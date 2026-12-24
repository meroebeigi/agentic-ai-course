"""One-based PDF pages, local embeddings and a reusable vector index."""
from functools import lru_cache
from pathlib import Path
from urllib.request import urlretrieve
import json
import hashlib
import numpy as np
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

URLS = {"vestas": "https://www.vestas.com/content/dam/vestas-com/global/en/investor/reports-and-presentations/financial/2024/fy-2024/Vestas%20Annual%20Report%202024.pdf.coredownload.inline.pdf",
        "novo": "https://www.novonordisk.com/content/dam/nncorp/global/en/investors/irmaterial/annual_report/2025/novo-nordisk-annual-report-2024.pdf"}
CACHE = Path(__file__).parent / ".cache"
MODEL = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache
def encoder():
    # Load the local embedding model once per Python process.
    from fastembed import TextEmbedding
    return TextEmbedding(MODEL, threads=4)


class LocalVectors(Embeddings):
    def embed_documents(self, texts):
        # Convert model arrays to the list format expected by LangChain.
        return [v.tolist() for v in encoder().embed(texts, batch_size=24)]

    def embed_query(self, text):
        # Use the same encoder for questions and documents so their vectors are comparable.
        return self.embed_documents([text])[0]


embeddings = LocalVectors()


@lru_cache
def pages(name):
    # Keep the original PDF page order and refresh extracted text when the source changes.
    CACHE.mkdir(exist_ok=True)
    file = CACHE / (name + ".pdf")
    if not file.exists():
        urlretrieve(URLS[name], file)
    cache = file.with_suffix(".json")
    if not cache.exists() or cache.stat().st_mtime < file.stat().st_mtime:
        data = [page.extract_text() or "" for page in PdfReader(file).pages]
        cache.write_text(json.dumps(data), encoding="utf8")
    data = json.loads(cache.read_text(encoding="utf8"))
    return [Document(page_content=text, metadata={"page": i, "source": name})
            for i, text in enumerate(data, 1)]


def split(docs):
    # Overlap chunks so a sentence near an edge can appear with its surrounding context.
    return RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)


class ReportIndex:
    def __init__(self, chunks):
        # Tie the cache to both the embedding model and the ordered text.
        self.chunks = chunks
        texts = [doc.page_content for doc in chunks]
        digest = hashlib.sha256((MODEL + json.dumps(texts)).encode()).hexdigest()[:20]
        path = CACHE / (digest + ".npy")
        if not path.exists():
            np.save(path, np.asarray(embeddings.embed_documents(texts), dtype="float32"))
        self.matrix = np.load(path, allow_pickle=False)
        self.matrix /= np.maximum(np.linalg.norm(self.matrix, axis=1, keepdims=True), 1e-12)

    def similarity_search_with_score(self, query, k=3):
        # Normalize the query before the dot product so the scores are cosine similarities.
        q = np.array(embeddings.embed_query(query))
        scores = self.matrix @ (q / np.linalg.norm(q))
        return [(self.chunks[i], float(scores[i])) for i in np.argsort(-scores)[:k]]

    def similarity_search(self, query, k=3):
        # Discard scores only when the caller needs documents alone.
        return [doc for doc, score in self.similarity_search_with_score(query, k)]


@lru_cache
def index(name):
    # Reuse an index for repeated questions about the same company.
    return ReportIndex(split(pages(name)))


if __name__ == "__main__":
    for name in URLS:
        print(name, len(pages(name)), "pages", flush=True)
        print(len(index(name).chunks), "chunks", flush=True)

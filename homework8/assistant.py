"""A short-lived conversation over two 2024 annual reports."""
from typing import Literal
import json
import re
from pathlib import Path
from pydantic import BaseModel
from models import model
from answers import retrieve_docs, cited
from reports import URLS


class Company(BaseModel):
    company: Literal["vestas", "novo", "unknown"]


class ReportChat:
    def __init__(self):
        # Keep the conversation on this object so separate chats do not share a company.
        self.history = []
        self.classifier = model("groq").with_structured_output(Company, method="json_schema")
        self.writer = model("azure")

    def ask(self, question):
        # Resolve the active report before retrieving evidence for this turn.
        previous = self.history[-1]["company"] if self.history else "unknown"
        # A named report takes precedence over stale conversation context.
        names = [name for name, label in (("vestas", "vestas"), ("novo", "novo nordisk"))
                 if label in question.casefold()]
        if len(names) == 1:
            name = names[0]
        elif names:
            name = "unknown"
        else:
            choice = self.classifier.invoke([
                ("system", "Choose vestas for wind energy and novo for pharmaceuticals. "
                 "For a follow-up use the previous company. Otherwise choose unknown."),
                ("human", f"Previous company: {previous}. Question: {question}")])
            name = choice.company
        if name == "unknown":
            return {"company": name, "answer": "Please specify Vestas or Novo Nordisk."}
        docs = retrieve_docs(name, question)
        assert all(d.metadata["source"] == name for d in docs)
        answer = cited(self.writer, name + " 2024: " + question, docs).content
        turn = dict(company=name, question=question, answer=answer,
                    retrieved=sorted({d.metadata["page"] for d in docs}))
        self.history.append(turn)
        return turn


def verify(history):
    # Check the company switch separately from the numerical and citation checks.
    assert [row["company"] for row in history] == ["vestas","vestas","novo"]
    for row in history:
        pages = set(map(int,re.findall(r"\d+", row["answer"].split("Sources: pages")[-1])))
        assert pages and pages <= set(row["retrieved"])
    assert "17295" in re.sub(r"[,.\s]", "", history[0]["answer"])
    assert "35100" in re.sub(r"[,\s]", "", history[1]["answer"])
    assert "insulin" in history[2]["answer"].lower()


if __name__ == "__main__":
    # Validate the saved answers before displaying the offline replay.
    history = json.loads(Path(__file__).with_name("example.json").read_text(encoding="utf8"))
    verify(history)
    for row in history:
        print(row["question"], row["answer"], sep="\n")
        print(URLS[row["company"]], "\n")
    print("Offline replay passed.")

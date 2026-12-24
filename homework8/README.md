# Session 8 · Retrieval, routing and runtime context

## Scope

Report indexing, source selection, simulated memory, page citations, and static and dynamic context.

## Goal

Answer follow-up questions about 2024 annual reports and switch companies when the user explicitly names another report.

## Approach

I split 373 PDF pages into 1,995 passages and used MiniLM to rank them locally. Text matching helps locate financial tables. Groq resolves follow-ups and Azure writes answers from the selected passages. The [saved answers](example.json) include retrieved page numbers.

## Challenges while running

The first run carried Vestas into a Novo Nordisk question. Explicit company names now override the previous turn. Another question asked for a turbine count, while the evidence gave capacity in megawatts. The assistant reported insufficient evidence.

## Learning outcome

I learned to check company, reporting period, units and page references separately. The [offline replay](offline-results.txt) checks the source switch and figures. A human still needs to read the cited tables.

## Exercise files and results

[ReDI’s Session 8 folder](https://github.com/ReDI-Aarhus/Agentic-AI/tree/d75d599c6f2648061675cae03229ec217d9be464/classes/08-rag) contains six labs and no separate homework assignment. [Homework 8](session_08.ipynb) is an independent report assistant. It remembers the previous company for follow-ups. Explicit company names take priority because the first model-only test incorrectly kept the old report after a company switch.

## Completed labs

- [Indexing](code/indexing.ipynb) compares cosine scores for turbines and cake.
- [RAG workflow](code/rag_workflow.ipynb) checks PDF page references before displaying an answer.
- [Routing](code/routing.ipynb) selects a report or skips retrieval for general questions.
- [Memory](code/rag_memory.ipynb) tests storing and recalling a fictional fact. The forget tool simulates removal as requested in the lab.
- [Static context](code/static_runtime_context.ipynb) supplies a name and language at invocation.
- [Dynamic context](code/dynamic_runtime_context.ipynb) updates state and records each graph visit.

## Run locally

Double-click **Run Homework 8.cmd** or run `python assistant.py` for the offline replay. To run live, install `python -m pip install -r requirements.txt`, select that environment in Jupyter and run the notebooks from this folder or its code directory. The first run downloads public PDFs and MiniLM model files. Cached reports and vectors stay local.

Set COURSE_ENV_FILE to a private dotenv file or use homework8/.env. The existing Documents/class4/.env is also supported. Use GROQ_API_KEY, OPENAI_API_KEY, OPENAI_ENDPOINT (Azure v1 URL) and AZURE_OPENAI_DEPLOYMENT. Groq GPT-OSS 120B handles dynamic context and routing. Azure handles report writing, memory and static context. Only the question and selected passages are needed for report writing. Live requests use quota.

## Source checks

Both reports use one-based PDF pages. [Vestas 2024](https://www.vestas.com/content/dam/vestas-com/global/en/investor/reports-and-presentations/financial/2024/fy-2024/Vestas%20Annual%20Report%202024.pdf.coredownload.inline.pdf) reports EUR 17,295 million revenue on page 10 and 35,100 year-end FTEs on page 11. [Novo Nordisk 2024](https://www.novonordisk.com/content/dam/nncorp/global/en/investors/irmaterial/annual_report/2025/novo-nordisk-annual-report-2024.pdf) lists insulin, GLP-1 and other diabetes therapies on page 110. These are historical report examples. A page-number check alone cannot confirm every generated statement.

The [saved embedding matrices and page index](results/) reproduce the vector rows for both reports.

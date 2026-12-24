# Session 6 · Multi-agent research and persistent memory

## Scope

Supervisor routing, retrieval, writing, retries, human approval and SQLite checkpoints. The evidence comes from simulated course material.

## Goal

Resume a conversation after restarting Python while keeping unrelated conversations separate.

## Approach

A supervisor clears stale state, a researcher selects facts and a Groq writer cites them. The [class labs](code/) compare a fixed pipeline with specialist routing, approval and memory. The [saved conversations](results/conversations.json) show the classroom runs, including an early fallback. The [example preferences](results/preferences.json) show which style each demonstration profile used.

## Challenges while running

Groq sometimes returned full-width citation brackets. I normalized them before checking source numbers. A fresh interpreter reopened the same checkpoint to verify persistence. The [failure tests](offline-results.txt) distinguish temporary outages from invalid input.

## Learning outcome

I learned that a thread checkpoint restores a conversation, while a separate profile table can share a preference. Valid citation numbers still need a factual check.

## Exercise files and results

[Completed notebook with test outputs and architecture notes](session_06.ipynb) · [Course assignment](https://github.com/ReDI-Aarhus/Agentic-AI/blob/main/classes/06-agents-multi-agent-memory/homework/lecture6_homework_research_assistant.ipynb)

A LangGraph supervisor sends a question to a keyword researcher. A Groq writer uses the numbered classroom statements to produce an answer. The evidence is simulated. SQLite restores each conversation by thread ID. A separate table stores the optional shared response style.

## Run locally

1. From this folder, install the packages with `python -m pip install -r requirements.txt`.
2. Set `GROQ_API_KEY` privately in the environment or a local ignored `.env`. You can also set `COURSE_ENV_FILE` to an existing dotenv file. The default model is `openai/gpt-oss-20b`. Override it with `GROQ_MODEL`.
3. Run `python demo.py` or double-click **Run Homework 6.cmd** on Windows. The demo sends two questions to Groq and handles an unknown topic locally. Run `python test_research.py` for offline failure tests.

To try another question, run this in the notebook after setup.

```python
print(ask("What are the costs of a multi-agent system?", "practice")["answer"])
```

The writer sends the question, prior question and retrieved evidence to Groq. Use classroom examples only. Keep the local SQLite files private. The notebook includes saved outputs, so you can read the results without making API calls.

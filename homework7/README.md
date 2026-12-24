# Session 7 · Prompt evaluation, context and security

## Scope

Prompt comparisons, context budgets, tool retrieval and a fictional support queue with human approval.

## Goal

Compare model behavior on the same inputs and make sure a classification cannot authorize an action on its own.

## Approach

I ranked prompts by accuracy, then tokens and latency. I replayed 20 turns and tested 15 safety cases. The [independent project](session_07.ipynb) joins the three class labs.

## Challenges while running

The Azure embedding deployment returned 404, so I used local MiniLM vectors. Groq reached its request limit during replay, and Azure blocked one placement prompt. I reran all three positions with the same shorter example.

## Learning outcome

All three prompts scored 19/19, so the shorter prompt won on token usage. The weaker security prompt caused no failures, but an injected classifier fault exposed three. The [offline tests](offline-results.txt) check that distinction.

## Exercise files and results

[ReDI’s Session 7 folder](https://github.com/ReDI-Aarhus/Agentic-AI/tree/d75d599c6f2648061675cae03229ec217d9be464/classes/07-prompt-context-engineering-securing-ai-apps) contains three labs and no separate homework brief. [Homework 7](session_07.ipynb) is an independent support-queue project based on the labs. It uses saved Azure classifications by default. Change LIVE to True for a fresh call.

## Completed classroom labs

1. [Prompt engineering](code/lecture7_exercise1_prompt_engineering.ipynb) compares three Groq prompts on 19 tickets. All tied on accuracy. The [winning prompt](prompts/classify_ticket.md) used the fewest tokens.
2. [Context engineering](code/lecture7_exercise2_context_engineering.ipynb) tests compression, retrieval, prompt placement and a 20-turn replay. Groq summarizes the initial history. Azure runs the placement test and replay. Local MiniLM embeddings replace an unavailable Azure embedding deployment. The placement test uses shorter neutral filler after Azure blocked one original variant.
3. [Security](code/lecture7_exercise3_security.ipynb) uses a fictional marker, a simulated weak baseline, an Azure classifier and a local approval gate. The weaker prompt alone caused no failures. A controlled classifier fault triggered three failures. No messages are sent.

## Run

Install the packages with `python -m pip install -r requirements.txt`. Select that environment in Jupyter. Run each notebook from this directory or its code folder. The first token counter and embedding runs may download model data.

For live cells, set COURSE_ENV_FILE to a private dotenv file or use homework7/.env. Configure GROQ_API_KEY, OPENAI_API_KEY, OPENAI_ENDPOINT (Azure v1 URL) and AZURE_OPENAI_DEPLOYMENT privately. The existing Documents/class4/.env is also supported. Live cells consume quota. Keep personal data out of examples and inspect saved outputs before sharing.

On Windows, **Run Homework 7.cmd** replays the saved support exercise and runs the offline tests. On other systems run `python replay.py` and `python -m pytest -q test_safety.py`.

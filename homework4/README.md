# Homework 4 · Structured output and model settings

[ReDI Aarhus assignment](https://github.com/ReDI-Aarhus/Agentic-AI/tree/main/classes/04-llm-applications-structured-output/homework)

I used Azure OpenAI for all three exercises. The code also accepts a standard OpenAI configuration.

## 1. Text classification

[The classifier](exercise1.py) uses a JSON schema to limit answers to valid labels. It sends one batch per task to reduce requests. Only the text goes to the model. Python compares predictions with the course labels locally.

| Task | Correct | Accuracy |
|---|---:|---:|
| Product sentiment | 7/10 | 70% |
| Email routing | 12/12 | 100% |
| Game chat moderation | 20/20 | 100% |

These results come from one live batch run. Reviews 7, 9 and 10 were classified as negative. The course labels were positive, neutral and positive. Review 10 describes switching puppy food and mentions unpleasant side effects, which may explain the disagreement.

The JSON examples come from the linked course homework. I kept the first ten reviews used by the starter (Kenneth12/productreviewsentiment) and included every email and chat example to cover all departments and both moderation outcomes.

## 2. Model parameters

[View the notebook with saved responses](exercise2.ipynb). The baseline and three trials use the same question. The eight-token limit cut off the answer before the number appeared. Run `python experiment.py` to repeat the experiment in a terminal.

## 3. Bonus chatbot

Run `python chatbot.py`. Give the chatbot a practice number, then ask it to recall the number. It sends the full conversation each turn and keeps history in memory until you type `quit`.

## Run locally

Install dependencies with `python -m pip install -r requirements.txt`. Set `COURSE_ENV_FILE` to your private dotenv file or create an ignored `.env` here. Set `OPENAI_API_KEY` and either `OPENAI_MODEL` for OpenAI or both `OPENAI_ENDPOINT` (Azure v1 URL) and `AZURE_OPENAI_DEPLOYMENT` for Azure. Use a deployment that supports structured outputs and sampling settings.

Run `python exercise1.py` or double-click **Run Homework 4.cmd** on Windows to run both exercises and optionally start the chatbot. Live calls use API quota. To read saved results without making requests, open the notebook on GitHub.

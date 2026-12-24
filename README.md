# Agentic AI coursework · ReDI School Aarhus

I built this collection to learn how a Python program can choose tools, remember a conversation and answer questions from documents. Each session includes commented code, examples and a README describing the goal, approach, execution challenges and learning outcomes.

## Sessions

| Session | What I built | What I checked |
| --- | --- | --- |
| [1 · Python foundations](homework1/) | Rule-based assistant and local tools | Priority order, invalid inputs and conversation history |
| [2 · Object-oriented programming](homework2/) | Coffee shop, library and gym models | Stock limits, inheritance and CSV round trips |
| [3 · Environments and APIs](homework3/) | File exercises, chat requests and image recognition | Python isolation, authentication and image input |
| [4 · Structured output](homework4/) | Three classifiers and a chatbot | Label accuracy, missing predictions and token limits |
| [5 · Tools and agents](homework5/) | Customer support and fictional application reviews | Tool selection, return boundaries and missing skill lookups |
| [6 · Persistent memory](homework6/) | Multi-agent assistant using simulated research | Restart recovery, separate threads and retry limits |
| [7 · Prompt evaluation](homework7/) | Support routing and simulated approval | 19 ticket labels, a 20-turn replay and 15 safety cases |
| [8 · Retrieval](homework8/) | Annual report assistant | Company changes, units and PDF page references |

Sessions 7 and 8 include independent practice projects because the course provided classroom labs without separate homework briefs. The original course materials are in [ReDI’s repository](https://github.com/ReDI-Aarhus/Agentic-AI/tree/main/classes).

## Reading and reproducing results

Open the notebooks on GitHub to inspect saved examples without using API quota. The [Session 5 notebook](homework5/session_05.ipynb) includes recorded observations and an optional live demonstration. For local checks, see the saved runs for [Session 1](homework1/offline-results.txt), [Session 5](homework5/offline-results.txt), [Session 6](homework6/offline-results.txt), [Session 7](homework7/offline-results.txt) and [Session 8](homework8/offline-results.txt). [Conversation examples](homework6/results/conversations.json) and [report vectors](homework8/results/) are available separately.

Use the requirements and run instructions in each session folder. Live examples may produce different results as models and service limits change. Keep credentials in an ignored local dotenv file and set `COURSE_ENV_FILE` to its path. Never paste credentials into notebook cells or outputs.

## In-class exercises

These completed notebooks adapt exercises from [ReDI School Aarhus, Agentic AI](https://github.com/ReDI-Aarhus/Agentic-AI/tree/d75d599c6f2648061675cae03229ec217d9be464/classes). All 17 classroom notebooks include saved results. Session 3 has no separate classroom notebook in the source repository.

| Session | Class materials |
| --- | --- |
| 1 | [Python refresher and object-oriented programming](homework1/code/) |
| 2 | [Object-oriented programming continued](homework2/code/) |
| 3 | [Course links and note about the empty code folder](homework3/code/) |
| 4 | [LLM applications and structured output](homework4/code/) |
| 5 | [Messages, structured output and tools](homework5/code/) |
| 6 | [Advanced agents, multi-agent workflows and memory](homework6/code/) |
| 7 | [Prompt engineering, context and security](homework7/code/) |
| 8 | [RAG, routing, memory and runtime context](homework8/code/) |


### Running the classroom notebooks

Install the [class dependencies](class-requirements.txt) with `python -m pip install -r class-requirements.txt`. Select that Python environment in Jupyter or VS Code and run each notebook from its own code directory.

Sessions 1 and 2 use standard Python. Session 4 uses Groq for chat and Azure OpenAI for chat, the [original ReDI banner](https://github.com/ReDI-Aarhus/Agentic-AI/blob/d75d599c6f2648061675cae03229ec217d9be464/assets/redi_banner.png) and structured responses. Session 5 uses Groq for messages and Azure for tools. Session 6 uses Groq. Session 7 uses Groq, Azure and local embeddings with its own [requirements](homework7/requirements.txt). Session 8 uses its own [RAG dependencies](homework8/requirements.txt). Orders, weather and approval actions are simulated.

Set COURSE_ENV_FILE to a private dotenv file containing GROQ_API_KEY, OPENAI_API_KEY, OPENAI_ENDPOINT (the Azure v1 base URL) and AZURE_OPENAI_DEPLOYMENT. The notebooks also recognize a local .env or Documents/class4/.env. Rerunning live examples consumes API quota. Review outputs before sharing any changes.

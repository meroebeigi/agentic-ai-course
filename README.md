# agentic-ai-course
Exercises and homework for ReDI School Aarhus Agentic AI System Development.

## Homework

- [Session 1 notebook](homework1/session_01.ipynb)
- [Session 2 notebook](homework2/session_02.ipynb)
- [Session 3 notebook](homework3/session_03.ipynb) and [input image](homework3/session_03_input.png)
- [Session 4 homework](homework4/) and [model parameter notebook](homework4/exercise2.ipynb)
- [Session 5 multi-tool agents](homework5/) and [notebook](homework5/session_05.ipynb)
- [Session 6 research assistant](homework6/) and [completed notebook](homework6/session_06.ipynb)
- [Session 7 independent support project](homework7/session_07.ipynb) and [setup](homework7/)
- [Session 8 independent report assistant](homework8/session_08.ipynb) and [setup](homework8/)

## In-class exercises

These completed notebooks adapt exercises from [ReDI School Aarhus, Agentic AI](https://github.com/ReDI-Aarhus/Agentic-AI/tree/d75d599c6f2648061675cae03229ec217d9be464/classes). All seventeen notebooks include saved results. Session 3 has no separate classroom notebook in the source repository.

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

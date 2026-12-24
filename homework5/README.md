# Homework 5 · Multi-tool agents

[Course assignment](https://github.com/ReDI-Aarhus/Agentic-AI/tree/main/classes/05-langchain-langgraph-tools-agents/homework) · [Notebook and observations](session_05.ipynb)

[agents.py](agents.py) defines the LangChain tools and the Pydantic review schema. [demo.py](demo.py) runs the five TechBuy questions, prints the full first exchange and checks whether the agent remembers the delivery date. It then prints structured reviews for two fictional applicants. The skill demand list is fixed classroom data.

## Running the exercises

Install the dependencies with `python -m pip install -r requirements.txt`. Run `python test_tools.py` for offline tests.

For the live examples, point `COURSE_ENV_FILE` at a private dotenv file or use an ignored `.env` in this folder. Supply `OPENAI_API_KEY` and either `OPENAI_MODEL` or the Azure v1 base URL in `OPENAI_ENDPOINT` with `AZURE_OPENAI_DEPLOYMENT`. Choose a model supporting tool calls and structured output.

Run `python demo.py` or double-click **Run Homework 5.cmd** on Windows. The launcher can reuse the existing Documents/class4 configuration. Live examples consume API quota. Conversation history stays in memory.

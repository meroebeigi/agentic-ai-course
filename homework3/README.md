# Session 3 · Python environments, files and model APIs

## Scope

Text files, imported utilities, virtual environments, private configuration, chat requests and image recognition.

## Goal

Run the same exercises reliably on Windows and keep model credentials separate from the notebook.

## Approach

The [combined lecture and homework notebook](session_03.ipynb) creates temporary projects and checks requests offline. The [live runner](run_session_03.py) uses Azure OpenAI for text and the [red square](session_03_input.png), then queries Groq. ReDI supplied [no separate class notebook](code/README.md) for this session.

## Challenges while running

The Windows Python shortcut did not point to the working interpreter. The launcher uses the installed Python 3.13 path. Groq initially returned HTTP 401 because two local configuration files contained different keys. The Documents copy authenticated successfully.

## Learning outcome

I learned to distinguish interpreter problems from authentication failures. A successful mock request checks the code path, while a live response verifies the provider configuration.

## Run the exercises

Install `openai` and `python-dotenv`. The notebook defaults to offline checks. On this computer, [Run Session 3.cmd](../Run%20Session%203.cmd) runs the live examples. On another machine, set `COURSE_ENV_FILE` and run `python run_session_03.py` from this folder.

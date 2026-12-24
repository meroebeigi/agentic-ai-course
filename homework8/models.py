"""Use only the selected provider's credentials. Never display raw provider errors."""
import os
from pathlib import Path
from dotenv import dotenv_values
from langchain_openai import ChatOpenAI


def model(provider):
    # Select the model and credentials together so the key goes to the correct provider.
    path = Path(os.getenv("COURSE_ENV_FILE") or Path(__file__).with_name(".env")).expanduser()
    if not path.exists() and not os.getenv("COURSE_ENV_FILE"):
        path = Path.home() / "Documents" / "class4" / ".env"
    private = dotenv_values(path, interpolate=False) if path.is_file() else {}

    def setting(key):
        # An explicit environment setting takes priority over the private file.
        value = os.getenv(key) or private.get(key)
        if not value:
            raise ValueError(f"Set {key} privately.")
        return value

    if provider == "groq":
        return ChatOpenAI(api_key=setting("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1",
                          model="openai/gpt-oss-120b", reasoning_effort="low",
                          temperature=0, use_responses_api=False, max_retries=1, timeout=50)
    if provider == "azure":
        return ChatOpenAI(api_key=setting("OPENAI_API_KEY"), base_url=setting("OPENAI_ENDPOINT"),
                          model=setting("AZURE_OPENAI_DEPLOYMENT"), use_responses_api=False,
                          temperature=0, max_retries=5, timeout=60)
    raise ValueError("Choose groq or azure.")

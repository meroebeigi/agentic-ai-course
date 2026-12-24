"""Shared Groq and OpenAI configuration. No credentials are stored in the notebook."""
import os
from pathlib import Path
from functools import lru_cache
from dotenv import dotenv_values
from openai import OpenAI

ROOT = Path(__file__).resolve().parent


@lru_cache
def connection():
    # Reuse one client and pair its endpoint with credentials for the chosen provider.
    path = Path(os.getenv("COURSE_ENV_FILE") or ROOT / ".env").expanduser()
    values = dotenv_values(path, interpolate=False)

    def setting(key):
        # An explicit environment setting takes priority over the private file.
        return os.getenv(key) or values.get(key)

    groq_key = setting("GROQ_API_KEY") or setting("GROQ_KEY")
    provider = (setting("COURSE_PROVIDER") or ("groq" if groq_key else "openai")).lower()
    if provider == "groq":
        key = groq_key
        endpoint = "https://api.groq.com/openai/v1"
        model = setting("GROQ_MODEL") or "openai/gpt-oss-20b"
    elif provider == "openai":
        key = setting("OPENAI_API_KEY")
        endpoint = setting("OPENAI_ENDPOINT")
        model = setting("AZURE_OPENAI_DEPLOYMENT" if endpoint else "OPENAI_MODEL")
    else:
        raise ValueError("Choose groq or openai for COURSE_PROVIDER.")
    if not key or not model:
        raise RuntimeError("Check your private .env file and model settings.")
    options = {"base_url": endpoint.rstrip("/") + "/"} if endpoint else {}
    return OpenAI(api_key=key, timeout=45, max_retries=4, **options), model


def complete(messages, **settings):
    # Report a safe status if a request fails, without printing provider details.
    client, model = connection()
    if model.startswith("openai/gpt-oss"):
        settings["reasoning_effort"] = "low"
    try:
        result = client.chat.completions.create(model=model, messages=messages, **settings)
    except Exception as error:
        status = getattr(error, "status_code", None)
        raise RuntimeError(f"Request failed ({status or 'connection error'}). Check your model and credentials.") from None
    choice = result.choices[0]
    return choice.message.content or "", choice.finish_reason, result.usage.completion_tokens

"""Shared OpenAI configuration. No credentials are stored in the notebook."""
import os
from pathlib import Path
from functools import lru_cache
from dotenv import dotenv_values
from openai import OpenAI

ROOT = Path(__file__).resolve().parent


@lru_cache
def connection():
    path = Path(os.getenv("COURSE_ENV_FILE") or ROOT / ".env").expanduser()
    values = dotenv_values(path, interpolate=False)

    def setting(key):
        return os.getenv(key) or values.get(key)

    key = setting("OPENAI_API_KEY")
    endpoint = setting("OPENAI_ENDPOINT")
    model = setting("AZURE_OPENAI_DEPLOYMENT") if endpoint else setting("OPENAI_MODEL")
    if not key or not model:
        raise RuntimeError("Check your private .env file and model settings.")
    options = {"base_url": endpoint.rstrip("/") + "/"} if endpoint else {}
    return OpenAI(api_key=key, timeout=45, max_retries=4, **options), model


def complete(messages, **settings):
    client, model = connection()
    try:
        result = client.chat.completions.create(model=model, messages=messages, **settings)
    except Exception as error:
        status = getattr(error, "status_code", None)
        raise RuntimeError(f"Request failed ({status or 'connection error'}). Check your model and credentials.") from None
    choice = result.choices[0]
    return choice.message.content or "", choice.finish_reason, result.usage.completion_tokens

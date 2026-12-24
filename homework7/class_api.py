"""Send only the supplied classroom prompts. Never print provider exceptions."""
from pathlib import Path
import os
import time
from dotenv import dotenv_values
from openai import OpenAI

root = Path(__file__).resolve().parent
path = Path(os.getenv("COURSE_ENV_FILE") or root / ".env").expanduser()
if not path.exists() and not os.getenv("COURSE_ENV_FILE"):
    path = Path.home() / "Documents" / "class4" / ".env"


def setting(name):
    # Stop before sending a request if the required setting is missing.
    value = os.getenv(name) or dotenv_values(path, interpolate=False).get(name)
    if not value:
        raise ValueError(f"Configure {name} privately.")
    return value


def ask(system, user, provider="groq", temperature=0, json_mode=False, n=1):
    # Measure the full request time and return token usage alongside the answer.
    groq = provider == "groq"
    url = "https://api.groq.com/openai/v1" if groq else setting("OPENAI_ENDPOINT")
    key = setting("GROQ_API_KEY" if groq else "OPENAI_API_KEY")
    model = "openai/gpt-oss-20b" if groq else setting("AZURE_OPENAI_DEPLOYMENT")
    options = {"reasoning_effort": "low"} if groq else {}
    if json_mode:
        options["response_format"] = {"type": "json_object"}
    start = time.monotonic()
    try:
        with OpenAI(api_key=key, base_url=url, max_retries=5, timeout=60) as client:
            response = client.chat.completions.create(
                model=model, messages=[{"role":"system","content":system},
                                       {"role":"user","content":user}],
                temperature=temperature, n=n, **options)
    except Exception as exc:
        raise RuntimeError(f"Provider request failed ({getattr(exc, 'status_code', 'network')})") from None
    values = [c.message.content or "" for c in response.choices]
    return (values[0] if n == 1 else values), round(time.monotonic()-start, 2), response.usage.total_tokens

"""Run Session 3 offline checks and live exercises without printing credentials."""
import base64
import json
import os
from pathlib import Path
import struct
import zlib
from dotenv import dotenv_values

root = Path(__file__).resolve().parent
os.chdir(root)
# Load only the course variables needed by the live cells.
config = dotenv_values(os.getenv("COURSE_ENV_FILE") or root / ".env", interpolate=False)
for key in ("OPENAI_API_KEY", "OPENAI_ENDPOINT", "AZURE_OPENAI_DEPLOYMENT", "OPENAI_MODEL", "GROQ_API_KEY", "GROQ_KEY", "GROQ_MODEL", "GROQ_COMPARE_MODELS"):
    if config.get(key):
        os.environ.setdefault(key, config[key])

# A deterministic PNG fixture for the notebook's image recognition exercise.
def chunk(tag, data):
    # A PNG chunk stores the data length and a checksum for the tag and data.
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))

png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 256, 256, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress((b"\0" + b"\xff\0\0" * 256) * 256)) + chunk(b"IEND", b""))
(root / "session_03_input.png").write_bytes(png)
os.environ["OPENAI_IMAGE_URL"] = "data:image/png;base64," + base64.b64encode(png).decode()
print("Saved session_03_input.png")
cells = json.loads((root / "session_03.ipynb").read_text(encoding="utf-8-sig"))["cells"]
scope = {}
failed = []
for i, cell in enumerate(cells, 1):
    if cell["cell_type"] != "code":
        continue
    code = "".join(cell["source"])
    switches = [s for s in ("RUN_OPENAI", "RUN_OPENAI_IMAGE", "RUN_GROQ") if s + " = False" in code]
    if not switches:
        exec(compile(code, f"Cell {i}", "exec"), scope)
        continue
    for switch in switches:
        try:
            if switch != "RUN_GROQ" and not os.getenv("OPENAI_API_KEY"):
                raise KeyError()
            live = code.replace(switch + " = False", switch + " = True")
            if os.getenv("GROQ_COMPARE_MODELS"):
                live = live.replace("RUN_COMPARISON = False", "RUN_COMPARISON = True")
            exec(compile(live, f"Cell {i}", "exec"), scope)
        except Exception as exc:
            failed.append(switch)
            print(switch, "failed:", type(exc).__name__, getattr(exc, "status_code", "") or "")
if failed:
    print("Check private settings for", ", ".join(failed))
    raise SystemExit(1)
print("Session 3 completed successfully.")

import json
import os
from pathlib import Path

source = Path(__file__).resolve().parent / "entry.txt"
text = source.read_text(encoding="utf-8").strip()

if not text or len(text) > 200:
    raise SystemExit(f"gate: {len(text)} chars, need 1..200")

folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
folder.mkdir(parents=True, exist_ok=True)
(folder / "entry.txt").write_text(text, encoding="utf-8")

print(json.dumps({"chars": len(text), "out": str(folder / "entry.txt"), "status": "done"}))

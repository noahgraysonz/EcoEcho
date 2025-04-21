import json
from pathlib import Path
from typing import Any, Dict, List

DATA_DIR = Path.home() / ".ecoecho"
DATA_FILE = DATA_DIR / "data.json"


def ensure_store() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text(json.dumps({"habits": [], "logs": []}, ensure_ascii=False, indent=2))


def read_store() -> Dict[str, Any]:
    ensure_store()
    return json.loads(DATA_FILE.read_text() or "{}")


def write_store(data: Dict[str, Any]) -> None:
    ensure_store()
    DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2))


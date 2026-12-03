"""The next session is kept only when a will was written."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['sessionwill']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import sessionwill

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, close):
    root = Path(directory) / "session"
    root.mkdir(parents=True, exist_ok=True)
    if close:
        sessionwill.close_session(root, "ship the lease", ["date is March"], ["calendar slip"])
    try:
        text = sessionwill.resume_session(root)
    except FileNotFoundError as exc:
        return _refuse(str(exc))
    return _keep(directory, text)

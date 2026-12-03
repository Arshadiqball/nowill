"""sessionwill — the next session cannot start without a will."""
from __future__ import annotations

from pathlib import Path


def close_session(root: Path, goal: str, decisions: list[str], risks: list[str]) -> Path:
    if not goal.strip():
        raise ValueError("goal required")
    if any(not item.strip() for item in decisions + risks):
        raise ValueError("blank decision or risk")
    path = root / "WILL.md"
    lines = ["# Session will", "", f"goal: {goal.strip()}", "", "## Decisions"]
    lines.extend(f"- {item.strip()}" for item in decisions)
    lines.append("")
    lines.append("## Risks")
    lines.extend(f"- {item.strip()}" for item in risks)
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def resume_session(root: Path) -> str:
    path = root / "WILL.md"
    if not path.exists():
        raise FileNotFoundError("WILL.md required")
    text = path.read_text(encoding="utf-8")
    if "goal:" not in text:
        raise RuntimeError("will has no goal")
    return text

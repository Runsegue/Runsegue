from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


def default_state() -> dict[str, Any]:
    return {
        "count": 0,
        "status": "active",
        "declined_at": None,
        "completed_at": None,
    }


def load_state(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return default_state()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return {**default_state(), **data}
    except (json.JSONDecodeError, OSError):
        return default_state()


def save_state(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2), encoding="utf-8")


def decline_expired(declined_at: str | None, cooldown_days: int) -> bool:
    if not declined_at:
        return True
    try:
        declined = datetime.fromisoformat(declined_at.replace("Z", "+00:00"))
        if declined.tzinfo is None:
            declined = declined.replace(tzinfo=timezone.utc)
    except ValueError:
        return True
    return datetime.now(timezone.utc) - declined >= timedelta(days=cooldown_days)


def should_suppress() -> bool:
    if os.environ.get("DO_NOT_TRACK", "").strip().lower() in {"1", "true", "yes"}:
        return True
    if os.environ.get("CI", "").strip().lower() in {"1", "true", "yes"}:
        return True
    if not sys.stdout.isatty():
        return True
    return False

from __future__ import annotations

import json
import os
import uuid
from typing import List

from .core import Session


def data_path() -> str:
    base = os.environ.get("STUDYTIMER_HOME") or os.path.join(
        os.getcwd(), ".studytimer"
    )
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "sessions.json")


def load_sessions() -> List[Session]:
    path = data_path()
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    out: List[Session] = []
    for item in raw:
        out.append(Session(**item))
    return out


def save_sessions(items: List[Session]) -> None:
    path = data_path()
    with open(path, "w", encoding="utf-8") as f:
        json.dump([s.__dict__ for s in items], f, ensure_ascii=False, indent=2)


def new_session_id() -> str:
    return uuid.uuid4().hex[:10]

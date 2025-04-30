from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
from typing import Optional, List, Dict


@dataclass
class Session:
    id: str
    kind: str  # "study" or "break"
    tag: Optional[str]
    start: str  # ISO8601
    end: Optional[str] = None

    def duration_minutes(self) -> float:
        if not self.end:
            return 0.0
        s = datetime.fromisoformat(self.start)
        e = datetime.fromisoformat(self.end)
        return round((e - s).total_seconds() / 60.0, 2)


def iso_now() -> str:
    # keep seconds precision for readability in logs
    return datetime.now().isoformat(timespec="seconds")


def summarize_day(sessions: List[Session], day: datetime) -> Dict[str, float]:
    start = datetime(day.year, day.month, day.day)
    end = start + timedelta(days=1)
    total = {"study": 0.0, "break": 0.0}
    for s in sessions:
        st = datetime.fromisoformat(s.start)
        if start <= st < end:
            total[s.kind] += s.duration_minutes()
    return total


def week_bounds(dt: datetime):
    # Monday as start
    start = dt - timedelta(days=dt.weekday())
    start = datetime(start.year, start.month, start.day)
    end = start + timedelta(days=7)
    return start, end


def summarize_week(sessions: List[Session], dt: datetime) -> Dict[str, float]:
    start, end = week_bounds(dt)
    total = {"study": 0.0, "break": 0.0}
    for s in sessions:
        st = datetime.fromisoformat(s.start)
        if start <= st < end:
            total[s.kind] += s.duration_minutes()
    return total

from studytimer.core import Session, summarize_day
from datetime import datetime


def test_duration():
    s = Session(id="x", kind="study", tag=None, start="2025-04-26T12:00:00", end="2025-04-26T12:25:00")
    assert abs(s.duration_minutes() - 25.0) < 0.01


def test_summarize_day():
    day = datetime(2025, 4, 26)
    ss = [
        Session(id="1", kind="study", tag="math", start="2025-04-26T09:00:00", end="2025-04-26T09:30:00"),
        Session(id="2", kind="break", tag=None, start="2025-04-26T09:30:00", end="2025-04-26T09:40:00"),
        Session(id="3", kind="study", tag="cs", start="2025-04-27T10:00:00", end="2025-04-27T10:25:00"),
    ]
    out = summarize_day(ss, day)
    assert out["study"] == 30.0
    assert out["break"] == 10.0

from studytimer.core import Session


def test_duration():
    s = Session(id="x", kind="study", tag=None, start="2025-04-26T12:00:00", end="2025-04-26T12:25:00")
    assert abs(s.duration_minutes() - 25.0) < 0.01


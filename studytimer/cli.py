import argparse
from datetime import datetime, timedelta
from typing import Optional

from .core import Session, iso_now, summarize_day, summarize_week
from .storage import load_sessions, save_sessions, new_session_id


def start(kind: str, tag: Optional[str], minutes: Optional[int]):
    sessions = load_sessions()
    s = Session(id=new_session_id(), kind=kind, tag=tag, start=iso_now())
    if minutes and minutes > 0:
        # auto-end for scripted usage
        s.end = (datetime.fromisoformat(s.start) + timedelta(minutes=minutes)).isoformat(
            timespec="seconds"
        )
    sessions.append(s)
    save_sessions(sessions)
    return s


def end():
    sessions = load_sessions()
    for s in reversed(sessions):
        if s.end is None:
            s.end = iso_now()
            save_sessions(sessions)
            return s
    raise SystemExit("No active session to end.")


def report(today: bool, week: bool):
    sessions = load_sessions()
    now = datetime.now()
    if today:
        t = summarize_day(sessions, now)
        print(f"today study={t['study']}m break={t['break']}m")
        # list tags summary (rough)
        by_tag = {}
        for s in sessions:
            if not s.end:
                continue
            if s.start[:10] == now.date().isoformat():
                key = s.tag or "_untagged"
                by_tag[key] = by_tag.get(key, 0.0) + s.duration_minutes()
        if by_tag:
            print("tags:")
            for k, v in sorted(by_tag.items()):
                print(f"  {k}: {v}m")
    if week:
        w = summarize_week(sessions, now)
        print(f"week study={w['study']}m break={w['break']}m")


def build_parser():
    p = argparse.ArgumentParser(prog="studytimer", description="CLI study timer")
    sp = p.add_subparsers(dest="cmd", required=True)

    p_start = sp.add_parser("start", help="start a session")
    p_start.add_argument("kind", choices=["study", "break"])
    p_start.add_argument("--tag", dest="tag")
    p_start.add_argument("--minutes", type=int)

    # alias for convenience
    for alias in ("study", "break"):
        pa = sp.add_parser(alias, help=f"shortcut for start {alias}")
        pa.add_argument("--tag")
        pa.add_argument("--minutes", type=int)

    sp.add_parser("end", help="end the latest active session")

    p_report = sp.add_parser("report", help="show reports")
    p_report.add_argument("--today", action="store_true")
    p_report.add_argument("--week", action="store_true")

    return p


def main():
    p = build_parser()
    args = p.parse_args()
    if args.cmd == "start":
        s = start(args.kind, args.tag, args.minutes)
        print(f"started {s.kind} id={s.id} tag={s.tag} at {s.start}")
        if s.end:
            print(f"auto-ended at {s.end}")
    elif args.cmd in ("study", "break"):
        s = start(args.cmd, getattr(args, "tag", None), getattr(args, "minutes", None))
        print(f"started {s.kind} id={s.id} tag={s.tag} at {s.start}")
        if s.end:
            print(f"auto-ended at {s.end}")
    elif args.cmd == "end":
        s = end()
        print(f"ended id={s.id} at {s.end}")
    elif args.cmd == "report":
        report(args.today, args.week)


if __name__ == "__main__":
    main()

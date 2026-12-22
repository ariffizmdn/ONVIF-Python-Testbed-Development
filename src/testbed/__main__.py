"""Run a synthetic session from the command line."""

import argparse
from pathlib import Path
from uuid import uuid4

from testbed.session import run_synthetic_session
from testbed.store import SQLiteStore


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path("data/sessions/synthetic.sqlite3"))
    parser.add_argument("--session-id", default=None)
    parser.add_argument("--scenario", default="synthetic pilot")
    args = parser.parse_args()
    args.db.parent.mkdir(parents=True, exist_ok=True)
    with SQLiteStore(args.db) as store:
        session = run_synthetic_session(store, args.session_id or str(uuid4()), args.scenario)
        count = len(store.list_events(session.session_id))
    print(f"Session {session.session_id}: {session.status}, {count} events in {args.db}")
    if session.status != "completed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()

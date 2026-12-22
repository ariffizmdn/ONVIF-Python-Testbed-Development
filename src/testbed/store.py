"""SQLite persistence for session and event records."""

from datetime import datetime
import json
from pathlib import Path
import sqlite3

from testbed.models import Event, Session, SessionStatus

_SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
    session_id TEXT PRIMARY KEY,
    started_at_utc TEXT NOT NULL,
    ended_at_utc TEXT,
    input_mode TEXT NOT NULL,
    scenario TEXT NOT NULL,
    status TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS events (
    event_id TEXT PRIMARY KEY,
    session_id TEXT NOT NULL REFERENCES sessions(session_id),
    source_id TEXT NOT NULL,
    event_type TEXT NOT NULL,
    timestamp_utc TEXT NOT NULL,
    payload TEXT NOT NULL,
    media_ref TEXT
);
CREATE INDEX IF NOT EXISTS events_session_time ON events(session_id, timestamp_utc);
"""


def _stamp(value: datetime) -> str:
    return value.isoformat(timespec="microseconds")


class SQLiteStore:
    def __init__(self, path: str | Path):
        self._db = sqlite3.connect(str(path))
        self._db.row_factory = sqlite3.Row
        self._db.execute("PRAGMA foreign_keys = ON")
        self._db.executescript(_SCHEMA)

    def __enter__(self) -> "SQLiteStore":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self._db.close()

    def create_session(self, session: Session) -> None:
        if session.status != "running":
            raise ValueError("new session must be running")
        with self._db:
            self._db.execute(
                "INSERT INTO sessions VALUES (?, ?, ?, ?, ?, ?)",
                (session.session_id, _stamp(session.started_at_utc), None,
                 session.input_mode, session.scenario, session.status),
            )

    def get_session(self, session_id: str) -> Session:
        row = self._db.execute("SELECT * FROM sessions WHERE session_id = ?", (session_id,)).fetchone()
        if row is None:
            raise KeyError(session_id)
        return Session(row["session_id"], datetime.fromisoformat(row["started_at_utc"]),
                       datetime.fromisoformat(row["ended_at_utc"]) if row["ended_at_utc"] else None,
                       row["input_mode"], row["scenario"], row["status"])

    def append_event(self, event: Event) -> None:
        session = self.get_session(event.session_id)
        if session.status != "running":
            raise ValueError("events require a running session")
        if event.timestamp_utc < session.started_at_utc:
            raise ValueError("event cannot precede session start")
        with self._db:
            self._db.execute(
                "INSERT INTO events VALUES (?, ?, ?, ?, ?, ?, ?)",
                (event.event_id, event.session_id, event.source_id, event.event_type,
                 _stamp(event.timestamp_utc), json.dumps(event.payload, allow_nan=False), event.media_ref),
            )

    def finish_session(self, session_id: str, ended_at_utc: datetime, status: SessionStatus) -> None:
        current = self.get_session(session_id)
        if current.status != "running" or status == "running":
            raise ValueError("only a running session can be finished")
        finished = Session(session_id, current.started_at_utc, ended_at_utc,
                           current.input_mode, current.scenario, status)
        latest = self._db.execute("SELECT MAX(timestamp_utc) FROM events WHERE session_id = ?",
                                  (session_id,)).fetchone()[0]
        if latest and finished.ended_at_utc < datetime.fromisoformat(latest):
            raise ValueError("session cannot end before its latest event")
        with self._db:
            self._db.execute("UPDATE sessions SET ended_at_utc = ?, status = ? WHERE session_id = ?",
                             (_stamp(finished.ended_at_utc), status, session_id))

    def list_events(self, session_id: str) -> list[Event]:
        self.get_session(session_id)
        rows = self._db.execute("SELECT * FROM events WHERE session_id = ? ORDER BY timestamp_utc, rowid",
                                (session_id,)).fetchall()
        return [Event(row["event_id"], row["session_id"], row["source_id"], row["event_type"],
                      datetime.fromisoformat(row["timestamp_utc"]), json.loads(row["payload"]), row["media_ref"])
                for row in rows]

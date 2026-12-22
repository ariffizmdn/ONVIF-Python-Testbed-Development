from dataclasses import replace
from datetime import UTC, datetime, timedelta
import sqlite3

import pytest

from testbed.models import Event, Session
from testbed.store import SQLiteStore

START = datetime(2026, 1, 1, tzinfo=UTC)


def test_session_and_events_round_trip(tmp_path):
    session = Session("s1", START, None, "simulated", "pilot", "running")
    events = [Event(f"e{i}", "s1", "mic", "audio_chunk_received",
                    START + timedelta(milliseconds=i), {"channels": 2}) for i in range(3)]
    path = tmp_path / "session.sqlite3"
    with SQLiteStore(path) as store:
        store.create_session(session)
        for event in events:
            store.append_event(event)
        store.finish_session("s1", START + timedelta(seconds=1), "completed")
    with SQLiteStore(path) as store:
        assert store.get_session("s1") == replace(session, ended_at_utc=START + timedelta(seconds=1), status="completed")
        assert store.list_events("s1") == events
        assert len(store.list_events("s1")) == 3


def test_duplicate_session_and_event_ids_are_rejected():
    session = Session("s1", START, None, "simulated", "pilot", "running")
    event = Event("e1", "s1", "mic", "audio_chunk_received", START, {})
    with SQLiteStore(":memory:") as store:
        store.create_session(session)
        with pytest.raises(sqlite3.IntegrityError):
            store.create_session(session)
        store.append_event(event)
        with pytest.raises(sqlite3.IntegrityError):
            store.append_event(event)


def test_finished_session_cannot_accept_events():
    with SQLiteStore(":memory:") as store:
        store.create_session(Session("s1", START, None, "simulated", "pilot", "running"))
        store.finish_session("s1", START, "completed")
        with pytest.raises(ValueError, match="running"):
            store.append_event(Event("e1", "s1", "mic", "audio_chunk_received", START, {}))

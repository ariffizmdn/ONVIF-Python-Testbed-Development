from datetime import UTC, datetime, timedelta, timezone

import pytest

from testbed.models import Event, Session


def test_session_can_start_without_an_end_time():
    session = Session("s1", datetime(2026, 1, 1, tzinfo=UTC), None,
                      "simulated", "pilot", "running")
    assert session.ended_at_utc is None


def test_session_rejects_naive_timestamps():
    with pytest.raises(ValueError, match="UTC"):
        Session("s1", datetime(2026, 1, 1), None, "simulated", "pilot", "running")


def test_session_rejects_non_utc_timestamps():
    with pytest.raises(ValueError, match="UTC"):
        Session("s1", datetime(2026, 1, 1, tzinfo=timezone(timedelta(hours=8))),
                None, "simulated", "pilot", "running")


def test_session_rejects_end_before_start():
    start = datetime(2026, 1, 1, tzinfo=UTC)
    with pytest.raises(ValueError, match="before"):
        Session("s1", start, start - timedelta(seconds=1), "simulated", "pilot", "completed")


def test_completed_session_requires_end_time():
    with pytest.raises(ValueError, match="ended_at_utc"):
        Session("s1", datetime(2026, 1, 1, tzinfo=UTC), None, "simulated", "pilot", "completed")


def test_event_requires_identifiers_and_json_payload():
    with pytest.raises(ValueError, match="event_id"):
        Event("", "s1", "mic", "audio_chunk_received", datetime.now(UTC), {})
    with pytest.raises(ValueError, match="payload"):
        Event("e1", "s1", "mic", "audio_chunk_received", datetime.now(UTC), {"x": float("nan")})


def test_event_has_no_outcome_field():
    event = Event("e1", "s1", "mic", "audio_chunk_received", datetime.now(UTC), {"channels": 2})
    assert not hasattr(event, "outcome")
    assert event.media_ref is None

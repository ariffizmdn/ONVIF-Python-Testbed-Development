from datetime import UTC, datetime

from testbed.session import run_synthetic_session
from testbed.sources import make_audio_chunk, make_video_frame
from testbed.store import SQLiteStore

START = datetime(2026, 1, 1, tzinfo=UTC)


def test_synthetic_inputs_are_repeatable():
    audio = make_audio_chunk(0)
    frame = make_video_frame(0)
    assert audio == make_audio_chunk(0)
    assert len(audio) == 320
    assert frame == make_video_frame(0)
    assert len(frame) == 16 * 12
    assert frame != make_video_frame(1)


def test_offline_session_records_audio_and_video():
    with SQLiteStore(":memory:") as store:
        session = run_synthetic_session(store, "s1", "pilot", started_at=START)
        events = store.list_events("s1")
        assert session.status == "completed"
        assert session.input_mode == "simulated"
        assert store.get_session("s1") == session
        assert len(events) == 6
        assert [e.event_type for e in events] == ["audio_chunk_received", "video_frame_received"] * 3
        assert session.ended_at_utc == events[-1].timestamp_utc


def test_source_failure_is_saved_and_session_stops():
    def broken_source(session):
        raise ValueError("invalid synthetic input")

    with SQLiteStore(":memory:") as store:
        session = run_synthetic_session(store, "s2", "failure trial", started_at=START, source=broken_source)
        assert session.status == "failed"
        events = store.list_events("s2")
        assert len(events) == 1
        assert events[0].event_type == "input_failed"
        assert events[0].payload["reason"] == "invalid synthetic input"


def test_missing_synthetic_input_is_reported():
    def audio_only(session):
        from testbed.sources import synthetic_events

        yield next(synthetic_events(session))

    with SQLiteStore(":memory:") as store:
        session = run_synthetic_session(store, "s3", "missing video", started_at=START, source=audio_only)
        assert session.status == "failed"
        assert store.list_events("s3")[-1].payload["reason"] == "missing synthetic events"

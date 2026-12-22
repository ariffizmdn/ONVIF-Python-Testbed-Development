"""Run a simulated session and persist its lifecycle and observations."""

from collections.abc import Callable, Iterable
from collections import Counter
from datetime import UTC, datetime

from testbed.models import Event, Session
from testbed.sources import synthetic_events
from testbed.store import SQLiteStore


def run_synthetic_session(
    store: SQLiteStore,
    session_id: str,
    scenario: str,
    *,
    started_at: datetime | None = None,
    source: Callable[[Session], Iterable[Event]] = synthetic_events,
) -> Session:
    session = Session(session_id, started_at or datetime.now(UTC), None, "simulated", scenario, "running")
    store.create_session(session)
    last_time = session.started_at_utc
    status = "completed"
    counts: Counter[str] = Counter()
    try:
        events = iter(source(session))
    except Exception as exc:
        events = iter(())
        failure = exc
    else:
        failure = None

    while failure is None:
        try:
            event = next(events)
            if event.session_id != session_id or event.timestamp_utc < session.started_at_utc:
                raise ValueError("source event does not match the session")
        except StopIteration:
            break
        except Exception as exc:
            failure = exc
            break
        store.append_event(event)
        counts[event.event_type] += 1
        last_time = max(last_time, event.timestamp_utc)

    if failure is None and counts != {"audio_chunk_received": 3, "video_frame_received": 3}:
        failure = ValueError("missing synthetic events" if counts["audio_chunk_received"] < 3
                             or counts["video_frame_received"] < 3 else "unexpected synthetic events")
    if failure is not None:
        status = "failed"
        store.append_event(Event(f"{session_id}:input_failed", session_id, "synthetic_input",
                                 "input_failed", last_time, {"reason": str(failure) or type(failure).__name__}))
    store.finish_session(session_id, last_time, status)
    return store.get_session(session_id)

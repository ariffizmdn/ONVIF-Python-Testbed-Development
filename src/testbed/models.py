"""Validated records for experimental sessions and observations."""

from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from typing import Literal

InputMode = Literal["live", "recorded", "simulated"]
SessionStatus = Literal["running", "completed", "failed", "interrupted"]


def _text(value: str, field: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a nonempty string")


def _utc(value: datetime, field: str) -> None:
    if not isinstance(value, datetime) or value.utcoffset() != timedelta(0):
        raise ValueError(f"{field} must be a timezone-aware UTC datetime")


@dataclass(frozen=True, slots=True)
class Session:
    session_id: str
    started_at_utc: datetime
    ended_at_utc: datetime | None
    input_mode: InputMode
    scenario: str
    status: SessionStatus

    def __post_init__(self) -> None:
        _text(self.session_id, "session_id")
        _text(self.scenario, "scenario")
        _utc(self.started_at_utc, "started_at_utc")
        if self.input_mode not in ("live", "recorded", "simulated"):
            raise ValueError("invalid input_mode")
        if self.status not in ("running", "completed", "failed", "interrupted"):
            raise ValueError("invalid status")
        if self.ended_at_utc is None:
            if self.status != "running":
                raise ValueError("ended_at_utc is required for a finished session")
        else:
            _utc(self.ended_at_utc, "ended_at_utc")
            if self.status == "running":
                raise ValueError("running session cannot have ended_at_utc")
            if self.ended_at_utc < self.started_at_utc:
                raise ValueError("ended_at_utc cannot be before started_at_utc")


@dataclass(frozen=True, slots=True)
class Event:
    event_id: str
    session_id: str
    source_id: str
    event_type: str
    timestamp_utc: datetime
    payload: dict
    media_ref: str | None = None

    def __post_init__(self) -> None:
        for field in ("event_id", "session_id", "source_id", "event_type"):
            _text(getattr(self, field), field)
        _utc(self.timestamp_utc, "timestamp_utc")
        if self.media_ref is not None:
            _text(self.media_ref, "media_ref")
        if not isinstance(self.payload, dict):
            raise ValueError("payload must be a JSON object")
        try:
            json.dumps(self.payload, allow_nan=False)
        except (TypeError, ValueError) as exc:
            raise ValueError("payload must contain JSON-compatible values") from exc

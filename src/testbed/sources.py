"""Deterministic synthetic audio and video inputs for offline checks."""

from collections.abc import Iterator
from datetime import timedelta
from math import pi, sin, sqrt

from testbed.models import Event, Session

SAMPLE_RATE_HZ = 16_000
CHANNELS = 2
FRAME_WIDTH = 16
FRAME_HEIGHT = 12


def make_audio_chunk(index: int) -> tuple[float, ...]:
    """Return 10 ms of interleaved stereo samples in the range [-1, 1]."""
    return tuple(0.5 * sin(2 * pi * 440 * (index * 160 + n) / SAMPLE_RATE_HZ + channel * 0.2)
                 for n in range(160) for channel in range(CHANNELS))


def make_video_frame(index: int) -> bytes:
    """Return a grayscale frame containing a moving bright square."""
    left = index % (FRAME_WIDTH - 2)
    return bytes(255 if left <= x < left + 3 and 4 <= y < 7 else 0
                 for y in range(FRAME_HEIGHT) for x in range(FRAME_WIDTH))


def synthetic_events(session: Session) -> Iterator[Event]:
    for index in range(3):
        audio = make_audio_chunk(index)
        frame = make_video_frame(index)
        at = session.started_at_utc + timedelta(milliseconds=index * 10)
        yield Event(f"{session.session_id}:audio:{index}", session.session_id, "synthetic_audio",
                    "audio_chunk_received", at,
                    {"chunk_index": index, "sample_rate_hz": SAMPLE_RATE_HZ, "channels": CHANNELS,
                     "samples_per_channel": len(audio) // CHANNELS,
                     "rms": sqrt(sum(v * v for v in audio) / len(audio))})
        yield Event(f"{session.session_id}:video:{index}", session.session_id, "synthetic_video",
                    "video_frame_received", at + timedelta(milliseconds=5),
                    {"frame_index": index, "width_px": FRAME_WIDTH, "height_px": FRAME_HEIGHT,
                     "mean_gray": sum(frame) / len(frame)})

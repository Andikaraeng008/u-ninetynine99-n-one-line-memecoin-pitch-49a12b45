"""Emit the $MOONRENT pitch chosen for this bounty."""

from pathlib import Path

PITCH = "$MOONRENT: we cannot afford the moon, so we are renting a timeshare on it, two weeks a year."
TARGET = Path("/output/entry.txt")


def emit_pitch() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(PITCH.encode("utf-8"))


if __name__ == "__main__":
    emit_pitch()

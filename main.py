"""Restart Required to Update: the honest one-line popup.

Assembles the popup text from its three beats and stores the result in
/output/entry.txt for the sealed grader.
"""

from pathlib import Path

BEATS = [
    "Restart required to install updates.",
    "Your deadline is in ten minutes.",
    "So is mine.",
]


def popup_text() -> str:
    return " ".join(BEATS)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(popup_text(), encoding="utf-8")


if __name__ == "__main__":
    emit()

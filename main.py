"""The alarm clock's excuse, in its own guilty voice.

Against the naive crowd: the brief's own phrase (hit snooze on
itself) is what thousands will submit, along with dead batteries
and 'you looked peaceful'. This line instead gives the clock a
specific memory and a coward's logic: it did its job, got
negotiated down by a half-asleep diplomat, and chose surrender.
The treaty image is the quotable twist. 90 of 160 characters.
"""

import os

LINE = (
    "I did wake you: you said 'five more minutes' like a man "
    "signing a treaty, so I stood down."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

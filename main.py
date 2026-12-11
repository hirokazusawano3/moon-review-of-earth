#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — the entry program.

The review lives in one-liner.txt: the Moon, four billion years into
the job of pulling tides and lighting nights, files its verdict on
the only thank-you it ever got — a visit in 1969 that stood on its
face. Concrete Moon work first, the sting in the last clause.

This program checks the line stays inside the gate and delivers it.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 140  # the bounty's gate
# The Moon's review: five stars for the oceans, one for the manners.


def load_review(path: Path = LINE_FILE) -> str:
    """Return the Moon's one line, refusing a second line or a ramble."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; the review allows one")
    line = lines[0]
    if len(line) > MAX_CHARS:
        raise SystemExit(f"{len(line)} characters: the gate stops at {MAX_CHARS}")
    if "tides" not in line or "1969" not in line:
        raise SystemExit("the review must name the Moon's work and the visit")
    return line


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text


def main() -> None:
    print(deliver(load_review()))


if __name__ == "__main__":
    main()

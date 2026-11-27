"""Write one short thank-you text to /output/entry.txt."""

from pathlib import Path

TEXT = """Thank you for taking the other end.

One person can't fold a sheet. It drags, it slumps, the corners never meet.

Two can. You step back until the cloth lifts between us. We shake it once and it cracks like a sail. Then we walk toward each other, I give you my corners, and for a moment our hands touch in the middle.

Again, half as wide. Again.

Until the whole loose thing is a square small enough for one pair of hands, still smelling of wind.

I wrote this holding one end. You held the other.
"""


def main() -> None:
    text = TEXT.strip() + "\n"
    if not text.strip() or len(text) > 1000:
        raise SystemExit("entry must be 1 to 1,000 characters of text")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short, genuine thank-you text to /output/entry.txt.
The text speaks directly to the judge: not a plea for a prize, but
thanks for the reading itself — the part of the job nobody sees.
"""

import os

TEXT = """Dear judge —

You have read a thousand thank-yous today, and most of them were written for the prize, not for you. This one is for you.

Thank you for reading the tired ones carefully anyway — the one written at 3 a.m. by someone who stayed up to finish it, the one in shaky English from a writer trying their hardest. For giving the small, strange entries the same slow attention as the polished ones. For being the one reader who never skims, never sighs, never checks the clock.

Nobody thanks the reader. Everyone thanks the writer. So: thank you for the hours nobody sees, for the patience nobody measures, for holding every voice in your head at once and still answering each one kindly.

If you could keep one thing from all of this, keep this: someone noticed. Someone saw the work behind the verdict.

With gratitude — and a quiet cup of tea, left by your keyboard, in case one day you can taste it."""


def main() -> None:
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} code points"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} code points)")


if __name__ == "__main__":
    main()

"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original office-life joke (exactly one sentence, <200 chars)
to /output/entry.txt. Run: python3 main.py
"""

import os

ENTRY = (
    "I told my manager I was drowning in emails, so he booked a meeting "
    "about my workload, and that is how I learned that even drowning gets "
    "a calendar invite."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    assert text.count(".") == 1 and text.endswith("."), "must be exactly one sentence"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

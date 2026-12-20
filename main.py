"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes one original line (1-139 chars) — the text an alarm clock would
send its owner after the fifth snooze — to /output/entry.txt.
"""
import os
import sys

LINE = "Fifth snooze. The blanket filed for custody, the floor is freezing, and your 9 AM meeting just marked you absent."


def main():
    # Gate: one line, 1-139 chars, no newlines, CRs, or control characters.
    if not (1 <= len(LINE) <= 139):
        print(f"entry length {len(LINE)} out of range 1-139", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in LINE):
        print("entry must be a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("entry must not start or end with whitespace", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)}-char entry to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

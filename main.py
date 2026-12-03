#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan -- make.fun entry.

Writes the final seven-day desk-break plan to entry.txt in
$MAKEFUN_OUTPUT_DIR (or /output). Python 3.13 standard library only.
"""

import os

TEXT = """Seven-Day Desk-Break Plan: 5 min a day, no equipment. Each day ends: breathe in 4, out 6, x5.
Day 1 - 9:30: gaze far away 20 sec; shoulder rolls back x10; chin tucks, hold 5 sec, x5.
Day 2 - 11:00: eyes closed, rest 20 sec; ear to shoulder, hold 10 sec each side; squeeze shoulder blades, hold 5 sec, x5.
Day 3 - 1:30: side bends, hold 10 sec each side, x3; wrist circles x10 each way; blink slowly x10.
Day 4 - 3:00: stand, reach arms up, hold 10 sec, x3; shoulder rolls forward x10; chin tucks, hold 5 sec, x5.
Day 5 - 10:00: palms over closed eyes 20 sec; hands clasped behind back, lift gently, hold 10 sec, x3; ankle circles x10 each way.
Day 6 - 2:00: seated knee lifts x10 each; head turns slowly, hold 5 sec each side; gaze far away 20 sec.
Day 7 - 4:30: best of the week - gaze 20 sec, shoulder rolls x10, chin tucks x5, side bends each side - then breathe."""


def main() -> None:
    # Gate self-check: entry must be 1-1000 chars of non-whitespace text.
    if not (1 <= len(TEXT) <= 1000 and TEXT.strip()):
        raise SystemExit(f"entry length {len(TEXT)} fails the 1-1000 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Where the GPS Finally Gives Up -- make.fun entry (program/v1).

Design (written from the judge brief, not from any other entry):
the line is spoken by the GPS itself at the exact moment it stops
helping. It opens with the device's own record (it has guided millions
of drivers), then confesses the betrayal (this driver is the first one
it abandons), and signs off with a flat, passive-aggressive "Good luck."
No stock phrasing: no "recalculating", no "signal lost", no "fastest
route". The joke is the device quietly blaming the person holding it,
in its own voice -- a confession, not a description of a device.
"""

import os

LINE = "I have guided 4 million drivers. You are the first one I am abandoning. Good luck."

def main() -> None:
    # Gate from the brief: the entry must be 1-200 characters. Fail loudly
    # instead of writing an out-of-gate line.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line outside the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

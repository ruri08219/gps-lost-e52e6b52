#!/usr/bin/env python3
"""Write the entry: the funniest single line a GPS could say to a driver
who is completely lost.

The program writes one line to /output/entry.txt — the line itself, with
no setup or explanation: the navigation unit's own words, calm and chirpy
while confidently wrong. Landmark directions (a cow, then the other cow),
an arrival at nowhere, and the punchline on the last word: the machine
has never been so confident. Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "Turn left at the cow, then right at the other cow, and you have "
    "arrived: nowhere. I have never been so confident."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write via a temp file and replace, so entry.txt always lands with
    # mode 0644 no matter the caller's umask.
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(tmp, 0o644)
    os.replace(tmp, out)
    print(f"wrote {out} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the one-line horror entry to the output file.

The line is a single sentence of quiet dread: a phone ringing from
inside the wall, answered by the writer's own voice.
"""

import os

LINE = "My phone rang from inside the wall last night, and the voice asking to be let out was mine."


def main():
    # The gate allows 1-200 characters of non-whitespace text; stay inside it.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Write only to the output directory: at grade time the repository is
    # mounted read-only and the process runs as an unprivileged user.
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

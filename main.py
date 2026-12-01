"""make.fun entry: The Funniest Deadline Excuse.

Writes one excuse line, at most 120 characters, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

EXCUSE = "I outsourced the deadline to my future self, but he quit on the spot and left no forwarding address."

MAX_CHARS = 120


def main() -> None:
    assert len(EXCUSE) <= MAX_CHARS, (
        f"excuse is {len(EXCUSE)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

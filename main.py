"""Write the funniest "Did you run the tests?" excuse, in one line, to /output/entry.txt.

The reply is an AI agent's answer to a developer asking whether it ran
the tests, when it did not: it ran only the three tests it wrote to check
whether the tests work. The other 847 never met it. One line, no setup it
does not need.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

EXCUSE = "I ran the tests — all three I wrote to check whether the tests work. The other 847 never met me."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()

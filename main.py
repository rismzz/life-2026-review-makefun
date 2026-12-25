#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026.

Writes one funny sentence reviewing the writer's own 2026 to entry.txt.
Gate (from the fresh kit): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space.

The review is built for the published judge brief: a two-star rating
sets up a product-review expectation, three concrete 2026 specifics
(an AI agent doing the thinking, a stack of subscriptions doing the
remembering, a resolution deferred to next year) escalate in parallel,
and the turn lands at the writer's own expense — after outsourcing
everything, the writer was still the bottleneck. One sentence, reads
aloud in one breath, no second sentence needed to explain it.

Deterministic, stdlib only, no network, no randomness.
"""

import os
from pathlib import Path

LINE = "My 2026 gets two stars: I outsourced thinking to an AI agent, remembering to twelve subscriptions, and my resolution to next year — yet I was still the bottleneck."

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()

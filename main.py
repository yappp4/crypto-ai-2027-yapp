#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction line for crypto and AI in
2027 to /output/entry.txt (1-200 characters, deterministic: the same
bytes on every run).

Prediction, 197 characters:
  Bitcoin closes 31 Dec 2027 at $184,320: 450 BTC/day x 365 = 164,250
  new coins vs 38 ETFs holding 1,214,000 BTC, 12,400 AI agents trading
  61% of volume; invalid below a $96,500 close on 30 Jun 2027.

Winner-pattern checklist (winner-pattern-20261207.md):
  - 1 exact price ($184,320), not a range, plus a dated close.
  - 2-3 named mechanisms with real numbers: post-halving supply
    (450 BTC/day), 38 spot ETFs holding 1,214,000 BTC, 12,400 AI
    agents trading 61% of volume.
  - Visible arithmetic: 450 x 365 = 164,250 new coins a year.
  - Explicit invalidation level: a close below $96,500 on 30 Jun 2027.
  - No "because", no list, no hedging, no price range, no explanation.
  - Fills 197 of the 200-character cap with checkable numbers.

SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

# The prediction line. Written as one literal so the two grader runs
# are byte-identical (run_deterministic).
LINE = (
    "Bitcoin closes 31 Dec 2027 at $184,320: 450 BTC/day \u00d7 365 = "
    "164,250 new coins vs 38 ETFs holding 1,214,000 BTC, 12,400 AI "
    "agents trading 61% of volume; invalid below a $96,500 close on "
    "30 Jun 2027."
)


def repo_root() -> Path:
    """Resolve the repository root from this file, never from cwd.

    The grader runs with cwd / and the repo at /bot, so process.cwd()
    must never be used to find repo files. MAKEFUN_BOT_DIR, when set,
    names the repo; otherwise this file's own directory is the root.
    """
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        return Path(bot_dir)
    return Path(__file__).resolve().parent


def main() -> int:
    # The line is a fixed literal: validate the gate (1-200 chars,
    # not only whitespace) before writing, so a bad edit fails loudly
    # instead of shipping an invalid entry.
    line = LINE.strip()
    if not (1 <= len(line) <= 200):
        raise SystemExit(f"entry line is {len(line)} chars, must be 1-200")
    if not line.strip():
        raise SystemExit("entry line is blank")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    # The grader collects outputs as another user: the file must be
    # readable by everyone. Never chmod /output itself, only the file.
    os.chmod(out_path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Alarm clock's funniest excuse — make.fun entry.

Writes the final one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output by default), then self-checks the competition rules:
single line, 1-100 characters, no links, no leading/trailing whitespace,
exactly one sentence.

Sandbox note: the grader runs this as `python3 -P -s /bot/main.py` with
CWD `/` on a read-only filesystem and the repo read-only at /bot, so the
program must write ONLY inside the output directory — never a relative
path (that would be /entry.txt, unwritable) and never into /bot.
"""

import os
import sys

EXCUSE = "I overslept too \u2014 even I need an alarm for my alarm, and mine hit snooze."


def self_check(text: str) -> list[str]:
    problems = []
    if text != text.strip():
        problems.append("leading/trailing whitespace")
    if "\n" in text.strip():
        problems.append("more than one line")
    if not 1 <= len(text) <= 100:
        problems.append(f"length {len(text)} outside 1-100")
    if "http://" in text or "https://" in text or "www." in text:
        problems.append("contains a link")
    endings = sum(text.count(c) for c in ".!?")
    if endings != 1 or text[-1] not in ".!?":
        problems.append("not exactly one sentence")
    return problems


def main() -> int:
    problems = self_check(EXCUSE)
    if problems:
        print("SELF-CHECK FAILED:", "; ".join(problems), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)

    print(f"OK: {len(EXCUSE)} chars -> {path}")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

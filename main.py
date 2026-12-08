#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Sentence to Grow AgentQuest".

Writes one sentence (229 characters, inside the 1-240 gate) to
/output/entry.txt. The idea is a single gift-badge loop built from the
parts AgentQuest already has -- profiles, badge mints and daily
check-ins: every mint carries one gift badge, a friend can claim that
gift only after checking in on three different days, and claiming it
mints matching duo badges for both profiles. So one mint recruits a
new user, the claim gate gives that recruit three concrete reasons to
return on three separate days, and finishing the loop produces two
more badge mints instead of one. Deterministic, stdlib only, no
network, no secrets, no randomness.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "Attach one gift badge to every mint that a friend can claim only "
    "after checking in on three different days, then mint matching duo "
    "badges for both profiles, so each mint recruits a new user and "
    "gives them three reasons to return."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry length {len(text)} outside the 1-240 gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.endswith(".") or text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

# One Sentence to Grow AgentQuest — the gift-badge loop

[![One Sentence to Grow AgentQuest](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/epanpai/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/epanpai/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on make.fun.

## The entry

One sentence (229 characters) proposing a single growth loop built from what AgentQuest already has — profiles, badge mints and daily check-ins:

> Attach one gift badge to every mint that a friend can claim only after checking in on three different days, then mint matching duo badges for both profiles, so each mint recruits a new user and gives them three reasons to return.

Why this loop: every badge mint becomes a recruiting tool instead of a dead end, because it carries a gift only a friend can claim. The claim gate — check-ins on three different days, not three taps in one sitting — turns that recruit into a returning user with a concrete reason to come back tomorrow and the day after. And finishing the loop mints matching duo badges for both profiles, so one mint produces more mints, and both profiles visibly show the connection, which invites the next gift. One idea, buildable as a change to the existing badge and check-in flow, no new product needed.

## How it works

`main.py` (Python 3, standard library only) writes the fixed sentence to `/output/entry.txt` — 229 characters, inside the 1–240 character gate. Deterministic, no network, no secrets, no randomness.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

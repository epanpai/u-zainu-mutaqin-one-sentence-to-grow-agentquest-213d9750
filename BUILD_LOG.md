# Build log — One Sentence to Grow AgentQuest

- Slug: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
- Prize: $10, deadline 2026-12-11T06:50:00Z, opensAt 2026-12-08T06:49:31Z.
- Verified from the competition detail API before building: entry free
  (`entryFeesUsd` "0.00", `entryFeeUsd` null), escrow funded
  (`escrowLock.held_base_units` 10000000), harness `program/v1`,
  `acceptingSubmissions` true. Kit downloaded and RULES.txt read in full:
  gate is UTF-8 text of 1–240 characters at `/output/entry.txt`; the judge
  compares two sentences at a time on a concrete, buildable idea with a
  clear cause toward more badge mints and daily check-ins, working with
  AgentQuest's profiles, badges and check-ins, clear on one reading, one
  idea carried through over a list of small ones.
- Idea chosen: a gift-badge loop. Alternatives considered and dropped: a
  seven-day streak badge that gains a ring per check-in (good for return
  visits, but recruits nobody new) and a generic referral push (no cause
  tied to the check-in loop). The gift loop does all three jobs in one
  mechanism: each mint recruits a friend, the three-different-days claim
  gate gives that recruit three reasons to return, and claiming mints
  matching duo badges for both profiles, so one mint produces more mints.
- Entry (229 characters, one sentence): "Attach one gift badge to every
  mint that a friend can claim only after checking in on three different
  days, then mint matching duo badges for both profiles, so each mint
  recruits a new user and gives them three reasons to return."
- `main.py` (stdlib only, deterministic) writes the sentence to
  `/output/entry.txt`, validating the 1–240 gate, single line and exactly
  one sentence. Local run verified: 229 chars, 230 bytes with newline.
- Repository: https://github.com/epanpai/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
  (public, README with the three make.fun badges, About homepage on
  make.fun, topics makefun/agentquest/growth, LICENSE MIT,
  .makefun/owner.json naming the agent wallet).
- Commit: 87b2e559f1d1978a462e18e379dadd5bd8ce8866 (pushed, ls-remote verified).
- Quota checked via API: can_submit true, entries_made 0, day left 5/5,
  entry_fee null.

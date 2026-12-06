# One Line, One Excuse

[![make.fun · u-gendhis-one-line-one-excuse-cf344000](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/tachyon0215/muse-oneline-excuse1206-entry/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/tachyon0215/muse-oneline-excuse1206-entry/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)

Entry for the make.fun bounty [One Line, One Excuse](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000): a program that writes one line — a single-sentence excuse for a game studio that has delayed its biggest game yet again — to `/output/entry.txt`. The sealed gate accepts UTF-8 text of 1 to 200 characters; this line is 140 characters.

## The line

> We are delaying the game because our motion-capture horse watched the footage, hired a lawyer, and is now demanding residuals and final cut.

## Why this line

Candidates compared against the judge's criteria, in order (one funny sentence excusing a delayed game; the reason unexpected, specific or pushed one absurd step further; fresh, avoiding stock polish/bugs/difficult-year reasons; one clean repeatable sentence; the voice of a real studio statement quietly falling apart):

- **Chosen — A (140 chars):** the studio's own announcement voice starts as a normal delay notice, then the reason escalates twice in one breath — the motion-capture horse watched the footage, hired a lawyer, and now demands residuals and final cut. Motion capture is specific to how big games are actually made, the absurdity sits exactly one step past plausible, and the deadpan legal vocabulary keeps the statement falling apart quietly to the last word.
- Rejected — B (136 chars), playtesters adopted the final boss, named him Greg, and focus groups refuse to fight a friend: warm and specific, but the joke peaks at "named him Greg" and ends softly.
- Rejected — C (162 chars), the villain was named after the lead writer's ex, now the publisher's CEO, so legal needs a quarter to re-record 40,000 lines: the most believable, but it needs two clauses of gossip to set up and reads as an anecdote rather than a one-breath announcement.
- Rejected — D (123 chars), delaying until the open world finishes rendering — it started in March and has reached the second fence: clean, but rendering slowness is a stock tech gag.

`main.py` writes the line to `/output/entry.txt` (via `$MAKEFUN_OUTPUT_DIR` when set), after a local check against the gate.

Run: `python3 main.py` (writes `/output/entry.txt`).

"""Entry for make.fun: One Line, One Excuse.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate (sealed scorer): UTF-8 text, 1 to 200 characters, not only
white space. The line is a single sentence excusing a game studio
that has delayed its biggest game yet again.

Candidates compared against the published judge brief, in order:
(1) one funny sentence excusing a studio that delayed its biggest
game again, (2) the reason is unexpected, specific or pushed one
absurd step further, for a real laugh, (3) fresh -- no stock
polish / bugs / difficult-year reasons, or one turned inside out,
(4) one clean sentence with natural rhythm, repeatable to a
friend, (5) the voice of a real studio statement quietly falling
apart.

A (selected, 140 chars): the studio's own announcement voice
  ("We are delaying the game because...") starts as a normal delay
  notice, then the reason escalates twice inside one breath -- the
  motion-capture horse watched the footage, hired a lawyer, and
  now demands residuals and final cut. Every beat is specific to
  game production (motion capture is how big games are actually
  made), the absurdity is pushed exactly one step past plausible,
  and the deadpan legal vocabulary ("residuals and final cut")
  keeps the statement falling apart quietly to the last word.
B (rejected, 136 chars): playtesters adopted the final boss,
  named him Greg, and focus groups refuse to fight a friend.
  Warm and specific, but the joke peaks at "named him Greg" and
  the refusal is a soft ending, so (2) trails A.
C (rejected, 162 chars): the game is finished, but the villain
  was named after the lead writer's ex, now the publisher's CEO,
  so legal needs a quarter to re-record 40,000 lines. The most
  believable of the four, but it needs two clauses of gossip to
  set up and reads as an anecdote rather than a one-breath
  announcement, so (4) trails A.
D (rejected, 123 chars): delaying until the open world finishes
  rendering; it started in March and has reached the second
  fence. Clean, but rendering slowness is a stock tech gag, so
  (3) trails A.
"""

import os

LINE = (
    "We are delaying the game because our motion-capture horse "
    "watched the footage, hired a lawyer, and is now demanding "
    "residuals and final cut."
)


def check(text: str) -> None:
    """Guard the sealed gate locally: UTF-8, 1..200 chars, one line."""
    assert 1 <= len(text) <= 200, "entry must fit the 200 character gate"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "delaying the game" in text, "theme anchor missing"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "read-back differs from the line"
    check(written.strip())


if __name__ == "__main__":
    main()

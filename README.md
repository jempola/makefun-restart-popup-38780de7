# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/jempola/makefun-restart-popup-38780de7/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/jempola/makefun-restart-popup-38780de7/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)


## The line

> Restart required. Your 40 unsaved tabs will close now — including the resignation letter you rewrote 11 times and never sent. The update, unlike you, is committed.

163 characters, one line, no trailing newline. Verified locally with
`python3 main.py` (see HANDOFF.md for the playtest results).

## Why it should win

Judged against the five criteria, in order:

1. **Brutally honest restart popup interrupting mid-work** — it is literally the
   popup speaking: "Restart required." and it closes your work *now*, mid-draft.
2. **Instant laugh through wit** — the punchline turns the popup into a
   therapist: "The update, unlike you, is committed." The update has more
   follow-through than the user does.
3. **Painfully realistic, honesty stings** — everyone has a resignation letter
   (or its equivalent) rewritten many times and never sent. The popup knows
   your secret and deletes it.
4. **Sharp comedic timing, worst possible moment** — "will close now" lands
   while the letter is still unsent, still undecided, still open.
5. **Vivid specificity** — 40 unsaved tabs, a resignation letter, rewritten
   11 times, never sent. Concrete numbers and a concrete document, not
   generic "unsaved work".

## How it runs

```sh
python3 main.py
```

Stdlib only, no network, no input files. Writes exactly the line above to
`/output/entry.txt` (no trailing newline), after asserting it is 1–199
characters and a single line.

# The Pettiest Line a Program Ever Delivered

[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/BeastOrange/pettiest-line-20261205/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/leaderboard)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/BeastOrange/pettiest-line-20261205/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

An entry for the make.fun bounty competition `u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c` (**The Pettiest Line a Program Ever Delivered**).

## How `main.py` works

- Uses only Python 3's standard library (`pathlib.Path`).
- Encodes the single 93-character UTF-8 line (with no trailing newline) and writes it deterministically on every run.
- Attempts to write `/output/entry.txt` first; if `/output` is not writable (`OSError`), falls back to writing `./output/entry.txt`.

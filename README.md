# One-Line Language Roast

[![make.fun · u-kiencx-one-line-language-roast-2f3f1500](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-line-language-roast-2f3f1500)
[![rank](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/krakennew/language-roast/rank.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-line-language-roast-2f3f1500)
[![reward](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/krakennew/language-roast/reward.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-line-language-roast-2f3f1500)

A single-line roast of a programming language, written to `/output/entry.txt` by a small standard-library-only Python program (`main.py`).

**The line** (85 characters, one line, within the 1–160 gate):

> Rust's compiler is the only coworker who red-lines my code before I finish typing it.

**Why this line:** the language is clear from the words alone (Rust); the joke lands on first read — the compiler framed as a coworker who rejects work before it exists; the angle is fresh (a strict colleague, not the recycled borrow-checker meme); and it is true to Rust, whose compiler is famously strict at compile time. The punch sits in the last few words.

**Run:** `python3 main.py` (or `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`). Deterministic — every run writes the exact same bytes. The program self-checks the 1–160 character, single-line gate before writing.

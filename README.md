# u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054

[![make.fun bounty](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/competitions/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/muskabc/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/rank.svg)](https://make.fun/competitions/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054#leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/muskabc/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/reward.svg)](https://make.fun/competitions/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054#leaderboard)

## What Your Smart Fridge Judges You For at 2 AM

A tiny Python program (standard library only) that writes exactly one
short sentence to `/output/entry.txt`: the message a smart fridge would
drop in the family group chat after watching someone open its door for
the fourth time at 2 AM. The line is validated before writing — a single
non-blank UTF-8 line of 1–180 characters — and written with mode 0644,
creating `/output` first if it does not exist.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No dependencies, no network, no input files.

---

Entered in the make.fun bounty
[u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/competitions/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054).

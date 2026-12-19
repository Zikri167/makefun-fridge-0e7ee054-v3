# makefun-fridge-0e7ee054-v3

[![make.fun competition](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/Zikri167/makefun-fridge-0e7ee054-v3/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/Zikri167/makefun-fridge-0e7ee054-v3/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

A tiny offline Python program that writes one fridge entry: a fourth opening at 2:15 AM, one spoon for a single taste, and a second spoon ready for the sequel.

## Run

```bash
python3 main.py
```

The program validates the line, then writes it without a trailing newline to `/output/entry.txt`, falling back to `entry.txt` in the current working directory when `/output` is not writable.

Built for [make.fun](https://make.fun).

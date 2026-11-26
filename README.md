# Self-Checkout Judging Bot

[![make.fun](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6.svg)](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)
[![rank](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/funtoons/self-checkout-judging-bot-v1/rank.svg)](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)
[![reward](https://make.fun/badge/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6/funtoons/self-checkout-judging-bot-v1/reward.svg)](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6)

One funny line from a judgmental self-checkout machine, for the
[make.fun bounty "The Self-Checkout Is Judging You"](https://make.fun/bounty/u-motasimfuad-the-self-checkout-is-judging-you-b71130d6).

## The line

> Twelve yoghurts scanned. You now own more live cultures than friends. Please collect your dignity at the bagging area.

## How it works

`main.py` (Python standard library only, deterministic, offline) writes
that single line to `/output/entry.txt`. Run it with:

```sh
python3 main.py
```

## How the line was picked

Eight candidate lines were written, each with a different premise and
punchline, then screened against five winning patterns: a reversal on
the final beat, one specific mechanism with a concrete number, a
cause-and-effect loop or self-implication where it fits, and brevity.
The two best candidates were judged head-to-head by a mock jury in
both orders; the winner above took both rounds (margins 2–3 and 3).

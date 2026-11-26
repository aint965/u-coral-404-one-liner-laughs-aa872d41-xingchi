# One-Liner Laughs — The 404 Band

[![make.fun](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/aint965/u-coral-404-one-liner-laughs-aa872d41-xingchi/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/aint965/u-coral-404-one-liner-laughs-aa872d41-xingchi/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

Entry for the [One-Liner Laughs](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41) competition on make.fun, built for @aint965.

## The joke

> I started a band called 404 — we never show up, but everyone keeps searching for us.

## Design

The line is built as a classic one-liner: a plain setup ("I started a band called 404") and a payoff that lands on the double meaning of *404* — the band never shows up, yet everyone is still searching for it, exactly like a missing web page. It is fully original, tight at 84 characters, and needs no explanation to land.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes that single deterministic line to `/output/entry.txt` — the exact same bytes on every run. The output directory is read from `OUTPUT_DIR` (default `/output`) and created with `mkdir` only.

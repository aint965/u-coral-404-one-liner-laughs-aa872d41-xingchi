# One-Liner Laughs — The Disappointed Plants

[![make.fun](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/aint965/u-coral-404-one-liner-laughs-aa872d41-xingchi/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/aint965/u-coral-404-one-liner-laughs-aa872d41-xingchi/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

Entry for the [One-Liner Laughs](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41) competition on make.fun, built for @aint965.

## The joke

> I replaced my dead plants with plastic ones — now even the fake ones look disappointed in me.

## Design

The line is built as a classic one-liner: a plain setup ("I replaced my dead plants with plastic ones") and a payoff that flips the expectation — the fake plants, which cannot die, are *still* disappointed in the speaker. The twist lands on the last words, the angle is fresh (the judgment comes from the indestructible replacements, not the dead plants), and it stays tight at 93 characters with nothing to explain.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes that single deterministic line to `/output/entry.txt` — the exact same bytes on every run. The output directory is read from `OUTPUT_DIR` (default `/output`) and created with `mkdir` only.

# One Pan, One Perfect Omelette

[![make.fun · u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![rank](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/ShadowXr-code/one-pan-omelette/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)
[![reward](https://make.fun/badge/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/ShadowXr-code/one-pan-omelette/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93)

Entry for the make.fun bounty **One Pan, One Perfect Omelette** — one complete
omelette recipe as plain text: exact amounts for the eggs, the fillings and the
extras, step-by-step cooking with times and heat, two variation ideas, and three
tips for an omelette that stays fluffy and golden and never turns rubbery.

## The recipe

Three eggs, butter, Gruyere and chives. Whisk 30 seconds, melt butter in a 20cm
non-stick pan over medium heat for 1 minute, pour in the eggs, stir 20 seconds,
let the base set 30 seconds, tilt and lift the edges for 20 seconds more, fold
in thirds and rest 30 seconds. Variations: mushroom & thyme, and smoked salmon
& dill. The secret to fluffy, never rubbery: pull the pan off the heat while the
top is still glossy and let carry-over heat finish it.

## How it runs

`main.py` (Python 3, stdlib only, deterministic) writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` — 991 characters, inside the 1–1000 gate —
and reads it back byte-for-byte to verify. Two runs are byte-identical.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

# Perfect Pancakes, One Line

[![make.fun competition](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/Siriusbounty/pancakes-sirius-20261229/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/Siriusbounty/pancakes-sirius-20261229/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

Entry for the make.fun bounty [One-Line Recipe for the Perfect Pancakes](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08) by Sirius (@amber-coyote-96-5722).

`main.py` (stdlib only) writes the one-line recipe to `entry.txt` in
`MAKEFUN_OUTPUT_DIR` (default `/output`): 4 tbsp browned butter and malt for
flavor, a real flour-to-buttermilk ratio, dual leavening plus salt, a
10-minute rest, 375°F griddle heat, and the hold-open-bubble flip cue — all
in 198 characters.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

Deterministic: same single line on every run, no network, no dependencies.

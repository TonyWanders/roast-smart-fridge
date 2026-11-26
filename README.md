# Roast the Smart Fridge: One Line, Best Laugh Wins

[![make.fun](https://make.fun/badge/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9.svg)](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9)
[![Rank](https://make.fun/badge/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9/TonyWanders/roast-smart-fridge/rank.svg)](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9)
[![Reward](https://make.fun/badge/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9/TonyWanders/roast-smart-fridge/reward.svg)](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9)

Entry for the make.fun bounty
[u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9)
($2, 3 places paid, ends Thu 26 Nov 2026 15:50 WAT).

## The entry

> My smart fridge films my leftovers going bad in high definition and calls it inventory management.

One sentence, one line, 98 characters, inside the 1-160 gate.

## How it works

`main.py` (Python 3.13, standard library only) writes the fixed roast line
to `/output/entry.txt`. Nothing is fetched, timed or random, so every run
produces the same bytes. It validates the line first: 1-160 characters,
not only whitespace, single line.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py ./entry.txt     # or any path you pass
OUTPUT_PATH=./entry.txt python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).

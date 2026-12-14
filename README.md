[![The Product Photo Prompt Formula competition — u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tanakatsu33/makefun-ppf-1214-a/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/tanakatsu33/makefun-ppf-1214-a/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable fill-in product photo prompt formula with every photographic decision locked as a named slot, plus one filled candle example. Built for [The Product Photo Prompt Formula competition](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/product-photo-output python3 main.py
```

Writes the fixed 730-character, 98-word prompt to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default: `/output`), without a trailing newline. Uses only the Python standard library and checks the competition's text limits before writing.

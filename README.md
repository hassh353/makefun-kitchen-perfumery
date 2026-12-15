# makefun-kitchen-perfumery

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/hassh353/makefun-kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/hassh353/makefun-kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Entry for the make.fun bounty "Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe": a short beginner DIY perfume recipe inspired by La Vie Est Belle, built only from its public notes (top blackcurrant and pear; heart iris, jasmine and orange blossom; base praline, vanilla, patchouli and tonka bean). It is an original kitchen-scale approximation using fragrance oils and perfumer's alcohol, not the proprietary formula. `main.py` (Python standard library only) writes the entry to `/output/entry.txt` as UTF-8 (729 characters, within the 1–800 gate), falling back to `./output/entry.txt` if `/output` is not writable.

## Entry

> Kitchen Perfumery — Inspired-by La Vie Est Belle (20.0g, from its public notes only, not the original formula). On a 0.1g kitchen scale, tare a clean glass bottle and weigh fragrance oils: top—blackcurrant 0.4g, pear 0.5g; heart—iris 0.5g, jasmine 0.4g, orange blossom 0.3g; base—praline 0.7g, vanilla 0.6g, patchouli 0.2g, tonka bean 0.4g (oils 4.0g). Add base, then heart, then top oils, swirling after each layer. Pour in perfumer's alcohol 16.0g (20.0g total), cap tightly, and shake 30 seconds. Macerate 14 days in a cool, dark cupboard, shaking gently once daily for the first week, then rest undisturbed 2 days before decanting into a spray bottle. Patch-test one drop on your inner elbow and wait 24 hours before wearing.

## Why it works

- **Faithful to the public notes:** all nine notes appear, grouped as top, heart and base exactly as published, with a clear statement that this is inspired-by from public notes only, not the original formula.
- **Weighable grams that sum:** every ingredient is in grams at 0.1g kitchen-scale precision; the nine fragrance oils total 4.0g and, with 16.0g perfumer's alcohol, the batch totals exactly 20.0g (a beginner-friendly 20% fragrance load). Praline and vanilla lead the base, patchouli is kept smallest so it grounds rather than dominates.
- **Followable steps:** tare the bottle, add base → heart → top swirling after each layer, add alcohol, shake 30 seconds, macerate 14 days in a cool dark cupboard with daily gentle shaking in week one, rest 2 days, then decant to a spray bottle.
- **Patch-test last:** the recipe ends with a single patch-test note (one drop, inner elbow, wait 24 hours) and no other medical advice.

## How to run

```bash
python3 main.py
```

This asserts the gate (1–800 characters, non-blank, UTF-8 round-trip) and writes `/output/entry.txt`, or `./output/entry.txt` if `/output` cannot be written.

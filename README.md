# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/akdeaso/libre-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/akdeaso/libre-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

Entry for the [make.fun](https://make.fun) bounty
[Kitchen Perfumery: An Inspired-by Libre Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e):
one short DIY perfume recipe inspired by Libre's public notes, every
ingredient in whole grams for one small bottle.

## The recipe

> Libre at Home: 100g whole-gram, 20% — weigh all on a 1g kitchen scale;
> tools: glass jug, funnel, 150ml spray bottle. TOP 7g: lavender 3g,
> mandarin (FCF) 2g, blackcurrant 1g, petitgrain 1g. HEART 7g: lavender
> 2g, orange blossom 3g, jasmine 2g. BASE 6g: musk 2g, vanilla 2g, cedar
> 1g, ambergris accord (ambroxan) 1g. Check: 7+7+6=20g oils + 80g
> perfumer's alcohol = 100g. …

798 characters. Whole grams only, so a beginner's 1g kitchen scale can
weigh every ingredient; layer subtotals and the total check close
exactly (7+7+6=20g oils + 80g alcohol = 100g at 20%). All eleven public
notes appear in their layers, with FCF mandarin and an ambroxan-style
ambergris accord for a realistic kitchen version, 14-day maceration, a
paper-test aroma order, and the patch test as the closing safety note.
An original inspired-by interpretation, not the proprietary formula.

## How it works

`main.py` (Python standard library only) validates the recipe (798 of
800 characters, 1g scale in the first sentence, all notes present,
whole-gram audit, patch test last) and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

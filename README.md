# u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374

[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Hasanrdp/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Hasanrdp/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

A short DIY recipe for making Madam Moiselle perfume at home — an original
"inspired by" recreation built only from the scent's public notes, not the
proprietary commercial formula. The entry program writes that one recipe to
`/output/entry.txt`, where make.fun's judge model compares it two at a time
against the other entries. The recipe:

> Madam Moiselle at home: 10ml alcohol; top 2d each orange, mandarin, bergamot, orange blossom; heart 3d Turkish rose, jasmine, ylang ylang, mimosa; base 2d patchouli, white musk, vanilla, vetiver, tonka, opoponax. Macerate 4wk, filter. Patch-test; never neat; avoid eyes/flame.

It was written to fit the 280-character gate while keeping all fourteen
public notes in their top, heart and base groups, with a usable proportion
for each group, a maceration step, and safety notes: patch-test first, never
apply the oils undiluted, keep them away from eyes and flame. It is 276
characters: a bright citrus opening, a floral heart, and a warm musky base
that reads as one short recipe a reader could actually follow.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

The program is deterministic: it writes the same 276 bytes on every run and
verifies them against a pinned SHA-256 and byte count before reporting
success. Pure Python standard library, no network, no randomness, no input
read.

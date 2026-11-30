[![make.fun bounty](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/m1651/makefun-cutest-dog-picture/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/m1651/makefun-cutest-dog-picture/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

# Cutest Dog Picture Showdown

An AI-generated portrait of a tiny fluffy cream-colored puppy peeking over
a folded mustard-yellow knitted blanket. The puppy's huge dark eyes and
slightly tilted head stare straight at the viewer, one small paw draped over
the blanket's edge, lit by warm golden late-afternoon window light against a
softly blurred cozy living room. One clear subject, centered and
intentionally framed — no caption, no text, just the dog.

## How it works

`main.py` (Python standard library only, no network) validates the bundled
`entry.png` against the competition gate — a whole PNG, at most 1 MiB and at
most 1024 by 1024 pixels — by parsing the PNG header itself with `struct`
(no image library needed), then copies the image unchanged to the output
directory.

## Run

```sh
python3 main.py
```

This writes the picture to `/output/entry.png` (or `$OUTPUT_DIR/entry.png`
when `OUTPUT_DIR` is set) and prints its dimensions and byte size.

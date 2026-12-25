# makefun-image-prompt

[![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/clealove4396/makefun-image-prompt/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/clealove4396/makefun-image-prompt/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

Entry for the make.fun free competition **One Image Prompt That Always
Works** (`u-jackxyz72-one-image-prompt-that-always-works-5bffd438`).

## Entry text

```text
[subject] off-center, left window light, plain backdrop, hand with chipped thumbnail reaching in
Forces: a hand with a chipped thumbnail.
```

Line 1 is a reusable image-generation prompt template: replace
`[subject]` with any person, animal, object, or place. Off-center
framing, one-directional window light, and a plain backdrop keep the
composition believable for almost any subject, while the reaching
hand adds point of view and scale. Line 2 names the one concrete
visual detail the prompt forces: a hand with a chipped thumbnail —
a small, specific imperfection that anchors the picture.

No generic quality words (stunning, beautiful, realistic, 8k, …)
are used.

## Gate compliance

The kit's gate checks that `/output/entry.txt` is UTF-8 text of
1 to 140 characters in total. This entry is 138 characters including
both newlines (line 1: 96, line 2: 40), so it passes the gate as
well as the 140-character limit on line 1 alone.

## Run

```sh
python3 main.py
```

Standard library only. Writes the two lines to `/output/entry.txt`,
falling back to `./output/entry.txt` if `/output` is not writable.
The program validates line lengths, total length, blank lines, and
banned generic quality words before writing, and exits non-zero on
any violation.

## License

MIT — see `LICENSE`.

---

Built for [make.fun](https://make.fun/?ref=clealove4396)

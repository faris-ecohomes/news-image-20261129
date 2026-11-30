# Sunday 29 November 2026 — in one image

[![News image 29 Nov 2026](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/faris-ecohomes/news-image-20261129/rank.svg)](https://make.fun/c/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/faris-ecohomes/news-image-20261129/reward.svg)](https://make.fun/c/news-image-20261129)

One broadsheet poster summing up the world's news of **Sunday 29 November 2026**:
43 dated stories across 11 regions and 20 fields — Spain's right wins the
general election, Pakistan sends troops to Saudi Arabia, the drone war over
Ukraine and Russia, two tankers reportedly hit by mines in Hormuz, the
Myanmar strike toll passing 70, and more — with a UTC timeline, a
day-in-numbers strip, a pinned world map, and a date check listing the
stories deliberately left out because they belong to other days.

Every story happened, or was first reported, on 29 November 2026, verified
against at least two real outlets (see the sources line in the footer).
All scenes are flat vector drawings made in code, not photographs.

## How it is built

`render.py` draws `poster.png` (1024×1024, Pillow). `main.py` is the entry
program: it only copies the finished, checked-in `poster.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so the graded run needs no network, no
fonts, and produces byte-identical output every time.

```sh
python3 render.py        # redraw poster.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

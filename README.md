# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun bounty](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/rsronihasan5/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/rsronihasan5/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

An entry for the [make.fun](https://make.fun) bounty
**Loaf Achieved: A Flour-Dusted Robot's First Sourdough**.

A tiny, earnest kitchen robot has clearly lost a fight with a bag of flour:
apron and face dusted white, one glowing eye squinting with pride, both arms
hoisting a hilariously lopsided sourdough loaf that leans like it might slide
off the board. Charm first, comedy second, clarity always.

![Loaf Achieved](loaf.jpg)

## How it works

`main.py` (Python standard library only) copies the shipped image
`loaf.jpg` (1024×1024 JPEG, under 1 MiB) byte-for-byte to
`/output/entry.png`, honouring `MAKEFUN_OUTPUT_DIR` when set. The output
directory itself is never removed, and repeated runs are byte-identical.

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

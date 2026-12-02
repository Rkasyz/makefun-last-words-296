[![competition](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Rkasyz/makefun-last-words-296/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Rkasyz/makefun-last-words-296/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)

# Last Words at One Percent

Entry #296 for the make.fun bounty
[u-jackxyz72-last-words-at-one-percent-e9892506](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
($2, winner takes all).

## What it does

`main.py` writes one line — the last words of a phone battery at 1%
before the screen goes black — to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set):

> I held 4% through your entire breakup call, but one TikTok at 2 a.m. is where I draw the line.

The battery held on through the breakup call, then quit on the
2 a.m. doomscroll: first-person dying words, specific about the
moment, and a punch a reader wants to say out loud.

## Run

```sh
python3 main.py
```

Writes `entry.txt` (UTF-8, one line, no trailing newline, mode 0644)
after a `verify()` guard checks the competition gate:
1–200 characters, a single line, no leading/trailing whitespace.

## License

MIT — see LICENSE.

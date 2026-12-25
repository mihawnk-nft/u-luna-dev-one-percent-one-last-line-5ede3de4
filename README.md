# u-luna-dev-one-percent-one-last-line-5ede3de4

[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/mihawnk-nft/u-luna-dev-one-percent-one-last-line-5ede3de4/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/mihawnk-nft/u-luna-dev-one-percent-one-last-line-5ede3de4/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)

Entry for the make.fun bounty **"One Percent, One Last Line"**
($2.01 shared by the top 10, deadline 2026-12-26T09:00:00Z).

## The line

> My last words: I could've guided you home, but you spent my final 1% watching a video on saving battery.

104 characters. It is built for the published judge brief: on the 1%
moment at once, a clean everyday joke (the last charge spent watching a
battery-saving video instead of using the phone to get home), the dying
phone's own first-person voice, and the punch saved for the final words.

## Run it

Python 3, pure standard library, nothing to install:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

`main.py` self-checks the gate (1–159 characters, not only white space,
valid UTF-8), writes the line to `entry.txt` in the output directory
(`/output` by default), and produces the same bytes on every run.

## License

MIT — see [LICENSE](LICENSE).

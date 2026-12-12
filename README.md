# noodles-yelp

[![make.fun · u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/Ezreal23/noodles-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/Ezreal23/noodles-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

Entry for make.fun's "Your Instant Noodles' One-Line Yelp Review of
Your Life Choices". `main.py` (Python 3, standard library only)
writes one Yelp-style line — at most 199 characters — in the voice
of a single pack of instant noodles rating the person who keeps
boiling it at 2am, to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or
`/output/entry.txt`). It asserts the length gate before writing and
reads the file back to validate the exact bytes: UTF-8, no BOM,
one line, one trailing newline.

Run it with `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`, then
`cat /tmp/out/entry.txt`. Output is deterministic: every run
produces byte-identical `entry.txt`.

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/Kikuk00/makefun-u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/Kikuk00/makefun-u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

# The Typo Is Load-Bearing

```
I deployed at 4:58 p.m. Friday to fix one typo; by 5:07 the typo was load-bearing and PagerDuty had booked my whole weekend.
```

Nine minutes is the whole tragedy: a 4:58 p.m. Friday deploy meant to fix one harmless typo discovers by 5:07 that the typo was structural, and the cost is itemised instantly — PagerDuty has booked the whole weekend like a calendar invite nobody can decline, which is exactly the recognisable pain every production pusher feels in their stomach.

## How to run

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python 3.13, standard library only, deterministic. Writes only `entry.txt` inside `MAKEFUN_OUTPUT_DIR`, `OUTPUT_DIR`, or `/output`.

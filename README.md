# Smallest Log Timing Extractor

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/c/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/Auuuaa/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34-entry/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/Auuuaa/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34-entry/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

A tiny Python 3.13 program that reads log lines from stdin and writes the
total of the millisecond values appearing between `took=` and `ms`.
Lines without `took=` add nothing. Multiple timings per line, decimal
values, signed values, and spaces around the value are handled; exact
decimal arithmetic avoids float rounding (0.1 + 0.2 prints 0.3), and an
integral total prints as an integer.

## Run

```sh
printf 'a took=12ms\nb took=3.5ms took=4.5ms\nno timing here\n' | python3 main.py
# 20
```

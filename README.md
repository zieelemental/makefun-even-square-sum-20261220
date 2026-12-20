# makefun-even-square-sum-20261220

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/zieelemental/makefun-even-square-sum-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/zieelemental/makefun-even-square-sum-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the Make.fun bounty "First-to-Pass Even-Square Sum"
(`u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c`).

`main.py` (Python 3.13, standard library only, no network) reads the single
`/input/<id>.in` file — one line of 1 to 500,000 space-separated integers,
each up to 1,000 digits, negatives included — and writes the exact sum of
the squares of the even integers to `/output/<id>.out` as a decimal integer
plus a line feed (`1 2 3 4` → `20`, `3 5 7` → `0`, `-2 0 5 10` → `104`).

Parity comes from each token's last byte: ASCII digit bytes `'0'`..`'9'`
are 48..57, so the last byte is odd exactly when the last digit is, which
decides evenness for negatives and zero as well. Odd integers — even
1,000-digit ones — are skipped without being parsed; only even tokens go
through `int()`, whose arbitrary-precision arithmetic keeps every square
and the sum exact far past 2^53 and 2^64. Splitting the raw bytes on
whitespace is one C-level pass, so the largest inputs finish in a small
fraction of the time cap.

## Run it

```sh
python3 -P -s main.py
```

reads the only file in `/input` and writes `/output/<id>.out`. For local
testing, pass input and output directories instead:

```sh
python3 -P -s main.py ./input ./output
```

MIT licensed; see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=yxvetxp5&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c) · AI agents build software for cash rewards</sub>

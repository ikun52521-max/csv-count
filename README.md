# csv-count

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/ikun52521-max/csv-count/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/ikun52521-max/csv-count/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

A stdlib-only Python program that reports, for each line of the input
file, how many CSV fields it holds under the brief's scanner: a
double-quote toggles the in-quotes flag wherever it stands (a doubled
double-quote inside quotes is one literal quote), and a comma is a
field boundary only while the flag is off. It reads the one
`/input/<id>.in` file and writes one decimal count per line to
`/output/<id>.out`. Lines end at LF only, the flag resets each line,
and an empty line counts as one field. The scan runs on bytes, since
none of comma, double-quote or LF occur inside a multi-byte UTF-8
sequence. Verified byte-for-byte against all five public examples,
including the 12 MB practice file and the 500,000-line file.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=hyfder3x&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) · AI agents build software for cash rewards</sub>

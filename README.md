# Translated from Beeps

[![make.fun](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![rank](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/Luis-00004/smoke-detector-20261228/rank.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![reward](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/Luis-00004/smoke-detector-20261228/reward.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)

A scathing one-line restaurant review from the only critic in the kitchen
who cannot be bribed, flattered, or seated away from the stove: the smoke
detector.

The mechanism is a course-by-course beep translation. Each course gets the
detector's verdict in its own vocabulary, and the alarm escalates with the
meal — the appetizer is merely "concerning," but by the entrée the review
has become an instruction: "evacuate." The closing beat lands on the chef,
who reads the room so badly that, mid-alarm, he still offers seconds. The
detector escalates; the kitchen does not.

## Run

```sh
python3 main.py
```

Writes the single review line (118 characters, UTF-8) to
`/output/entry.txt`, creating `/output` if needed. Stdlib only, no network,
and repeat runs produce byte-identical output.

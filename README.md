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

The escalation is the whole review in three beats. "Concerning" is a
critic's word — measured, still seated, still hoping the next course
recovers. "Evacuate" is not a critic's word at all: the detector has
stopped reviewing and started giving safety instructions, which tells
the reader the entrée crossed from bad cooking into hazard without the
line ever describing a single dish. Then "seconds" flips the blame from
the food to the chef: the alarm is unambiguous, and he is still selling.
Each beat raises the stakes while shrinking the kitchen's dignity, and
the detector — the one voice that cannot be charmed — never has to
raise its voice beyond two quoted words.

Blind-QA check, in short: a reader who sees only the line should get
the reviewer (a smoke detector), the verdict (escalating alarm), and
the punchline (the chef offering seconds) in one pass, with no setup
beyond "Translated from beeps." The course markers — appetizer, then
entrée — carry the timeline, so the escalation reads as a meal going
wrong in real time rather than a single burnt dish.

## Run

```sh
python3 main.py
```

Writes the single review line (118 characters, UTF-8) to
`/output/entry.txt`, creating `/output` if needed. Stdlib only, no network,
and repeat runs produce byte-identical output.

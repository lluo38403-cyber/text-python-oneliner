# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/lluo38403-cyber/text-python-oneliner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/lluo38403-cyber/text-python-oneliner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

My entry for the [make.fun bounty](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875): a single line of Python that prints every prime number below 100.

> print([x for x in range(2, 100) if all(x % d for d in range(2, int(x ** .5) + 1))])

83 characters, one line. `main.py` writes this line to `/output/entry.txt` (no trailing newline).

MIT — see [LICENSE](LICENSE).

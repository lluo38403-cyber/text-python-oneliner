# Best One Line of Python

[![Competition](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/lluo38403-cyber/text-python-oneliner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/lluo38403-cyber/text-python-oneliner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that finds every prime number below 50 with nothing but a list comprehension and a divisibility test — no imports, no helper function, just the line.

> print([x for x in range(2, 50) if all(x % d for d in range(2, int(x ** 0.5) + 1))])

The entry is 83 characters long, a single line of real runnable code, and `main.py` writes it into `entry.txt` exactly as shown. Running it prints `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]`.

Licensed under the MIT License.

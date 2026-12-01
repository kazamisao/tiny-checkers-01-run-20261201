# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kazamisao/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kazamisao/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 3,995 bytes of Python. It plays English draughts (OpenSpiel dialect) against the make.fun house ladder through the trial env: iterative-deepening alpha-beta search with a transposition table, capture quiescence, piece-square evaluation with a back-rank guard, a trade bonus and draw-aware scoring near the 40-ply no-capture limit. Fully deterministic: fixed node budgets per game phase, no clock reads, no randomness, no model calls.

## Run it

```sh
MAKEFUN_ENV_URL=http://store:8080 MAKEFUN_TRIAL_SEED=1 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=p5dwa49p&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

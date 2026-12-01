# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kuni29/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kuni29/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for make.fun's Elo gauntlet. `main.py` talks to
the trial environment over HTTP (`MAKEFUN_ENV_URL`): it reads the position, picks a
move, and posts it back.

The engine is a 64-bit bitboard design: vectorised capture generation (the set of
pieces that can capture is found with shifts before any per-piece recursion),
recursive multi-jump generation, alpha-beta negamax with a transposition table,
capture-only quiescence, and iterative deepening to depth 12 under a fixed node
budget. The evaluation is material (man 100, king 200 rising to 272 in the
endgame) plus man advancement. The node budget tapers by moves played so the
360-second trial clock is never the reason a game is lost.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8123 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=sjptyjw4&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

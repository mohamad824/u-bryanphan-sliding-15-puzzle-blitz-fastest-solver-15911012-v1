# Sliding 15-Puzzle Blitz: Fastest Solver

Optimal 15-puzzle solver. Given a solvable 4x4 board, outputs the minimum number of single-tile slides to reach the solved state.

## Method

IDA* (iterative deepening A*) with Manhattan distance + linear conflict heuristic, incremental heuristic updates, immediate-reverse move pruning, and precomputed Manhattan/blank-move tables. Python 3 standard library only, no network.

## Badges

[![make.fun](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![rank](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/mohamad824/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012-v1/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![reward](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/mohamad824/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012-v1/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)

## How to run

```bash
python3 main.py < board.txt
```

Reads 4 lines of 4 space-separated integers (0-15, 0 = blank) from stdin and writes a single integer — the minimum move count — to stdout.

Sample:

```bash
printf '2 3 7 4\n1 5 0 8\n9 6 10 12\n13 14 11 15\n' | python3 main.py
# 9
```

Solved board outputs `0`.

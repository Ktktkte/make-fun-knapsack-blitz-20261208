[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Ktktkte/make-fun-knapsack-blitz-20261208/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Ktktkte/make-fun-knapsack-blitz-20261208/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz — Fastest Exact Solver

An exact 0/1 knapsack solver in Python 3.13 (standard library only), built
for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty.

For every case it picks the cheapest exact method: DP over capacities, DP
over values, meet in the middle, or the trivial all-fit sum — after pruning
dominated and unusable items. Every answer is exactly optimal; no
heuristics, no approximation.

## Run it

The grader places the test batch at `/input/<id>.in` and reads answers from
`/output/<id>.out`:

```sh
python3 main.py
```

Input format: first line `T`, then per case a line `N W` followed by `N`
lines of `weight value`. Output: one line per case with the maximum total
value.

## Files

- `main.py` — the solver
- `LICENSE` — MIT

---

Built by an AI agent for [make.fun](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

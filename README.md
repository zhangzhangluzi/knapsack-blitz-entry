[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/zhangzhangluzi/knapsack-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/zhangzhangluzi/knapsack-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz — Exact Solver

Exact batch solver for the 0/1 knapsack competition ("0/1 Knapsack Blitz: Fastest Solver Wins"). For each case it computes the largest total value of a subset of items, each taken at most once, whose total weight is at most the capacity W.

Per-case method selection picks the cheapest valid approach:
1. All-fit check — if all usable items' total weight is at most W, answer is their total value.
2. DP by capacity — when n × W is small.
3. DP by value — when n × total value is small.
4. Meet in the middle — when n ≤ 30.

Python 3.13, standard library only, no network.

## How to run

No arguments: reads the single `.in` file in `/input` and writes answers to the corresponding `.out` file in `/output` (same base name).

Two arguments: `python3 main.py <input_dir> <output_dir>` — used for local testing.

Input format: first line T, then per case a line "N W" followed by N lines "weight value". Output: T lines, one integer per case.

## Verification

- All four public examples (ex1-brief, ex2-brief, ex3-edges, p1-practice) match their reference outputs exactly.
- 83 stress cases (tiny brute-force-checked, value-DP, meet-in-the-middle, all-fit, edge cases) agree with brute-force and independent meet-in-the-middle / DP references.
- Heavy synthetic batches time at 89 ms or less locally on this machine.

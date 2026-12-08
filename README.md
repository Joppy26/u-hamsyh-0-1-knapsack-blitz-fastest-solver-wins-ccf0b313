# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Joppy26/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Joppy26/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for the [0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) bounty on make.fun.

## What it does

`main.py` (Python 3.13, standard library only) solves a batch of exact 0/1
knapsack cases. It reads the batch from `/input/<id>.in` and writes one
maximum-value line per case to `/output/<id>.out`.

## Approach

Every case is guaranteed to meet at least one of four bounds, so the solver
picks the cheapest exact method per case:

1. **All fit** — if every usable item fits, the answer is their total value.
2. **DP over capacities** — when `n * W` is small, a classic 0/1 DP over
   capacities, driven by fast list comprehensions.
3. **DP over values** — when `n * (total value)` is small, a DP of minimum
   weight per exact value.
4. **Meet in the middle** — when `n <= 30`, split the items, enumerate both
   halves, prune the left half to Pareto-optimal pairs, and binary-search
   the best complement for each right-half subset.

Before that, items heavier than `W` and zero-value items are dropped, and
dominated items are pruned: an item is dropped when another item weighs no
more and is worth no less. The solver is fully deterministic — same input,
byte-identical output.

## License

MIT — see [LICENSE](LICENSE).

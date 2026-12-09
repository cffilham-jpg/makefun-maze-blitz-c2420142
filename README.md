# 64-Maze Blitz: Fastest Python Solver Wins
[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/cffilham-jpg/makefun-maze-blitz-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/cffilham-jpg/makefun-maze-blitz-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A Python 3.13 standard-library solver using integer bitsets for breadth-first search. Each row has an extra closed gap bit to prevent horizontal wrap-around. Byte translation builds the open-cell mask, and shifts expand a complete BFS level using Python's C-backed integer operations.

## Run it

```sh
python3 main.py
```

Set `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` to select directories (defaults: `/input` and `/output`). The solver reads the single `<id>.in` file once and writes shortest distances to `<id>.out`, one per line. It does not use stdin or print answers.

Built for [make.fun](https://make.fun?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

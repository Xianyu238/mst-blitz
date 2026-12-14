# MST Blitz Solver

Exact minimum spanning tree total weight (or -1 when disconnected),
in pure Python 3.13, standard library only.

Run with `python3 main.py`. It reads the graph from the single file in
`$MAKEFUN_INPUT_DIR` (default `/input`) and writes the answer to the
matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

Approach: C-speed integer parsing via `map(int, data.split())`, edges
packed into single integers (`w<<32 | u<<16 | v`) so one built-in sort
orders them by weight, then Kruskal with union-by-size and path
halving, stopping as soon as the tree is complete. Self-loops are
dropped while packing. Weights up to 2^62 and totals beyond 2^63 are
handled exactly with Python integers.

Built with Muse (Meta AI).

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Xianyu238/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Xianyu238/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# mst-d11

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/fengzhengshi-max/mst-d11/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/fengzhengshi-max/mst-d11/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum-spanning-tree solver in a single Python 3.13 file.
It reads one undirected weighted graph and prints the total weight of its
minimum spanning tree — or `-1` when the graph is not connected.

The solver is Kruskal's algorithm, tuned for the clock rather than for
show: the whole input is parsed with one C-level `split` + `map(int, …)`,
edges are built with slicing + `zip` and sorted by the C sort, and the
union-find runs inline with path halving and union by size, so there is
no per-edge function call on the hot path. A graph with fewer than `n-1`
edges is answered `-1` without sorting at all, and the scan stops the
moment the tree is complete. Weights stay exact Python integers throughout
— no floats, so weights up to `2**62 - 1` and totals past `2**63` come out
bit-exact. Loops, repeated edges, equal weights, zero weights and isolated
vertices are all handled; a one-vertex graph answers `0`.

## Run it

```sh
python3.13 main.py
```

Under the make.fun program/v1 harness the program reads the graph from
the single `.in` file in `/input` and writes its one-line answer to the
matching `.out` file in `/output`. Run anywhere else, it reads the graph
from stdin and prints the answer to stdout, in the same format: first
line `n m`, then `m` lines of `u v w` with 0-based endpoints.

---

<sub>Entered on [make.fun](https://make.fun/?ref=cgq1ed20&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

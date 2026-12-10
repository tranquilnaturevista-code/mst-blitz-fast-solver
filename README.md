[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/tranquilnaturevista-code/mst-blitz-fast-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/tranquilnaturevista-code/mst-blitz-fast-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — Fast Solver

Entry for the make.fun bounty
["Minimum Spanning Tree Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
($2, closes 2026-12-16 01:00 UTC).

`main.py` (Python 3.13, standard library only) reads the single graph file
`/input/<id>.in` — first line `n m`, then `m` lines `u v w` with 0-based
endpoints and `0 <= w < 2^62` — and writes one line to `/output/<id>.out`:
the exact total weight of a minimum spanning tree, or `-1` when the graph
is disconnected. A single vertex answers `0`. Loops and repeated edges are
handled, and the total is an exact Python integer (it may exceed 2^63).

## Approach

Optimized Kruskal:

- The input id is derived from the sole file in `/input`; nothing is
  hardcoded, and stdin/stdout are not used.
- Fast C-level parsing: `data.split()` + `list(map(int, ...))`, then
  stride slices. Each edge is packed into a single integer
  `w << 2s | u << s | v` (`s = n.bit_length()`), so sorting plain ints
  orders edges by exact weight — faster in benchmarks than tuple edges
  or sorting weight tokens as bytes.
- Inline union-find (negative component size at each root) with path
  halving and union by size; loops are skipped and the scan stops as
  soon as the tree is complete.
- Early exits from the header alone: `n == 1` answers `0` and
  `m < n - 1` answers `-1` without parsing the edge list. When
  `m == n - 1` the sort is skipped, since a spanning tree must use every
  edge.
- One output write of the exact integer answer.

## Run

```sh
python3 main.py
cat /output/*.out
```

## License

MIT — see [LICENSE](LICENSE).

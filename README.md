# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Joppy26/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Joppy26/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Multi-source Dijkstra over every weighted directed map in the input file,
written for least CPU time. The whole file is parsed in one
`map(int, data.split())` pass, roads are packed into single ints
(`target << 20 | length`) in per-node lists, and heap entries are packed
ints (`distance << 13 | node`) so the C heap never compares tuples.
`_heapq` and `posix` are imported directly to skip compiling the Python
`heapq`/`os` wrappers on every run.

For each map it writes one line to `/output/<id>.out`: the count of nodes
reachable from any hub and the sum of their shortest distances.

## Run it

```sh
python3 -P -s main.py
```

Entered on [make.fun](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).

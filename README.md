# Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Joppy26/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Joppy26/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Each input file contains up to 32 directed road maps. Every map names
a handful of hub towns, and for each map the program reports how many
towns are reachable from the nearest hub together with the sum of the
shortest distances from that nearest hub.

## Approach

All hubs of a map are seeded into one priority queue at distance zero,
so a single multi-source Dijkstra run settles every town's nearest-hub
distance at once. The implementation leans on a few packing tricks to
stay fast in pure Python:

- The entire input is converted to a flat list of integers in one
  C-level pass, then walked with an index cursor.
- Each road is stored as a single packed integer (destination in the
  high bits, length in the low 20 bits), avoiding per-road tuples.
- Heap entries are packed integers too (distance shifted left, town
  index in the low 13 bits), so heap ordering is plain integer
  comparison and stale entries are dropped lazily.

Zero-length roads, parallel roads, self-loops, unreachable towns and
distance sums beyond 2^32 are all handled naturally; Python's
unbounded integers keep the totals exact.

## Run

```sh
python3 -P -s main.py
```

The program reads the single `.in` file in `/input` and writes the
answers to `/output/<same-id>.out`. Standard library only.

## Bounty

[make.fun bounty](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

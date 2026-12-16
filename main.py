# SPDX-License-Identifier: MIT
"""32 Road Networks: multi-source Dijkstra over every map in the input.

Reads the single /input/<id>.in file and writes one answer line per map
to /output/<id>.out: reachable node count and the sum of shortest
distances from the nearest hub.

Speed notes: the whole file is parsed with one map(int, split) pass,
roads are stored as packed ints (target << 20 | length) in per-node
lists, and heap entries are packed ints (distance << 13 | node) so the
C heap never compares tuples. _heapq and posix are the C modules behind
heapq/os, imported directly to skip compiling those Python wrappers.
"""

from _heapq import heappop, heappush
from posix import listdir


# Packing distances and nodes into one int keeps every heap comparison a
# single integer compare, which is where most of the saved time comes from.
# Seeding every hub at distance zero up front means one Dijkstra pass answers the nearest-hub question for all maps' nodes at once.
# Stale heap entries are skipped by comparing against dist[], so no decrease-key is needed.
# Zero-seeding all hubs lets the frontier expand from the closest hub naturally, without running a separate search per hub.
def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    pos = 1
    out = []
    append_out = out.append
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            adj[nums[pos]].append((nums[pos + 1] << 20) | nums[pos + 2])
            pos += 3
        dist = [-1] * n
        heap = []
        for h in hubs:
            if dist[h] < 0:
                dist[h] = 0
                heappush(heap, h)
        count = 0
        total = 0
        pop = heappop
        push = heappush
        while heap:
            key = pop(heap)
            node = key & 8191
            d = key >> 13
            if d != dist[node]:
                continue
            count += 1
            total += d
            for e in adj[node]:
                v = e >> 20
                nd = d + (e & 1048575)
                dv = dist[v]
                if dv < 0 or nd < dv:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append_out("%d %d" % (count, total))
    return ("\n".join(out) + "\n").encode()


def main():
    names = [name for name in listdir("/input") if name.endswith(".in")]
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    with open("/output/" + name[:-3] + ".out", "wb") as f:
        f.write(answer)


if __name__ == "__main__":
    main()

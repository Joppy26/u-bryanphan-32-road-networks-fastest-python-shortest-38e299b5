"""Nearest-hub distances on directed road networks.

The input holds several independent maps.  For every map we need, for
each town, the length of the shortest directed route that starts at
any one of the hub towns, and then a single summary line: how many
towns can be reached at all, and the sum of those shortest lengths.

Because every hub starts at distance zero, one multi-source Dijkstra
run per map answers all towns at once; there is no need to search
separately from each hub.  Road lengths are never negative, which is
exactly the property Dijkstra's algorithm relies on, and zero-length
roads, parallel roads and self-loops need no special handling.

Speed notes (pure standard library, CPython 3.13):

* The whole input is tokenised and converted to integers in a single
  C-level pass (``bytes.split`` plus ``map(int, ...)``), so the
  per-map code only walks a flat list of ints with an index cursor.
* Each directed road is stored as one packed integer in an adjacency
  list: the destination town in the high bits and the road length in
  the low 20 bits (lengths are at most 1,000,000 < 2**20).  Packing
  avoids allocating a tuple per road.
* Heap entries are also single packed integers: the tentative
  distance shifted left by 13 bits with the town index in the low
  bits (at most 5,000 towns < 2**13).  Integer comparison then orders
  the heap by distance first, which is all Dijkstra needs, and stale
  entries are recognised by comparing against the recorded distance.
* Distances are unbounded Python ints, so totals well beyond 2**32
  stay exact.

The program reads the single ``.in`` file found in ``/input`` and
writes the answers to ``/output/<same-id>.out``.
"""

import os
from _heapq import heapify, heappop, heappush

# Sentinel for "not reached yet"; any real route is far shorter.
_INFINITY = 1 << 62

# Bit widths used by the packing scheme described above.
_LENGTH_BITS = 20
_LENGTH_MASK = (1 << _LENGTH_BITS) - 1
_TOWN_BITS = 13
_TOWN_MASK = (1 << _TOWN_BITS) - 1


def solve(data: bytes) -> bytes:
    """Return the answer lines for one complete input payload."""
    if not data.strip():
        return b""

    # One flat list of ints for the entire file; ``pos`` is the cursor.
    numbers = list(map(int, data.split()))
    pos = 1
    map_count = numbers[0]
    answer_lines = []

    for _ in range(map_count):
        town_count = numbers[pos]
        road_count = numbers[pos + 1]
        hub_count = numbers[pos + 2]
        pos += 3

        hubs = numbers[pos:pos + hub_count]
        pos += hub_count

        # Build packed adjacency lists for this map.
        adjacency = [[] for _ in range(town_count)]
        roads_end = pos + 3 * road_count
        for i in range(pos, roads_end, 3):
            start = numbers[i]
            finish = numbers[i + 1]
            length = numbers[i + 2]
            adjacency[start].append((finish << _LENGTH_BITS) | length)
        pos = roads_end

        # Seed every hub at distance zero in a single heap.  A packed
        # entry with distance 0 is just the town index itself.
        distance = [_INFINITY] * town_count
        heap = []
        for hub in hubs:
            if distance[hub] != 0:
                distance[hub] = 0
                heap.append(hub)
        heapify(heap)

        # Multi-source Dijkstra with lazy deletion of stale entries.
        while heap:
            entry = heappop(heap)
            current = entry >> _TOWN_BITS
            town = entry & _TOWN_MASK
            # If a shorter route to this town was found after this
            # entry was pushed, the popped value is obsolete and the
            # town has already been settled via that better entry.
            if current != distance[town]:
                continue
            for packed_road in adjacency[town]:
                neighbour = packed_road >> _LENGTH_BITS
                candidate = current + (packed_road & _LENGTH_MASK)
                if candidate < distance[neighbour]:
                    distance[neighbour] = candidate
                    heappush(heap, (candidate << _TOWN_BITS) | neighbour)

        reachable = 0
        total = 0
        for value in distance:
            if value != _INFINITY:
                reachable += 1
                total += value
        answer_lines.append(f"{reachable} {total}")

    return ("\n".join(answer_lines) + "\n").encode()


def main() -> None:
    """Read the lone input file and write its matching output file."""
    input_names = sorted(
        name for name in os.listdir("/input") if name.endswith(".in")
    )
    input_name = input_names[0]
    with open(os.path.join("/input", input_name), "rb") as handle:
        payload = handle.read()

    os.makedirs("/output", exist_ok=True)
    output_name = input_name[:-len(".in")] + ".out"
    with open(os.path.join("/output", output_name), "wb") as handle:
        handle.write(solve(payload))


if __name__ == "__main__":
    main()

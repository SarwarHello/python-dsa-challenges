# Day 10 - Finding the first match

From the repository root after [setup](../README.md), run
`python 10_binary_search/examples.py` with the virtual environment active.
On [1, 3, 3, 3, 5] all three searches agree.

```text
3 -> 1
4 -> None
```

Both binary searches return the first zero-based match or None, including for
empty input. They leave the integer sequence unchanged. Supply values in
nondecreasing order. Unsorted input may give incorrect results. If order is
uncertain, check it once before repeated queries or use a linear scan.

## Why continue after a match?

For target 3 the midpoint at index 2 matches, but index 1 could match too.
The loop and recursive calls narrow the half-open interval [low, high).

| Bounds before probe | Index | Value | Change |
| --- | --- | --- | --- |
| [0, 5) | 2 | 3 | high becomes 2 |
| [0, 2) | 1 | 3 | high becomes 1 |
| [0, 1) | 0 | 1 | low becomes 1 |

All positions below low contain smaller values. All positions at or above
high contain values at least as large as the target. Sorted order preserves
these facts when either boundary moves. Each step at least halves the number
of remaining positions. When the bounds meet, low is the first possible match.
It can equal the sequence length. Check bounds and equality before returning
an index. For 4 the candidate is index 4, which holds 5, so return None.

## Choosing a search

| Method | Worst-case time | Extra space | Input |
| --- | --- | --- | --- |
| Linear scan | O(n) | O(1) | Any order |
| Iterative binary search | O(log n) | O(1) | Sorted |
| Recursive binary search | O(log n) | O(log n) | Sorted |

Assume constant-time indexing and comparisons. The recursive version passes
bounds and uses a stack frame per level. Copying list slices would add linear
work. For a single query on unsorted data, a scan preserves original indices
and avoids sorting. For repeated lookups in sorted data, prefer the loop for
constant working space.

[Tests](../tests/test_search.py) compare both versions with linear search
on every sorted sequence of length 0 through 7 over the integers -2 through 2,
with targets -3 through 3. A 65,536-element duplicate run checks that each
version uses at most 18 indexed reads, including the final equality check.

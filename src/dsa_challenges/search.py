"""First-match searches on nondecreasing integer sequences."""

from collections.abc import Sequence


def binary_search_iterative(values: Sequence[int], target: int) -> int | None:
    """Return the first matching index or None. Assume sorted input.

    Leave values intact. Use O(log n) probes and O(1) extra space.
    """
    low, high = 0, len(values)
    while low < high:
        mid = (low + high) // 2
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low if low < len(values) and values[low] == target else None


def binary_search_recursive(values: Sequence[int], target: int) -> int | None:
    """Return the first matching index or None. Assume sorted input.

    Leave values intact. Use O(log n) probes and O(log n) stack space.
    """

    def lower_bound(low: int, high: int) -> int:
        if low == high:
            return low
        mid = (low + high) // 2
        if values[mid] < target:
            return lower_bound(mid + 1, high)
        return lower_bound(low, mid)

    index = lower_bound(0, len(values))
    return index if index < len(values) and values[index] == target else None

# Problem index

| Day | Exercise | Pattern | Evidence |
| --- | --- | --- | --- |
| 8 | reverse_in_place | Opposing endpoint swaps | tests/test_arrays.py |
| 8 | move_zeros | Read/write pointers and stable compaction | tests/test_arrays.py |
| 8 | pair_sum_sorted | Opposing pointers with ordered elimination | tests/test_two_pointers.py |
| 8 | sorted_squares | Endpoint comparison, backward output fill | tests/test_two_pointers.py |
| 9 | pair_sum_unsorted | Complement lookup with earliest-index memory | tests/test_hash_maps.py |
| 9 | first_unique_index | Full counts followed by ordered selection | tests/test_frequencies.py |
| 9 | multiset_intersection | Frequency allowances and stable matching | tests/test_frequencies.py |
| 10 | binary_search_iterative | First match with half-open bounds | tests/test_search.py |
| 10 | binary_search_recursive | Recursive lower bound without slices | tests/test_search.py |

[Day 10 walkthrough](../10_binary_search/README.md) compares both with linear search.

See the [Day 8 guide](../08_arrays_two_pointers/README.md) for full contracts,
correctness arguments and complexity. Later topics should add distinct problems,
not repeat these implementations just to create activity.

See the [Day 9 guide](../09_hash_maps_frequencies/README.md) for hash-map contracts and collision analysis.

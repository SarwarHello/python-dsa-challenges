"""Compare first matches for repeated and missing targets."""

from dsa_challenges.search import binary_search_iterative, binary_search_recursive

values = [1, 3, 3, 3, 5]
for target in (3, 4):
    linear = next((i for i, v in enumerate(values) if v == target), None)
    iterative = binary_search_iterative(values, target)
    recursive = binary_search_recursive(values, target)
    assert iterative == recursive == linear
    print(f"{target} -> {linear}")

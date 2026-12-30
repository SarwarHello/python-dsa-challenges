"""Search contracts and comparisons with a linear scan."""

from itertools import combinations_with_replacement

import pytest

from dsa_challenges.search import binary_search_iterative


@pytest.fixture(params=[binary_search_iterative])
def search(request):
    return request.param


@pytest.mark.parametrize(
    "values,target,expected",
    [
        ([], 0, None),
        ([5], 5, 0),
        ([5], 4, None),
        ([-5, 2, 9], -5, 0),
        ([-5, 2, 9], 9, 2),
        ([2, 2, 2], 2, 0),
        ([1, 3, 3, 3, 5], 3, 1),
        ([1, 2, 4], 3, None),
        ([2, 4], 5, None),
        ([2, 4], 1, None),
        ([-(10**90), 0, 10**90], 10**90, 2),
    ],
)
def test_first_match(search, values, target, expected):
    original = values.copy()
    assert search(values, target) == expected
    assert values == original


def test_against_linear_scan(search):
    for size in range(8):
        for values in combinations_with_replacement(range(-2, 3), size):
            for target in range(-3, 4):
                expected = next((i for i, v in enumerate(values) if v == target), None)
                assert search(values, target) == expected

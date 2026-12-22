import random
from itertools import combinations

from three_sum_two_pointers import three_sum


def _brute_force(nums):
    n = len(nums)
    seen = set()
    for i, j, k in combinations(range(n), 3):
        if nums[i] + nums[j] + nums[k] == 0:
            seen.add(tuple(sorted([nums[i], nums[j], nums[k]])))
    return seen


class TestKnownExamples:
    def test_the_classic_example(self):
        result = sorted(three_sum([-1, 0, 1, 2, -1, -4]))
        assert result == sorted([[-1, -1, 2], [-1, 0, 1]])

    def test_no_triple_sums_to_zero(self):
        assert three_sum([0, 1, 1]) == []

    def test_all_zeros(self):
        assert three_sum([0, 0, 0]) == [[0, 0, 0]]

    def test_fewer_than_three_elements(self):
        assert three_sum([]) == []
        assert three_sum([1, 2]) == []


class TestNoDuplicateTriples:
    def test_heavy_duplication_does_not_produce_repeated_triples(self):
        rng = random.Random(4)
        for _ in range(50):
            nums = [rng.choice([-2, -1, 0, 1, 2]) for _ in range(rng.randint(0, 10))]
            result = three_sum(nums)
            as_tuples = [tuple(t) for t in result]
            assert len(as_tuples) == len(set(as_tuples))


class TestEveryTripleActuallySumsToZero:
    def test_returned_triples_are_valid(self):
        rng = random.Random(5)
        for _ in range(50):
            nums = [rng.randint(-5, 5) for _ in range(rng.randint(0, 10))]
            for triple in three_sum(nums):
                assert sum(triple) == 0
                assert triple == sorted(triple)


class TestRandomStressAgainstBruteForce:
    def test_many_random_arrays_match_an_exhaustive_combinations_scan(self):
        """The core correctness property: the set of unique zero-
        sum triples found by the two-pointer scan must match an
        exhaustive check of every possible 3-element combination -
        confirming the two duplicate-skipping steps (for the fixed
        first element, and for the two-pointer scan itself) never
        drop a genuinely distinct triple nor let a duplicate
        through."""
        rng = random.Random(1)
        for _ in range(100):
            nums = [rng.randint(-5, 5) for _ in range(rng.randint(0, 10))]
            got = {tuple(t) for t in three_sum(nums)}
            assert got == _brute_force(nums)

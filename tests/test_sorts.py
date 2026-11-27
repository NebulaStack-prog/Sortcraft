"""Correctness, edge cases and stability tests for Sortcraft."""
import itertools
import random
import unittest
from functools import total_ordering

from sorts import (
    bubble_sort, selection_sort, insertion_sort, cocktail_sort,
    gnome_sort, comb_sort, shell_sort, merge_sort, quick_sort,
    heap_sort, counting_sort, radix_sort, bucket_sort, python_sort,
)

INTEGER_SORTS = (
    bubble_sort, selection_sort, insertion_sort, cocktail_sort,
    gnome_sort, comb_sort, shell_sort, merge_sort, quick_sort,
    heap_sort, counting_sort, radix_sort, python_sort,
)
STABLE_COMPARISON_SORTS = (
    bubble_sort, insertion_sort, cocktail_sort, gnome_sort,
    merge_sort, python_sort,
)


@total_ordering
class Record:
    def __init__(self, key, label):
        self.key = key
        self.label = label

    def __eq__(self, other):
        return self.key == other.key

    def __lt__(self, other):
        return self.key < other.key


class TaggedInt(int):
    def __new__(cls, key, label):
        value = super().__new__(cls, key)
        value.label = label
        return value


class TaggedFloat(float):
    def __new__(cls, key, label):
        value = super().__new__(cls, key)
        value.label = label
        return value


def run_sort(sorter, data):
    return sorter(data, seed=42) if sorter is quick_sort else sorter(data)


class SortingTests(unittest.TestCase):
    def assert_sorted(self, sorter, values):
        data = list(values)
        expected = sorted(data)
        self.assertIs(run_sort(sorter, data), data)
        self.assertEqual(data, expected)

    def test_integer_edge_cases(self):
        cases = [
            [], [1], [1, 0], [1, 1, 1], list(range(20)),
            list(range(20, -1, -1)), [-5, 0, -2, 10, -5],
        ]
        for sorter in INTEGER_SORTS:
            for values in cases:
                with self.subTest(sort=sorter.__name__, values=values):
                    self.assert_sorted(sorter, values)

    def test_exhaustive_small_arrays(self):
        for size in range(6):
            for values in itertools.product((-1, 0, 1), repeat=size):
                for sorter in INTEGER_SORTS:
                    with self.subTest(sort=sorter.__name__, values=values):
                        self.assert_sorted(sorter, values)

    def test_seeded_random_arrays(self):
        rng = random.Random(24)
        for _ in range(25):
            values = [rng.randrange(-100, 101) for _ in range(rng.randrange(100))]
            for sorter in INTEGER_SORTS:
                with self.subTest(sort=sorter.__name__):
                    self.assert_sorted(sorter, values)

    def test_comparison_sorts_with_strings(self):
        for sorter in INTEGER_SORTS:
            if sorter in (counting_sort, radix_sort):
                continue
            with self.subTest(sort=sorter.__name__):
                self.assert_sorted(sorter, ["pear", "apple", "pear", "banana"])

    def test_stable_comparison_sorts(self):
        for sorter in STABLE_COMPARISON_SORTS:
            data = [Record(2, "a"), Record(1, "b"), Record(2, "c"), Record(1, "d")]
            with self.subTest(sort=sorter.__name__):
                self.assertIs(sorter(data), data)
                self.assertEqual([x.label for x in data], ["b", "d", "a", "c"])

    def test_stable_integer_sorts(self):
        for sorter in (counting_sort, radix_sort):
            data = [TaggedInt(2, "a"), TaggedInt(-1, "b"),
                    TaggedInt(2, "c"), TaggedInt(-1, "d")]
            with self.subTest(sort=sorter.__name__):
                self.assert_sorted(sorter, data)
                sorter(data)
                self.assertEqual([x.label for x in data], ["b", "d", "a", "c"])

    def test_bucket_edges_and_random_values(self):
        rng = random.Random(24)
        cases = [[], [0.0], [0.999999, 0.0], [0.5] * 50,
                 [0.99 - i / 1000 for i in range(100)],
                 [rng.random() for _ in range(500)]]
        for values in cases:
            with self.subTest(size=len(values)):
                self.assert_sorted(bucket_sort, values)

    def test_bucket_stability(self):
        data = [TaggedFloat(0.7, "a"), TaggedFloat(0.2, "b"),
                TaggedFloat(0.7, "c"), TaggedFloat(0.2, "d")]
        bucket_sort(data)
        self.assertEqual([x.label for x in data], ["b", "d", "a", "c"])

    def test_bucket_rejects_out_of_domain(self):
        for value in (-0.1, 1.0, float("inf"), float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                bucket_sort([0.3, value])

    def test_radix_large_signed_integers(self):
        self.assert_sorted(radix_sort, [10**50, -10**40, 0, -7, 10**50])

    def test_quick_sort_large_ordered_and_equal_lists(self):
        for values in (list(range(5000)), list(range(5000, 0, -1)), [3] * 5000):
            self.assert_sorted(quick_sort, values)


if __name__ == "__main__":
    unittest.main()

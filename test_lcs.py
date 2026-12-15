"""Run with python -m unittest -v test_lcs."""

import unittest
from itertools import product

from lcs import lcs_length, pair_stats


def reference_lcs(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        prev = row
        row = [0]
        for j, y in enumerate(b):
            row.append(prev[j] + 1 if x == y else max(row[-1], prev[j + 1]))
    return row[-1]


class TestLCS(unittest.TestCase):
    def test_exhaustive(self):
        sequences = [s for n in range(7) for s in product((0, 1), repeat=n)]
        for a in sequences:
            for b in sequences:
                self.assertEqual(lcs_length(a, b), reference_lcs(a, b), (a, b))

    def test_multiple_machine_words(self):
        a = [1, 100000, 2] * 70
        b = [2, 100000, 1] * 65
        self.assertEqual(lcs_length(a, b), reference_lcs(a, b))

    def test_filter(self):
        self.assertIsNone(pair_stats([], []))
        self.assertIsNone(pair_stats([1, 1], [1, 1]))
        self.assertEqual(pair_stats([], [1]).n_eff, 1)

    def test_evidence(self):
        a, b = [1, 2, 3, 4], [1, 3, 2, 4]
        stats = pair_stats(a, b)
        self.assertEqual(stats.s, 3)
        self.assertEqual(stats.rho, 0.75)
        self.assertEqual(stats.unmatched, 2)
        self.assertEqual(stats.n_eff, 3.5)
        self.assertAlmostEqual(stats.tau, 0.35)
        self.assertEqual(pair_stats(a, b, lam=0).n_eff, 8)
        self.assertEqual(pair_stats(a + [5], b + [5], lam=1).n_eff, 2)

    def test_invalid_inputs(self):
        with self.assertRaises(TypeError):
            lcs_length("abc", "abc")
        with self.assertRaises(ValueError):
            pair_stats([1], [2], lam=1.1)
        with self.assertRaises(ValueError):
            pair_stats([1], [2], delta=float("nan"))

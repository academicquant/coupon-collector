import unittest
from fractions import Fraction as F
from itertools import product

from coupon import (chance_complete, draws_needed, expected_draws,
                    expected_draws_unequal, simulate, variance_draws)


def occupancy(n, draws):
    """Distribution of the number of types seen, one draw at a time."""
    state = [F(1)] + [F(0)] * n
    for _ in range(draws):
        new = [F(0)] * (n + 1)
        for seen, p in enumerate(state):
            new[seen] += p * F(seen, n)
            if seen < n:
                new[seen + 1] += p * F(n - seen, n)
        state = new
    return state


def expected_by_subsets(p):
    """Solve the chain over sets of types already seen."""
    full = (1 << len(p)) - 1
    e = {full: F(0)}
    for mask in range(full - 1, -1, -1):
        missing = [i for i in range(len(p)) if not mask >> i & 1]
        step = sum(p[i] * e[mask | 1 << i] for i in missing)
        e[mask] = (1 + step) / sum(p[i] for i in missing)
    return e[0]


class CouponTest(unittest.TestCase):
    def test_die(self):
        self.assertEqual(expected_draws(6), F(147, 10))
        self.assertEqual(variance_draws(6), F(3899, 100))

    def test_partial_collection(self):
        self.assertEqual(expected_draws(6, have=6), 0)
        self.assertEqual(expected_draws(6, have=5), 6)
        for n in range(1, 9):
            for have in range(n):
                self.assertEqual(expected_draws(n, have),
                                 F(n, n - have) + expected_draws(n, have + 1))

    def test_chance_against_chain(self):
        for n in range(1, 8):
            for draws in range(0, 25):
                self.assertEqual(chance_complete(n, draws), occupancy(n, draws)[n])

    def test_chance_against_listing_every_sequence(self):
        for draws in range(0, 8):
            hits = sum(len(set(s)) == 3 for s in product(range(3), repeat=draws))
            self.assertEqual(chance_complete(3, draws), F(hits, 3**draws))

    def test_draws_needed(self):
        self.assertEqual(draws_needed(6, F(1, 2)), 13)
        for n in range(1, 8):
            for target in (F(1, 2), F(9, 10), F(99, 100)):
                d = draws_needed(n, target)
                self.assertGreaterEqual(chance_complete(n, d), target)
                self.assertLess(chance_complete(n, d - 1), target)

    def test_unequal(self):
        self.assertEqual(expected_draws_unequal([F(1, 6)] * 6), F(147, 10))
        for p in ([F(1, 2), F(1, 3), F(1, 6)], [F(7, 10), F(1, 10), F(1, 10), F(1, 10)]):
            self.assertEqual(expected_draws_unequal(p), expected_by_subsets(p))

    def test_simulation(self):
        self.assertAlmostEqual(simulate(6, seed=1), 14.7, delta=0.2)

    def test_bad_input(self):
        for call in (lambda: expected_draws(0), lambda: expected_draws(3, 4),
                     lambda: variance_draws(0), lambda: chance_complete(3, -1),
                     lambda: draws_needed(3, 1),
                     lambda: expected_draws_unequal([F(1, 2), F(1, 3)])):
            self.assertRaises(ValueError, call)


if __name__ == "__main__":
    unittest.main()

"""Coupon collector: how many draws until you've seen every type."""
import random
from fractions import Fraction
from itertools import combinations
from math import comb


def expected_draws(n, have=0):
    """Expected further draws to finish n equally likely types when you hold `have`."""
    if n < 1 or not 0 <= have <= n:
        raise ValueError("need n >= 1 and 0 <= have <= n")
    return sum((Fraction(n, missing) for missing in range(1, n - have + 1)), Fraction(0))


def variance_draws(n):
    """Variance of the full collection time. The waits are independent geometrics."""
    if n < 1:
        raise ValueError("need n >= 1")
    total = Fraction(0)
    for missing in range(1, n + 1):
        p = Fraction(missing, n)
        total += (1 - p) / p**2
    return total


def chance_complete(n, draws):
    """Chance that every type has appeared within `draws` draws."""
    if n < 1 or draws < 0:
        raise ValueError("need n >= 1 and draws >= 0")
    return sum(
        ((-1) ** k * comb(n, k) * Fraction(n - k, n) ** draws for k in range(n + 1)),
        Fraction(0),
    )


def draws_needed(n, target):
    """Fewest draws that finish the set with probability at least `target`."""
    target = Fraction(target)
    if not 0 <= target < 1:
        raise ValueError("target must be in [0, 1)")
    draws = 0
    while chance_complete(n, draws) < target:
        draws += 1
    return draws


def expected_draws_unequal(probabilities):
    """Same question when the types have different chances (they must sum to 1)."""
    p = [Fraction(x) for x in probabilities]
    if not p or any(x <= 0 for x in p) or sum(p) != 1:
        raise ValueError("probabilities must be positive and sum to 1")
    total = Fraction(0)
    for size in range(1, len(p) + 1):
        for group in combinations(p, size):
            total += (-1) ** (size + 1) / sum(group)
    return total


def simulate(n, trials=20_000, seed=None):
    rng = random.Random(seed)
    total = 0
    for _ in range(trials):
        seen = set()
        while len(seen) < n:
            seen.add(rng.randrange(n))
            total += 1
    return total / trials

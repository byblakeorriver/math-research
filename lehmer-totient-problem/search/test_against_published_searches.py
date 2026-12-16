"""Check the search tree against counts published by two earlier searches.

Wong (MSc thesis, Simon Fraser University, 1997) reports 730 prefixes of 11
primes for 13 prime factors and 29631 prefixes of 12 primes for 14.
Bhattacharjee (self-published, 2026) reports that 61, 725 and 29549 of the
prefixes for 12, 13 and 14 prime factors leave a non-empty interval for the
next prime.  Both use the classical rules below.  Our engine prunes interior
nodes with a sharper bound, so it visits fewer prefixes; these tests pin down
that this is the only difference.

Run with: python3 -m unittest test_against_published_searches
"""

import math
import unittest

import lehmer


def classical_prefixes(num_primes):
    """Prefixes of num_primes - 2 primes in the classical tree (quotient 2, least prime >= 5).

    A prefix has A = product of p, B = product of p - 1.  With m primes still
    to choose, a prime p may come next if
        A*p < 2*B*(p - 1)            the product of p/(p-1) stays below 2,
        A*p**m > 2*B*(p - 1)**m      m primes of size p could still pass 2,
        p is not 1 modulo an earlier prime.
    """
    found = []

    def walk(prefix, a, b):
        m = num_primes - len(prefix)
        if m == 2:
            found.append((prefix, a, b))
            return
        for p in lehmer.primes_after(prefix[-1] if prefix else 3):
            if a * p**m <= 2 * b * (p - 1) ** m:
                break
            if a * p >= 2 * b * (p - 1):
                continue
            if any((p - 1) % q == 0 for q in prefix):
                continue
            walk(prefix + (p,), a * p, b * (p - 1))

    walk((), 1, 1)
    return found


def classical_interval(prefix, a, b):
    """Integers p above the prefix with a*p < 2b(p-1) and a*p^2 > 2b(p-1)^2, as (low, high)."""
    c = 2 * b - a
    low = max(prefix[-1] + 1, (2 * b) // c + 1)
    high = (2 * b + math.isqrt(4 * b * b - 2 * b * c)) // c
    while a * high * high <= 2 * b * (high - 1) ** 2:
        high -= 1
    while a * (high + 1) ** 2 > 2 * b * high**2:
        high += 1
    return low, high


def engine_prefixes(num_primes):
    """Products of the prefixes for which the engine scans a non-empty range, with the k used."""
    calls = []
    original = lehmer.pair_candidates

    def spy(m, f, k, s, p_min, scan_limit=10**8, stats=None, residues=None):
        b = k * f
        a = b - m
        c = b * m - s * a
        if c > 1 and max(p_min, b // a + 1) <= (b + math.isqrt(c - 1)) // a:
            calls.append((m, k))
        return original(m, f, k, s, p_min, scan_limit, stats, residues)

    lehmer.pair_candidates = spy
    try:
        solutions, stats = lehmer.tree_search(num_primes)
    finally:
        lehmer.pair_candidates = original
    return calls, solutions, stats


class PublishedCountsTest(unittest.TestCase):
    PUBLISHED = {12: (63, 61), 13: (730, 725), 14: (29631, 29549)}

    def check(self, num_primes):
        total, nonempty_count = self.PUBLISHED[num_primes]
        classical = classical_prefixes(num_primes)
        self.assertEqual(len(classical), total)
        nonempty = {}
        for prefix, a, b in classical:
            low, high = classical_interval(prefix, a, b)
            if low <= high:
                nonempty[a] = (prefix, b, low, high)
        self.assertEqual(len(nonempty), nonempty_count)

        calls, solutions, stats = engine_prefixes(num_primes)
        self.assertEqual(solutions, [])
        self.assertEqual({k for _, k in calls}, {2})
        ours = {m for m, _ in calls}
        self.assertEqual(len(ours), stats.pair_scans)
        # Every prefix we scan is one of theirs.
        self.assertLessEqual(ours, set(nonempty))
        # The ones we skip have a tiny interval with no integer solution p < q in it.
        skipped = set(nonempty) - ours
        self.assertGreater(len(skipped), 0)
        for a in skipped:
            prefix, b, low, high = nonempty[a]
            self.assertLessEqual(high - low, 1)
            c = 2 * b - a
            for p in range(low, high + 1):
                t = c * p - 2 * b
                if t > 0 and (a * p - 1) % t == 0:
                    self.assertLessEqual(1 + (a * p - 1) // t, p)
        return len(ours)

    def test_twelve_prime_factors(self):
        self.assertEqual(self.check(12), 59)

    def test_thirteen_prime_factors(self):
        self.assertEqual(self.check(13), 716)

    def test_fourteen_prime_factors(self):
        self.assertEqual(self.check(14), 29395)


if __name__ == "__main__":
    unittest.main()

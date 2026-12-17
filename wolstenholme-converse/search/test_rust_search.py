"""Tests for rust_search.py: the Rust program must agree with the Python search."""
import shutil
import unittest

import rust_search as R
import solution_search as S
import wolstenholme as W


@unittest.skipUnless(shutil.which('cargo'), 'the Rust toolchain is not installed')
class TestRustSearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        R.build()

    def test_same_numbers_as_the_python_search(self):
        # the Rust program lists the numbers that pass for every prime factor, exponents
        # ignored; the Python search has a mode that lists exactly the same thing
        limit = 30_000_000
        python = S.search(limit, workers=1, radical=True)
        rust = R.run(limit)
        self.assertEqual(rust['radical'], python['solutions'])
        self.assertGreaterEqual(len(rust['radical']), 8)

    def test_same_tally_as_the_python_search(self):
        limit = 300_000_000
        python = S.search(limit, workers=2)
        rust = R.run(limit)
        rows = {row['digits']: row for row in rust['rows']}
        self.assertEqual(sorted(rows), sorted(python['rows']))
        for digits, row in python['rows'].items():
            self.assertEqual(rows[digits]['primes'], row['primes'], digits)
            self.assertEqual(rows[digits]['members'], row['members'], digits)
            self.assertAlmostEqual(rows[digits]['predicted'], row['members_predicted'], delta=0.01)
            # Python counts every exact check; Rust counts the route A hits apart
            self.assertEqual(rows[digits]['candidates'] + rows[digits]['route_a_hits'], row['checks'], digits)

    def test_vector_instructions_change_nothing(self):
        fast = R.run(3_000_000_000)
        plain = R.run(3_000_000_000, '--no-simd')
        self.assertEqual(fast['radical'], plain['radical'])
        self.assertEqual([r['members'] for r in fast['rows']], [r['members'] for r in plain['rows']])
        self.assertFalse(plain['simd'])

    def test_exact_verdicts_below_2e10(self):
        # the published answer: exactly three solutions below 2*10^10
        result = R.search(20_000_000_000)
        self.assertEqual(result['solutions'], [27173, 2001341, 16024189487])
        self.assertEqual(result['undecided'], [])
        # what the others fail on: a prime that divides n more than once
        self.assertIn(333, result['near'])
        for n in result['near']:
            self.assertTrue(W.is_solution(n, radical=True))
            self.assertFalse(W.is_solution(n))
            self.assertTrue(any(a > 1 for a in W.factorize(n).values()), n)

    def test_member_counts_of_the_python_run_to_1e12(self):
        # ../search/results/search_1e12.txt, the Python run of 2026-12-16
        rust = R.run(10 ** 12)
        members = {row['digits']: row['members'] for row in rust['rows']}
        self.assertEqual(members, {1: 51952557, 2: 244276220, 3: 132389639, 4: 27971174,
                                   5: 4192450, 6: 309893})
        self.assertEqual(sum(row['route_a_hits'] for row in rust['rows']), 3)
        self.assertEqual(sum(row['candidates'] for row in rust['rows']), 16176556 - 3)


    def test_stretches_of_primes_at_bounds_python_cannot_search_in_full(self):
        # A full Python search of 10^14 would take days, but for a short stretch of primes
        # the Python code is fast enough at any bound. The count and the sum of the members
        # must agree. Each case takes nineteen primes in a row, so the Rust program puts
        # sixteen through the vector loop and three through the one-at-a-time code.
        # The cases cover members with many digits, the table for two-digit members, and
        # the vector loop with 1, 3, 15, 99, 999, 1110, 9999, 15999 and 18410 high digits.
        # (Kept to primes below 8 million: a Python table for a larger one needs too much memory.)
        cases = [(10 ** 14, 10007), (10 ** 14, 73699), (10 ** 14, 100003), (10 ** 14, 1000003),
                 (10 ** 14, 2500009), (10 ** 14, 4500007), (10 ** 14, 6000011),
                 (10 ** 15, 100003), (10 ** 15, 250007), (10 ** 15, 1000003),
                 (10 ** 16, 1000003), (10 ** 16, 3000017)]
        for limit, start in cases:
            primes, n = [], start
            while len(primes) < 19:
                if W.is_prime(n):
                    primes.append(n)
                n += 1
            count = total = 0
            for p in primes:
                top = limit // p
                self.assertGreater(top, 2 * p)
                if top < p * p:
                    members = S.two_digit_members(p, top, W.central_binomials(p))
                else:
                    members = [m for m in S.members(p, top) if m > 2 * p]
                count += len(members)
                total += sum(members)
            # '--p-big 0' keeps the program from first building the exact integer w(p), which
            # takes minutes for primes in the millions and has no bearing on the members
            rust = R.run(limit, '--primes', str(primes[0]), str(primes[-1] + 1), '--p-big', '0')
            self.assertEqual(sum(row['primes'] for row in rust['rows']), 19, (limit, start))
            self.assertEqual(sum(row['members'] for row in rust['rows']), count, (limit, start))
            self.assertEqual(sum(row['member_sum'] for row in rust['rows']) % 2 ** 64, total % 2 ** 64,
                             (limit, start))
            self.assertGreater(count, 0, (limit, start))


if __name__ == '__main__':
    unittest.main()

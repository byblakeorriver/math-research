"""Two hand computations from the classical papers, re-run in exact arithmetic.

The survey report notes a slip in each.  Neither affects any current bound,
because later results supersede both.

Run with: python3 -m unittest test_classical_arithmetic
"""

import math
import unittest
from fractions import Fraction


class ClassicalArithmeticTest(unittest.TestCase):
    def test_lieuwens_1970_progression(self):
        # For 3 | n, Lieuwens compares n with 3, 5 and the integers 17 + 6j:
        #   (3/2)(5/4) * product over j = 0..N of (17 + 6j)/(16 + 6j)  must exceed 4.
        # He states that this needs N >= 210, giving more than 212 factors and
        # n > 3*5*product over j = 0..210 of (17 + 6j) > 5.5*10^570.
        product = Fraction(3, 2) * Fraction(5, 4)
        last = -1
        while product <= 4:
            last += 1
            product *= Fraction(17 + 6 * last, 16 + 6 * last)
        self.assertEqual(last, 211)  # one step later than stated
        self.assertEqual(2 + last + 1, 214)  # so the method gives 214 factors
        displayed = 15 * math.prod(17 + 6 * j for j in range(211))
        self.assertTrue(5 * 10**569 < displayed < 6 * 10**569)  # 5.6*10^569

    def test_subbarao_siva_rama_prasad_1985_count(self):
        # Theorem 5 (3 | n forces at least 1850 prime factors) takes r as the least
        # integer with
        #   product over x = 0..r-6, x not in L, of (29 + 6x)/(28 + 6x) > 22528/12903,
        # where L holds the x for which 29 + 6x is divisible by 5, 7, 11, 13, 17, 19 or 23.
        target = Fraction(4) / (
            Fraction(3, 2) * Fraction(5, 4) * Fraction(11, 10) * Fraction(17, 16) * Fraction(23, 22)
        )
        self.assertEqual(target, Fraction(22528, 12903))
        product, x, terms = Fraction(1), -1, 0
        while product <= target:
            x += 1
            value = 29 + 6 * x
            if any(value % q == 0 for q in (5, 7, 11, 13, 17, 19, 23)):
                continue
            product *= Fraction(value, value - 1)
            terms += 1
        self.assertEqual(x + 6, 1850)  # the printed r
        self.assertEqual(5 + terms, 915)  # but the product holds only 915 numbers


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Divisors of an integer in a residue class, without factoring it.

The problem.  Given c >= 1 and a class r modulo a (a >= 2, 0 < r < a,
gcd(r, a) = 1), find every pair (d, e) with

    d * e = c,    d <= e,    d = e = r (mod a).

Why the search needs it.  Fix all primes of a would-be solution except the last
two, p < q.  Let m be the product of the fixed primes, f the product of
(prime - 1), b = 2*f, a = b - m and c = b*m - s*a.  Then the equation
m*p*q - s = 2*f*(p - 1)*(q - 1) is the same as

    (a*p - b) * (a*q - b) = c,

so d = a*p - b and e = a*q - b are divisors of c that are both -b modulo a.
For 15 prime factors c has up to 58 digits, and factoring 34 million such
numbers is out of reach here.  The method below never factors.

The method.  Write d = r + a*u and e = r + a*v with 0 <= u <= v.  Then

    a*u*v + r*(u + v) = w,        where w = (c - r*r) / a,

so the sum S = u + v satisfies r*S = w (mod a).  S therefore lies in ONE class
modulo a: S = S0 + a*j with S0 = w * r^(-1) mod a.  For each such S the product
is forced, u*v = (w - r*S)/a, and u, v are the roots of z^2 - S*z + u*v.  They
are integers exactly when S^2 - 4*u*v is a perfect square.

How many sums are there?  While d <= sqrt(c), the sum, seen as a function of u,
S(u) = u + (w - r*u)/(a*u + r), does not increase: its slope is 1 - c/d^2 <= 0.
So for any U >= 1

    every pair with u >= U has   2*U <= S <= U + (w - r*U) // (a*U + r).

That is a range of about w/(a*U), and one value in a is in the right class:
about c/(a^3 * U) sums.  The pairs with u < U are found by dividing c by
r + a*u for each of them.  Taking U near sqrt(c/a^3) balances the two parts at
about 2*sqrt(c/a^3) steps.  When a^3 > c, which is the usual case in the
search, that is one division and at most a couple of square tests.

This is the "sum route" of D. Bhattacharjee's 2026 paper (Section 4.4), which
relates it to H. W. Lenstra, "Divisors in residue classes" (1984).  The
derivation above was written out independently, and test_residue_class.py
compares the code with plain trial division.

Pure standard library; Python 3.9+.
"""

from __future__ import annotations

import math
from itertools import accumulate
from typing import List, Optional, Tuple

_BLOCK = 1 << 16  # how many candidates are handled per list, to bound memory

# A perfect square can only leave certain remainders.  These two tables reject
# more than 99% of the non-squares before the exact test.
_SQUARE_MOD_64 = bytes(1 if x in {i * i % 64 for i in range(64)} else 0 for x in range(64))
_M = 45045  # 3^2 * 5 * 7 * 11 * 13
_squares_mod_m = {i * i % _M for i in range(_M)}
_SQUARE_MOD_M = bytes(1 if x in _squares_mod_m else 0 for x in range(_M))


def _pairs(c: int, a: int, r: int, w: int, work: Optional[List[int]]) -> List[Tuple[int, int]]:
    """class_divisor_pairs without the argument checks.  w = (c - r*r) // a >= 0."""
    root = math.isqrt(c)
    u_max = (root - r) // a  # d = r + a*u <= sqrt(c).  root >= r because c >= r*r.
    split = min(u_max + 1, max(1, math.isqrt(2 * (w // (a * a)))))
    found: List[Tuple[int, int]] = []

    # Part 1: u < split.  Divide c by each d = r + a*u.
    d, end = r, r + a * split
    while d < end:
        stop = min(end, d + _BLOCK * a)
        found += [(x, c // x) for x in range(d, stop, a) if c % x == 0]
        d = stop
    if work is not None:
        work[0] += split

    # Part 2: u >= split.  Test every sum S = u + v in its class.
    if split <= u_max:
        s_low = max(2 * split, 2 * (root - r) // a)
        s_high = split + (w - r * split) // (a * split + r)
        s0 = w * pow(r, -1, a) % a
        j = max(0, -((s0 - s_low) // a))  # first j with s0 + a*j >= s_low
        j_end = (s_high - s0) // a
        if work is not None and j_end >= j:
            work[1] += j_end - j + 1
        step = 2 * a * a
        while j <= j_end:
            n = min(_BLOCK, j_end - j + 1)
            s = s0 + a * j
            # disc(S) = S^2 - 4*(w - r*S)/a.  Going from S to S + a adds
            # 2*a*S + a^2 + 4*r, and that increment itself grows by 2*a^2.
            disc = s * s - 4 * ((w - r * s) // a)
            delta = 2 * a * s + a * a + 4 * r
            discs = accumulate(range(delta, delta + (n - 1) * step, step), initial=disc)
            for i in [i for i, x in enumerate(discs) if _SQUARE_MOD_64[x & 63] and _SQUARE_MOD_M[x % _M]]:
                si = s + a * i
                di = si * si - 4 * ((w - r * si) // a)
                if di < 0:
                    continue
                e = math.isqrt(di)
                if e * e != di:
                    continue
                u = (si - e) // 2  # si and e have the same parity
                if u >= split:
                    found.append((r + a * u, r + a * (si - u)))
            j += n

    found.sort()
    return found


def class_divisor_pairs(c: int, a: int, r: int, work: Optional[List[int]] = None) -> List[Tuple[int, int]]:
    """Every (d, e) with d*e = c, 1 <= d <= e and d = e = r (mod a), sorted by d.

    Needs a >= 2, 0 < r < a and gcd(r, a) = 1.  No factoring and no primality
    test is used.  If `work` is a list of two integers, the number of divisions
    and the number of sums tested are added to it.
    """
    if a < 2 or not 0 < r < a or math.gcd(r, a) != 1:
        raise ValueError("need a >= 2, 0 < r < a and gcd(r, a) = 1")
    if c < r * r or (c - r * r) % a:
        return []  # two numbers in the class multiply to r*r modulo a, and to at least r*r
    return _pairs(c, a, r, (c - r * r) // a, work)


def two_prime_pairs(a: int, b: int, c: int, work: Optional[List[int]] = None) -> List[Tuple[int, int]]:
    """Every integer pair (p, q), p <= q, with (a*p - b)*(a*q - b) = c and a*p > b.

    Needs a >= 2 and gcd(a, b) = 1.  Nothing here assumes that p or q is prime.
    """
    r = -b % a
    if r == 0:
        raise ValueError("need a >= 2 and gcd(a, b) = 1")
    w, rest = divmod(c - r * r, a)
    if rest or w < 0:
        return []
    # Quick exit, valid in every case.  A pair with u = 0 needs r | c.  A pair
    # with u >= 1 has a sum S <= 1 + (w - r)//(a + r), and S >= S0 because S is
    # S0 plus a non-negative multiple of a.  Almost every problem of the search
    # ends here.  (pow raises ValueError if gcd(a, b) > 1.)
    if c % r and w * pow(r, -1, a) % a > 1 + (w - r) // (a + r):
        return []
    return [((d + b) // a, (e + b) // a) for d, e in _pairs(c, a, r, w, work)]

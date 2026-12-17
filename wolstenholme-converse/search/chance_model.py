"""A chance model for two-prime solutions n = p·q of w(n) ≡ 1 (mod n), and a test of it.

For primes p < q, n = p·q is a solution exactly when
    (A)  q divides w(p) - 1, and
    (B)  p divides w(q) - 1.
(A) needs q > 2p. (B) needs every base-p digit of q to be at most (p-1)/2.

The model: (A) holds with chance 1/q; (B) holds with chance 1/(p-1) once the digits allow it;
and the two are independent. condition_counts tests the first two statements one at a time on
every pair of primes in a box. expected_two_prime adds the chances up over all pairs below a
bound, using the density of primes for q.

Usage:  python3 chance_model.py
"""
import sys
from bisect import bisect_right
from math import exp, isqrt, log

import wolstenholme as W


def condition_counts(p_max, q_max):
    """Count (A) and (B) over all primes 5 <= p <= p_max and 2p < q <= q_max."""
    primes = W.primes_up_to(q_max)
    out = {'a_found': 0, 'a_predicted': 0.0, 'b_found': 0, 'b_predicted': 0.0, 'allowed': 0,
           'both': [], 'pairs': 0}
    wp, at = 1, 1
    for p in primes:
        if p > p_max:
            break
        for k in range(at + 1, p + 1):
            wp = wp * (4 * k - 2) // k
        at = p
        if p < 5:
            continue
        table = W.central_binomials(p)
        h = (p - 1) // 2
        allowed = 0
        for q in primes[bisect_right(primes, 2 * p):]:
            out['pairs'] += 1
            hit_a = wp % q == 1
            out['a_found'] += hit_a
            out['a_predicted'] += 1.0 / q
            x, product, ok = q, 1, True
            while x:
                x, d = divmod(x, p)
                if d > h:
                    ok = False
                    break
                product = product * table[d] % p
            if ok:
                allowed += 1
                if product == 2:
                    out['b_found'] += 1
                    if hit_a:
                        out['both'].append((p, q))
        out['allowed'] += allowed
        out['b_predicted'] += allowed / (p - 1)
    return out


def _lnln(a, b):
    """Integral of dx / (x ln x) from a to b."""
    return log(log(b) / log(a)) if b > a else 0.0


def _allowed_reciprocals(p, limit):
    """Estimate of the sum of 1/q over primes q with 2p < q <= limit/p and allowed digits.

    q = H·p + d. A block of allowed d holds about half of the primes near H·p, which have
    density p / ((p-1) ln(H·p)) among numbers prime to p, so one allowed high part H gives
    about 1 / (2 H ln(H·p)). High parts with several digits are counted by their density.
    """
    h = (p - 1) // 2
    hmax = limit // (p * p)
    if hmax < 2:
        return 0.0
    total = 0.0
    top = min(h, hmax)                          # one-digit high parts 2..top
    exact = min(top, 40)
    for H in range(2, exact + 1):
        total += 1.0 / (2 * H * log(H * p))
    if top > exact:
        total += 0.5 * _lnln((exact + 0.5) * p, (top + 0.5) * p)
    density = (h + 1) / p
    i = 2                                       # high parts with i digits
    while p ** (i - 1) <= hmax:
        low = p ** (i - 1)
        high = min((h + 1) * low, hmax + 1)
        total += 0.5 * density ** (i - 1) * _lnln(low * p, high * p)
        i += 1
    return total


_PRIMES = None
_SIEVE_TO = 3_000_000


def expected_two_prime(limit, p_min=5):
    """The model's expected number of solutions n = p·q <= limit with p >= p_min."""
    global _PRIMES
    if _PRIMES is None:
        _PRIMES = W.primes_up_to(_SIEVE_TO)
    top = isqrt(limit // 2)
    total = 0.0
    for p in _PRIMES:
        if p > top:
            break
        if p >= p_min:
            total += _allowed_reciprocals(p, limit) / (p - 1)
    if top > _SIEVE_TO:                         # beyond the sieve: primes p by their density
        steps = 4000
        a, b = log(_SIEVE_TO), log(top)
        previous = None
        for k in range(steps + 1):
            t = exp(a + (b - a) * k / steps)
            value = _allowed_reciprocals(int(t), limit) / (t - 1) / log(t) * t
            if previous is not None:
                total += 0.5 * (value + previous) * (b - a) / steps
            previous = value
    return total


def smallest_open_prime(bound):
    """The smallest prime p >= 5 with p·(w(p) - 1) > bound.

    q divides w(p) - 1, so n = p·q is at most p·(w(p) - 1): smaller primes p cannot give a
    solution above the bound, whatever the model says.
    """
    p = 5
    while p * (W.w(p) - 1) <= bound or not W.is_prime(p):
        p += 2
    return p


def expected_new(searched, limit):
    """Expected number of two-prime solutions n with searched < n <= limit."""
    p_min = smallest_open_prime(searched)
    return expected_two_prime(limit, p_min) - expected_two_prime(searched, p_min)


def main():
    print('Test of the two conditions, one at a time, on every pair of primes p < q in a box')
    counts = condition_counts(2000, 1_000_000)
    print('primes 5 <= p <= 2000, primes 2p < q <= 1000000: %d pairs' % counts['pairs'])
    print('(A) q divides w(p) - 1:  found %d, model %.1f' % (counts['a_found'], counts['a_predicted']))
    print('(B) p divides w(q) - 1:  found %d, model %.1f  (%d of the q have allowed digits)'
          % (counts['b_found'], counts['b_predicted'], counts['allowed']))
    print('both at once (solutions p·q):', counts['both'])
    print()
    print('Expected number of two-prime solutions n = p·q <= N, p >= 5, under the model')
    for k in (9, 10, 11, 12, 13, 14, 15, 16, 17):
        print('  N = 10^%-2d  %.3f' % (k, expected_two_prime(10 ** k)))
    print('  N = 2·10^10 %.3f   (three are known)' % expected_two_prime(2 * 10 ** 10))
    print()
    for searched, label in ((2 * 10 ** 10, '2·10^10'), (10 ** 12, '10^12'), (10 ** 14, '10^14')):
        print('Expected new two-prime solutions above %s (smallest prime still open: %d)'
              % (label, smallest_open_prime(searched)))
        for k in (11, 12, 13, 14, 15, 16, 17):
            if 10 ** k > searched:
                e = expected_new(searched, 10 ** k)
                print('  up to 10^%-2d  %.3f   chance of at least one: %4.1f%%' % (k, e, 100 * (1 - exp(-e))))
        print()


if __name__ == '__main__':
    main()

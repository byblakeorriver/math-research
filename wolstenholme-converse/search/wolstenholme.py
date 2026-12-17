"""Exact arithmetic for the converse of Wolstenholme's theorem.

w(n) = binomial(2n-1, n-1). Wolstenholme (1862): w(p) ≡ 1 (mod p^3) for every prime p >= 5.
The question studied here is which composite n have w(n) ≡ 1 modulo n (or n^2, or n^3).

This module decides such congruences exactly. It is written to be easy to check, not to be
fast: the search in pair_search.py is tested against it, and uses it for every final verdict.

Three facts carry the work.

1. Lucas and Kummer. Let p be an odd prime and write n in base p. Then w(n) ≡ 1 (mod p)
   exactly when every digit d is at most (p-1)/2 and the product of binomial(2d, d) over the
   digits is ≡ 2 (mod p). (If a digit is larger, adding n to itself carries, so p divides
   binomial(2n, n) = 2 w(n).)
2. The part of x! prime to p repeats with period p^a modulo p^a, which gives w(n) modulo
   any small prime power from one table.
3. Ljunggren (1952): binomial(p·a, p·b) ≡ binomial(a, b) (mod p^3) for a prime p >= 5, so
   w(p·x) ≡ w(x) (mod p^3). Used only when the table in 2 would be too large.
"""
from math import comb, gcd, isqrt

TABLE_LIMIT = 200_000        # largest prime power handled with a table of residues
DIRECT_LIMIT = 20_000_000    # longest product that w_mod_prime_power will multiply out
SMALL_TABLE = 5_000          # tables up to this size are kept for the life of the process

# Miller-Rabin with the first twelve primes as bases is a proof of primality below this number:
# it is the smallest composite that passes all twelve (OEIS A014233, read 2026-12-16).
_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
_MR_LIMIT = 318_665_857_834_031_151_167_461


class Undecided(Exception):
    """A congruence that the methods in this module cannot decide. Never guessed at."""


def w(n):
    """binomial(2n-1, n-1), exactly."""
    return comb(2 * n - 1, n - 1)


def direct_solutions(limit):
    """Every n in 2..limit with w(n) ≡ 1 (mod n), from exact integers. Slow; the ground truth."""
    found = []
    value = 1                                   # w(1)
    for n in range(2, limit + 1):
        value = value * (4 * n - 2) // n        # w(n) = w(n-1) (4n-2) / n
        if value % n == 1:
            found.append(n)
    return found


def primes_up_to(n):
    if n < 2:
        return []
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b'\0\0'
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sieve[i]]


def is_prime(n):
    """Deterministic Miller-Rabin. A proof of primality or compositeness below _MR_LIMIT."""
    if n < 2:
        return False
    for p in _MR_BASES:
        if n % p == 0:
            return n == p
    if n >= _MR_LIMIT:
        raise Undecided('is_prime: %d is beyond the proven range' % n)
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


_SMALL_PRIMES = primes_up_to(1000)
_SMALL_SQUARE = 1009 * 1009                    # a number below this with no factor under 1000 is prime


def _rho(n):
    """A proper factor of a composite n that has no small prime factor (Pollard's rho).

    The constants are fixed, so the run is repeatable. Whatever comes back is a true divisor;
    the caller proves the pieces prime with is_prime.
    """
    r = isqrt(n)
    if r * r == n:
        return r
    for c in range(1, 200):
        x = y = 2
        d = 1
        while d == 1:                           # many steps per gcd
            product = 1
            for _ in range(64):
                x = (x * x + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                product = product * (x - y) % n
            d = gcd(product, n)
        if d == n:                              # the batch overshot: repeat one step at a time
            x = y = 2
            d = 1
            while d == 1:
                x = (x * x + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                d = gcd(x - y, n)
        if d != n:
            return d
    raise Undecided('could not factor %d' % n)


def _split(n, out):
    """Add the prime factors of n (which has no factor under 1000) to the dict out."""
    if n < _SMALL_SQUARE or is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = _rho(n)
    _split(d, out)
    _split(n // d, out)


def factorize(n):
    """{prime: exponent}. Trial division by the primes under 1000, then Pollard's rho."""
    out = {}
    for p in _SMALL_PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out[p] = e
    if n > 1:
        _split(n, out)
    return out


def central_binomials(p):
    """[binomial(2d, d) mod p for d = 0..(p-1)/2], for an odd prime p."""
    h = (p - 1) // 2
    inverse = [0, 1] + [0] * (h - 1)
    table = [1] * (h + 1)
    value = 1
    for d in range(1, h + 1):
        if d > 1:
            inverse[d] = (p - p // d) * inverse[p % d] % p
        value = value * (4 * d - 2) % p * inverse[d] % p     # C(2d,d) = C(2d-2,d-1) (4d-2)/d
        table[d] = value
    return table


def central_binomial_mod(d, p):
    """binomial(2d, d) mod p for one digit 0 <= d < p, p prime."""
    if 2 * d >= p:
        return 0                                # p divides (2d)! but not d!
    num = den = 1
    for i in range(1, d + 1):
        num = num * (d + i) % p
        den = den * i % p
    return num * pow(den, -1, p) % p


def digits_allow(n, p):
    """True when every base-p digit of n is at most (p-1)/2. Necessary for w(n) ≡ 1 (mod p)."""
    h = (p - 1) // 2
    while n:
        n, d = divmod(n, p)
        if d > h:
            return False
    return True


def one_mod_prime(n, p, table=None):
    """True when w(n) ≡ 1 (mod p), for an odd prime p (fact 1 in the module docstring).

    table, if given, is central_binomials(p); without it each digit is worked out directly.
    """
    if not digits_allow(n, p):
        return False
    product = 1
    while n:
        n, d = divmod(n, p)
        if d:
            product = product * (table[d] if table else central_binomial_mod(d, p)) % p
    return product == 2


_small_tables = {}
_last_table = (None, None)


def _unit_table(p, q):
    """t[r] = product of the j in 1..r that p does not divide, modulo q = p^a, for r = 0..q-1."""
    global _last_table
    if q in _small_tables:
        return _small_tables[q]
    if _last_table[0] == q:
        return _last_table[1]
    table = [1] * q
    value = 1
    for j in range(1, q):
        if j % p:
            value = value * j % q
        table[j] = value
    if q <= SMALL_TABLE:
        _small_tables[q] = table
    else:
        _last_table = (q, table)
    return table


def _factorial_parts(x, p, q, table):
    """(v, u) with x! = p^v · u and u reduced modulo q = p^a."""
    v, u = 0, 1
    block = table[q - 1]                        # product of one full period
    while x:
        full, rest = divmod(x, q)
        if full:
            u = u * pow(block, full, q) % q
        u = u * table[rest] % q
        x //= p                                 # x! = (those j) · p^(x//p) · (x//p)!
        v += x
    return v, u


def _w_mod_direct(k, p, q):
    """w(k) mod q = p^a by multiplying out w(k) = prod over i = 1..k-1 of (k+i)/i."""
    v = 0
    num = den = 1
    for i in range(1, k):
        x = k + i
        while x % p == 0:
            x //= p
            v += 1
        num = num * x % q
        y = i
        while y % p == 0:
            y //= p
            v -= 1
        den = den * y % q
    return pow(p, v, q) * num * pow(den, -1, q) % q


def w_mod_prime_power(n, p, a):
    """w(n) mod p^a, exactly, for a prime p and a >= 1. Raises Undecided when it cannot."""
    q = p ** a
    if q <= TABLE_LIMIT:
        table = _unit_table(p, q)
        v1, u1 = _factorial_parts(2 * n - 1, p, q, table)
        v2, u2 = _factorial_parts(n - 1, p, q, table)
        v3, u3 = _factorial_parts(n, p, q, table)
        v = v1 - v2 - v3
        if v >= a:
            return 0
        return p ** v * u1 * pow(u2 * u3, -1, q) % q
    if p < 5 or a > 3:
        raise Undecided('w(%d) mod %d^%d: modulus too large for a table, and no reduction applies'
                        % (n, p, a))
    k = n
    while k % p == 0:                           # Ljunggren: w(p·x) ≡ w(x) (mod p^3)
        k //= p
    if k > DIRECT_LIMIT:
        raise Undecided('w(%d) mod %d^%d: the direct product would have %d terms' % (n, p, a, k))
    return _w_mod_direct(k, p, q)


_tables = {}


def _table(p):
    """central_binomials(p) for a prime under 1000 (kept), None for a larger one."""
    if p > 1000:
        return None
    if p not in _tables:
        _tables[p] = central_binomials(p)
    return _tables[p]


def is_solution(n, radical=False):
    """True when w(n) ≡ 1 (mod n), decided exactly from the prime factorisation of n >= 2.

    radical=True asks for less: w(n) ≡ 1 modulo each prime that divides n, exponents ignored.
    That weaker property has many more examples, which makes it a good test of a search.

    The tests run cheapest first, and the function returns at the first failure, because the
    search calls it millions of times on numbers that fail at once.
    """
    factors = []
    m = n
    for p in _SMALL_PRIMES:
        if p * p > m:
            break
        if m % p == 0:
            a = 0
            while m % p == 0:
                m //= p
                a += 1
            if p > 2 and not digits_allow(n, p):
                return False
            factors.append((p, a))
    if m > 1:
        large = {}
        _split(m, large)
        for p in large:
            if p > 2 and not digits_allow(n, p):
                return False
        factors.extend(sorted(large.items()))
    tests = []                                  # (rough cost, uses a prime power, p, a)
    for p, a in factors:
        if radical:
            a = 1
        if p == 2 or a > 1:
            tests.append((30 if p ** a <= TABLE_LIMIT else n, True, p, a))
        elif p < 1000:
            tests.append((5, False, p, a))
        else:
            cost, x = 0, n
            while x:
                x, d = divmod(x, p)
                cost += d
            tests.append((cost, False, p, a))
    for cost, power, p, a in sorted(tests):
        if power:
            if not _one_mod_prime_power(n, p, a):
                return False
        elif not one_mod_prime(n, p, _table(p)):
            return False
    return True


def _one_mod_prime_power(n, p, a):
    """True when w(n) ≡ 1 (mod p^a).

    When p^a is too large for a table, a smaller power that does fit is tried first: failing
    modulo p^b with b < a settles the question, and almost every n fails there.
    """
    b = a
    while b > 1 and p ** b > TABLE_LIMIT:
        b -= 1
    if b < a and p ** b <= TABLE_LIMIT and w_mod_prime_power(n, p, b) != 1 % p ** b:
        return False
    return w_mod_prime_power(n, p, a) == 1 % p ** a

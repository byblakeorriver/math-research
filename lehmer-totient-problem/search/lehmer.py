#!/usr/bin/env python3
"""Exhaustive search for composite n with phi(n) | n - s.

s = +1 is Lehmer's totient problem (no composite solution is known).
s = -1 is the sibling equation phi(n) | n + 1, which HAS composite solutions
(15, 255, 65535, 83623935, 4294967295, 6992962672132095).  The same engine
solves both, so the s = -1 case is the known-answer test for the s = +1 search.

Two independent methods:

  brute   sieve phi(n) for every n <= N and test the divisibility directly.
  tree    for a fixed number K of prime factors, enumerate every set of primes
          p1 < ... < pK that survives a list of necessary conditions, and solve
          for the last two primes exactly.  Finite for each K, unbounded in n.

Facts used by the tree search.  Let n = p1...pK be a solution, n - s = k*phi(n).

  F0  n is odd and squarefree, and k >= 2.
  F1  If p and q are primes dividing n then p does not divide q - 1.
      (Otherwise p | phi(n) | n - s and p | n, so p | s.)
  F2  Every proper divisor d of n has d/phi(d) < k.
  F3  gcd(k, n) = 1, because k | n - s.
  F4  If 3 | n then k = s (mod 3).  (Every other prime of n is 2 mod 3 by F1,
      so phi(n) = 2 (mod 3), and n - s = -s (mod 3).)

The last two primes p < q come from the identity (A*p - B)*(A*q - B) = C (see
pair_candidates).  By default every p in the admissible range is tested
directly ("scan"), which involves no primality or factoring assumption at all.
Only when that range is wider than --scan-limit is C factored instead.

Pure standard library; Python 3.9+.
"""

from __future__ import annotations

import argparse
import math
import sys
import time
from array import array
from bisect import bisect_left, bisect_right
from dataclasses import dataclass, field
from typing import Dict, Iterator, List, Optional, Sequence, Tuple

# --------------------------------------------------------------------------
# Primes, primality, factoring
# --------------------------------------------------------------------------

SIEVE_LIMIT = 2_000_000


def _build_sieve(limit: int) -> Tuple[bytearray, List[int]]:
    composite = bytearray(limit + 1)
    composite[0] = composite[1] = 1
    for i in range(2, math.isqrt(limit) + 1):
        if not composite[i]:
            composite[i * i :: i] = b"\x01" * len(range(i * i, limit + 1, i))
    return composite, [i for i in range(2, limit + 1) if not composite[i]]


_COMPOSITE, PRIMES = _build_sieve(SIEVE_LIMIT)

# Miller-Rabin with the first 13 primes as bases is a proof of primality for
# n below this bound (Sorenson & Webster, "Strong pseudoprimes to twelve prime
# bases", Math. Comp. 86 (2017)).  Above it the answer "prime" is only probable.
# The answer "composite" is always a proof, so the search can never lose a
# solution to this test; it could only report a false one, and every reported
# solution is re-checked by hand anyway.
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
MR_PROOF_LIMIT = 3_317_044_064_679_887_385_961_981


def is_prime(n: int) -> bool:
    if n <= SIEVE_LIMIT:
        return n >= 2 and not _COMPOSITE[n]
    for p in PRIMES[:60]:
        if n % p == 0:
            return False
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def primes_after(p: int) -> Iterator[int]:
    """Every prime greater than p, in increasing order, without an upper limit."""
    i = bisect_right(PRIMES, p)
    while i < len(PRIMES):
        yield PRIMES[i]
        i += 1
    n = max(p, PRIMES[-1]) + 1
    n += 1 - (n & 1)
    while True:
        if is_prime(n):
            yield n
        n += 2


def _pollard_brent(n: int) -> int:
    """A non-trivial factor of the odd composite n.  Deterministic."""
    for c in range(1, 256):
        y, r, q, g = 2, 1, 1, 1
        x = ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            done = 0
            while done < r and g == 1:
                ys = y
                for _ in range(min(128, r - done)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                done += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g
    raise RuntimeError(f"Pollard-Brent found no factor of {n}")


def factorize(n: int) -> Dict[int, int]:
    """Complete factorization of n >= 1 as {prime: exponent}."""
    if n < 1:
        raise ValueError("factorize needs a positive integer")
    out: Dict[int, int] = {}
    for p in PRIMES[:400]:  # primes below 2750
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        root = math.isqrt(m)
        if root * root == m:
            stack += [root, root]
            continue
        d = _pollard_brent(m)
        stack += [d, m // d]
    return out


def divisors(fac: Dict[int, int]) -> List[int]:
    divs = [1]
    for p, e in fac.items():
        divs = [d * p**i for d in divs for i in range(e + 1)]
    return divs


# --------------------------------------------------------------------------
# Brute force
# --------------------------------------------------------------------------


def phi_sieve(limit: int) -> array:
    """phi[n] for 0 <= n <= limit."""
    phi = array("I", range(limit + 1))
    for p in range(2, limit + 1):
        if phi[p] == p:  # untouched so far, hence prime
            for multiple in range(p, limit + 1, p):
                phi[multiple] -= phi[multiple] // p
    return phi


def brute_force(limit: int, s: int = 1) -> List[int]:
    """Every composite n <= limit with phi(n) | n - s."""
    phi = phi_sieve(limit)
    return [n for n in range(4, limit + 1) if phi[n] != n - 1 and (n - s) % phi[n] == 0]


# --------------------------------------------------------------------------
# Exact solvers for the last one and the last two primes
# --------------------------------------------------------------------------


def last_prime_candidates(m: int, f: int, k: int, s: int) -> List[int]:
    """Integers q > 1 with  m*q - s = k*f*(q - 1).

    Needs A = k*f - m > 0.  The equation is linear: q = 1 + (m - s)/A.
    """
    a = k * f - m
    if a <= 0:
        raise ValueError("k*f must exceed m")
    if (m - s) % a:
        return []
    q = 1 + (m - s) // a
    return [q] if q > 1 else []


WHEEL_PRIMES = (2, 3, 5, 7, 11, 13)
WHEEL = math.prod(WHEEL_PRIMES)
_wheel_cache: Dict[Tuple[int, ...], List[int]] = {}


def wheel_for(prefix: Sequence[int]) -> List[int]:
    """Residues mod 30030 open to a further prime factor p > 13 of a solution
    that is already divisible by the primes in `prefix`.

    p is coprime to 30030 because it is a prime above 13, and p != 1 (mod l)
    for every prime l of the prefix by F1.  About 11% of all residues survive
    when 5, 7 and 13 are in the prefix.
    """
    excluded = tuple(l for l in WHEEL_PRIMES if l in prefix)
    residues = _wheel_cache.get(excluded)
    if residues is None:
        residues = [
            r for r in range(WHEEL) if all(r % l for l in WHEEL_PRIMES) and all(r % l != 1 for l in excluded)
        ]
        _wheel_cache[excluded] = residues
    return residues


def _scan(a: int, b: int, c: int, p_lo: int, p_hi: int, residues: Optional[List[int]]) -> Tuple[List[int], int]:
    """Every p in [p_lo, p_hi] with (a*p - b) | c, and the number of p tested.

    With `residues`, p > 13 is only tested in those classes mod WHEEL.
    Needs a*p_lo > b.
    """
    if residues is None:
        return [p for p in range(p_lo, p_hi + 1) if c % (a * p - b) == 0], p_hi - p_lo + 1
    small_hi = min(p_hi, WHEEL_PRIMES[-1])
    hits = [p for p in range(p_lo, small_hi + 1) if c % (a * p - b) == 0]
    tested = max(0, small_hi - p_lo + 1)
    lo = max(p_lo, WHEEL_PRIMES[-1] + 1)
    if lo > p_hi:
        return hits, tested
    steps: Optional[List[int]] = None
    base = lo - lo % WHEEL
    while base <= p_hi:
        d0 = a * base - b
        if base >= lo and base + WHEEL - 1 <= p_hi:  # whole block
            if steps is None:
                steps = [a * r for r in residues]
            hits += [(d0 + step + b) // a for step in steps if c % (d0 + step) == 0]
            tested += len(steps)
        else:
            block = residues[bisect_left(residues, lo - base) : bisect_right(residues, p_hi - base)]
            hits += [base + r for r in block if c % (d0 + a * r) == 0]
            tested += len(block)
        base += WHEEL
    return hits, tested


def pair_candidates(
    m: int,
    f: int,
    k: int,
    s: int,
    p_min: int,
    scan_limit: int = 10**8,
    stats: Optional["Stats"] = None,
    residues: Optional[List[int]] = None,
) -> List[Tuple[int, int]]:
    """Integer pairs p_min <= p < q with  m*p*q - s = k*f*(p - 1)*(q - 1)
    and A*p > B, where A = k*f - m > 0 and B = k*f.

    With C = B*m - s*A the equation is equivalent to (A*p - B)*(A*q - B) = C,
    so p comes from a divisor d of C with d*d < C and d = -B (mod A).
    Pure algebra: nothing here assumes that m, p or q are prime, unless
    `residues` is given, which drops p outside those classes mod WHEEL.

    The range of p has about sqrt(C)/A integers.  Up to `scan_limit` of them
    are tested one by one; beyond that C is factored and its divisors are used.
    """
    b = k * f
    a = b - m
    if a <= 0:
        raise ValueError("k*f must exceed m")
    c = b * m - s * a
    if c <= 1:
        return []
    root = math.isqrt(c - 1)  # d <= root  <=>  d*d < c
    p_lo = max(p_min, b // a + 1)
    p_hi = (b + root) // a
    if p_lo > p_hi:
        return []
    if p_hi - p_lo < scan_limit:
        ps, tested = _scan(a, b, c, p_lo, p_hi, residues)
        if stats:
            stats.pair_scans += 1
            stats.scan_candidates += tested
    else:
        fac = factorize(c)
        if stats:
            stats.pair_factorings += 1
            stats.largest_factored = max(stats.largest_factored, c)
            if max(fac) > MR_PROOF_LIMIT:
                stats.unproven_factorings += 1
        ps = [(d + b) // a for d in divisors(fac) if d <= root and (d + b) % a == 0]
        ps = [p for p in ps if p >= p_lo]
    found = []
    for p in ps:
        e = c // (a * p - b)
        if (e + b) % a == 0:
            found.append((p, (e + b) // a))
    return sorted(found)


# --------------------------------------------------------------------------
# Tree search
# --------------------------------------------------------------------------


@dataclass
class Stats:
    nodes: List[int] = field(default_factory=list)  # prefixes visited, by length
    pair_scans: int = 0
    scan_candidates: int = 0  # values of p tested one by one
    pair_factorings: int = 0
    unproven_factorings: int = 0  # factorings resting on a probable prime above MR_PROOF_LIMIT
    largest_factored: int = 0
    last_solves: int = 0
    largest_prime_tried: int = 0
    seconds: float = 0.0

    @property
    def total_nodes(self) -> int:
        return sum(self.nodes)


def k_lower(m: int, f: int, s: int, has3: bool) -> int:
    """Smallest k allowed for a solution having m as a proper divisor (F2, F4)."""
    k = m // f + 1
    if has3:
        while (k - s) % 3:
            k += 1
    return k


def verify(primes: Sequence[int], s: int) -> bool:
    """Independent check that the product of `primes` solves phi(n) | n - s."""
    if len(set(primes)) != len(primes) or not all(is_prime(p) for p in primes):
        return False
    n = math.prod(primes)
    phi = math.prod(p - 1 for p in primes)
    return (n - s) % phi == 0


def tree_search(
    num_primes: int, s: int = 1, mode: str = "pairs", scan_limit: int = 10**8, use_wheel: bool = True
) -> Tuple[List[Tuple[int, ...]], Stats]:
    """All n with exactly `num_primes` prime factors and phi(n) | n - s.

    mode "pairs": solve the last two primes together (fast).
    mode "naive": enumerate all but the last prime (slow, independent check).
    """
    if num_primes < 2:
        raise ValueError("need at least two prime factors")
    if s not in (1, -1):
        raise ValueError("s must be +1 or -1")
    if mode not in ("pairs", "naive"):
        raise ValueError("mode must be 'pairs' or 'naive'")

    stats = Stats(nodes=[0] * (num_primes + 1))
    solutions: List[Tuple[int, ...]] = []
    started = time.perf_counter()

    def record(primes: Tuple[int, ...]) -> None:
        if not verify(primes, s):
            raise AssertionError(f"solver produced a non-solution: {primes}")
        solutions.append(primes)

    def solve_last(prefix: Tuple[int, ...], m: int, f: int) -> None:
        stats.last_solves += 1
        last = prefix[-1]
        has3 = prefix[0] == 3
        k = k_lower(m, f, s, has3)
        # q - 1 = (m - s)/(k*f - m) must be at least `last`
        while m - s >= (k * f - m) * last:
            if math.gcd(k, m) == 1:
                for q in last_prime_candidates(m, f, k, s):
                    if q > last and is_prime(q):
                        record(prefix + (q,))
            k += 3 if has3 else 1

    def solve_pair(prefix: Tuple[int, ...], m: int, f: int) -> None:
        last = prefix[-1] if prefix else 1
        has3 = bool(prefix) and prefix[0] == 3
        p_min = 3 if last < 3 else last + 2
        q_min = p_min + 2
        residues = wheel_for(prefix) if use_wheel else None
        k = k_lower(m, f, s, has3)
        # k*f*(p-1)*(q-1) = m*p*q - s <= m*p*q + 1, largest at the smallest p, q
        while k * f * (p_min - 1) * (q_min - 1) <= m * p_min * q_min + 1:
            if math.gcd(k, m) == 1:
                for p, q in pair_candidates(m, f, k, s, p_min, scan_limit, stats, residues):
                    if is_prime(p) and is_prime(q):
                        record(prefix + (p, q))
            k += 3 if has3 else 1

    def extend(prefix: Tuple[int, ...], m: int, f: int, remaining: int) -> None:
        if remaining == 2 and mode == "pairs":
            solve_pair(prefix, m, f)
            return
        if remaining == 1:
            solve_last(prefix, m, f)
            return
        has3 = bool(prefix) and prefix[0] == 3
        bound = k_lower(m, f, s, has3) * f
        for q in primes_after(prefix[-1] if prefix else 2):
            # The remaining primes are distinct odd numbers >= q, q+2, q+4, ...
            # so n/phi(n) <= (m/f) * prod (q+2t)/(q+2t-1).  A solution needs
            # n/phi(n) = k + s/phi(n) with k >= k_lower.  Both sides only get
            # worse as q grows, so the first failure ends the loop.
            num, den = m, bound
            for t in range(remaining):
                num *= q + 2 * t
                den *= q + 2 * t - 1
            if (num <= den) if s == 1 else (num + 1 < den):
                break
            if q > stats.largest_prime_tried:
                stats.largest_prime_tried = q
            if any((q - 1) % p == 0 for p in prefix):  # F1
                continue
            stats.nodes[len(prefix) + 1] += 1
            extend(prefix + (q,), m * q, f * (q - 1), remaining - 1)

    extend((), 1, 1, num_primes)
    stats.seconds = time.perf_counter() - started
    return sorted(solutions, key=math.prod), stats


# --------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------


def _main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)

    brute = sub.add_parser("brute", help="test every n up to a limit")
    brute.add_argument("--limit", type=int, default=10_000_000)
    brute.add_argument("--sign", type=int, choices=(1, -1), default=1)

    tree = sub.add_parser("tree", help="exhaust all n with exactly K prime factors")
    tree.add_argument("--min-k", type=int, default=2)
    tree.add_argument("--max-k", type=int, required=True)
    tree.add_argument("--sign", type=int, choices=(1, -1), default=1)
    tree.add_argument("--mode", choices=("pairs", "naive"), default="pairs")
    tree.add_argument("--scan-limit", type=int, default=10**8, help="widest range of p tested one by one")

    args = parser.parse_args(argv)
    target = "n - 1" if args.sign == 1 else "n + 1"

    if args.command == "brute":
        started = time.perf_counter()
        hits = brute_force(args.limit, args.sign)
        print(f"composite n <= {args.limit:,} with phi(n) | {target}: {hits or 'none'}")
        print(f"({time.perf_counter() - started:.1f} s)")
        return 0

    print(f"phi(n) | {target}, mode={args.mode}, scan limit={args.scan_limit:,}")
    print(
        f"{'K':>3} {'solutions':>9} {'prefixes':>12} {'pair scans':>11} {'p tested':>15} "
        f"{'factorings':>10} {'unproven':>8} {'max prime':>12} {'seconds':>9}"
    )
    for num_primes in range(args.min_k, args.max_k + 1):
        solutions, stats = tree_search(num_primes, args.sign, args.mode, args.scan_limit)
        print(
            f"{num_primes:>3} {len(solutions):>9} {stats.total_nodes:>12,} {stats.pair_scans:>11,} "
            f"{stats.scan_candidates:>15,} {stats.pair_factorings:>10,} {stats.unproven_factorings:>8,} "
            f"{stats.largest_prime_tried:>12,} {stats.seconds:>9.2f}",
            flush=True,
        )
        for primes in solutions:
            print(f"      n = {math.prod(primes)} = {' * '.join(map(str, primes))}")
    return 0


if __name__ == "__main__":
    sys.exit(_main())

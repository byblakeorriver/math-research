#!/usr/bin/env python3
"""Conditional lower bounds on the number of prime factors of a Lehmer number.

A Lehmer number is a composite n with phi(n) | n - 1.  Write n - 1 = k*phi(n).
This script recomputes, from two elementary facts, how many prime factors such
an n must have under a side condition (3 | n, or k >= 3, or gcd(n, 30) = 1).

Facts used (proved in the README, "Basic structure of a solution"):
  A. n is odd and squarefree and n/phi(n) = k + 1/phi(n) > k.  Since n/phi(n)
     is the product of p/(p - 1) over the primes p dividing n, that product
     must exceed the smallest k the side condition allows (the "threshold").
  B. If primes p and q both divide n, then q is not 1 (mod p).
  C. If 3 | n then k = 1 (mod 3), so k >= 4.

Method.  Take the candidate primes in increasing order.  For the first `depth`
of them, branch on whether the prime divides n:
    q | n       every later prime that is 1 (mod q) is ruled out (fact B);
    q not | n   q is dropped.
At a leaf of this decision tree the set of primes still allowed is fixed.  The
product of p/(p - 1) over any r allowed primes is at most the product over the
r smallest, so the number of extra primes needed is at least the number of
smallest allowed primes it takes to pass the threshold, and n is at least the
product of those primes.  Every n satisfying the side condition lies in some
leaf, so the minimum over the leaves is a valid bound.  Depth 0 uses fact B
only for the primes the side condition forces.

A leaf that is cut short (it is already worse than the best leaf, or the sieve
ran out) still reports a valid lower bound for that leaf; the result is marked
"sieve limit" if such a leaf decides the minimum.

Sums are floating point; --exact repeats the deciding leaves in exact integer
arithmetic.  Usage:

    python3 conditional_bounds.py            # the standard table
    python3 conditional_bounds.py --exact    # also verify with exact integers
"""

import argparse
import math
import time


def odd_primes(limit):
    """All odd primes up to limit."""
    size = limit // 2 + 1  # index i stands for the number 2i + 1
    sieve = bytearray([1]) * size
    sieve[0] = 0
    for i in range(1, (math.isqrt(limit) - 1) // 2 + 1):
        if sieve[i]:
            start = 2 * i * (i + 1)
            sieve[start :: 2 * i + 1] = bytearray(len(range(start, size, 2 * i + 1)))
    return [2 * i + 1 for i in range(1, size) if sieve[i] and 2 * i + 1 <= limit]


def tree_bound(primes, threshold, forced, min_prime, depth):
    """Minimum over the decision tree of (number of primes, log10 of their product).

    forced: primes the side condition puts in n.  min_prime: smallest other
    prime allowed.  Returns two dicts, for the count and for the size, each
    with keys value, path, exact, count.  A path lists the decided primes,
    negative when the prime was excluded; count is the leaf's number of primes.
    """
    logt = math.log(threshold)
    best = {
        "count": {"value": math.inf, "path": None, "exact": True, "count": 0},
        "size": {"value": math.inf, "path": None, "exact": True, "count": 0},
    }

    def allowed(q, chosen):
        return all(q % f != 1 for f in chosen)

    def record(count, lg, path, exact):
        for key, value in (("count", count), ("size", lg)):
            if value < best[key]["value"]:
                best[key] = {"value": value, "path": path, "exact": exact, "count": count}

    def leaf(chosen, idx, s, lg, count, path):
        exact = True
        while s <= logt:
            if count > best["count"]["value"] and lg > best["size"]["value"]:
                exact = False  # cannot beat the best leaf on either measure
                break
            while idx < len(primes) and not allowed(primes[idx], chosen):
                idx += 1
            if idx == len(primes):
                exact = False  # sieve ran out; count and lg are still lower bounds
                break
            q = primes[idx]
            idx += 1
            s += math.log1p(1.0 / (q - 1))
            lg += math.log10(q)
            count += 1
        record(count, lg, path, exact)

    def walk(chosen, idx, s, lg, count, levels, path):
        if levels == 0 or s > logt:
            leaf(chosen, idx, s, lg, count, path)
            return
        while not allowed(primes[idx], chosen):
            idx += 1
        q = primes[idx]
        walk(chosen + [q], idx + 1, s + math.log1p(1.0 / (q - 1)), lg + math.log10(q),
             count + 1, levels - 1, path + [q])
        walk(chosen, idx + 1, s, lg, count, levels - 1, path + [-q])

    start = next(i for i, p in enumerate(primes) if p >= min_prime)
    s0 = sum(math.log(p / (p - 1)) for p in forced)
    lg0 = sum(math.log10(p) for p in forced)
    walk(list(forced), start, s0, lg0, len(forced), depth, [])
    return best["count"], best["size"]


def leaf_primes(primes, forced, min_prime, path, count):
    """The first `count` primes of the leaf reached by `path` (forced ones included)."""
    chosen = list(forced) + [q for q in path if q > 0]
    after = max([min_prime - 1] + [abs(q) for q in path])
    result = list(chosen)
    for q in primes:
        if len(result) == count:
            break
        if q > after and all(q % f != 1 for f in chosen):
            result.append(q)
    if len(result) != count:
        raise ValueError("sieve limit too small to rebuild the leaf")
    return result


def product(numbers):
    """Exact product by pairwise multiplication (fast for many factors)."""
    numbers = list(numbers)
    while len(numbers) > 1:
        numbers = [numbers[i] * numbers[i + 1] if i + 1 < len(numbers) else numbers[i]
                   for i in range(0, len(numbers), 2)]
    return numbers[0] if numbers else 1


def exact_check(leaf, threshold, fixed_count):
    """Exact integers: the leaf's primes pass the threshold, and one fewer do not.

    fixed_count is the number of primes fixed by the side condition and the
    path; the "one fewer" test applies only when the leaf has other primes.
    Returns E with product(leaf) >= 10**E, or raises AssertionError.
    """
    num = product(leaf)
    den = product(p - 1 for p in leaf)
    assert num > threshold * den, "the leaf does not pass the threshold"
    if len(leaf) > fixed_count:
        last = leaf[-1]
        assert num // last <= threshold * (den // (last - 1)), "one prime fewer already passes"
    digits = int(num.bit_length() * math.log10(2))
    while 10 ** digits > num:
        digits -= 1
    while 10 ** (digits + 1) <= num:
        digits += 1
    return digits


CASES = [
    # label, threshold, forced primes, smallest other prime, depths to report
    ("3 | n (then k >= 4)", 4, [3], 5, [0, 1]),
    ("3 not | n and k >= 3", 3, [], 5, [0, 1, 2, 3, 4, 5, 6, 7, 8]),
    ("gcd(n, 30) = 1 (k >= 2)", 2, [], 7, [0, 1, 2, 3, 4, 6, 8, 10, 12]),
    ("3 not | n (k >= 2)", 2, [], 5, [0, 1, 2, 4, 6, 8, 10, 12]),
]


def describe(path):
    return "{" + ", ".join(str(q) if q > 0 else f"not {-q}" for q in path) + "}"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--limit", type=int, default=20_000_000, help="sieve limit (default 2*10^7)")
    parser.add_argument("--exact", action="store_true", help="verify the deciding leaves with exact integers")
    args = parser.parse_args()

    began = time.time()
    primes = odd_primes(args.limit)
    print(f"sieve limit {args.limit:,}: {len(primes):,} odd primes")
    for label, threshold, forced, min_prime, depths in CASES:
        print(f"\n{label}: product of p/(p-1) must exceed {threshold}")
        print(f"  {'depth':>5}  {'primes >=':>10}  {'n >':>14}  deciding leaf (count)")
        for depth in depths:
            count, size = tree_bound(primes, threshold, forced, min_prime, depth)
            note = "" if count["exact"] and size["exact"] else "  [sieve limit: raise --limit]"
            line = (f"  {depth:>5}  {count['value']:>10,}  {'10^' + format(size['value'], '.2f'):>14}"
                    f"  {describe(count['path'])}{note}")
            if args.exact and count["exact"] and size["exact"]:
                digits = None
                for found in (count, size):
                    leaf = leaf_primes(primes, forced, min_prime, found["path"], found["count"])
                    fixed = len(forced) + sum(1 for q in found["path"] if q > 0)
                    digits = exact_check(leaf, threshold, fixed)
                line += f"  exact: ok, n > 10^{digits:,}"
            print(line)
    print(f"\n{time.time() - began:.1f} s")


if __name__ == "__main__":
    main()

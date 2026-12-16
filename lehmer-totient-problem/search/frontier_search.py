#!/usr/bin/env python3
"""Exhaustive search for n with exactly K prime factors and phi(n) | n - s, quotient 2.

The older engine in lehmer.py fixes K - 2 primes and tries every value of the
next one.  That is fine through 14 primes, where the widest range has 55 million
values.  For 15 primes the ranges reach 10^14.  This program also fixes K - 2
primes, but finds the last two with residue_class.two_prime_pairs, which costs a
few big-number operations per problem however long the range is.

Steps, for s = +1 (Lehmer's equation):

  1. quotient_is_two(K) checks by exact arithmetic that a solution with K prime
     factors has (n - 1)/phi(n) = 2 and is not divisible by 3.  True for K <= 32.
  2. frontier(K) lists every increasing set of K - 3 primes >= 5 that can still
     be completed.  A set with product m and f = product of (p - 1) has
     c0 = 2f - m > 0.  With `left` primes still to choose, the next prime p must
     satisfy
         c0 * p > 2f                      the product of p/(p-1) stays below 2,
         m * p^left > 2f * (p - 1)^left   `left` primes of size p could pass 2,
         p is not 1 modulo an earlier prime.
     These are the classical rules of Wong (1997) and Bhattacharjee (2026).
  3. For each set, admissible_primes sieves the range of the (K-2)th prime.
  4. Each admissible prime gives a "two-prime problem": find integers p < q with
     (a*p - b)*(a*q - b) = c.  If there is no such pair above the last prime,
     that set of K - 2 primes cannot be completed.  No primality test is used
     for this negative answer.

For s = -1 (the sister equation phi(n) | n + 1) the same program runs with
least prime 3 and the bound m * p^left + 1 >= 2f * (p - 1)^left.  It finds the
solutions of quotient 2, which are all the known ones, so it is the
known-answer test for the whole pipeline.

Checks built into every run:
  * planted pairs: for about one problem in `control_every`, a made-up c with a
    known pair is solved by the same function, and the pair must come back;
  * direct scan: a problem whose range starts at or below `scan_span` is also
    solved by dividing c by every candidate, and the two answers must agree;
  * the counts of sets, ranges and problems can be compared with published ones.

The chance tally.  With K - 1 primes fixed the last factor is forced, and it is
a whole number only if t = a*p - b divides c.  If nothing special is going on,
that happens about once in t tries.  `predicted` is the sum of 1/t over every
admissible prime p of every problem; `near_solutions` lists the coincidences
that actually occur.  Terms with t < t_cut are found one by one.  The rest use
the density of admissible primes near p, sigma/log(p), where sigma is the share
of primes that are not 1 modulo any prime of the set.

Run:  python3 frontier_search.py --primes 15 --workers 3
Pure standard library; Python 3.9+.
"""

from __future__ import annotations

import argparse
import math
import sys
import time
from dataclasses import dataclass, field
from fractions import Fraction
from itertools import compress
from multiprocessing import Pool
from typing import Callable, Iterator, List, Optional, Sequence, Tuple

import lehmer
from residue_class import two_prime_pairs

CHUNK = 1 << 22  # integers sieved per task
T_CUT = 10**17  # tally terms with t below this are found one by one
EXACT_SPAN = 0  # ranges shorter than this are tallied one by one in full (used to check small cases)
EXACT_CAP = 200_000  # at most this many values are looked at one by one per problem
CONTROL_EVERY = 1000
SCAN_SPAN = 5000

Primes = Tuple[int, ...]


# --------------------------------------------------------------------------
# Step 1: the quotient is 2
# --------------------------------------------------------------------------


def quotient_is_two(num_primes: int) -> bool:
    """True if every composite n with phi(n) | n - 1 and exactly `num_primes`
    prime factors has (n - 1)/phi(n) = 2 and is not divisible by 3.

    n/phi(n) = k + 1/phi(n) is larger than the quotient k, and k >= 2.
    Without 3: n/phi(n) is at most the product of p/(p-1) over the smallest
    primes from 5 on; if that is at most 3 then k = 2.
    With 3: every other prime is 2 mod 3 and k is 1 mod 3 (facts F1 and F4 in
    lehmer.py), so k >= 4; impossible if the largest possible n/phi(n) is at most 4.
    """
    without_three = Fraction(1)
    with_three = Fraction(3, 2)
    count_without, count_with = 0, 1
    for p in lehmer.PRIMES[2:]:  # 5, 7, 11, ...
        if count_without < num_primes:
            without_three *= Fraction(p, p - 1)
            count_without += 1
        if count_with < num_primes and p % 3 == 2:
            with_three *= Fraction(p, p - 1)
            count_with += 1
        if count_without == num_primes and count_with == num_primes:
            return without_three <= 3 and with_three <= 4
    raise ValueError("too many primes for the prime table")


# --------------------------------------------------------------------------
# Step 2: the frontier
# --------------------------------------------------------------------------


def first_prime(s: int) -> int:
    return 5 if s == 1 else 3


def _can_reach(m: int, f: int, p: int, left: int, s: int) -> bool:
    """Could `left` more primes, all at least p, still bring the product of p/(p-1) to its target?"""
    lhs = m * p**left
    rhs = 2 * f * (p - 1) ** left
    return lhs > rhs if s == 1 else lhs + 1 >= rhs


def next_prime_range(prefix: Primes, m: int, f: int, left: int, s: int) -> Tuple[int, int]:
    """(lo, hi): the integers allowed by size as the next prime after `prefix`.

    m is the product of the prefix, f the product of (p - 1), and `left` counts
    the primes still to choose, the next one included.  Needs left >= 2.
    The range is empty when lo > hi.
    """
    c0 = 2 * f - m
    lo = max(prefix[-1] + 1 if prefix else first_prime(s), 2 * f // c0 + 1)
    if not _can_reach(m, f, lo, left, s):
        return lo, lo - 1
    good, bad = lo, 2 * lo
    while _can_reach(m, f, bad, left, s):
        good, bad = bad, 2 * bad
    while bad - good > 1:
        mid = (good + bad) // 2
        if _can_reach(m, f, mid, left, s):
            good = mid
        else:
            bad = mid
    return lo, good


def frontier(num_primes: int, s: int) -> Tuple[List[Tuple[Primes, int, int]], List[int]]:
    """Every set of num_primes - 3 primes that passes the rules, as (primes, m, f),
    and the number of tree nodes at each depth."""
    depth = num_primes - 3
    if depth < 0:
        raise ValueError("need at least three prime factors")
    sets: List[Tuple[Primes, int, int]] = []
    nodes = [0] * (depth + 1)

    def walk(prefix: Primes, m: int, f: int) -> None:
        nodes[len(prefix)] += 1
        if len(prefix) == depth:
            sets.append((prefix, m, f))
            return
        lo, hi = next_prime_range(prefix, m, f, num_primes - len(prefix), s)
        for p in lehmer.primes_after(lo - 1):
            if p > hi:
                break
            if any((p - 1) % q == 0 for q in prefix):
                continue
            walk(prefix + (p,), m * p, f * (p - 1))

    walk((), 1, 1)
    return sets, nodes


# --------------------------------------------------------------------------
# Step 3: the sieve
# --------------------------------------------------------------------------


def admissible_primes(prefix: Sequence[int], lo: int, hi: int) -> Iterator[int]:
    """The primes p in [lo, hi] that are not 1 modulo any prime of `prefix`, in order.

    A sieve over the odd numbers of the range.  Needs lo >= 3.
    """
    if lo < 3:
        raise ValueError("the range must start at 3 or above")
    first = lo | 1
    if first > hi:
        return iter(())
    limit = math.isqrt(hi)
    if limit > lehmer.SIEVE_LIMIT:
        raise ValueError("range too high for the prime table")
    n = (hi - first) // 2 + 1  # seg[i] stands for first + 2*i
    seg = bytearray(b"\x01") * n
    zeros = memoryview(bytes(n))
    for l in lehmer.PRIMES:
        if l > limit:
            break
        if l == 2:
            continue
        start = max(l * l, first + (-first) % l)  # first multiple of l to strike
        if start % 2 == 0:
            start += l
        i = (start - first) // 2
        if i < n:
            seg[i::l] = zeros[: (n - 1 - i) // l + 1]
    for q in prefix:
        i = ((1 - first) % (2 * q)) // 2  # first odd number that is 1 modulo q
        if i < n:
            seg[i::q] = zeros[: (n - 1 - i) // q + 1]
    return compress(range(first, hi + 1, 2), seg)


# --------------------------------------------------------------------------
# The chance tally
# --------------------------------------------------------------------------


def _digamma_1_plus(x: float) -> float:
    """digamma(1 + x) for 0 <= x <= 1, good to about 0.002."""
    y = 1.0 + x
    return math.log(y) - 0.5 / y - 1.0 / (12.0 * y * y) + 1.0 / (120.0 * y**4)


def chance_terms(
    a: int, b: int, c: int, r: int, pc: int, prefix: Primes, p_last: int, sigma: float, t_cut: int, exact_span: int
) -> Tuple[float, float, float, int, Optional[Tuple[int, int]]]:
    """The chance tally of one two-prime problem.

    The fixed primes are prefix + (p_last,).  r = -b mod a and pc = (b + r)/a,
    so that the candidate p = pc + u has t = a*p - b = r + a*u.

    Returns (expected near-solutions, the part of it found one by one,
    number of admissible primes p, how many of them were found one by one,
    (smallest t, its p) among those found one by one or None).
    """
    u0 = p_last + 1 - pc  # the next prime must be above p_last
    if u0 < 0:
        u0 = 0
    if r == 0 and u0 == 0:
        u0 = 1  # t = a*u must be positive
    if a >= t_cut and r >= t_cut and pc > 4 * exact_span + 2:
        # Every term is below 1/t_cut and the range is long: density only.
        # The range ends near u = pc (the candidates p run from about pc to 2*pc).
        if pc < 3 or u0 + 1 >= pc:
            return 0.0, 0.0, 0.0, 0, None
        x = r / a
        if u0 == 0:
            log_p = math.log(pc)
            series = 1.0 / x + log_p - _digamma_1_plus(x)  # sum of 1/(u + x), u = 0 .. about pc
        else:
            log_p = math.log(pc + u0)
            series = math.log((pc + 0.5) / (u0 + x - 0.5))
        density = sigma / log_p
        return density * series / a, 0.0, density * (pc - u0), 0, None

    u_max = (math.isqrt(c - 1) - r) // a  # t*t < c
    if u0 > u_max:
        return 0.0, 0.0, 0.0, 0, None
    if u_max - u0 < exact_span:
        u_cut = u_max
    else:
        u_cut = min(u_max, u0 + EXACT_CAP - 1, (t_cut - 1 - r) // a)
    exact = 0.0
    looked_at = 0
    best: Optional[Tuple[int, int]] = None
    primes = prefix + (p_last,)
    for u in range(u0, u_cut + 1):
        p = pc + u
        if p & 1 == 0:
            continue  # p > p_last >= 3
        for q in primes:
            if (p - 1) % q == 0:
                break
        else:
            if lehmer.is_prime(p):
                t = r + a * u
                exact += 1.0 / t
                looked_at += 1
                if best is None or t < best[0]:
                    best = (t, p)
    predicted = exact
    cases = float(looked_at)
    if u_cut < u_max:  # the rest of the range, by density
        u1 = max(u0, u_cut + 1)
        x = r / a
        density = sigma / math.log(pc + u1)
        if u1 == 0:
            series = 1.0 / x + math.log(u_max + x + 0.5) - _digamma_1_plus(x)
        else:
            series = math.log((u_max + x + 0.5) / (u1 + x - 0.5))
        predicted += density * series / a
        cases += density * (u_max - u1 + 1)
    return predicted, exact, cases, looked_at, best


# --------------------------------------------------------------------------
# Step 4: the two-prime problems of one range
# --------------------------------------------------------------------------


@dataclass
class Summary:
    num_primes: int = 0
    sign: int = 1
    nodes: List[int] = field(default_factory=list)  # tree nodes by depth
    nonempty_sets: int = 0  # sets of K-3 primes with room for another prime
    range_length: int = 0  # integers in those ranges
    problems: int = 0  # two-prime problems = admissible (K-2)th primes
    cube: int = 0  # problems with a^3 > c
    fallbacks: int = 0  # problems with a = 1, solved by the older engine
    integer_pairs: List[Primes] = field(default_factory=list)  # K-2 primes, then integers p < q
    near_solutions: List[Primes] = field(default_factory=list)  # K-1 primes and a whole last factor
    solutions: List[Primes] = field(default_factory=list)
    divisions: int = 0  # work of the solver beyond its quick exit
    sums: int = 0
    hardest: int = 0  # largest c // a^3
    controls_total: int = 0
    controls_missed: int = 0
    scan_checked: int = 0
    scan_mismatches: int = 0
    predicted: float = 0.0
    predicted_exact: float = 0.0
    cases: float = 0.0
    exact_terms: int = 0
    smallest_t: Optional[int] = None
    closest: Optional[Primes] = None  # the K-1 primes with the smallest t
    seconds: float = 0.0


def solve_chunk(task: tuple) -> Summary:
    """Solve the two-prime problem of every admissible prime in one range."""
    s, prefix, m0, f0, lo, hi, t_cut, exact_span, control_every, scan_span = task
    c0 = 2 * f0 - m0
    two_f0 = 2 * f0
    sigma0 = 1.0
    for q in prefix:
        sigma0 *= (q - 2) / (q - 1)
    threshold = (1 << 32) // control_every if control_every else 0
    out = Summary()
    work = [0, 0]
    for p in admissible_primes(prefix, lo, hi):
        out.problems += 1
        a = c0 * p - two_f0  # positive, because p is above 2*f0/c0
        m = m0 * p
        b = two_f0 * (p - 1)
        c = b * m - s * a
        if a < 2:
            out.fallbacks += 1
            pairs = lehmer.pair_candidates(m, b // 2, 2, s, p + 1)
            r, pc = 0, b
        else:
            cubed = a * a * a
            if cubed > c:
                out.cube += 1
            elif c // cubed > out.hardest:
                out.hardest = c // cubed
            pairs = two_prime_pairs(a, b, c, work)
            r = -b % a
            pc = (b + r) // a  # smallest integer p with a*p > b
        ours = [(x, y) for x, y in pairs if p < x < y]
        for x, y in ours:
            primes = prefix + (p, x, y)
            out.integer_pairs.append(primes)
            if lehmer.is_prime(x) and all((x - 1) % q for q in prefix + (p,)):
                (out.solutions if lehmer.verify(primes, s) else out.near_solutions).append(primes)

        if a >= 2 and pc <= scan_span:  # short range: solve it again by dividing
            u_first = max(0, p + 1 - pc)
            u_last = (math.isqrt(c - 1) - r) // a
            direct = [
                ((d + b) // a, (c // d + b) // a) for d in range(r + a * u_first, r + a * u_last + 1, a) if c % d == 0
            ]
            out.scan_checked += 1
            if direct != ours:
                out.scan_mismatches += 1

        predicted, exact, cases, looked_at, best = chance_terms(
            a, b, c, r, pc, prefix, p, sigma0 * (p - 2) / (p - 1), t_cut, exact_span
        )
        out.predicted += predicted
        out.predicted_exact += exact
        out.cases += cases
        out.exact_terms += looked_at
        if best is not None and (out.smallest_t is None or best[0] < out.smallest_t):
            out.smallest_t = best[0]
            out.closest = prefix + (p, best[1])

        if a >= 2 and (p * 2654435761 & 0xFFFFFFFF) < threshold:  # a planted pair must be found
            u_star = 1 + p % 89
            if out.controls_total & 1:
                v_star = u_star + a * (2 + p % 5)  # c far above a^3
            else:
                v_star = u_star + a // (3 * u_star) + p % 1009  # c below a^3, the usual case
            fake = (r + a * u_star) * (r + a * v_star)
            out.controls_total += 1
            if (pc + u_star, pc + v_star) not in two_prime_pairs(a, b, fake):
                out.controls_missed += 1
    out.divisions, out.sums = work
    return out


def _merge(total: Summary, part: Summary) -> None:
    for name in (
        "problems", "cube", "fallbacks", "divisions", "sums", "controls_total", "controls_missed",
        "scan_checked", "scan_mismatches", "predicted", "predicted_exact", "cases", "exact_terms",
    ):  # fmt: skip
        setattr(total, name, getattr(total, name) + getattr(part, name))
    total.integer_pairs += part.integer_pairs
    total.near_solutions += part.near_solutions
    total.solutions += part.solutions
    total.hardest = max(total.hardest, part.hardest)
    if part.smallest_t is not None and (total.smallest_t is None or part.smallest_t < total.smallest_t):
        total.smallest_t, total.closest = part.smallest_t, part.closest


def run(
    num_primes: int,
    s: int = 1,
    workers: int = 1,
    t_cut: int = T_CUT,
    exact_span: int = EXACT_SPAN,
    control_every: int = CONTROL_EVERY,
    scan_span: int = SCAN_SPAN,
    log: Optional[Callable[[int, int, Summary], None]] = None,
) -> Summary:
    """Search every n with exactly num_primes prime factors and phi(n) | n - s, quotient 2."""
    if s not in (1, -1):
        raise ValueError("s must be +1 or -1")
    if s == 1 and not quotient_is_two(num_primes):
        raise ValueError(f"with {num_primes} prime factors the quotient need not be 2")
    started = time.perf_counter()
    sets, nodes = frontier(num_primes, s)
    total = Summary(num_primes=num_primes, sign=s, nodes=nodes)
    tasks = []
    for prefix, m, f in sets:
        lo, hi = next_prime_range(prefix, m, f, 3, s)
        if lo > hi:
            continue
        total.nonempty_sets += 1
        total.range_length += hi - lo + 1
        for start in range(lo, hi + 1, CHUNK):
            end = min(hi, start + CHUNK - 1)
            tasks.append((s, prefix, m, f, start, end, t_cut, exact_span, control_every, scan_span))
    tasks.sort(key=lambda task: task[4] - task[5])  # longest ranges first
    if workers > 1:
        with Pool(workers) as pool:
            for done, part in enumerate(pool.imap_unordered(solve_chunk, tasks, chunksize=16), 1):
                _merge(total, part)
                if log:
                    log(done, len(tasks), total)
    else:
        for done, task in enumerate(tasks, 1):
            _merge(total, solve_chunk(task))
            if log:
                log(done, len(tasks), total)
    total.integer_pairs.sort()
    total.near_solutions.sort()
    total.solutions.sort()
    total.seconds = time.perf_counter() - started
    return total


# --------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------

# Counts published by Wong (1997) and Bhattacharjee (2026) for Lehmer's equation.
PUBLISHED = {
    13: {"problems": 730},
    14: {"problems": 29631},
    15: {"sets": 55125, "nonempty_sets": 54985, "problems": 33865004, "cube": 33786783},
}


def report(out: Summary) -> str:
    target = "n - 1" if out.sign == 1 else "n + 1"
    pub = PUBLISHED.get(out.num_primes, {}) if out.sign == 1 else {}
    k = out.num_primes

    def versus(key: str, value: int) -> str:
        if key not in pub:
            return f"{value:,}"
        verdict = "same" if pub[key] == value else "DIFFERENT"
        return f"{value:,}   (published: {pub[key]:,}, {verdict})"

    rows = [
        ("tree nodes by depth", str(out.nodes)),
        (f"sets of {k - 3} primes", versus("sets", out.nodes[-1])),
        ("... with room for another prime", versus("nonempty_sets", out.nonempty_sets)),
        ("integers in those ranges", f"{out.range_length:,}"),
        ("two-prime problems", versus("problems", out.problems)),
        ("... with a^3 > c", versus("cube", out.cube)),
        ("... solved by the older engine (a = 1)", f"{out.fallbacks:,}"),
        ("largest c / a^3", f"{out.hardest:.3e}"),
        ("work beyond the quick exit", f"{out.divisions:,} divisions, {out.sums:,} sums"),
        ("whole-number pairs (p, q) found", f"{len(out.integer_pairs):,}"),
        (f"near-solutions ({k - 1} primes, whole q)", f"{len(out.near_solutions):,}"),
        ("SOLUTIONS", f"{len(out.solutions):,}"),
        ("planted pairs found", f"{out.controls_total - out.controls_missed:,} of {out.controls_total:,}"),
        ("problems re-solved by direct scan", f"{out.scan_checked:,}, disagreements {out.scan_mismatches:,}"),
        ("chance tally: cases", f"{out.cases:,.0f}  ({out.exact_terms:,} looked at one by one)"),
        (
            "chance tally: near-solutions predicted",
            f"{out.predicted:.3e}  ({out.predicted_exact:.3e} from the one-by-one part)",
        ),
    ]
    if out.smallest_t is not None:
        rows.append(("smallest t", f"{out.smallest_t:.3e}  for {out.closest}"))
    for name, items in (
        ("whole-number pair", out.integer_pairs),
        ("near-solution", out.near_solutions),
        ("SOLUTION", out.solutions),
    ):
        rows += [(name, str(primes)) for primes in items[:20]]
    rows.append(("time", f"{out.seconds:,.1f} s"))
    lines = [f"phi(n) | {target}, exactly {k} prime factors, quotient 2"]
    lines += [f"  {label:<40}{value}" for label, value in rows]
    return "\n".join(lines)


def _main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--primes", type=int, required=True, help="number of prime factors K")
    parser.add_argument("--sign", type=int, choices=(1, -1), default=1, help="+1: phi(n) | n - 1; -1: phi(n) | n + 1")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--control-every", type=int, default=CONTROL_EVERY)
    parser.add_argument("--scan-span", type=int, default=SCAN_SPAN)
    parser.add_argument("--exact-span", type=int, default=EXACT_SPAN, help="tally ranges shorter than this one by one")
    parser.add_argument("--out", help="append the report to this file")
    args = parser.parse_args(argv)

    last = [time.perf_counter()]

    def log(done: int, total: int, so_far: Summary) -> None:
        now = time.perf_counter()
        if now - last[0] >= 30 or done == total:
            last[0] = now
            print(f"  {done:,}/{total:,} ranges, {so_far.problems:,} problems", file=sys.stderr, flush=True)

    out = run(
        args.primes, args.sign, args.workers, exact_span=args.exact_span,
        control_every=args.control_every, scan_span=args.scan_span, log=log,
    )  # fmt: skip
    text = report(out)
    print(text)
    if args.out:
        with open(args.out, "a") as handle:
            handle.write(text + "\n\n")
    return 0 if not out.controls_missed and not out.scan_mismatches else 1


if __name__ == "__main__":
    sys.exit(_main())

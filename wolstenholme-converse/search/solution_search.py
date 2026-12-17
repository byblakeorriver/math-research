"""Search for composite n, not prime powers, with w(n) ≡ 1 (mod n), w(n) = binomial(2n-1, n-1).

These are the terms of OEIS A228562. The three known ones are 29·937, 787·2543 and
69239·231433. Any counterexample to the converse of Wolstenholme's theorem that is not a prime
power is among them, because w(n) ≡ 1 (mod n^3) implies w(n) ≡ 1 (mod n).

How the search works
--------------------
For an odd prime p let G(p) be the set of m with w(m) ≡ 1 (mod p). By Lucas and Kummer, m is
in G(p) exactly when every base-p digit d of m is at most (p-1)/2 and the product of
binomial(2d, d) over the digits is ≡ 2 (mod p). So G(p) can be listed directly, without
testing every m. Also p·m is in G(p) exactly when m is, since the extra digit is 0.

Every solution n is odd, and for each prime p dividing n, n is in G(p). Sort the prime factors
of n, with repeats: s <= p <= ... Then:

  route A  n = p·q with q prime.  Then q is in G(p) and w(p) ≡ 1 (mod q).
           It is found when the search lists G(p): m = q, and q divides w(p) - 1.
           (m = p^2 and m = p^3 also divide w(p) - 1; those n are prime powers and are skipped.)
  route B  n has three or more prime factors, s the smallest and p the next.
           Then m = n/p is in G(p), s divides m, s <= p and s·p·p <= n.
           It is found when the search lists G(p): m has a prime factor s <= min(p, N/p^2).

In both routes m > 2p, so only primes p with p·(2p+1) <= N are needed. Each test applied on
the way is a necessary condition, so nothing is lost; the final verdict on each survivor is
wolstenholme.is_solution, which is exact.

A tally runs alongside. If the product of binomials behaves like a random residue, the number
of members of G(p) in a range is the number of m with allowed digits, divided by p - 1, and a
member m divides w(p) - 1 with chance 1/m. The run prints both predictions next to the counts.
It also prints the model's expected number of two-prime solutions: the sum of 1/m over the
members, each weighted by the chance that an odd m prime to p is prime, 2p / ((p-1) ln m).

Usage:  python3 solution_search.py LIMIT [WORKERS]
"""
import sys
import time
from bisect import bisect_right
from math import log
from multiprocessing import Pool

import wolstenholme as W


def count_allowed(x, p):
    """How many m in 0..x have every base-p digit at most (p-1)/2."""
    if x < 0:
        return 0
    h = (p - 1) // 2
    digits = []
    while x:
        x, d = divmod(x, p)
        digits.append(d)
    total = 0
    for i in range(len(digits) - 1, -1, -1):    # most significant digit first
        d = digits[i]
        total += min(d, h + 1) * (h + 1) ** i    # a smaller allowed digit here, anything after
        if d > h:
            return total
    return total + 1                            # x itself


def member_blocks(p, top, table=None, block=8192):
    """Yield lists that together hold every m in 1..top with w(m) ≡ 1 (mod p), each once.

    A member is a "high part" H (all digits but the last) followed by a last digit d. H fixes
    what binomial(2d, d) must be, and a lookup gives the digits d that have that value.
    """
    h = (p - 1) // 2
    if table is None:
        table = W.central_binomials(p)
    by_value = {}
    for d, c in enumerate(table):
        by_value.setdefault(c, []).append(d)
    out = [d for d in by_value.get(2, ()) if 0 < d <= top]      # high part 0: one digit
    hmax = top // p
    used = h if hmax >= p else min(h, hmax)                     # digits a high part can contain
    inverse = [pow(c, -1, p) for c in table[:used + 1]]
    stack = [(H, inverse[H]) for H in range(min(h, hmax), 0, -1)]
    while stack:
        H, inv = stack.pop()                    # inv = 1 / product of binomials over digits of H
        base = H * p
        digits = by_value.get(2 * inv % p)
        if digits:
            if base + h <= top:
                out.extend([base + d for d in digits])
            else:
                out.extend([base + d for d in digits if base + d <= top])
        if base <= hmax:                        # room for one more digit: H·p + d is a high part
            last = min(h, hmax - base)
            stack.extend([(base + d, inv * inverse[d] % p) for d in range(last, -1, -1)])
        if len(out) >= block:
            yield out
            out = []
    if out:
        yield out


def members(p, top):
    """Sorted list of every m in 1..top with w(m) ≡ 1 (mod p)."""
    return sorted(m for block in member_blocks(p, top) for m in block)


def two_digit_members(p, top, table):
    """Every m with 2p < m <= top and w(m) ≡ 1 (mod p), when top < p^2 (two digits at most).

    The same answer as member_blocks, but it scans the table once instead of indexing it,
    which is what matters for a large p with few high digits.
    """
    h = (p - 1) // 2
    targets = {}
    for H in range(2, min(h, top // p) + 1):
        targets.setdefault(2 * pow(table[H], -1, p) % p, []).append(H)
    if not targets:
        return []
    out = []
    for d in [d for d, c in enumerate(table) if c in targets]:
        for H in targets[table[d]]:
            m = H * p + d
            if m <= top:
                out.append(m)
    return out


def largest_prime_needed(limit):
    """The largest t with t·(2t+1) <= limit: primes above it have no member m > 2p in range."""
    t = int((limit / 2) ** 0.5)
    while t > 0 and t * (2 * t + 1) > limit:
        t -= 1
    while (t + 1) * (2 * t + 3) <= limit:
        t += 1
    return t


def predicted_members(p, limit):
    """Model count of members m of G(p) with 2p < m <= limit/p."""
    return (count_allowed(limit // p, p) - count_allowed(2 * p, p)) / (p - 1)


def make_tasks(limit, pieces=60):
    """Split the primes 3..largest_prime_needed into ranges [lo, hi) of similar estimated cost."""
    top = largest_prime_needed(limit)
    primes = [p for p in W.primes_up_to(top) if p >= 3]
    if not primes:
        return []
    costs = [p + 8 * predicted_members(p, limit) for p in primes]
    share = sum(costs) / pieces
    tasks, lo, acc = [], primes[0], 0.0
    for i, p in enumerate(primes):
        acc += costs[i]
        if acc >= share and i + 1 < len(primes):
            tasks.append((lo, primes[i + 1]))
            lo, acc = primes[i + 1], 0.0
    tasks.append((lo, top + 1))
    return tasks


def _is_power_of(m, p):
    while m % p == 0:
        m //= p
    return m == 1


def _empty_row():
    return {'primes': 0, 'members': 0, 'members_predicted': 0.0, 'route_a_hits': 0,
            'route_a_predicted': 0.0, 'two_prime_predicted': 0.0, 'checks': 0}


def search_primes(task):
    """Examine every prime p with lo <= p < hi. Returns solutions, tallies and timing."""
    limit, lo, hi, radical = task
    started = time.time()
    sieve = W.primes_up_to(hi - 1)
    odd = [p for p in sieve if p >= 3]
    solutions, unresolved, rows = set(), [], {}
    checks = 0

    def verdict(n):
        nonlocal checks
        checks += 1
        try:
            if W.is_solution(n, radical) and len(W.factorize(n)) > 1:
                solutions.add(n)
        except W.Undecided as problem:
            unresolved.append((n, str(problem)))

    wp, at = None, 0                            # w(at), exactly
    for p in odd[bisect_right(odd, lo - 1):]:
        top = limit // p
        if top <= 2 * p:
            break
        if wp is None:
            wp = W.w(p)
        else:
            for k in range(at + 1, p + 1):
                wp = wp * (4 * k - 2) // k
        at = p
        table = W.central_binomials(p)
        row = rows.setdefault(len(str(p)), _empty_row())
        row['primes'] += 1
        row['members_predicted'] += predicted_members(p, limit)
        trial = odd[:bisect_right(odd, min(p, limit // (p * p)))]
        blocks = [two_digit_members(p, top, table)] if top < p * p else member_blocks(p, top, table)
        low = 2 * p
        found = hits = 0
        chance = prime_chance = 0.0
        before = checks
        for block in blocks:
            for m in block:
                if m <= low:
                    continue
                found += 1
                if not m & 1:
                    continue                    # n must be odd
                if m % p:                       # route A: m = q, a prime other than p
                    chance += 1.0 / m
                    prime_chance += 1.0 / (m * log(m))
                    if wp % m == 1:
                        hits += 1
                        verdict(p * m)
                for s in trial:                 # route B: s is the smallest prime factor of m
                    if m % s == 0:
                        if s == p:
                            if not _is_power_of(m, p):      # p·m is a prime power otherwise
                                verdict(p * m)
                        elif W.digits_allow(p * m, s):
                            verdict(p * m)
                        break
        row['members'] += found
        row['route_a_hits'] += hits
        row['route_a_predicted'] += chance
        row['two_prime_predicted'] += prime_chance * 2 * p / (p - 1)   # odd, prime to p
        row['checks'] += checks - before
    return {'lo': lo, 'hi': hi, 'solutions': sorted(solutions), 'unresolved': unresolved,
            'rows': rows, 'seconds': time.time() - started}


def search(limit, workers=3, radical=False, pieces=60, report=None):
    """Every composite n <= limit, not a prime power, with w(n) ≡ 1 (mod n).

    radical=True searches for the weaker property instead (see wolstenholme.is_solution).
    report, if given, is called with each finished piece. Returns a dict of results and tallies.
    """
    started = time.time()
    tasks = [(limit, lo, hi, radical) for lo, hi in make_tasks(limit, pieces)]
    tasks.sort(key=lambda t: t[1] - t[2])       # widest ranges first: they are the slow ones
    solutions, unresolved, rows = set(), [], {}
    cpu = 0.0

    def absorb(piece):
        nonlocal cpu
        solutions.update(piece['solutions'])
        unresolved.extend(piece['unresolved'])
        cpu += piece['seconds']
        for key, row in piece['rows'].items():
            total = rows.setdefault(key, _empty_row())
            for name, value in row.items():
                total[name] += value
        if report:
            report(piece)

    if workers <= 1 or len(tasks) <= 1:
        for task in tasks:
            absorb(search_primes(task))
    else:
        with Pool(workers) as pool:
            for piece in pool.imap_unordered(search_primes, tasks):
                absorb(piece)
    result = {'limit': limit, 'radical': radical, 'solutions': sorted(solutions),
              'unresolved': sorted(unresolved), 'rows': dict(sorted(rows.items())),
              'pieces': len(tasks), 'seconds': time.time() - started, 'cpu_seconds': cpu}
    for name in _empty_row():
        result[name] = sum(row[name] for row in rows.values())
    return result


def print_report(result, out=sys.stdout):
    def line(text=''):
        print(text, file=out)

    limit = result['limit']
    line('Search for composite n <= %d, not prime powers, with binomial(2n-1, n-1) ≡ 1 (mod n)' % limit)
    if result['radical']:
        line('WEAKER PROPERTY: modulo each prime factor of n only (a test of the search, not the real thing)')
    line('primes p examined: %d (3 to %d), in %d pieces' % (result['primes'], largest_prime_needed(limit), result['pieces']))
    line('time: %.1f s elapsed, %.1f s of processor time' % (result['seconds'], result['cpu_seconds']))
    line()
    line('Tally by size of p. "members" are the m in G(p) with 2p < m <= N/p.')
    line('"hits" are the odd members m, prime to p, that divide w(p) - 1; chance 1/m each.')
    line('"two-prime" is the expected number of hits with m prime, i.e. of solutions p·q.')
    line('%-12s %8s %13s %14s %7s | %9s %5s | %9s | %9s' % (
        'digits of p', 'primes', 'members', 'predicted', 'ratio', 'hits pred', 'hits', 'two-prime', 'checks'))
    rows = list(result['rows'].items()) + [('all', result)]
    for key, row in rows:
        ratio = row['members'] / row['members_predicted'] if row['members_predicted'] else float('nan')
        line('%-12s %8d %13d %14.1f %7.4f | %9.3f %5d | %9.3f | %9d' % (
            key, row['primes'], row['members'], row['members_predicted'], ratio,
            row['route_a_predicted'], row['route_a_hits'], row['two_prime_predicted'], row['checks']))
    line()
    line('exact checks made: %d' % result['checks'])
    line('undecided cases: %d' % len(result['unresolved']))
    for n, why in result['unresolved']:
        line('  UNDECIDED %d: %s' % (n, why))
    line('SOLUTIONS: %d' % len(result['solutions']))
    for n in result['solutions']:
        factors = ' · '.join('%d^%d' % (p, a) if a > 1 else '%d' % p for p, a in sorted(W.factorize(n).items()))
        line('  %d = %s' % (n, factors))


def main(argv):
    limit = int(float(argv[1]))
    workers = int(argv[2]) if len(argv) > 2 else 3
    done = [0]

    def report(piece):
        done[0] += 1
        print('  piece %3d: p in [%d, %d) took %.1f s, solutions so far in this piece: %s'
              % (done[0], piece['lo'], piece['hi'], piece['seconds'], piece['solutions']),
              file=sys.stderr, flush=True)

    result = search(limit, workers=workers, report=report)
    print_report(result)


if __name__ == '__main__':
    main(sys.argv)

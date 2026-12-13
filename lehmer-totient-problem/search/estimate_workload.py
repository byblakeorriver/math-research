"""Estimate the size of the K-prime search: exact walk to prefix length K-3, then
count / integrate over the (K-2)-th prime without visiting each one."""
import sys, time, math
from bisect import bisect_right
import lehmer as L

K = int(sys.argv[1]); s = 1
EXACT_LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 20000

parents = []          # prefixes of length K-3
by_depth = [0] * (K + 1)

def bound_ok(m, f, klo, q, remaining):
    num, den = m, klo * f
    for t in range(remaining):
        num *= q + 2 * t
        den *= q + 2 * t - 1
    return num > den

def walk(prefix, m, f, remaining):
    if remaining == 3:
        parents.append((prefix, m, f))
        return
    has3 = bool(prefix) and prefix[0] == 3
    klo = L.k_lower(m, f, s, has3)
    for q in L.primes_after(prefix[-1] if prefix else 2):
        if not bound_ok(m, f, klo, q, remaining):
            break
        if any((q - 1) % p == 0 for p in prefix):
            continue
        by_depth[len(prefix) + 1] += 1
        walk(prefix + (q,), m * q, f * (q - 1), remaining - 1)

t0 = time.perf_counter()
walk((), 1, 1, K)
print(f"K={K}: exact prefix counts by length up to {K-3}: {by_depth[1:K-2]}  ({time.perf_counter()-t0:.1f}s)", flush=True)

def li_count(a, b):
    """approximate number of primes in (a, b] for b beyond the sieve"""
    if b <= a: return 0.0
    # integrate dx/ln x with a geometric grid
    n = 64; total = 0.0; la, lb = math.log(a), math.log(b)
    for i in range(n):
        x0 = math.exp(la + (lb - la) * i / n); x1 = math.exp(la + (lb - la) * (i + 1) / n)
        xm = math.sqrt(x0 * x1)
        total += (x1 - x0) / math.log(xm)
    return total

def child_width(m, f, q):
    """float estimate of the p-range width of the pair solve below prefix+q, k chosen as the solver does"""
    m2 = m * q; f2 = f * (q - 1)
    k = m2 // f2 + 1
    b = k * f2; a = b - m2
    c = b * m2 - a
    root = math.isqrt(c - 1)
    p_lo = max(q + 2, b // a + 1); p_hi = (b + root) // a
    return max(0, p_hi - p_lo + 1)

children = 0.0; work = 0.0; exact_parents = 0; est_parents = 0
biggest = []
for prefix, m, f in parents:
    has3 = prefix[0] == 3
    klo = L.k_lower(m, f, s, has3)
    last = prefix[-1]
    # largest q satisfying the bound (monotone)
    if not bound_ok(m, f, klo, last + 2, 3):
        continue
    lo, hi = last + 2, 2 * (last + 2)
    while bound_ok(m, f, klo, hi, 3):
        lo, hi = hi, hi * 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if bound_ok(m, f, klo, mid, 3): lo = mid
        else: hi = mid
    qmax = lo
    dens = math.prod(1 - 1 / (p - 1) for p in prefix)   # share of primes q with q != 1 mod p for all p in prefix
    if qmax <= L.SIEVE_LIMIT:
        i0 = bisect_right(L.PRIMES, last); i1 = bisect_right(L.PRIMES, qmax)
        nprimes = i1 - i0
    else:
        i0 = bisect_right(L.PRIMES, last); i1 = len(L.PRIMES)
        nprimes = (i1 - i0) + li_count(max(last, L.SIEVE_LIMIT), qmax)
    if qmax <= L.SIEVE_LIMIT and nprimes <= EXACT_LIMIT:
        exact_parents += 1
        cnt = 0; w = 0
        for q in L.PRIMES[i0:i1]:
            if any((q - 1) % p == 0 for p in prefix): continue
            cnt += 1; w += child_width(m, f, q)
        children += cnt; work += w
        biggest.append((w, cnt, qmax, prefix))
    else:
        est_parents += 1
        # exact for the first EXACT_LIMIT primes above `last` (this includes the near-miss zone when
        # q* = 2f/(2f-m) is close to `last`), geometric-grid integral for the rest
        cnt = 0.0; w = 0.0
        qstar = (klo * f) // (klo * f - m)        # child ratio drops below klo once q > qstar
        start = max(last, qstar - 1)
        # count the (cheap) children below qstar: they need k = klo+1 and have empty ranges
        if qstar > last:
            if qstar <= L.SIEVE_LIMIT:
                cnt += (bisect_right(L.PRIMES, qstar) - bisect_right(L.PRIMES, last)) * dens
            else:
                cnt += li_count(last, qstar) * dens
        taken = 0; qq = start
        for q in L.primes_after(start):
            if q > qmax or taken >= EXACT_LIMIT: break
            qq = q
            taken += 1
            if any((q - 1) % p == 0 for p in prefix): continue
            cnt += 1; w += child_width(m, f, q)
        if qq < qmax:
            n = 400; la, lb = math.log(qq), math.log(qmax)
            for i in range(n):
                x0 = math.exp(la + (lb - la) * i / n); x1 = math.exp(la + (lb - la) * (i + 1) / n)
                xm = int(math.sqrt(x0 * x1)) | 1
                npr = (x1 - x0) / math.log(xm) * dens
                cnt += npr; w += npr * child_width(m, f, xm)
        children += cnt; work += w
        biggest.append((w, cnt, qmax, prefix))

biggest.sort(reverse=True)
print(f"  prefixes of length {K-3}: {len(parents):,}  (children enumerated exactly for {exact_parents:,}, estimated for {est_parents:,})")
print(f"  estimated prefixes of length {K-2} (pair solves): {children:,.0f}")
print(f"  estimated total p-range width (values of p before the wheel): {work:,.0f}")
print(f"  share of the work in the 10 heaviest length-{K-3} prefixes: {sum(b[0] for b in biggest[:10]) / max(work, 1):.1%}")
for w, cnt, qmax, prefix in biggest[:5]:
    print(f"    work={w:,.0f} children={cnt:,.0f} qmax={qmax:,} prefix={prefix}")
print(f"  total time {time.perf_counter()-t0:.1f}s")

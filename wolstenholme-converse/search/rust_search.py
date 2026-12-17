"""Run the fast Rust search and give its output the exact final verdict.

The Rust program in ../search-rs does the heavy part: for a bound N it lists every odd n <= N
with at least two prime factors and binomial(2n-1, n-1) ≡ 1 modulo each prime factor of n.
Every solution of binomial(2n-1, n-1) ≡ 1 (mod n) that is not a prime power is on that list.
The list is short, and this module then decides each entry exactly with wolstenholme.py, so
the yes-or-no on any number still comes from the one piece of code that is checked against
exact integers.

Usage:  python3 rust_search.py LIMIT [THREADS]
"""
import json
import os
import subprocess
import sys

import wolstenholme as W

HERE = os.path.dirname(os.path.abspath(__file__))
CRATE = os.path.join(HERE, '..', 'search-rs')
BINARY = os.path.join(CRATE, 'target', 'release', 'wsearch')


def build():
    """Compile the Rust program (a no-op when it is up to date)."""
    subprocess.run(['cargo', 'build', '--release', '--quiet'], cwd=CRATE, check=True)


def run(limit, *options, threads=3):
    """Run the Rust search and return what it prints, as a dict."""
    command = [BINARY, str(limit), '--threads', str(threads), '--json', *options]
    done = subprocess.run(command, check=True, capture_output=True, text=True)
    return json.loads(done.stdout)


def search(limit, threads=3):
    """The Rust search followed by the exact verdicts.

    Adds to the Rust result:
      solutions  the n with binomial(2n-1, n-1) ≡ 1 (mod n): the real thing
      near       the n that pass for every prime factor but fail for a repeated one
      undecided  (n, reason) for any n the exact arithmetic could not decide
    """
    result = run(limit, threads=threads)
    result['solutions'], result['near'], result['undecided'] = [], [], []
    for n in result['radical']:
        try:
            (result['solutions'] if W.is_solution(n) else result['near']).append(n)
        except W.Undecided as problem:
            result['undecided'].append((n, str(problem)))
    return result


def _factors(n):
    return ' · '.join('%d^%d' % (p, a) if a > 1 else '%d' % p for p, a in sorted(W.factorize(n).items()))


def print_report(result, out=sys.stdout):
    def line(text=''):
        print(text, file=out)

    line('Search for composite n <= %d, not prime powers, with binomial(2n-1, n-1) ≡ 1 (mod n)' % result['limit'])
    line('Rust program, %d threads, %.1f s; vector instructions %s' % (
        result['threads'], result['seconds'], 'used' if result['simd'] else 'not used'))
    line('primes p examined: %d (3 to %d)' % (sum(r['primes'] for r in result['rows']), result['top_prime']))
    line()
    line('Tally by size of p. "members" are the m in G(p) with 2p < m <= N/p.')
    line('"A tests" are the members that could be a prime q dividing w(p) - 1; "A hits" are those that are.')
    line('"candidates" are the n = p·m sent to the full test for a third prime factor.')
    line('%-12s %9s %15s %17s %8s %12s %7s %12s' % (
        'digits of p', 'primes', 'members', 'predicted', 'ratio', 'A tests', 'A hits', 'candidates'))
    keys = ('primes', 'members', 'predicted', 'route_a_tests', 'route_a_hits', 'candidates')
    total = {key: sum(row[key] for row in result['rows']) for key in keys}
    for name, row in [(str(row['digits']), row) for row in result['rows']] + [('all', total)]:
        ratio = row['members'] / row['predicted'] if row['predicted'] else float('nan')
        line('%-12s %9d %15d %17.1f %8.4f %12d %7d %12d' % (
            name, row['primes'], row['members'], row['predicted'], ratio,
            row['route_a_tests'], row['route_a_hits'], row['candidates']))
    line('sum of all members modulo 2^64: %d' % (sum(row['member_sum'] for row in result['rows']) % 2 ** 64))
    line()
    line('numbers passing for every prime factor: %d' % len(result['radical']))
    line('  of which fail for a repeated prime factor: %d' % len(result['near']))
    for n in result['near']:
        line('    %d = %s' % (n, _factors(n)))
    line('undecided cases: %d' % len(result['undecided']))
    for n, why in result['undecided']:
        line('  UNDECIDED %d: %s' % (n, why))
    line('SOLUTIONS: %d' % len(result['solutions']))
    for n in result['solutions']:
        line('  %d = %s' % (n, _factors(n)))


def main(argv):
    limit = int(float(argv[1]))
    threads = int(argv[2]) if len(argv) > 2 else 3
    build()
    print_report(search(limit, threads))


if __name__ == '__main__':
    main(sys.argv)

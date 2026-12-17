use crate::digits::{central_binomials, one_mod_prime};
use crate::members::*;

/// Every m in (2p, top] with w(m) = 1 (mod p), by testing each m.
fn brute(p: u64, top: u64) -> Vec<u64> {
    let t = central_binomials(p);
    (2 * p + 1..=top).filter(|&m| one_mod_prime(m, p, Some(&t))).collect()
}

fn from_table(p: u64, top: u64) -> Vec<u64> {
    let mut table = PrimeTable::new();
    table.load(p);
    let mut out = Vec::new();
    table.for_each_member(2 * p, top, &mut |m| out.push(m));
    out.sort_unstable();
    out
}

fn from_stream(p: u64, top: u64) -> Vec<u64> {
    let mut out = Vec::new();
    stream_members(p, top, &mut out);
    out.sort_unstable();
    out
}

#[test]
fn table_members_equal_brute_force() {
    for (p, top) in [(3u64, 5000u64), (5, 20000), (7, 20000), (11, 30000), (13, 30000), (29, 40000), (101, 60000), (787, 200000), (1009, 100000)] {
        assert_eq!(from_table(p, top), brute(p, top), "{p} {top}");
    }
}

#[test]
fn table_respects_the_bound_exactly() {
    let full = brute(29, 30000);
    for top in [936u64, 937, 938, 841, 840, 59, 58, 28, 1, 0].into_iter().chain(full[5..25].iter().copied()) {
        let expected: Vec<u64> = full.iter().copied().filter(|&m| m <= top).collect();
        assert_eq!(from_table(29, top), expected, "{top}");
    }
}

#[test]
fn a_table_can_be_reloaded() {
    let mut table = PrimeTable::new();
    for p in [101u64, 7, 787, 3, 29] {
        table.load(p);
        let mut out = Vec::new();
        table.for_each_member(2 * p, 20000, &mut |m| out.push(m));
        out.sort_unstable();
        assert_eq!(out, brute(p, 20000), "{p}");
    }
}

#[test]
fn targets_are_w_of_the_high_digit() {
    for p in [101u64, 787, 10007] {
        let t = central_binomials(p);
        let k = ((p - 1) / 2 - 1).min(120) as usize;
        let w = targets(p, k);
        assert_eq!(w.len(), k);
        for (i, &x) in w.iter().enumerate() {
            // 2 * w(H) = binomial(2H, H)
            assert_eq!(2 * x % p, t[i + 2] as u64, "{p} {i}");
        }
    }
}

#[test]
fn stream_members_equal_brute_force() {
    // two-digit members only, so top stays below p^2; the number of high digits runs from 2 up
    for p in [101u64, 103, 787, 1009, 2003] {
        let h = (p - 1) / 2;
        for d in [2u64, 3, 4, 5, 8, 9, 10, 17, 33, 34, 35, 40, h - 1, h, h + 5] {
            if d >= p {
                continue;
            }
            for top in [d * p - 1, d * p, d * p + h / 3, d * p + h, (d + 1) * p - 1] {
                assert_eq!(from_stream(p, top), brute(p, top), "{p} {top}");
            }
        }
    }
}

#[test]
fn stream_respects_the_bound_exactly() {
    let p = 787u64;
    let full = brute(p, 40 * p);
    assert!(full.len() > 10);
    for &m in &full {
        for top in [m - 1, m, m + 1] {
            let expected: Vec<u64> = full.iter().copied().filter(|&x| x <= top).collect();
            assert_eq!(from_stream(p, top), expected, "{top}");
        }
    }
    assert!(from_stream(p, 2 * p).is_empty() && from_stream(p, 100).is_empty());
}

#[test]
fn stream_and_table_agree_on_larger_primes() {
    for (p, top) in [(69239u64, 16024189487u64 / 69239), (100003, 100003 * 9 + 777), (500009, 1_000_000_000_000 / 500009), (700001, 1_000_000_000_000 / 700001)] {
        let a = from_stream(p, top);
        assert_eq!(a, from_table(p, top), "{p}");
        if p == 69239 {
            assert!(a.contains(&231433));
        }
    }
}

fn batch_of_eight(primes: &[u64; 8], limit: u64) -> Vec<Vec<u64>> {
    let mut found = Vec::new();
    stream_batch(primes, limit, &mut found);
    let mut per_prime = vec![Vec::new(); 8];
    for (lane, m) in found {
        per_prime[lane as usize].push(m);
    }
    for list in per_prime.iter_mut() {
        list.sort_unstable();
    }
    per_prime
}

fn eight_primes_from(start: u64) -> [u64; 8] {
    let mut out = [0u64; 8];
    let mut n = start | 1;
    let mut i = 0;
    while i < 8 {
        if crate::arith::is_prime(n) {
            out[i] = n;
            i += 1;
        }
        n += 2;
    }
    out
}

#[test]
fn batch_of_eight_equals_the_table_method() {
    if !simd_available() {
        return;
    }
    // (first prime, limit): one to forty high digits, and limits where the count changes inside the batch
    let cases = [
        (700_001u64, 1_000_000_000_000u64),
        (500_009, 1_000_000_000_000),
        (300_007, 1_000_000_000_000),
        (200_003, 1_000_000_000_000),
        (160_001, 1_000_000_000_000),
        (100_003, 1_000_000_000_000),
        (70_001, 1_000_000_000_000),
        (577_345, 1_000_000_000_000),
        (408_240, 1_000_000_000_000),
        (5_000_011, 100_000_000_000_000),
        (1009, 40_000_000),
        (2003, 30_000_000),
        (10_007, 10_007 * 10_007 * 3),
        // many high digits, where the loop works out binomial(2d, d) itself in blocks of 256
        (5119, 5119 * 5119 * 30),        // the smallest of the eight has exactly ten blocks
        (5119, 5119 * 5119 * 5),
        (5119, 5119 * 5119 * 6),
        (10_007, 10_007 * 10_007 * 150),
        (58_601, 100_000_000_000_000),   // 29,000 high digits, nearly every allowed one
        (100_003, 100_000_000_000_000),  // 10,000 high digits
        (1_000_003, 100_000_000_000_000),
        (523, 523 * 523 * 9),            // fewer steps than one block
    ];
    for (start, limit) in cases {
        let primes = eight_primes_from(start);
        let got = batch_of_eight(&primes, limit);
        for lane in 0..8 {
            let p = primes[lane];
            assert_eq!(got[lane], from_table(p, limit / p), "prime {p} limit {limit}");
        }
    }
}

#[test]
fn batch_finds_the_partner_of_69239() {
    if !simd_available() {
        return;
    }
    let mut primes = eight_primes_from(69_200);
    assert!(primes.contains(&69239));
    primes.reverse(); // the order inside a batch must not matter
    let got = batch_of_eight(&primes, 16_024_189_487);
    let lane = primes.iter().position(|&p| p == 69239).unwrap();
    assert!(got[lane].contains(&231433));
}

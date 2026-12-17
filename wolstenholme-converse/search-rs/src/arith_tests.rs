use crate::arith::*;
use crate::testutil::*;

#[test]
fn inv64_is_an_inverse() {
    for n in [1u64, 3, 5, 937, 69239, (1 << 32) + 15, u64::MAX, 0x1234_5678_9abc_def1] {
        assert_eq!(n.wrapping_mul(inv64(n)), 1, "{n}");
    }
}

#[test]
fn small_prime_table_is_the_primes_below_1000() {
    let expected: Vec<u32> = plain_primes(999).iter().map(|&p| p as u32).collect();
    assert_eq!(SMALL_PRIMES.to_vec(), expected);
    assert_eq!(SMALL_DIVIDERS.len(), 167);
    assert_eq!(SMALL_DIVIDERS[0].p, 3);
    assert_eq!(SMALL_DIVIDERS[166].p, 997);
}

#[test]
fn dividers_agree_with_remainders() {
    let mut rng = Rng(7);
    for d in SMALL_DIVIDERS.iter() {
        for i in 0..200u64 {
            let m = if i < 100 { i * d.p + (i % 3) } else { rng.next() >> (i % 40) };
            assert_eq!(d.divides(m), m % d.p == 0, "{} {}", m, d.p);
        }
        assert!(d.divides(0) && d.divides(d.p) && d.divides(d.p * d.p));
        assert!(d.divides(u64::MAX / d.p * d.p));
    }
    let big = Divider::new(1_000_003);
    assert!(big.divides(1_000_003 * 999_983) && !big.divides(1_000_003 * 999_983 + 2));
}

#[test]
fn exact_table_of_w_matches_pascal() {
    assert_eq!(W_EXACT[1], 1);
    for h in 1..=34usize {
        assert_eq!(W_EXACT[h] as u128, exact_w(h), "{h}");
    }
}

#[test]
fn montgomery_multiplication_equals_plain() {
    let mut rng = Rng(1);
    for &n in &[3u64, 5, 937, 231433, 4294967291, 1_000_000_000_039, (1 << 61) - 1, 18446744073709551557] {
        let m = Mont::new(n);
        assert_eq!(m.from(m.one), 1 % n);
        for _ in 0..300 {
            let (a, b) = (rng.below(n), rng.below(n));
            assert_eq!(m.from(m.mul(m.to(a), m.to(b))), mulmod(a, b, n), "{a} {b} {n}");
            assert_eq!(m.from(m.to(a)), a);
        }
        // a Montgomery value times a plain multiplier of any size
        for _ in 0..100 {
            let (a, k) = (rng.below(n), rng.next());
            assert_eq!(m.mul(m.to(a), k), mulmod(a, k % n, n), "{a} {k} {n}");
        }
    }
}

#[test]
fn powmod_and_modinv() {
    assert_eq!(powmod(2, 10, 1_000_000), 1024);
    assert_eq!(powmod(3, 0, 7), 1);
    assert_eq!(powmod(5, 936, 937), 1);
    let mut rng = Rng(3);
    for &n in &[7u64, 937, 231433, 1_000_000_007, (1 << 61) - 1] {
        for _ in 0..200 {
            let a = 1 + rng.below(n - 1);
            assert_eq!(mulmod(a, modinv(a, n), n), 1, "{a} {n}");
            assert_eq!(powmod(a, n - 1, n), 1);
        }
    }
    assert_eq!(modinv(3, 10), 7);
}

#[test]
fn is_prime_agrees_with_a_sieve() {
    let primes = plain_primes(30000);
    let mut k = 0;
    for n in 0..=30000u64 {
        let expected = k < primes.len() && primes[k] == n;
        if expected {
            k += 1;
        }
        assert_eq!(is_prime(n), expected, "{n}");
    }
}

#[test]
fn is_prime_rejects_strong_pseudoprimes_and_accepts_large_primes() {
    // the smallest composites that pass Miller-Rabin for the first 1, 4, 7, 11 prime bases
    for n in [2047u64, 3215031751, 341550071728321, 3825123056546413051, 561, 1105, 16843 * 16843, 29 * 937] {
        assert!(!is_prime(n), "{n}");
    }
    for n in [231433u64, 2124679, 1_000_000_000_039, (1 << 61) - 1, 18446744073709551557] {
        assert!(is_prime(n), "{n}");
    }
}

#[test]
fn base_two_test_passes_every_prime() {
    for &p in plain_primes(20000).iter().skip(1) {
        assert!(is_prp2(p), "{p}");
    }
    assert!(is_prp2(2047)); // the first composite that fools it
    assert!(!is_prp2(2049) && !is_prp2(9) && !is_prp2(15) && !is_prp2(29 * 937));
}

#[test]
fn factor_multiplies_back() {
    let mut rng = Rng(11);
    let mut cases: Vec<u64> = (2..3000).collect();
    for _ in 0..300 {
        cases.push(rng.next() >> 10);
        cases.push(rng.next() >> 24);
    }
    for n in cases {
        if n < 2 {
            continue;
        }
        let f = factor(n);
        let mut prod = 1u64;
        let mut last = 0;
        for &(p, e) in &f {
            assert!(is_prime(p) && p > last, "{n} {p}");
            last = p;
            prod *= p.pow(e);
        }
        assert_eq!(prod, n);
    }
}

#[test]
fn factor_known_cases() {
    assert_eq!(factor(1), vec![]);
    assert_eq!(factor(360), vec![(2, 3), (3, 2), (5, 1)]);
    assert_eq!(factor(16024189487), vec![(69239, 1), (231433, 1)]);
    assert_eq!(factor(1000003 * 1000033), vec![(1000003, 1), (1000033, 1)]);
    assert_eq!(factor(1000003 * 1000003), vec![(1000003, 2)]);
    assert_eq!(factor(1009 * 1013 * 1019), vec![(1009, 1), (1013, 1), (1019, 1)]);
    assert_eq!(factor(8559293287), vec![(37, 4), (4567, 1)]);
    assert_eq!(factor(4294967291 * 4294967279), vec![(4294967279, 1), (4294967291, 1)]);
}

#[test]
fn odd_prime_sieve() {
    assert_eq!(odd_primes_up_to(30), vec![3, 5, 7, 11, 13, 17, 19, 23, 29]);
    assert_eq!(odd_primes_up_to(2), Vec::<u32>::new());
    assert_eq!(odd_primes_up_to(3), vec![3]);
    assert_eq!(odd_primes_up_to(1_000_000).len(), 78497);
    let expected: Vec<u32> = plain_primes(5000).iter().skip(1).map(|&p| p as u32).collect();
    assert_eq!(odd_primes_up_to(5000), expected);
}

#[test]
fn divider_divides_with_remainder() {
    let mut rng = Rng(21);
    for p in [3u64, 5, 7, 937, 69239, 1_000_003, 4294967291] {
        let d = Divider::new(p);
        for i in 0..2000u64 {
            let x = match i % 4 {
                0 => rng.next(),
                1 => rng.next() >> 20,
                2 => i * p + (i % p),
                _ => u64::MAX - i,
            };
            assert_eq!(d.divrem(x), (x / p, x % p), "{x} {p}");
        }
    }
}

#[test]
fn montgomery_form_of_a_small_number() {
    for &n in &[3u64, 937, 231433, 1_000_000_000_039, (1 << 61) - 1, 18446744073709551557] {
        let m = Mont::new(n);
        for a in 0..200u64 {
            assert_eq!(m.small(a), m.to(a), "{a} {n}");
            assert_eq!(m.from(m.small(a)), a % n);
        }
    }
}

#[test]
fn rising_products_equal_plain_products() {
    // bases of every size, so that groups of one, two and three factors are all used
    for &(base, count, q) in &[(5u64, 5u64, 1_000_003u64), (29, 28, 937), (1000, 999, 2_000_003), (70_000, 500, 1_000_000_007), (3_000_000, 1000, 1_000_000_007), (5_000_000_000, 300, (1 << 61) - 1), (0, 20, 1_000_003)] {
        let m = Mont::new(q);
        let (a, b) = rising_products(&m, base, count);
        let (mut x, mut y) = (1u64, 1u64);
        for i in 1..=count {
            x = mulmod(x, (base + i) % q, q);
            y = mulmod(y, i % q, q);
        }
        // a / b = x / y, whatever common factor a and b carry
        assert_eq!(mulmod(m.from(a), y, q), mulmod(m.from(b), x, q), "{base} {count} {q}");
        assert!(a != 0 && b != 0);
    }
}

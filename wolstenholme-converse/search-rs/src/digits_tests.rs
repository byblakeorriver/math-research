use crate::digits::*;
use crate::testutil::*;

const KNOWN: [(u64, u64); 3] = [(29, 937), (787, 2543), (69239, 231433)];
// Odd composite n, not prime powers, with w(n) = 1 modulo each prime factor.
// The list is what the Python search and a brute force in Python both give.
const RADICAL_BELOW_2100000: [u64; 7] = [333, 27173, 30899, 61479, 115625, 708831, 2001341];

#[test]
fn table_matches_exact_binomials() {
    for &p in plain_primes(61).iter().skip(1) {
        let t = central_binomials(p);
        assert_eq!(t.len() as u64, (p - 1) / 2 + 1);
        for (d, &c) in t.iter().enumerate() {
            assert_eq!(c as u128, exact_central(d) % p as u128, "{d} {p}");
        }
    }
}

#[test]
fn table_matches_single_values() {
    for p in [101u64, 787, 10007, 69239] {
        let t = central_binomials(p);
        for d in [0, 1, 2, 17, (p - 1) / 4, (p - 1) / 2] {
            assert_eq!(t[d as usize] as u64, central_binomial_mod(d, p), "{d} {p}");
        }
    }
}

#[test]
fn single_values_match_exact_binomials() {
    for p in [3u64, 7, 61, 101, 1_000_000_007] {
        for d in 0..p.min(60) {
            assert_eq!(central_binomial_mod(d, p) as u128, exact_central(d as usize) % p as u128, "{d} {p}");
        }
    }
    assert_eq!(central_binomial_mod(51, 101), 0);
    assert_eq!(central_binomial_mod(100, 101), 0);
}

#[test]
fn digit_rule_equals_exact_computation() {
    let ws: Vec<u128> = (1..=64).map(exact_w).collect();
    for &p in plain_primes(61).iter().skip(1) {
        let t = central_binomials(p);
        for n in 1..=64u64 {
            let expected = ws[n as usize - 1] % p as u128 == 1;
            assert_eq!(one_mod_prime(n, p, Some(&t)), expected, "{n} {p}");
            assert_eq!(one_mod_prime(n, p, None), expected, "{n} {p}");
        }
    }
}

#[test]
fn known_solutions_pass_for_both_primes() {
    for (p, q) in KNOWN {
        assert!(one_mod_prime(p * q, p, None) && one_mod_prime(p * q, q, None), "{p} {q}");
        assert!(one_mod_prime(q, p, None), "{p} {q}");
    }
    assert!(!(one_mod_prime(29 * 941, 29, None) && one_mod_prime(29 * 941, 941, None)));
    assert!(!(one_mod_prime(31 * 937, 31, None) && one_mod_prime(31 * 937, 937, None)));
}

#[test]
fn digits_allow_is_the_carry_rule() {
    // 937 = 1*29^2 + 3*29 + 9, all digits at most 14
    assert!(digits_allow(937, 29));
    assert!(!digits_allow(15, 29) && digits_allow(14, 29) && digits_allow(0, 29));
    assert!(!digits_allow(29 * 15 + 3, 29) && digits_allow(29 * 14 + 14, 29));
    for n in 0..2000u64 {
        for p in [3u64, 5, 7, 11] {
            let mut x = n;
            let mut ok = true;
            while x > 0 {
                ok &= x % p <= (p - 1) / 2;
                x /= p;
            }
            assert_eq!(digits_allow(n, p), ok);
        }
    }
}

#[test]
fn count_allowed_equals_brute_force() {
    for p in [3u64, 5, 7, 11, 29, 101] {
        let mut count = 0u64;
        for x in 0..3000u64 {
            count += digits_allow(x, p) as u64;
            assert_eq!(count_allowed(x, p), count, "{x} {p}");
        }
    }
    assert_eq!(count_allowed(1_000_000_000_000, 3), {
        // numbers below 3^25 with digits 0 or 1 and at most 10^12: 10^12 = 3^25 * 1.18, so all 2^26 with 26 digits up to it
        let mut c = 0u64;
        let mut x = 0u64;
        // count by enumeration of binary patterns
        for bits in 0u64..(1 << 26) {
            let mut v = 0u64;
            let mut pw = 1u64;
            let mut b = bits;
            while b > 0 {
                if b & 1 == 1 {
                    v += pw;
                }
                pw *= 3;
                b >>= 1;
            }
            if v <= 1_000_000_000_000 {
                c += 1;
            }
            x = x.max(v);
        }
        assert!(x > 1_000_000_000_000);
        c
    });
}

#[test]
fn predicted_members_is_the_stated_ratio() {
    let (p, limit) = (29u64, 1_000_000u64);
    let expected = (count_allowed(limit / p, p) - count_allowed(2 * p, p)) as f64 / 28.0;
    assert!((predicted_members(p, limit) - expected).abs() < 1e-9);
}

#[test]
fn radical_solutions_below_2100000() {
    let small = SmallTables::new();
    let found: Vec<u64> = (9..=2_100_000u64).step_by(2).filter(|&n| is_radical_solution(n, &small, 0)).collect();
    assert_eq!(found, RADICAL_BELOW_2100000);
}

#[test]
fn radical_test_rejects_primes_and_prime_powers() {
    let small = SmallTables::new();
    for n in [3u64, 9, 27, 25, 125, 937, 29, 16843 * 16843, 2124679, 1_000_003u64 * 1_000_003] {
        assert!(!is_radical_solution(n, &small, 0), "{n}");
    }
    for (p, q) in KNOWN {
        assert!(is_radical_solution(p * q, &small, 0));
    }
    assert!(!is_radical_solution(29 * 941, &small, 0));
    assert!(!is_radical_solution(16024189487 + 2, &small, 0));
}

#[test]
fn is_two_test_agrees_with_the_value() {
    for p in [7u64, 61, 101, 787, 10007, 1_000_000_007] {
        for d in 0..p.min(400) {
            assert_eq!(central_binomial_is_two(d, p), central_binomial_mod(d, p) == 2 % p, "{d} {p}");
        }
    }
    // binomial(18, 9) = 48620 = 2 modulo 37 and modulo 73
    assert!(central_binomial_is_two(9, 37) && central_binomial_is_two(9, 73) && !central_binomial_is_two(9, 41));
}

#[test]
fn fast_digit_test_agrees_with_the_plain_one() {
    use crate::arith::Divider;
    let mut rng = Rng(9);
    for p in [3u64, 5, 7, 29, 101, 997, 69239] {
        let dv = Divider::new(p);
        for i in 0..3000u64 {
            let n = if i < 1500 { i } else { rng.next() >> (i % 45) };
            assert_eq!(digits_allow_fast(n, &dv), digits_allow(n, p), "{n} {p}");
        }
    }
}

#[test]
fn a_known_prime_factor_changes_no_verdict() {
    // the search passes the prime whose test it has already done; the verdict must not move
    let small = SmallTables::new();
    for n in RADICAL_BELOW_2100000 {
        for (p, _) in crate::arith::factor(n) {
            assert!(is_radical_solution(n, &small, p), "{n} {p}");
        }
    }
    let mut checked = 0;
    for n in (9..400_000u64).step_by(2) {
        let plain = is_radical_solution(n, &small, 0);
        for (p, _) in crate::arith::factor(n) {
            if one_mod_prime(n, p, None) {
                assert_eq!(is_radical_solution(n, &small, p), plain, "{n} {p}");
                checked += 1;
            }
        }
    }
    assert!(checked > 1000);
}

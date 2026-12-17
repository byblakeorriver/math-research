use crate::bigint::*;
use crate::testutil::*;

fn limbs_of(x: u128) -> Vec<u64> {
    if x >> 64 == 0 {
        vec![x as u64]
    } else {
        vec![x as u64, (x >> 64) as u64]
    }
}

/// The remainder of a many-limb number, the slow obvious way.
fn rem_plain(limbs: &[u64], m: u64) -> u64 {
    let mut r: u128 = 0;
    for &l in limbs.iter().rev() {
        r = ((r << 64) | l as u128) % m as u128;
    }
    r as u64
}

#[test]
fn chain_matches_exact_values() {
    let mut c = WChain::new();
    assert_eq!((c.k(), c.limbs()), (1, &[1u64][..]));
    for k in 1..=64u64 {
        c.advance_to(k);
        assert_eq!(c.k(), k);
        assert_eq!(c.limbs(), &limbs_of(exact_w(k as usize))[..], "{k}");
    }
}

#[test]
fn chain_can_jump_and_never_goes_back() {
    let mut a = WChain::new();
    a.advance_to(500);
    let mut b = WChain::new();
    for k in 2..=500 {
        b.advance_to(k);
    }
    assert_eq!(a.limbs(), b.limbs());
    a.advance_to(100);
    assert_eq!(a.k(), 500);
    assert!(a.limbs().len() >= 15 && *a.limbs().last().unwrap() != 0);
}

#[test]
fn one_mod_equals_plain_remainder() {
    let mut rng = Rng(5);
    let mut c = WChain::new();
    for k in [2u64, 3, 5, 29, 64, 65, 400, 787, 3000] {
        c.advance_to(k);
        let mut ms: Vec<u64> = (3..1200).step_by(2).collect();
        for i in 0..300 {
            ms.push((rng.next() >> (2 + i % 50)) | 1);
        }
        for m in ms {
            if m < 3 {
                continue;
            }
            assert_eq!(c.is_one_mod(m), rem_plain(c.limbs(), m) == 1, "{k} {m}");
        }
    }
}

#[test]
fn known_pairs() {
    let mut c = WChain::new();
    c.advance_to(29);
    assert!(c.is_one_mod(937) && !c.is_one_mod(941) && !c.is_one_mod(929));
    c.advance_to(787);
    assert!(c.is_one_mod(2543) && !c.is_one_mod(2539));
    c.advance_to(69239);
    assert!(c.is_one_mod(231433) && !c.is_one_mod(231431));
}

#[test]
fn wolstenholme_for_the_chain() {
    // w(p) = 1 modulo p^3 for a prime p >= 5, and not modulo p^4 unless p is a Wolstenholme prime
    let mut c = WChain::new();
    for p in [5u64, 7, 101, 1009] {
        c.advance_to(p);
        assert!(c.is_one_mod(p) && c.is_one_mod(p * p) && c.is_one_mod(p * p * p), "{p}");
        assert!(!c.is_one_mod(p * p * p * p), "{p}");
    }
    c.advance_to(16843);
    assert!(c.is_one_mod(16843u64.pow(4)));
}

#[test]
fn direct_method_agrees_with_the_chain() {
    let primes = plain_primes(3000);
    let mut c = WChain::new();
    let mut hits = 0;
    for &p in primes.iter().filter(|&&p| (5..300).contains(&p)) {
        c.advance_to(p);
        for &q in primes.iter().filter(|&&q| q > 2 * p) {
            let d = w_is_one_mod_direct(p, q);
            assert_eq!(d, c.is_one_mod(q), "{p} {q}");
            hits += d as u32;
        }
    }
    assert!(hits >= 1); // 29 and 937 at least
    for (p, q) in [(29u64, 937u64), (787, 2543), (69239, 231433)] {
        assert!(w_is_one_mod_direct(p, q));
        assert!(!w_is_one_mod_direct(p, q + 6) || !crate::arith::is_prime(q + 6));
    }
}

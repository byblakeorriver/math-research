//! The digit rule and the tests built on it.
//!
//! For an odd prime p, w(n) = binomial(2n-1, n-1) is 1 modulo p exactly when every base-p
//! digit d of n is at most (p-1)/2 and the product of binomial(2d, d) over the digits is
//! 2 modulo p (Lucas and Kummer).

use crate::arith::{is_prime, modinv, mulmod, rising_products, split_rough, Divider, Mont, SMALL_DIVIDERS};

/// [binomial(2d, d) mod p for d = 0..=(p-1)/2], for an odd prime p below 2^32.
pub fn central_binomials(p: u64) -> Vec<u32> {
    debug_assert!(p & 1 == 1 && p < 1 << 32);
    let h = ((p - 1) / 2) as usize;
    let mut inverse = vec![0u32; h + 2];
    inverse[1] = 1;
    let mut table = vec![1u32; h + 1];
    let mut c = 1u64;
    for d in 1..=h as u64 {
        let i = if d > 1 {
            let v = (p - p / d) * inverse[(p % d) as usize] as u64 % p;
            inverse[d as usize] = v as u32;
            v
        } else {
            1
        };
        let k = if 4 * d - 2 >= p { 4 * d - 2 - p } else { 4 * d - 2 };
        c = c * k % p * i % p; // C(2d,d) = C(2d-2,d-1) * (4d-2) / d
        table[d as usize] = c as u32;
    }
    table
}

/// binomial(2d, d) mod p for one digit 0 <= d < p, p an odd prime of any size.
pub fn central_binomial_mod(d: u64, p: u64) -> u64 {
    if 2 * d >= p {
        return 0; // p divides (2d)! but not d!
    }
    if d == 0 {
        return 1 % p;
    }
    // (d+1)...(2d) and d!, on a common scale, so their quotient is the plain one
    let (num, den) = rising_products(&Mont::new(p), d, d);
    mulmod(num, modinv(den, p), p)
}

/// True when binomial(2d, d) = 2 modulo the odd prime p. Same as comparing
/// central_binomial_mod with 2, but without the modular inverse.
pub fn central_binomial_is_two(d: u64, p: u64) -> bool {
    if 2 * d >= p || d == 0 {
        return false; // the value is 0 or 1
    }
    let m = Mont::new(p);
    let (num, den) = rising_products(&m, d, d);
    num == m.add(den, den)
}

/// True when every base-p digit of n is at most (p-1)/2.
#[inline]
pub fn digits_allow(mut n: u64, p: u64) -> bool {
    let h = (p - 1) / 2;
    while n > 0 {
        if n % p > h {
            return false;
        }
        n /= p;
    }
    true
}

/// digits_allow for a prime that has a Divider: no division instruction.
#[inline]
pub fn digits_allow_fast(mut n: u64, dv: &Divider) -> bool {
    let h = (dv.p - 1) / 2;
    while n > 0 {
        let (q, r) = dv.divrem(n);
        if r > h {
            return false;
        }
        n = q;
    }
    true
}

/// True when w(n) = 1 modulo the odd prime p. table, if given, is central_binomials(p)
/// (then p is below 2^32); without it each digit is worked out directly.
pub fn one_mod_prime(n: u64, p: u64, table: Option<&[u32]>) -> bool {
    let Some(table) = table else {
        return one_mod_large(n, p);
    };
    let h = (p - 1) / 2;
    let mut product = 1 % p;
    let mut x = n;
    while x > 0 {
        let d = x % p;
        x /= p;
        if d > h {
            return false;
        }
        product = product * table[d as usize] as u64 % p;
    }
    product == 2 % p
}

fn one_mod_large(n: u64, p: u64) -> bool {
    if !digits_allow(n, p) {
        return false;
    }
    let mut digits = [0u64; 64]; // the digits that are not 0; a 0 contributes a factor 1
    let mut count = 0;
    let mut x = n;
    while x > 0 {
        let d = x % p;
        x /= p;
        if d > 0 {
            digits[count] = d;
            count += 1;
        }
    }
    if count == 1 {
        return central_binomial_is_two(digits[0], p);
    }
    let mut product = 1 % p;
    for &d in &digits[..count] {
        product = mulmod(product, central_binomial_mod(d, p), p);
    }
    product == 2 % p
}

/// How many m in 0..=x have every base-p digit at most (p-1)/2.
pub fn count_allowed(x: u64, p: u64) -> u64 {
    let h = (p - 1) / 2;
    let mut digits = Vec::new();
    let mut y = x;
    while y > 0 {
        digits.push(y % p);
        y /= p;
    }
    let mut total = 0u64;
    for i in (0..digits.len()).rev() {
        let d = digits[i];
        total += d.min(h + 1) * (h + 1).pow(i as u32); // a smaller allowed digit here
        if d > h {
            return total;
        }
    }
    total + 1 // x itself
}

/// The chance model's count of m with w(m) = 1 (mod p) and 2p < m <= limit / p.
pub fn predicted_members(p: u64, limit: u64) -> f64 {
    (count_allowed(limit / p, p) - count_allowed(2 * p, p)) as f64 / (p - 1) as f64
}

/// central_binomials for every odd prime below 1000, in the order of SMALL_DIVIDERS.
pub struct SmallTables {
    tables: Vec<Vec<u32>>,
}

impl SmallTables {
    pub fn new() -> SmallTables {
        SmallTables { tables: SMALL_DIVIDERS.iter().map(|d| central_binomials(d.p)).collect() }
    }
    #[inline]
    pub fn table(&self, index: usize) -> &[u32] {
        &self.tables[index]
    }
}

/// True when the odd number n has at least two different prime factors and w(n) = 1 modulo
/// each of them. Exponents are ignored, which is why this is called the radical test.
/// Every solution of w(n) = 1 (mod n) that is not a prime power passes it.
///
/// known is a prime factor of n for which the caller has already established
/// w(n) = 1 (mod known); its tests are skipped. Pass 0 if there is none.
///
/// The cheap tests run first and the function leaves at the first failure, because the
/// search calls it on a great many numbers that fail at once.
pub fn is_radical_solution(n: u64, small: &SmallTables, known: u64) -> bool {
    debug_assert!(n & 1 == 1);
    let mut small_found = [0usize; 16];
    let mut small_count = 0;
    let mut m = n;
    for (i, dv) in SMALL_DIVIDERS.iter().enumerate() {
        if dv.p * dv.p > m {
            break;
        }
        if dv.divides(m) {
            if dv.p != known && !digits_allow_fast(n, dv) {
                return false;
            }
            m = m.wrapping_mul(dv.inv); // exact division
            while dv.divides(m) {
                m = m.wrapping_mul(dv.inv);
            }
            small_found[small_count] = i;
            small_count += 1;
        }
    }
    // what is left has no prime factor below 1000 (or the loop stopped early and it is prime)
    let mut one = [0u64; 1];
    let mut several: Vec<u64> = Vec::new();
    let large: &[u64] = if m == 1 {
        &[]
    } else if m < 1009 * 1009 || is_prime(m) {
        one[0] = m;
        &one
    } else {
        split_rough(m, &mut several);
        several.sort_unstable();
        several.dedup();
        &several
    };
    for &q in large {
        if q != known && !digits_allow(n, q) {
            return false;
        }
    }
    if small_count + large.len() < 2 {
        return false; // a prime or a prime power
    }
    for &i in &small_found[..small_count] {
        let p = SMALL_DIVIDERS[i].p;
        if p != known && !one_mod_prime(n, p, Some(small.table(i))) {
            return false;
        }
    }
    large.iter().all(|&q| q == known || one_mod_prime(n, q, None))
}

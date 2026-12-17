//! Basic arithmetic on 64-bit integers: Montgomery multiplication, primality, factoring,
//! and a few tables that the compiler works out at build time.

/// n^-1 modulo 2^64 for odd n, by Newton's iteration (3 correct bits, then 6, 12, 24, 48, 96).
pub const fn inv64(n: u64) -> u64 {
    let mut x = n;
    let mut i = 0;
    while i < 5 {
        x = x.wrapping_mul(2u64.wrapping_sub(n.wrapping_mul(x)));
        i += 1;
    }
    x
}

const fn small_primes() -> [u32; 168] {
    let mut sieve = [true; 1000];
    let mut out = [0u32; 168];
    let mut count = 0;
    let mut i = 2;
    while i < 1000 {
        if sieve[i] {
            out[count] = i as u32;
            count += 1;
            let mut j = i * i;
            while j < 1000 {
                sieve[j] = false;
                j += i;
            }
        }
        i += 1;
    }
    out
}

/// The primes below 1000, computed at compile time.
pub const SMALL_PRIMES: [u32; 168] = small_primes();

/// Tests "p divides m" for an odd p with one multiplication:
/// m is a multiple of p exactly when m * p^-1 (mod 2^64) is at most (2^64 - 1) / p.
#[derive(Clone, Copy)]
pub struct Divider {
    pub p: u64,
    pub inv: u64,
    pub lim: u64,
}

impl Divider {
    pub const fn new(p: u64) -> Divider {
        Divider { p, inv: inv64(p), lim: u64::MAX / p }
    }
    #[inline(always)]
    pub fn divides(&self, m: u64) -> bool {
        m.wrapping_mul(self.inv) <= self.lim
    }
    /// (x / p, x % p), by multiplication instead of the slow division instruction.
    #[inline(always)]
    pub fn divrem(&self, x: u64) -> (u64, u64) {
        // lim = (2^64 - 1) / p, so this estimate of the quotient is at most 2 too small
        let mut q = ((x as u128 * self.lim as u128) >> 64) as u64;
        let mut r = x - q * self.p;
        while r >= self.p {
            r -= self.p;
            q += 1;
        }
        (q, r)
    }
}

const fn small_dividers() -> [Divider; 167] {
    let mut out = [Divider { p: 1, inv: 1, lim: u64::MAX }; 167];
    let mut i = 0;
    while i < 167 {
        out[i] = Divider::new(SMALL_PRIMES[i + 1] as u64);
        i += 1;
    }
    out
}

/// Dividers for the odd primes below 1000, computed at compile time.
pub const SMALL_DIVIDERS: [Divider; 167] = small_dividers();

const fn w_exact() -> [u64; 35] {
    let mut out = [1u64; 35];
    let mut h = 2;
    while h < 35 {
        // w(h) = w(h-1) * (4h-2) / h, exactly
        out[h] = (out[h - 1] as u128 * (4 * h as u128 - 2) / h as u128) as u64;
        h += 1;
    }
    out
}

/// W_EXACT[h] = binomial(2h-1, h-1) for h = 1..=34, the largest that fits 64 bits.
pub const W_EXACT: [u64; 35] = w_exact();

pub fn mulmod(a: u64, b: u64, m: u64) -> u64 {
    ((a as u128 * b as u128) % m as u128) as u64
}

#[cfg(test)]
pub fn powmod(mut a: u64, mut e: u64, m: u64) -> u64 {
    let mut r = 1 % m;
    a %= m;
    while e > 0 {
        if e & 1 == 1 {
            r = mulmod(r, a, m);
        }
        a = mulmod(a, a, m);
        e >>= 1;
    }
    r
}

/// a^-1 modulo m, for gcd(a, m) = 1.
pub fn modinv(a: u64, m: u64) -> u64 {
    let (mut r0, mut r1) = (m as i128, (a % m) as i128);
    let (mut t0, mut t1) = (0i128, 1i128);
    while r1 != 0 {
        let q = r0 / r1;
        (r0, r1) = (r1, r0 - q * r1);
        (t0, t1) = (t1, t0 - q * t1);
    }
    debug_assert!(r0 == 1, "modinv: {a} and {m} are not coprime");
    t0.rem_euclid(m as i128) as u64
}

/// a * b / 2^64 modulo n (Montgomery). Needs n odd, ninv = inv64(n) and a * b < n * 2^64.
#[inline(always)]
pub fn mmul(a: u64, b: u64, n: u64, ninv: u64) -> u64 {
    let t = a as u128 * b as u128;
    let m = (t as u64).wrapping_mul(ninv);
    let mp = ((m as u128 * n as u128) >> 64) as u64;
    let hi = (t >> 64) as u64;
    if hi >= mp {
        hi - mp
    } else {
        hi.wrapping_sub(mp).wrapping_add(n)
    }
}

/// Montgomery arithmetic modulo an odd n. A value x is held as x * 2^64 mod n.
#[derive(Clone, Copy)]
pub struct Mont {
    pub n: u64,
    pub ninv: u64,
    pub one: u64,
}

impl Mont {
    pub fn new(n: u64) -> Mont {
        debug_assert!(n & 1 == 1 && n > 1);
        Mont { n, ninv: inv64(n), one: n.wrapping_neg() % n } // 2^64 mod n = (2^64 - n) mod n
    }
    /// Product of two Montgomery values; or of a Montgomery value and a plain multiplier of
    /// any size, in which case the result is the plain product reduced modulo n.
    #[inline(always)]
    pub fn mul(&self, a: u64, b: u64) -> u64 {
        mmul(a, b, self.n, self.ninv)
    }
    #[inline(always)]
    pub fn add(&self, a: u64, b: u64) -> u64 {
        let (s, carry) = a.overflowing_add(b);
        if carry || s >= self.n {
            s.wrapping_sub(self.n)
        } else {
            s
        }
    }
    /// The Montgomery form of a small number, by doubling and adding. No division.
    pub fn small(&self, a: u64) -> u64 {
        let mut r = 0u64;
        let mut bit = 64 - a.leading_zeros();
        while bit > 0 {
            bit -= 1;
            r = self.add(r, r);
            if (a >> bit) & 1 == 1 {
                r = self.add(r, self.one);
            }
        }
        r
    }
    /// The Montgomery form of any number, by a 128-bit division. Only the tests need it.
    #[cfg(test)]
    pub fn to(&self, a: u64) -> u64 {
        ((((a % self.n) as u128) << 64) % self.n as u128) as u64
    }
    #[cfg(test)]
    pub fn from(&self, a: u64) -> u64 {
        self.mul(a, 1)
    }
    pub fn pow(&self, mut a: u64, mut e: u64) -> u64 {
        let mut r = self.one;
        while e > 0 {
            if e & 1 == 1 {
                r = self.mul(r, a);
            }
            a = self.mul(a, a);
            e >>= 1;
        }
        r
    }
    /// One round of the strong (Miller-Rabin) test to the given base, with n - 1 = d * 2^s.
    fn strong(&self, base: u64, d: u64, s: u32) -> bool {
        let minus_one = self.n - self.one;
        let mut x = self.pow(self.small(base), d);
        if x == self.one || x == minus_one {
            return true;
        }
        for _ in 1..s {
            x = self.mul(x, x);
            if x == minus_one {
                return true;
            }
        }
        false
    }
}

/// Miller-Rabin with the first primes as bases. That is a proof for every 64-bit n: the
/// smallest composites that pass for the first 4, 7, 9 and 12 prime bases are 3215031751,
/// 341550071728321, 3825123056546413051 and a number above 2^64 (OEIS A014233).
pub fn is_prime(n: u64) -> bool {
    if n < 2 {
        return false;
    }
    for &p in &SMALL_PRIMES[..12] {
        if n % p as u64 == 0 {
            return n == p as u64;
        }
    }
    if n < 41 * 41 {
        return true;
    }
    let bases = if n < 3_215_031_751 {
        4
    } else if n < 341_550_071_728_321 {
        7
    } else if n < 3_825_123_056_546_413_051 {
        9
    } else {
        12
    };
    let m = Mont::new(n);
    let s = (n - 1).trailing_zeros();
    let d = (n - 1) >> s;
    SMALL_PRIMES[..bases].iter().all(|&a| m.strong(a as u64, d, s))
}

/// The strong test to base 2 alone, for an odd n >= 3. Never rejects a prime; passes a few
/// composites, so it is only a cheap filter in front of an exact test.
pub fn is_prp2(n: u64) -> bool {
    debug_assert!(n & 1 == 1 && n >= 3);
    let m = Mont::new(n);
    let s = (n - 1).trailing_zeros();
    m.strong(2, (n - 1) >> s, s)
}

fn gcd(mut a: u64, mut b: u64) -> u64 {
    while b != 0 {
        (a, b) = (b, a % b);
    }
    a
}

fn isqrt(n: u64) -> u64 {
    let mut r = (n as f64).sqrt() as u64;
    while r * r > n {
        r -= 1;
    }
    while (r + 1) * (r + 1) <= n {
        r += 1;
    }
    r
}

/// A proper factor of an odd composite n (Pollard's rho, fixed constants, so repeatable).
fn rho(n: u64) -> u64 {
    let r = isqrt(n);
    if r * r == n {
        return r;
    }
    let m = Mont::new(n);
    let step = |x: u64, c: u64| -> u64 {
        let y = m.mul(x, x) + c;
        if y >= n {
            y - n
        } else {
            y
        }
    };
    let mut c = 1u64;
    loop {
        let cm = m.small(c);
        let (mut x, mut y) = (m.small(2), m.small(2));
        let mut d = 1u64;
        while d == 1 {
            let (sx, sy) = (x, y);
            let mut prod = m.one;
            for _ in 0..64 {
                x = step(x, cm);
                y = step(step(y, cm), cm);
                prod = m.mul(prod, x.abs_diff(y));
            }
            d = gcd(prod, n);
            if d == n {
                // the batch hid the factor: repeat it one step at a time
                (x, y) = (sx, sy);
                d = 1;
                while d == 1 {
                    x = step(x, cm);
                    y = step(step(y, cm), cm);
                    d = gcd(x.abs_diff(y), n);
                }
                break;
            }
        }
        if d != n {
            return d;
        }
        c += 1;
    }
}

/// Push the prime factors of n (odd, no factor below 1000) onto out, with repeats.
pub fn split_rough(n: u64, out: &mut Vec<u64>) {
    if n < 1009 * 1009 || is_prime(n) {
        out.push(n);
    } else {
        let d = rho(n);
        split_rough(d, out);
        split_rough(n / d, out);
    }
}

/// The prime factorisation of n as (prime, exponent), smallest prime first.
pub fn factor(mut n: u64) -> Vec<(u64, u32)> {
    let mut out: Vec<(u64, u32)> = Vec::new();
    for &p in SMALL_PRIMES.iter() {
        let p = p as u64;
        if p * p > n {
            break;
        }
        if n % p == 0 {
            let mut e = 0;
            while n % p == 0 {
                n /= p;
                e += 1;
            }
            out.push((p, e));
        }
    }
    if n > 1 {
        let mut rest = Vec::new();
        split_rough(n, &mut rest);
        rest.sort_unstable();
        for q in rest {
            match out.last_mut() {
                Some(last) if last.0 == q => last.1 += 1,
                _ => out.push((q, 1)),
            }
        }
    }
    out
}

/// The odd primes up to limit, in order.
pub fn odd_primes_up_to(limit: u64) -> Vec<u32> {
    if limit < 3 {
        return Vec::new();
    }
    let half = ((limit - 1) / 2) as usize; // index i stands for the number 2i + 1
    let mut composite = vec![false; half + 1];
    let mut i = 1usize;
    while (2 * i + 1) * (2 * i + 1) <= limit as usize {
        if !composite[i] {
            let p = 2 * i + 1;
            let mut j = (p * p - 1) / 2;
            while j <= half {
                composite[j] = true;
                j += p;
            }
        }
        i += 1;
    }
    (1..=half).filter(|&i| !composite[i]).map(|i| (2 * i + 1) as u32).collect()
}

/// One group of T consecutive factors, multiplied as plain integers.
#[inline(always)]
fn group<const T: usize>(first: u64) -> u64 {
    let mut x = first;
    let mut u = 1;
    while u < T {
        x *= first + u as u64;
        u += 1;
    }
    x
}

#[inline(always)]
fn rising_with<const T: usize>(m: &Mont, base: u64, count: u64) -> (u64, u64) {
    let t = T as u64;
    let mut a = [m.one; 4];
    let mut b = [m.one; 4];
    let mut i = 1u64;
    while i + 4 * t - 1 <= count {
        for j in 0..4u64 {
            a[j as usize] = m.mul(a[j as usize], group::<T>(base + i + j * t));
            b[j as usize] = m.mul(b[j as usize], group::<T>(i + j * t));
        }
        i += 4 * t;
    }
    while i <= count {
        a[0] = m.mul(a[0], base + i);
        b[0] = m.mul(b[0], i);
        i += 1;
    }
    (m.mul(m.mul(a[0], a[1]), m.mul(a[2], a[3])), m.mul(m.mul(b[0], b[1]), m.mul(b[2], b[3])))
}

/// The two products (base+1)(base+2)...(base+count) and count!, modulo m.n. Both come out
/// multiplied by the same power of 2^-64, so they can be compared or divided, which is all
/// the callers need.
///
/// Up to three consecutive factors are first multiplied as plain 64-bit integers, as many as
/// fit, so that there is one Montgomery step per group instead of one per factor. Four
/// groups run side by side, because the steps of one chain have to wait for each other.
pub fn rising_products(m: &Mont, base: u64, count: u64) -> (u64, u64) {
    let bits = 64 - (base + count).leading_zeros();
    match 64 / bits.max(1) {
        0 | 1 => rising_with::<1>(m, base, count),
        2 => rising_with::<2>(m, base, count),
        _ => rising_with::<3>(m, base, count),
    }
}

//! Listing G(p) = { m : w(m) = 1 (mod p) } in a range, for one odd prime p.
//!
//! Two methods. PrimeTable works for any p and any range: it builds the table of
//! binomial(2d, d) mod p and walks the allowed digit strings. stream_members is for a
//! large p whose members have two digits only; it needs no table at all.

use crate::arith::{inv64, mmul, modinv, Divider, W_EXACT};
use crate::digits::central_binomials;

/// The table method. One PrimeTable is kept per worker and reloaded for each prime.
pub struct PrimeTable {
    p: u64,
    h: u64,
    f: Vec<u32>,        // f[d] = binomial(2d, d) mod p
    finv: Vec<u32>,     // 1 / f[d]
    start: Vec<u32>,    // digits with f[d] = v are by_value[start[v]..start[v + 1]]
    by_value: Vec<u32>,
    stack: Vec<(u64, u32)>,
}

impl PrimeTable {
    pub fn new() -> PrimeTable {
        PrimeTable { p: 0, h: 0, f: Vec::new(), finv: Vec::new(), start: Vec::new(), by_value: Vec::new(), stack: Vec::new() }
    }

    pub fn load(&mut self, p: u64) {
        let h = (p - 1) / 2;
        let n = h as usize + 1;
        self.p = p;
        self.h = h;
        self.f = central_binomials(p);
        // all the inverses from one inversion: prefix products, invert the last, walk back
        self.finv.clear();
        self.finv.resize(n, 0);
        let mut acc = 1u64;
        for d in 0..n {
            self.finv[d] = acc as u32; // product of f[0..d]
            acc = acc * self.f[d] as u64 % p;
        }
        let mut inv = modinv(acc, p);
        for d in (0..n).rev() {
            let prefix = self.finv[d] as u64;
            self.finv[d] = (inv * prefix % p) as u32;
            inv = inv * self.f[d] as u64 % p;
        }
        // index the digits by the value of f
        self.start.clear();
        self.start.resize(p as usize + 1, 0);
        for &v in &self.f {
            self.start[v as usize + 1] += 1;
        }
        for v in 0..p as usize {
            self.start[v + 1] += self.start[v];
        }
        self.by_value.clear();
        self.by_value.resize(n, 0);
        let mut next: Vec<u32> = self.start[..p as usize].to_vec();
        for d in 0..n {
            let v = self.f[d] as usize;
            self.by_value[next[v] as usize] = d as u32;
            next[v] += 1;
        }
    }

    #[inline(always)]
    fn digits_with(&self, value: u64) -> &[u32] {
        &self.by_value[self.start[value as usize] as usize..self.start[value as usize + 1] as usize]
    }

    /// Reports the members that have exactly the high part hp, and keeps hp on the stack if it
    /// can take another digit. inv is 1 / (product of f over the digits of hp).
    #[inline(always)]
    fn visit(&self, hp: u64, inv: u32, lo: u64, top: u64, hmax: u64, stack: &mut Vec<(u64, u32)>, emit: &mut impl FnMut(u64)) {
        let p = self.p;
        let base = hp * p;
        let twice = 2 * inv as u64;
        let target = if twice >= p { twice - p } else { twice };
        for &d in self.digits_with(target) {
            let m = base + d as u64;
            if m <= top && m > lo {
                emit(m);
            }
        }
        if base <= hmax {
            stack.push((hp, inv));
        }
    }

    /// Calls emit(m) once for every m with lo < m <= top and w(m) = 1 (mod p).
    ///
    /// A member is a "high part" H (all digits but the last) followed by a last digit d.
    /// H fixes what binomial(2d, d) has to be, and the index gives the digits with that value.
    pub fn for_each_member(&mut self, lo: u64, top: u64, emit: &mut impl FnMut(u64)) {
        let (p, h) = (self.p, self.h);
        let reduce = Divider::new(p);
        for &d in self.digits_with(2 % p) {
            let m = d as u64; // high part 0: a single digit
            if m > lo && m <= top && m > 0 {
                emit(m);
            }
        }
        let hmax = top / p;
        let mut stack = std::mem::take(&mut self.stack);
        stack.clear();
        for hp in 1..=h.min(hmax) {
            self.visit(hp, self.finv[hp as usize], lo, top, hmax, &mut stack, emit);
        }
        while let Some((hp, inv)) = stack.pop() {
            // hp * p + d is a high part too, for every allowed digit d that keeps it in range
            let base = hp * p;
            for d in 0..=h.min(hmax - base) {
                let child = reduce.divrem(inv as u64 * self.finv[d as usize] as u64).1 as u32;
                self.visit(base + d, child, lo, top, hmax, &mut stack, emit);
            }
        }
        self.stack = stack;
    }
}

/// [w(H) mod p for H = 2..=k+1], where w(H) = binomial(2H-1, H-1). Needs k + 1 <= (p-1)/2.
/// The first 33 come from a table of exact values worked out at compile time.
pub fn targets(p: u64, k: usize) -> Vec<u64> {
    let top = k + 1;
    let mut w = Vec::with_capacity(k);
    for hh in 2..=top.min(34) {
        w.push(W_EXACT[hh] % p);
    }
    if top > 34 {
        let mut inverse = vec![0u64; top + 1];
        inverse[1] = 1;
        for i in 2..=top as u64 {
            inverse[i as usize] = (p - p / i) * inverse[(p % i) as usize] % p;
        }
        let mut c = W_EXACT[34] % p;
        for hh in 35..=top as u64 {
            c = c * ((4 * hh - 2) % p) % p * inverse[hh as usize] % p;
            w.push(c);
        }
    }
    w
}

/// The members m with 2p < m <= top, pushed onto out, for a prime p with top < p^2.
///
/// Such an m is H * p + d with a high digit 2 <= H <= top / p and a low digit 0 <= d <= h,
/// h = (p-1)/2, and it is a member exactly when binomial(2H, H) * binomial(2d, d) = 2 (mod p).
///
/// No table is built. With e = h - d, Wilson's theorem gives
///     binomial(2d, d) = -g / E  (mod p),    g = (d!)^-2,    E = (2e)!,
/// and both run by multiplication alone as d steps down from h:
///     g starts at (h!)^-2 = (-1)^(h+1)  and is multiplied by d^2,
///     E starts at 1                     and is multiplied by (2e+1)(2e+2).
/// The test for a high digit H then reads   w(H) * g + E = 0 (mod p).
/// g and E are kept in Montgomery form; each step scales both by the same 2^-64, which
/// leaves the test unchanged.
pub fn stream_members(p: u64, top: u64, out: &mut Vec<u64>) {
    debug_assert!(top / p < p, "stream_members is for two-digit members only");
    let h = (p - 1) / 2;
    let dmax = h.min(top / p);
    if dmax < 2 {
        return;
    }
    let w = targets(p, (dmax - 1) as usize);
    match w.len() {
        1 => stream_fixed::<1>(p, top, &w, out),
        2 => stream_fixed::<2>(p, top, &w, out),
        3 => stream_fixed::<3>(p, top, &w, out),
        4 => stream_fixed::<4>(p, top, &w, out),
        5 => stream_fixed::<5>(p, top, &w, out),
        6 => stream_fixed::<6>(p, top, &w, out),
        7 => stream_fixed::<7>(p, top, &w, out),
        8 => stream_fixed::<8>(p, top, &w, out),
        _ => stream_any(p, top, &w, out),
    }
}

/// The loop with the number of high digits fixed at compile time, so that the inner test is
/// unrolled. One copy is compiled for each K from 1 to 8.
fn stream_fixed<const K: usize>(p: u64, top: u64, w: &[u64], out: &mut Vec<u64>) {
    let mut wk = [0u64; K];
    wk.copy_from_slice(&w[..K]);
    let h = (p - 1) / 2;
    let pinv = inv64(p);
    let lim = u64::MAX / p;
    let mut g = if h & 1 == 1 { 1 } else { p - 1 };
    let mut e = 1u64;
    let mut d = h;
    let mut odd = 1u64; // 2e + 1
    loop {
        for i in 0..K {
            // x is a multiple of p exactly when x * p^-1 (mod 2^64) <= (2^64 - 1) / p
            if (wk[i] * g + e).wrapping_mul(pinv) <= lim {
                let m = (i as u64 + 2) * p + d;
                if m <= top {
                    out.push(m);
                }
            }
        }
        if d == 0 {
            break;
        }
        g = mmul(g, d * d, p, pinv);
        e = mmul(e, odd * (odd + 1), p, pinv);
        odd += 2;
        d -= 1;
    }
}

/// The same loop for any number of high digits.
fn stream_any(p: u64, top: u64, w: &[u64], out: &mut Vec<u64>) {
    let h = (p - 1) / 2;
    let pinv = inv64(p);
    let lim = u64::MAX / p;
    let mut g = if h & 1 == 1 { 1 } else { p - 1 };
    let mut e = 1u64;
    let mut d = h;
    let mut odd = 1u64;
    loop {
        for (i, &wi) in w.iter().enumerate() {
            if (wi * g + e).wrapping_mul(pinv) <= lim {
                let m = (i as u64 + 2) * p + d;
                if m <= top {
                    out.push(m);
                }
            }
        }
        if d == 0 {
            break;
        }
        g = mmul(g, d * d, p, pinv);
        e = mmul(e, odd * (odd + 1), p, pinv);
        odd += 2;
        d -= 1;
    }
}

/// True when the processor has the AVX2 instructions that stream_batch uses.
pub fn simd_available() -> bool {
    #[cfg(target_arch = "x86_64")]
    {
        std::is_x86_feature_detected!("avx2")
    }
    #[cfg(not(target_arch = "x86_64"))]
    {
        false
    }
}

/// stream_members for eight primes at once: pushes (index of the prime, m) onto out.
/// Each prime must be below 2^31 with limit / p^2 between 2 and (p-1)/2.
/// Without AVX2 it does the eight one after another.
pub fn stream_batch(primes: &[u64; 8], limit: u64, out: &mut Vec<(u8, u64)>) {
    #[cfg(target_arch = "x86_64")]
    {
        if simd_available() {
            unsafe { avx2::batch(primes, limit, out) };
            return;
        }
    }
    let mut one = Vec::new();
    for (lane, &p) in primes.iter().enumerate() {
        one.clear();
        stream_members(p, limit / p, &mut one);
        out.extend(one.iter().map(|&m| (lane as u8, m)));
    }
}

/// The streaming loop on 256-bit registers. A register holds four primes in its four 64-bit
/// lanes, and V registers run interleaved, so eight primes advance together.
///
/// The arithmetic differs from the scalar loop in three ways, all forced by what AVX2 has:
///  * the only wide multiply is 32 x 32 -> 64 bits, so the Montgomery factor is 2^32;
///  * a Montgomery step then needs its multiplier below 2^32, so d^2 and (2e+1)(2e+2) are
///    kept reduced modulo p. Their first differences are linear in d, so that takes
///    additions only;
///  * "x is a multiple of p" is tested by one Montgomery reduction: it gives p.
///
/// The eight primes differ a little in h = (p-1)/2. All lanes run until the largest h is
/// done. A lane that has passed d = 0 has g = 0 from then on, and nothing is reported
/// for it.
///
/// Two loops share this frame. With up to FEW high digits, `few` tests each one by a
/// multiplication, as the scalar loop does. With more, that test would cost more than the
/// rest of the step, so `many` computes binomial(2d, d) itself, as g / E, and looks it up
/// in a set; the division is done for a whole block of steps with one inversion.
#[cfg(target_arch = "x86_64")]
mod avx2 {
    use super::targets;
    use crate::arith::{inv64, modinv};
    use std::arch::x86_64::*;

    const V: usize = 2;
    const FEW: usize = 4;
    const BLOCK: usize = 256;

    #[inline(always)]
    unsafe fn load(a: &[u64; 4]) -> __m256i {
        _mm256_loadu_si256(a.as_ptr() as *const __m256i)
    }

    #[inline(always)]
    unsafe fn store(v: __m256i) -> [u64; 4] {
        let mut a = [0u64; 4];
        _mm256_storeu_si256(a.as_mut_ptr() as *mut __m256i, v);
        a
    }

    /// x in (-p, p) to [0, p)
    #[inline(always)]
    unsafe fn fix(x: __m256i, p: __m256i) -> __m256i {
        let negative = _mm256_cmpgt_epi64(_mm256_setzero_si256(), x);
        _mm256_add_epi64(x, _mm256_and_si256(negative, p))
    }

    /// a * b / 2^32 modulo p, with q = -1/p modulo 2^32, for a < p < 2^31 and b < 2^32
    #[inline(always)]
    unsafe fn mm32(a: __m256i, b: __m256i, p: __m256i, q: __m256i) -> __m256i {
        let t = _mm256_mul_epu32(a, b);
        let m = _mm256_mul_epu32(t, q);
        let u = _mm256_srli_epi64(_mm256_add_epi64(t, _mm256_mul_epu32(m, p)), 32);
        fix(_mm256_sub_epi64(u, p), p)
    }

    struct State {
        primes: [[u64; 4]; V],
        h: [[u64; 4]; V],
        top: [[u64; 4]; V],
        hmax: u64,
        p: [__m256i; V],
        q: [__m256i; V],
        g: [__m256i; V],
        e: [__m256i; V],
        dd: [__m256i; V], // d^2 mod p
        tt: [__m256i; V], // 2d - 1, the amount d^2 drops by at the next step
        uu: [__m256i; V], // (2e+1)(2e+2) mod p
        vv: [__m256i; V], // 8e + 10 mod p, the amount uu grows by at the next step
    }

    /// The multiplier that takes E to its next step: (2e+1)(2e+2) mod p, except that a 0 is
    /// replaced by 1. The 0 comes exactly once, at the step after a prime's last one
    /// (2e + 1 = p). Without the replacement E would be 0 from then on, and the block that
    /// contains the prime's last steps could not be inverted. With it, a finished lane
    /// carries a harmless non-zero E and a g that is 0.
    #[inline(always)]
    unsafe fn e_multiplier(uu: __m256i) -> __m256i {
        _mm256_sub_epi64(uu, _mm256_cmpeq_epi64(uu, _mm256_setzero_si256()))
    }

    /// One step: d goes down by one in every lane.
    #[inline(always)]
    unsafe fn advance(st: &mut State) {
        let two = _mm256_set1_epi64x(2);
        let eight = _mm256_set1_epi64x(8);
        for v in 0..V {
            let p = st.p[v];
            st.g[v] = mm32(st.g[v], st.dd[v], p, st.q[v]);
            st.e[v] = mm32(st.e[v], e_multiplier(st.uu[v]), p, st.q[v]);
            st.dd[v] = fix(_mm256_sub_epi64(st.dd[v], st.tt[v]), p);
            st.tt[v] = fix(_mm256_sub_epi64(st.tt[v], two), p);
            st.uu[v] = fix(_mm256_sub_epi64(_mm256_add_epi64(st.uu[v], st.vv[v]), p), p);
            st.vv[v] = fix(_mm256_sub_epi64(_mm256_add_epi64(st.vv[v], eight), p), p);
        }
    }

    /// Up to FEW high digits: test  w(H) * g + E = 0 (mod p)  for each of them.
    /// K is fixed at compile time, so the compiler unrolls the test.
    #[target_feature(enable = "avx2")]
    unsafe fn few<const K: usize>(st: &mut State, wa: &[[[u64; 4]; V]], out: &mut Vec<(u8, u64)>) {
        let mut w = [[_mm256_setzero_si256(); V]; K];
        for k in 0..K {
            for v in 0..V {
                w[k][v] = load(&wa[k][v]);
            }
        }
        let mut s = 0u64; // steps taken: d = h - s in every lane
        loop {
            for v in 0..V {
                let (p, q, g, e) = (st.p[v], st.q[v], st.g[v], st.e[v]);
                let mut hit = _mm256_setzero_si256();
                for wk in &w {
                    // x = w(H) * g + E is positive, so one reduction gives p exactly when p divides x
                    let x = _mm256_add_epi64(_mm256_mul_epu32(wk[v], g), e);
                    let m = _mm256_mul_epu32(x, q);
                    let y = _mm256_srli_epi64(_mm256_add_epi64(x, _mm256_mul_epu32(m, p)), 32);
                    hit = _mm256_or_si256(hit, _mm256_cmpeq_epi64(y, p));
                }
                if _mm256_movemask_epi8(hit) != 0 {
                    // rare: find which lane and which high digit, in plain arithmetic
                    let (ga, ea) = (store(g), store(e));
                    for lane in 0..4 {
                        let prime = st.primes[v][lane];
                        if s > st.h[v][lane] {
                            continue; // this lane is finished
                        }
                        for (k, wk) in wa.iter().enumerate() {
                            if (wk[v][lane] * ga[lane] + ea[lane]) % prime == 0 {
                                let m = (k as u64 + 2) * prime + (st.h[v][lane] - s);
                                if m <= st.top[v][lane] {
                                    out.push(((4 * v + lane) as u8, m));
                                }
                            }
                        }
                    }
                }
            }
            if s == st.hmax {
                break;
            }
            advance(st);
            s += 1;
        }
    }

    /// 2^32 / x modulo p in every lane, by Fermat's little theorem: x^(p-2). x is never 0.
    #[inline(always)]
    unsafe fn inverse(x: __m256i, p: __m256i, q: __m256i, one: __m256i, exponent: __m256i) -> __m256i {
        // Read x as the Montgomery form of a = x / 2^32. The loop raises a to the power p - 2
        // in that form, giving 2^32 / a. One more reduction divides by 2^32: 1 / a = 2^32 / x.
        let mut acc = one;
        let mut bit = 1i64 << 30;
        while bit != 0 {
            acc = mm32(acc, acc, p, q);
            let with = mm32(acc, x, p, q);
            let b = _mm256_set1_epi64x(bit);
            let set = _mm256_cmpeq_epi64(_mm256_and_si256(exponent, b), b);
            acc = _mm256_blendv_epi8(acc, with, set);
            bit >>= 1;
        }
        mm32(acc, _mm256_set1_epi64x(1), p, q)
    }

    /// What `many` knows about one prime: the values binomial(2d, d) has to take, and a
    /// bit table that answers "certainly not one of them" without a search.
    struct Wanted {
        sorted: Vec<(u32, u32)>, // (value of g / E that makes a member, high digit H)
        bits: Vec<u64>,
        mask: u64,
    }

    impl Wanted {
        fn new(p: u64, k: usize) -> Wanted {
            // binomial(2d, d) = -g / E, and it has to be 2 / binomial(2H, H) = 1 / w(H):
            // so g / E = -1 / w(H). All the inverses come from one inversion.
            let w = targets(p, k);
            let mut prefix = Vec::with_capacity(k);
            let mut acc = 1u64;
            for &x in &w {
                prefix.push(acc);
                acc = acc * x % p;
            }
            let mut inv = modinv(acc, p);
            let mut sorted = Vec::with_capacity(k);
            for i in (0..k).rev() {
                let value = p - inv * prefix[i] % p; // -1 / w(H), never 0
                inv = inv * w[i] % p;
                sorted.push((value as u32, i as u32 + 2));
            }
            sorted.sort_unstable();
            // a bit table 256 times the number of values where that fits the cache, so that a
            // value that is not wanted almost never looks as if it were
            let size = (256 * k).next_power_of_two().clamp(4096, 1 << 18);
            let mut bits = vec![0u64; size / 64];
            for &(value, _) in &sorted {
                let i = value as usize & (size - 1);
                bits[i / 64] |= 1 << (i % 64);
            }
            Wanted { sorted, bits, mask: size as u64 - 1 }
        }

        #[inline(always)]
        fn maybe(&self, value: u64) -> bool {
            let i = (value & self.mask) as usize;
            self.bits[i / 64] >> (i % 64) & 1 == 1
        }

        /// The high digits H for which this value of g / E makes a member.
        fn digits(&self, value: u64, mut found: impl FnMut(u64)) {
            let start = self.sorted.partition_point(|&(v, _)| (v as u64) < value);
            for &(v, hh) in &self.sorted[start..] {
                if v as u64 != value {
                    break;
                }
                found(hh as u64);
            }
        }
    }

    /// More than FEW high digits. Steps are taken a block at a time:
    ///   forward:  remember g and the multiplier of E at each step, and advance;
    ///   invert E at the last step of the block (the one inversion);
    ///   backward: 1 / E at a step is 1 / E at the next step times that step's multiplier,
    ///             so one multiplication each gives g / E for every step of the block.
    #[target_feature(enable = "avx2")]
    unsafe fn many(st: &mut State, k: usize, out: &mut Vec<(u8, u64)>) {
        let zero = _mm256_setzero_si256();
        let mut wanted: Vec<Wanted> = Vec::with_capacity(4 * V);
        let mut one = [zero; V]; // 2^32 mod p, the Montgomery form of 1
        let mut exponent = [zero; V];
        for v in 0..V {
            let (mut r, mut x) = ([0u64; 4], [0u64; 4]);
            for lane in 0..4 {
                let p = st.primes[v][lane];
                wanted.push(Wanted::new(p, k));
                r[lane] = (1u64 << 32) % p;
                x[lane] = p - 2;
            }
            one[v] = load(&r);
            exponent[v] = load(&x);
        }
        let mut g_at = vec![[zero; V]; BLOCK];
        let mut u_at = vec![[zero; V]; BLOCK];
        let total = st.hmax + 1; // the steps s = 0..=hmax
        let mut done = 0u64;
        while done < total {
            let len = BLOCK.min((total - done) as usize);
            for i in 0..len {
                g_at[i] = st.g;
                u_at[i] = [e_multiplier(st.uu[0]), e_multiplier(st.uu[1])];
                if i + 1 < len {
                    advance(st);
                }
            }
            for v in 0..V {
                let (p, q) = (st.p[v], st.q[v]);
                let mut j = inverse(st.e[v], p, q, one[v], exponent[v]); // 2^32 / E at the block's last step
                for i in (0..len).rev() {
                    if i + 1 < len {
                        j = mm32(j, u_at[i][v], p, q);
                    }
                    let quotient = store(mm32(g_at[i][v], j, p, q)); // g / E at step done + i
                    for lane in 0..4 {
                        let wants = &wanted[4 * v + lane];
                        if wants.maybe(quotient[lane]) {
                            let s = done + i as u64;
                            let (prime, h) = (st.primes[v][lane], st.h[v][lane]);
                            if s <= h {
                                wants.digits(quotient[lane], |hh| {
                                    let m = hh * prime + (h - s);
                                    if m <= st.top[v][lane] {
                                        out.push(((4 * v + lane) as u8, m));
                                    }
                                });
                            }
                        }
                    }
                }
            }
            done += len as u64;
            if done < total {
                advance(st);
            }
        }
    }

    #[target_feature(enable = "avx2")]
    pub unsafe fn batch(primes: &[u64; 8], limit: u64, out: &mut Vec<(u8, u64)>) {
        let zero = _mm256_setzero_si256();
        let mut st = State {
            primes: [[0; 4]; V],
            h: [[0; 4]; V],
            top: [[0; 4]; V],
            hmax: 0,
            p: [zero; V],
            q: [zero; V],
            g: [zero; V],
            e: [_mm256_set1_epi64x(1); V],
            dd: [zero; V],
            tt: [zero; V],
            uu: [zero; V],
            vv: [zero; V],
        };
        let mut k = 0usize; // high digits 2..=k+1, the most any of the eight primes needs
        let mut hmin = u64::MAX;
        for v in 0..V {
            for lane in 0..4 {
                let p = primes[4 * v + lane];
                let h = (p - 1) / 2;
                let top = limit / p;
                assert!(p < 1 << 31 && top / p >= 2 && top / p <= h, "stream_batch: prime {p} is out of range");
                st.primes[v][lane] = p;
                st.h[v][lane] = h;
                st.top[v][lane] = top;
                st.hmax = st.hmax.max(h);
                hmin = hmin.min(h);
                k = k.max((top / p - 1) as usize);
            }
        }
        // A prime that needs fewer high digits than k gets the extra ones too.
        // A match there has m > top and is dropped.
        assert!(k as u64 + 1 <= hmin);
        for v in 0..V {
            let (mut q, mut g, mut dd, mut tt, mut uu, mut vv) = ([0u64; 4], [0u64; 4], [0u64; 4], [0u64; 4], [0u64; 4], [0u64; 4]);
            for lane in 0..4 {
                let p = st.primes[v][lane];
                let h = st.h[v][lane];
                q[lane] = (inv64(p) as u32).wrapping_neg() as u64;
                g[lane] = if h & 1 == 1 { 1 } else { p - 1 };
                dd[lane] = h * h % p;
                tt[lane] = 2 * h - 1;
                uu[lane] = 2 % p;
                vv[lane] = 10 % p;
            }
            st.p[v] = load(&st.primes[v]);
            st.q[v] = load(&q);
            st.g[v] = load(&g);
            st.dd[v] = load(&dd);
            st.tt[v] = load(&tt);
            st.uu[v] = load(&uu);
            st.vv[v] = load(&vv);
        }
        if k > FEW {
            return many(&mut st, k, out);
        }
        let mut wa = vec![[[0u64; 4]; V]; k];
        for v in 0..V {
            for lane in 0..4 {
                for (i, w) in targets(st.primes[v][lane], k).into_iter().enumerate() {
                    wa[i][v][lane] = w;
                }
            }
        }
        match k {
            1 => few::<1>(&mut st, &wa, out),
            2 => few::<2>(&mut st, &wa, out),
            3 => few::<3>(&mut st, &wa, out),
            _ => few::<4>(&mut st, &wa, out),
        }
    }
}

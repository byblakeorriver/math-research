//! w(k) = binomial(2k-1, k-1) as an exact integer of many limbs, stepped from k to k + 1,
//! and the two ways to test "q divides w(p) - 1".

use crate::arith::{inv64, rising_products, Mont};

/// Holds w(k) exactly. It only moves forward: w(k+1) = w(k) * (4k+2) / (k+1).
pub struct WChain {
    k: u64,
    limbs: Vec<u64>, // least significant first, no leading zero limb
}

impl WChain {
    pub fn new() -> WChain {
        WChain { k: 1, limbs: vec![1] }
    }

    #[cfg(test)]
    pub fn k(&self) -> u64 {
        self.k
    }

    pub fn limbs(&self) -> &[u64] {
        &self.limbs
    }

    /// Move forward to w(target). Does nothing if the chain is already there or past it.
    pub fn advance_to(&mut self, target: u64) {
        while self.k < target {
            self.step();
        }
    }

    fn step(&mut self) {
        let k = self.k;
        let mut mult = 4 * k + 2;
        let div = k + 1;
        let mut shift = div.trailing_zeros();
        let odd = div >> shift;
        if shift > 0 {
            mult >>= 1; // 4k+2 = 2(2k+1): cancel one factor of two
            shift -= 1;
        }
        // One pass does both jobs: multiply by mult, and divide exactly by the odd number.
        // Exact division runs from the low limb up: each quotient limb is the limb times
        // odd^-1 modulo 2^64, and what that quotient limb contributes above is carried on.
        let oinv = inv64(odd);
        let mut carry = 0u64; // of the multiplication
        let mut c = 0u64; // of the division
        for limb in self.limbs.iter_mut() {
            let t = *limb as u128 * mult as u128 + carry as u128;
            carry = (t >> 64) as u64;
            let (l, borrow) = (t as u64).overflowing_sub(c);
            let q = l.wrapping_mul(oinv);
            *limb = q;
            c = ((q as u128 * odd as u128) >> 64) as u64 + borrow as u64;
        }
        if carry != 0 || c != 0 {
            let (l, borrow) = carry.overflowing_sub(c);
            let q = l.wrapping_mul(oinv);
            c = ((q as u128 * odd as u128) >> 64) as u64 + borrow as u64;
            self.limbs.push(q);
        }
        debug_assert!(c == 0, "the division in the step from {k} was not exact");
        if shift > 0 {
            let mut high = 0u64;
            for limb in self.limbs.iter_mut().rev() {
                let low = *limb << (64 - shift);
                *limb = (*limb >> shift) | high;
                high = low;
            }
            debug_assert!(high == 0);
        }
        while self.limbs.len() > 1 && *self.limbs.last().unwrap() == 0 {
            self.limbs.pop();
        }
        self.k = k + 1;
    }

    /// True when w(k) = 1 modulo m, for an odd m with 1 < m < 2^63.
    ///
    /// Montgomery reduction, one limb at a time from the low end, turns X = w(k) - 1 into
    /// X / 2^(64 * limbs) modulo m. That is 0 exactly when m divides X, which is all we ask.
    pub fn is_one_mod(&self, m: u64) -> bool {
        debug_assert!(m & 1 == 1 && m > 1 && m < 1 << 63);
        let neg_inv = inv64(m).wrapping_neg();
        let mut r = 0u64;
        let mut borrow = true; // subtract the 1
        for &limb in &self.limbs {
            let (l, b) = limb.overflowing_sub(borrow as u64);
            borrow = b;
            let s = r as u128 + l as u128;
            let q = (s as u64).wrapping_mul(neg_inv);
            r = ((s + q as u128 * m as u128) >> 64) as u64;
            if r >= m {
                r -= m;
            }
        }
        r == 0
    }
}

/// True when w(p) = 1 modulo q, by multiplying it out: w(p) = (p+1)(p+2)...(2p-1) / (p-1)!.
/// Meant for a prime q > 2p, where the denominator has an inverse. About 2p factors.
pub fn w_is_one_mod_direct(p: u64, q: u64) -> bool {
    let (numerator, denominator) = rising_products(&Mont::new(q), p, p - 1);
    numerator == denominator
}

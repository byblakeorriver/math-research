//! Helpers for tests: exact binomials from Pascal's triangle and a small random generator.

/// Row n of Pascal's triangle, exactly (fits u128 up to n = 130).
pub fn pascal_row(n: usize) -> Vec<u128> {
    let mut row = vec![1u128];
    for _ in 0..n {
        let mut next = vec![1u128; row.len() + 1];
        for i in 1..row.len() {
            next[i] = row[i - 1] + row[i];
        }
        row = next;
    }
    row
}

/// binomial(2n-1, n-1), exactly, for 1 <= n <= 64.
pub fn exact_w(n: usize) -> u128 {
    pascal_row(2 * n - 1)[n - 1]
}

/// binomial(2d, d), exactly, for d <= 63.
pub fn exact_central(d: usize) -> u128 {
    pascal_row(2 * d)[d]
}

pub struct Rng(pub u64);

impl Rng {
    pub fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
        let x = self.0;
        (x ^ (x >> 29)).wrapping_mul(0x9E3779B97F4A7C15) ^ (x >> 32)
    }
    pub fn below(&mut self, n: u64) -> u64 {
        self.next() % n
    }
}

/// Primes up to n by the plainest sieve, for checking the faster code against.
pub fn plain_primes(n: usize) -> Vec<u64> {
    let mut s = vec![true; n + 1];
    let mut out = Vec::new();
    for i in 2..=n {
        if s[i] {
            out.push(i as u64);
            let mut j = i * i;
            while j <= n {
                s[j] = false;
                j += i;
            }
        }
    }
    out
}

//! The search itself: every odd composite n <= limit with at least two different prime
//! factors and w(n) = 1 modulo each of them ("radical solutions").
//!
//! Every solution of w(n) = 1 (mod n) that is not a prime power is among them. The few
//! numbers this program prints are given their exact verdict by the Python reference.
//!
//! The method is the one in ../search/solution_search.py. For each odd prime p with
//! p(2p+1) <= limit, list the members m of G(p) with 2p < m <= limit/p. Then, for n = p*m:
//!
//!   route A  m is a prime q. n is a radical solution exactly when q divides w(p) - 1.
//!   route B  m has a prime factor s <= min(p, limit/p^2). Then n is tested in full.
//!
//! Sorting the prime factors of a radical solution n, with repeats, as s <= p <= ..., it is
//! found under p by route A if it has two prime factors and by route B if it has more.

use std::sync::atomic::{AtomicUsize, Ordering};
use std::time::Instant;

use crate::arith::{is_prime, is_prp2, odd_primes_up_to, Divider};
use crate::bigint::{w_is_one_mod_direct, WChain};
use crate::digits::{digits_allow_fast, is_radical_solution, predicted_members, SmallTables};
use crate::members::{simd_available, stream_batch, stream_members, PrimeTable};

/// Tally rows are indexed by the number of decimal digits of p.
pub const ROWS: usize = 12;

/// Without vector instructions, the streaming loop is used while limit / p^2, the number of
/// high digits a member can have, is at most this; below that the table method takes over.
/// The vector loop has no such limit: it serves every prime whose members have two digits,
/// once the high digit can take at most a quarter of the values up to p.
const STREAM_LIMIT: u64 = 25;

#[derive(Clone)]
pub struct Config {
    pub limit: u64,
    pub threads: usize,
    /// Primes up to this bound test "q divides w(p) - 1" against the exact big integer;
    /// larger ones multiply it out. None picks a bound from the limit.
    pub p_big: Option<u64>,
    pub simd: bool,
    /// Examine only the primes lo <= p < hi. None examines them all.
    pub primes: Option<(u64, u64)>,
}

#[derive(Clone, Default)]
pub struct Row {
    pub primes: u64,
    pub members: u64,
    /// The sum of the members modulo 2^64: a checksum that another program can reproduce.
    pub member_sum: u64,
    pub predicted: f64,
    pub route_a_tests: u64,
    pub route_a_hits: u64,
    pub candidates: u64,
}

pub struct Outcome {
    pub limit: u64,
    pub top_prime: u64,
    pub p_big: u64,
    pub threads: usize,
    pub seconds: f64,
    pub simd: bool,
    pub radical: Vec<u64>,
    pub rows: Vec<Row>,
}

/// The largest t with t(2t+1) <= limit. A prime above it has no member m > 2p in range.
pub fn largest_prime_needed(limit: u64) -> u64 {
    let mut t = ((limit / 2) as f64).sqrt() as u64;
    while t > 0 && t * (2 * t + 1) > limit {
        t -= 1;
    }
    while (t + 1) * (2 * t + 3) <= limit {
        t += 1;
    }
    t
}

fn decimal_digits(mut p: u64) -> usize {
    let mut n = 0;
    while p > 0 {
        n += 1;
        p /= 10;
    }
    n
}

fn is_power_of(mut m: u64, p: u64) -> bool {
    while m % p == 0 {
        m /= p;
    }
    m == 1
}

struct Worker<'a> {
    limit: u64,
    p_big: u64,
    small: &'a SmallTables,
    dividers: &'a [Divider],
    chain: WChain,
    rows: Vec<Row>,
    radical: Vec<u64>,
    row: usize,       // the row of the prime in hand
    trial: usize,     // how many dividers route B tries for it
    use_chain: bool,
    prefilter: bool,
}

impl<'a> Worker<'a> {
    fn begin_prime(&mut self, p: u64) {
        self.row = decimal_digits(p);
        let row = &mut self.rows[self.row];
        row.primes += 1;
        row.predicted += predicted_members(p, self.limit);
        let bound = p.min(self.limit / (p * p));
        self.trial = self.dividers.partition_point(|d| d.p <= bound);
        self.use_chain = p <= self.p_big;
        if self.use_chain {
            self.chain.advance_to(p);
            // for a long integer a quick primality filter is cheaper than the division
            self.prefilter = self.chain.limbs().len() > 40;
        }
    }

    #[inline]
    fn member(&mut self, p: u64, m: u64) {
        let row = &mut self.rows[self.row];
        row.members += 1;
        row.member_sum = row.member_sum.wrapping_add(m);
        if m & 1 == 0 {
            return; // n must be odd
        }
        for dv in &self.dividers[..self.trial] {
            if dv.divides(m) {
                // route B: dv.p is the smallest prime factor of m
                let n = p * m;
                if dv.p == p {
                    if !is_power_of(m, p) {
                        self.candidate(n, p);
                    }
                } else if digits_allow_fast(n, dv) {
                    self.candidate(n, p);
                }
                return;
            }
        }
        // route A: m has no small prime factor, so it may be a prime q dividing w(p) - 1
        self.rows[self.row].route_a_tests += 1;
        let divides = if self.use_chain {
            (!self.prefilter || is_prp2(m)) && self.chain.is_one_mod(m)
        } else {
            is_prp2(m) && w_is_one_mod_direct(p, m)
        };
        if divides && is_prime(m) {
            self.rows[self.row].route_a_hits += 1;
            self.radical.push(p * m);
        }
    }

    /// n = p * m with m in G(p), so w(n) = 1 (mod p) is already known.
    fn candidate(&mut self, n: u64, p: u64) {
        self.rows[self.row].candidates += 1;
        if is_radical_solution(n, self.small, p) {
            self.radical.push(n);
        }
    }
}

pub fn search(config: &Config) -> Outcome {
    let started = Instant::now();
    let limit = config.limit;
    let top_prime = largest_prime_needed(limit);
    let all_primes = odd_primes_up_to(top_prime);
    let p_big = config.p_big.unwrap_or_else(|| 50_000.max(((limit as f64).sqrt() / 8.0) as u64));
    let threads = config.threads.max(1);

    // route B never needs a divisor above the cube root of the limit
    let mut cube = (limit as f64).cbrt() as u64 + 2;
    while cube > 0 && cube * cube * cube > limit {
        cube -= 1;
    }
    let dividers: Vec<Divider> = all_primes.iter().take_while(|&&p| p as u64 <= cube).map(|&p| Divider::new(p as u64)).collect();
    let primes: Vec<u32> = match config.primes {
        Some((lo, hi)) => all_primes.into_iter().filter(|&p| lo <= p as u64 && (p as u64) < hi).collect(),
        None => all_primes,
    };
    let small = SmallTables::new();

    // Work is handed out in order of increasing p, which keeps every worker's big integer
    // moving forward. The small primes are the heavy ones and go one at a time.
    let mut blocks: Vec<(usize, usize)> = Vec::new();
    let mut i = 0;
    while i < primes.len() {
        let size = if primes[i] < 5000 { 1 } else { 16 };
        let j = (i + size).min(primes.len());
        blocks.push((i, j));
        i = j;
    }
    let next = AtomicUsize::new(0);
    let simd = config.simd && simd_available();

    let work = || -> (Vec<Row>, Vec<u64>) {
        let mut w = Worker {
            limit,
            p_big,
            small: &small,
            dividers: &dividers,
            chain: WChain::new(),
            rows: vec![Row::default(); ROWS],
            radical: Vec::new(),
            row: 0,
            trial: 0,
            use_chain: false,
            prefilter: false,
        };
        let mut table = PrimeTable::new();
        let mut found: Vec<u64> = Vec::new();
        let mut batch: Vec<(u8, u64)> = Vec::new();
        loop {
            let b = next.fetch_add(1, Ordering::Relaxed);
            if b >= blocks.len() {
                break;
            }
            let (mut j, end) = blocks[b];
            while j < end {
                let p = primes[j] as u64;
                let top = limit / p;
                let high = top / p; // how many high digits a member can have
                if simd && j + 8 <= end && high <= p / 4 && p >= 5000 && p < 1 << 31 {
                    // eight primes at once; high only falls as p grows, so all eight qualify
                    let mut eight = [0u64; 8];
                    for (slot, &q) in eight.iter_mut().zip(&primes[j..j + 8]) {
                        *slot = q as u64;
                    }
                    batch.clear();
                    stream_batch(&eight, limit, &mut batch);
                    for (lane, &q) in eight.iter().enumerate() {
                        w.begin_prime(q);
                        for &(l, m) in &batch {
                            if l as usize == lane {
                                w.member(q, m);
                            }
                        }
                    }
                    j += 8;
                    continue;
                }
                w.begin_prime(p);
                if high >= p || high > STREAM_LIMIT {
                    table.load(p);
                    table.for_each_member(2 * p, top, &mut |m| w.member(p, m));
                } else {
                    found.clear();
                    stream_members(p, top, &mut found);
                    for &m in &found {
                        w.member(p, m);
                    }
                }
                j += 1;
            }
        }
        (w.rows, w.radical)
    };

    let results: Vec<(Vec<Row>, Vec<u64>)> = if threads == 1 {
        vec![work()]
    } else {
        std::thread::scope(|scope| {
            let handles: Vec<_> = (0..threads).map(|_| scope.spawn(work)).collect();
            handles.into_iter().map(|h| h.join().unwrap()).collect()
        })
    };

    let mut rows = vec![Row::default(); ROWS];
    let mut radical = Vec::new();
    for (worker_rows, worker_radical) in results {
        for (total, row) in rows.iter_mut().zip(worker_rows) {
            total.primes += row.primes;
            total.members += row.members;
            total.member_sum = total.member_sum.wrapping_add(row.member_sum);
            total.predicted += row.predicted;
            total.route_a_tests += row.route_a_tests;
            total.route_a_hits += row.route_a_hits;
            total.candidates += row.candidates;
        }
        radical.extend(worker_radical);
    }
    radical.sort_unstable();
    radical.dedup();
    Outcome { limit, top_prime, p_big, threads, seconds: started.elapsed().as_secs_f64(), simd, radical, rows }
}

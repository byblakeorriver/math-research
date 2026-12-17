//! Search for composite n, not prime powers, with binomial(2n-1, n-1) = 1 (mod n).
//! A fast companion to ../search/solution_search.py, which stays the reference.
//!
//! Usage:  wsearch LIMIT [--threads N] [--json] [--p-big P] [--primes LO HI] [--no-simd]
//!
//! It prints the "radical solutions" up to LIMIT: odd n with at least two prime factors and
//! binomial(2n-1, n-1) = 1 modulo each prime factor. ../search/rust_search.py runs this
//! program and gives each of those numbers its exact verdict.

mod arith;
mod bigint;
mod digits;
mod members;
mod search;

#[cfg(test)]
mod arith_tests;
#[cfg(test)]
mod bigint_tests;
#[cfg(test)]
mod digits_tests;
#[cfg(test)]
mod members_tests;
#[cfg(test)]
mod search_tests;
#[cfg(test)]
mod testutil;

use search::{search, Config, Outcome};

fn usage() -> ! {
    eprintln!("usage: wsearch LIMIT [--threads N] [--json] [--p-big P] [--primes LO HI] [--no-simd]");
    std::process::exit(2);
}

fn print_json(out: &Outcome) {
    let rows: Vec<String> = out
        .rows
        .iter()
        .enumerate()
        .filter(|(_, r)| r.primes > 0)
        .map(|(digits, r)| {
            format!(
                "{{\"digits\": {}, \"primes\": {}, \"members\": {}, \"member_sum\": {}, \"predicted\": {:.3}, \"route_a_tests\": {}, \"route_a_hits\": {}, \"candidates\": {}}}",
                digits, r.primes, r.members, r.member_sum, r.predicted, r.route_a_tests, r.route_a_hits, r.candidates
            )
        })
        .collect();
    let radical: Vec<String> = out.radical.iter().map(|n| n.to_string()).collect();
    println!(
        "{{\"limit\": {}, \"top_prime\": {}, \"p_big\": {}, \"threads\": {}, \"seconds\": {:.3}, \"simd\": {}, \"rows\": [{}], \"radical\": [{}]}}",
        out.limit,
        out.top_prime,
        out.p_big,
        out.threads,
        out.seconds,
        out.simd,
        rows.join(", "),
        radical.join(", ")
    );
}

fn print_report(out: &Outcome) {
    println!("Odd n <= {} with two or more prime factors and binomial(2n-1, n-1) = 1 modulo each of them", out.limit);
    println!("primes p examined: {} (3 to {}); threads: {}; exact big integer up to p = {}", out.rows.iter().map(|r| r.primes).sum::<u64>(), out.top_prime, out.threads, out.p_big);
    println!("time: {:.1} s; vector instructions (AVX2): {}", out.seconds, if out.simd { "used" } else { "not used" });
    println!();
    println!("{:<12} {:>9} {:>15} {:>17} {:>8} {:>14} {:>5} {:>12}", "digits of p", "primes", "members", "predicted", "ratio", "route A tests", "hits", "candidates");
    let mut total = search::Row::default();
    let line = |name: &str, r: &search::Row| {
        let ratio = if r.predicted > 0.0 { r.members as f64 / r.predicted } else { f64::NAN };
        println!("{:<12} {:>9} {:>15} {:>17.1} {:>8.4} {:>14} {:>5} {:>12}", name, r.primes, r.members, r.predicted, ratio, r.route_a_tests, r.route_a_hits, r.candidates);
    };
    for (digits, r) in out.rows.iter().enumerate() {
        if r.primes > 0 {
            line(&digits.to_string(), r);
            total.primes += r.primes;
            total.members += r.members;
            total.member_sum = total.member_sum.wrapping_add(r.member_sum);
            total.predicted += r.predicted;
            total.route_a_tests += r.route_a_tests;
            total.route_a_hits += r.route_a_hits;
            total.candidates += r.candidates;
        }
    }
    line("all", &total);
    println!("sum of all members modulo 2^64: {}", total.member_sum);
    println!();
    println!("RADICAL SOLUTIONS: {}", out.radical.len());
    for &n in &out.radical {
        let parts: Vec<String> = arith::factor(n).iter().map(|&(p, e)| if e > 1 { format!("{p}^{e}") } else { p.to_string() }).collect();
        println!("  {} = {}", n, parts.join(" * "));
    }
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let mut limit: Option<u64> = None;
    let mut config = Config { limit: 0, threads: 3, p_big: None, simd: true, primes: None };
    let mut json = false;
    let mut i = 0;
    while i < args.len() {
        match args[i].as_str() {
            "--json" => json = true,
            "--no-simd" => config.simd = false,
            "--threads" | "--p-big" => {
                let value: u64 = args.get(i + 1).and_then(|v| v.parse().ok()).unwrap_or_else(|| usage());
                if args[i] == "--threads" {
                    config.threads = value as usize;
                } else {
                    config.p_big = Some(value);
                }
                i += 1;
            }
            "--primes" => {
                let lo: u64 = args.get(i + 1).and_then(|v| v.parse::<f64>().ok()).unwrap_or_else(|| usage()) as u64;
                let hi: u64 = args.get(i + 2).and_then(|v| v.parse::<f64>().ok()).unwrap_or_else(|| usage()) as u64;
                config.primes = Some((lo, hi));
                i += 2;
            }
            text => match text.parse::<f64>() {
                Ok(v) if v >= 1.0 && v < 9.0e18 && limit.is_none() => limit = Some(v as u64),
                _ => usage(),
            },
        }
        i += 1;
    }
    config.limit = limit.unwrap_or_else(|| usage());
    let out = search(&config);
    if json {
        print_json(&out);
    } else {
        print_report(&out);
    }
}

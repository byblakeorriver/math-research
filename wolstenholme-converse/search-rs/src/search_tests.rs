use crate::search::*;

const RADICAL_BELOW_2100000: [u64; 7] = [333, 27173, 30899, 61479, 115625, 708831, 2001341];

fn config(limit: u64) -> Config {
    Config { limit, threads: 1, p_big: None, simd: false, primes: None }
}

#[test]
fn largest_prime_needed_is_tight() {
    for limit in [100u64, 1000, 27173, 1_000_000, 1_000_000_000, 10_000_000_000_000_000] {
        let t = largest_prime_needed(limit);
        assert!(t * (2 * t + 1) <= limit, "{limit}");
        assert!((t + 1) * (2 * t + 3) > limit, "{limit}");
    }
    assert_eq!(largest_prime_needed(1), 0);
}

#[test]
fn finds_exactly_the_radical_solutions_below_2100000() {
    let out = search(&config(2_100_000));
    assert_eq!(out.radical, RADICAL_BELOW_2100000);
}

#[test]
fn small_limits() {
    for limit in [1u64, 10, 100, 332] {
        assert!(search(&config(limit)).radical.is_empty(), "{limit}");
    }
    assert_eq!(search(&config(333)).radical, vec![333]);
    assert_eq!(search(&config(27172)).radical, vec![333]);
    assert_eq!(search(&config(27173)).radical, vec![333, 27173]);
}

#[test]
fn both_ways_of_testing_divisibility_agree() {
    // p_big = 0 sends every prime to the direct product; a huge p_big sends all to the big integer
    let chain = search(&Config { p_big: Some(u64::MAX), ..config(2_100_000) });
    let direct = search(&Config { p_big: Some(0), ..config(2_100_000) });
    assert_eq!(chain.radical, RADICAL_BELOW_2100000);
    assert_eq!(direct.radical, RADICAL_BELOW_2100000);
    for (a, b) in chain.rows.iter().zip(direct.rows.iter()) {
        assert_eq!((a.members, a.route_a_hits, a.candidates), (b.members, b.route_a_hits, b.candidates));
    }
}

#[test]
fn threads_do_not_change_the_answer() {
    let one = search(&config(30_000_000));
    let three = search(&Config { threads: 3, ..config(30_000_000) });
    assert_eq!(one.radical, three.radical);
    for (a, b) in one.rows.iter().zip(three.rows.iter()) {
        assert_eq!((a.primes, a.members, a.route_a_hits, a.candidates), (b.primes, b.members, b.route_a_hits, b.candidates));
    }
}

#[test]
fn member_counts_equal_the_python_run_to_1e9() {
    // from ../search/results/search_1e9.txt: primes and members by the number of digits of p
    let out = search(&Config { threads: 3, ..config(1_000_000_000) });
    let primes: Vec<u64> = out.rows.iter().map(|r| r.primes).collect();
    let members: Vec<u64> = out.rows.iter().map(|r| r.members).collect();
    assert_eq!(&primes[1..6], &[3, 21, 143, 1061, 1273]);
    assert_eq!(&members[1..6], &[435398, 956917, 314858, 53108, 1712]);
    assert_eq!(members.iter().sum::<u64>(), 1761993);
    let predicted: f64 = out.rows.iter().map(|r| r.predicted).sum();
    assert!((predicted - 1772873.2).abs() < 0.1, "{predicted}");
    // the true solutions below 10^9, plus the numbers that fail only at a repeated prime
    assert!(out.radical.contains(&27173) && out.radical.contains(&2001341));
    let hits: u64 = out.rows.iter().map(|r| r.route_a_hits).sum();
    assert_eq!(hits, 2);
}

#[test]
fn a_run_can_be_split_by_ranges_of_p() {
    let whole = search(&config(50_000_000));
    let mut radical = Vec::new();
    let mut members = 0;
    let mut primes = 0;
    for range in [(0u64, 3u64), (3, 4), (4, 100), (100, 2000), (2000, u64::MAX)] {
        let part = search(&Config { primes: Some(range), ..config(50_000_000) });
        radical.extend(part.radical);
        members += part.rows.iter().map(|r| r.members).sum::<u64>();
        primes += part.rows.iter().map(|r| r.primes).sum::<u64>();
    }
    radical.sort_unstable();
    radical.dedup(); // 61479 = 3^5 * 11 * 23 turns up under p = 3 and again under p = 11
    assert_eq!(radical, whole.radical);
    assert_eq!(members, whole.rows.iter().map(|r| r.members).sum::<u64>());
    assert_eq!(primes, whole.rows.iter().map(|r| r.primes).sum::<u64>());
}

#[test]
fn vector_loop_does_not_change_the_answer() {
    // large enough that most primes go through the eight-at-a-time loop
    let plain = search(&Config { threads: 3, ..config(3_000_000_000) });
    let fast = search(&Config { threads: 3, simd: true, ..config(3_000_000_000) });
    assert_eq!(plain.radical, fast.radical);
    assert!(!plain.simd);
    for (a, b) in plain.rows.iter().zip(fast.rows.iter()) {
        assert_eq!((a.primes, a.members, a.route_a_tests, a.route_a_hits, a.candidates), (b.primes, b.members, b.route_a_tests, b.route_a_hits, b.candidates));
    }
}

#[test]
fn member_sums_are_reported() {
    // G(29) between 58 and 1000000/29: compare with the members listed one by one
    let out = search(&Config { primes: Some((29, 30)), ..config(1_000_000) });
    let table = crate::digits::central_binomials(29);
    let members: Vec<u64> = (59..=1_000_000u64 / 29).filter(|&m| crate::digits::one_mod_prime(m, 29, Some(&table))).collect();
    assert_eq!(out.rows[2].members, members.len() as u64);
    assert_eq!(out.rows[2].member_sum, members.iter().sum::<u64>());
    assert!(members.contains(&937));
}

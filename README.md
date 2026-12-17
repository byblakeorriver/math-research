# math-research

Notes, literature surveys and computational experiments on open problems in mathematics.
One directory per problem.

| Problem | Area | Status |
|---|---|---|
| [Lehmer's totient problem](lehmer-totient-problem/) | Number theory | Open since 1932. Literature survey done (December 2026). Search prototype finds no solution with 14 or fewer prime factors. |
| [The converse of Wolstenholme's theorem](wolstenholme-converse/) | Number theory | Open (Jones's conjecture). Frontier check done (December 2026). A search, in Python and in a much faster Rust version, finds the three known composite solutions of the weaker congruence modulo n and no other below 10^14. |
| [The degree–diameter problem](degree-diameter-problem/) | Graph theory | Open. Frontier check done (December 2026): the table of record graphs is in a rush, with 102 of its 126 entries improved during 2026, mostly with AI tools. No code. Next step not chosen. |
| [Maeda's conjecture](maeda-conjecture/) | Modular forms (Langlands program) | Open since 1997. Frontier check done (December 2026): checked by computer for every weight up to 14,000 in 2012, and nothing further since. No code. Next step not chosen. |

## Layout

Each problem directory holds:

- `README.md`: the statement, what is known, and the state of my own work
- `reports/`: long-form literature surveys, where one was made
- `research_notes/`: the source-cited notes behind each survey
- `data/`: tables of known values taken from the literature, where one was made
- `search/`: code, tests and results of computational experiments
- `search-rs/`: a Rust version of a search, where speed matters

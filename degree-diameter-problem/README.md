# The degree–diameter problem

**How many vertices can a graph have if every vertex has at most Δ neighbours and any two
vertices are at most D steps apart?**

A graph here is a network: points (vertices) joined by links (edges). Δ is the largest number
of links at any one point, and D, the diameter, is the largest number of steps needed to get
from one point to another. The largest possible number of vertices is written N(Δ, D). Other
terms are in the [Glossary](#glossary).

A table of records is kept for degrees 3 to 16 and diameters 2 to 10. Of its 126 entries,
seven are known exactly. The others are the largest graphs anyone has found. A new record is
one explicit graph, and anyone can check it with a short computation.

## Status of this directory (2026-12-17)

- **Frontier check: done.** It is a check of how far others have got, not a full literature
  survey. The notes are in
  [`research_notes/Degree diameter frontier check/sources.md`](research_notes/Degree%20diameter%20frontier%20check/sources.md),
  where every claim carries a source and a label saying how it was checked.
- **Main finding: the record table is in the middle of a rush.** During 2026, 102 of its 126
  entries were improved, nearly all since August, by about twenty people. Of the new records
  that the site describes, almost all say they were found with AI tools. Records change
  hands within days. See [What happened in 2026](#what-happened-in-2026).
- **No code and no search.** Nothing has been run for this problem.
- **Next step: not chosen.** See [Assessment](#assessment) and [Open options](#open-options).

## Glossary

- **Graph, vertex, edge.** A set of points (vertices) and links between pairs of them (edges).
- **Degree.** The number of edges at a vertex. Δ is the largest degree in the graph.
- **Distance.** The number of edges on a shortest path between two vertices.
- **Diameter, D.** The largest distance between any two vertices.
- **Order.** The number of vertices.
- **(Δ, D)-graph.** A graph with largest degree at most Δ and diameter at most D.
- **N(Δ, D).** The largest order of a (Δ, D)-graph.
- **Moore bound, M(Δ, D).** A simple ceiling on N(Δ, D). See the next section.
- **Moore graph.** A graph that reaches the Moore bound.
- **Defect.** How far the order of a graph falls short of the Moore bound.
- **Record, or largest known.** The best graph found so far. It is a lower bound for N(Δ, D).
- **Optimal.** Proved to be the largest possible, so that N(Δ, D) is known exactly.
- **Group.** A set with a way of combining two elements into a third, obeying the usual rules
  (the rotations of a square, or the integers modulo n under addition).
- **Cayley graph.** A graph built from a group: the vertices are the group's elements, and
  each vertex is joined to its products with a fixed small set of elements, the generators.
- **Vertex-transitive.** Looking the same from every vertex. Every Cayley graph is.
- **Semidirect product of cyclic groups.** A family of groups built from two "clock"
  groups, one of which twists the other. Many of the computer-found records before 2026
  came from these.
- **Lift, or voltage graph.** A way of blowing a very small graph up into a large one, with
  the copies wired together according to elements of a group. Cayley graphs are the simplest
  case.
- **Bipartite graph.** A graph whose vertices fall into two sides, with edges only between
  the sides.
- **Breadth-first search.** Exploring a graph outwards from a vertex, one step at a time. It
  gives the distances from that vertex.

## Basic structure

- **The Moore bound.** Start at any vertex. It has at most Δ neighbours. Each of those has at
  most Δ − 1 further neighbours, and so on for D steps. So
  N(Δ, D) ≤ M(Δ, D) = 1 + Δ + Δ(Δ − 1) + … + Δ(Δ − 1)^(D − 1).
- **It is almost never reached.** Apart from complete graphs (D = 1) and odd cycles (Δ = 2),
  a graph reaching the bound has D = 2 and Δ = 3, 7 or 57. For Δ = 3 it is the Petersen graph
  (10 vertices) and for Δ = 7 the Hoffman–Singleton graph (50 vertices). For Δ = 57 it would
  have 3,250 vertices, and whether it exists has been open since 1960.
- **The records are far below it.** Half of the 126 records are under 23% of the Moore bound.
  For (16, 10) the record has about 3.0·10^10 vertices, 4.6% of the bound.
- **Why Cayley graphs.** A Cayley graph looks the same from every vertex, so its diameter can
  be read off from a single breadth-first search. That costs about (order × degree) steps,
  which makes it possible to test a very large number of candidate graphs.

## What is known

Sources, and what was and was not checked, are in the [notes](research_notes/Degree%20diameter%20frontier%20check/sources.md).

### Exact values

Seven entries of the table are marked as proved optimal:

| (Δ, D) | N(Δ, D) | Moore bound | Remark |
|---|---|---|---|
| (3, 2) | 10 | 10 | Petersen graph, a Moore graph |
| (7, 2) | 50 | 50 | Hoffman–Singleton graph, a Moore graph |
| (4, 2) | 15 | 17 | |
| (5, 2) | 24 | 26 | |
| (6, 2) | 32 | 37 | settled by computer generation (Molodtsov, 2006) |
| (3, 3) | 20 | 22 | |
| (3, 4) | 38 | 46 | graphs that miss the bound by 2, 4 or 6 were ruled out (Jørgensen; Buset, 2000) |

### Other results

- No graph reaches the Moore bound when Δ ≥ 3 and D ≥ 3 (Damerell; Bannai and Ito).
- A Moore graph of degree 57 cannot be vertex-transitive (Higman), and its symmetry group
  has at most 375 elements (Mačaj and Širáň).
- For diameter 2, no graph of degree Δ with 5 < Δ < 50 has defect 2 (Conde and Gimbert).

### The small open cases are not close to settled

Record against the upper bound listed on the Combinatorics Wiki (a table last edited in
2022; results quoted in its own text lower some of these bounds by one or two):

| (Δ, D) | Record | Upper bound listed | Record dates from |
|---|---|---|---|
| (3, 5) | 70 | 92 | 1980s |
| (4, 3) | 41 | 52 | 1992 |
| (8, 2) | 57 | 63 | 1980s |
| (5, 3) | 76 | 104 | November 2026 (it was 72 from 1998) |

### How the record table was built

| When | Who | What |
|---|---|---|
| 1994 | Dinneen, Hafner | A table up to degree 15 and diameter 10, with 48 new values from computer searches over Cayley graphs of semidirect products of (mostly) cyclic groups |
| 2006–2008 | Loz, Širáň | More than half of the values improved, by lifts of graphs with at most four vertices and a random search over the same kind of groups |
| 2012 | Rodríguez, Canale | Three entries, from a master's thesis on "massive searches" for such graphs |
| 2013 | Miller, Širáň | The standard survey, second edition |
| 2024 | Comellas | Twelve new records, again Cayley graphs of semidirect products of cyclic groups |
| January 2026 | Comellas | The table as printed in arXiv:2406.18994v2 |
| August–December 2026 | about twenty people | Roughly 350 updates. See below |

The table is kept by Francesc Comellas. Roughly half of the graphs in the January 2026
table were Cayley graphs and lifts found by computer.

### The table on 15 December 2026

Largest known order for each maximum degree Δ and diameter D. Bold entries are proved
optimal. The same numbers, with the January 2026 values and the Moore bounds, are in
[`data/record_table.csv`](data/record_table.csv).

| Δ \ D | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | **10** | **20** | **38** | 70 | 132 | 208 | 360 | 624 | 1,250 |
| 4 | **15** | 41 | 104 | 364 | 760 | 1,344 | 3,300 | 8,001 | 19,701 |
| 5 | **24** | 76 | 252 | 660 | 2,860 | 6,000 | 18,898 | 61,946 | 205,262 |
| 6 | **32** | 126 | 441 | 1,518 | 8,802 | 20,400 | 80,190 | 331,387 | 1,407,672 |
| 7 | **50** | 176 | 684 | 2,810 | 12,654 | 56,952 | 267,512 | 1,336,852 | 6,645,690 |
| 8 | 57 | 253 | 1,100 | 5,445 | 40,640 | 139,867 | 803,797 | 4,609,937 | 27,126,823 |
| 9 | 74 | 585 | 1,823 | 9,020 | 77,458 | 310,640 | 1,961,496 | 13,456,702 | 89,658,816 |
| 10 | 91 | 650 | 2,702 | 33,397 | 137,235 | 625,464 | 4,574,934 | 35,280,175 | 272,837,061 |
| 11 | 108 | 741 | 3,783 | 37,711 | 194,758 | 1,211,210 | 9,804,378 | 81,997,216 | 702,364,838 |
| 12 | 133 | 827 | 6,156 | 43,740 | 364,392 | 2,219,399 | 20,117,979 | 182,156,667 | 1,727,968,053 |
| 13 | 162 | 1,011 | 7,776 | 88,452 | 538,740 | 3,719,898 | 36,479,250 | 367,752,638 | 3,808,495,106 |
| 14 | 183 | 1,218 | 9,720 | 95,790 | 825,086 | 6,333,203 | 65,587,703 | 734,281,443 | 8,128,721,601 |
| 15 | 190 | 1,899 | 15,552 | 122,958 | 1,428,369 | 9,804,378 | 111,883,836 | 1,331,960,854 | 16,036,108,946 |
| 16 | 216 | 2,304 | 17,172 | 172,032 | 1,793,786 | 15,234,375 | 186,305,628 | 2,409,000,243 | 30,204,056,429 |

## What happened in 2026

Gain of each entry between January 2026 and 15 December 2026. A dot means no change.

| Δ \ D | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | · | · | · | · | · | +6% | · | +4% | · |
| 4 | · | · | +6% | · | +3% | +2% | +2% | +6% | +11% |
| 5 | · | +6% | +19% | +2% | +3% | +9% | +11% | +7% | +10% |
| 6 | · | +14% | +13% | +8% | +11% | +5% | +4% | · | +12% |
| 7 | · | +5% | +2% | +2% | +3% | +7% | +7% | +9% | +11% |
| 8 | · | · | · | +6% | +2% | +7% | +9% | +9% | +9% |
| 9 | · | · | +11% | +9% | +2% | +11% | +16% | +11% | +36% |
| 10 | · | · | +16% | +153% | +2% | +7% | +7% | +26% | +36% |
| 11 | +4% | +4% | +18% | +92% | +24% | +21% | +32% | +12% | +17% |
| 12 | · | +5% | +32% | +48% | +1% | +11% | +26% | +15% | +15% |
| 13 | · | +18% | +19% | +118% | +1% | +12% | +22% | +48% | +24% |
| 14 | · | +33% | +19% | +65% | +1% | +2% | +17% | +22% | +15% |
| 15 | +2% | +56% | +33% | +59% | +1% | +14% | +24% | +14% | +60% |
| 16 | +8% | +44% | +17% | +30% | +1% | +2% | +33% | +19% | +133% |

- **102 of the 126 entries changed.** The median gain is 11%. The largest are (10, 5), from
  13,203 to 33,397, and (16, 10), from 1.3·10^10 to 3.0·10^10.
- **The pace.** The table's history lists roughly 350 record updates in 2026, from 22 people
  or teams. Nearly all came after the start of August, and October alone has about a
  hundred. (The count is mine, from the dated lists on the page. A few updates appear there
  twice.)
- **One entry as an example.** The site lists the history of (10, 4). From 1994 to 2024 the
  record was improved three times: 2,200, then 2,211, 2,286 and 2,331. Between 17 August and
  12 December 2026 it was improved ten times, by three people, and now stands at 2,702. Each
  of the last four steps came 4 to 12 days after the one before, and the latest added three
  vertices.
- **One contributor holds 72 of the 126 current records**, all set between August and
  14 December 2026.
- **How it is being done.** The site describes the current record for 54 of the 102 changed
  entries, and 52 of those descriptions say AI tools were used. Typical wording: "LLM-guided
  search over classical algebraic constructions, combined with local search and exact
  completion"; "all graphs were constructed using Claude Code and ChatGPT"; "The search
  programs were written and run by an AI assistant (Anthropic's Claude) under the author's
  direction". The maintainer used one too, for his own (10, 4) records.
- **Two kinds of gain.** Some records are new constructions: the (10, 5) record is a quotient
  of a finite geometry (the split Cayley hexagon H(9)), and (5, 3) = 76 is defined by a
  short list of rules on five points, with every permutation of the points as a symmetry.
  Others are small steps: take the current record graph, add a few vertices, and repair the
  diameter by switching edges.
- **The maintainer's own words.** The page offers "the June 2025 version of this table, from
  before AI use became widespread", and carries the warning "Table values will be updated as
  they arrive (it may take a few days)".
- **What did not move.** 24 entries are unchanged, among them all seven optimal ones and
  several old small records: (3, 5) = 70 from the 1980s, (4, 3) = 41 from 1992, and the
  diameter-2 entries for degrees 8, 9, 10, 12, 13 and 14.

### The neighbouring tables

The same question is asked for special kinds of graph, and the Combinatorics Wiki keeps
tables for them: bipartite graphs (table dated January 2012), Cayley graphs (September
2009), directed graphs (October 2008), and pages for vertex-transitive, arc-transitive,
circulant, planar and toroidal graphs. The pages I read (bipartite, Cayley,
vertex-transitive, directed) were last edited in January 2019 or February 2022, and two web
searches found no 2026 records for them. They look quiet, but nobody seems to be keeping
them up to date.

## Assessment

This is my own reading of the findings above.

- **A record here is within reach, and it will not last.** People working the way we would,
  with an AI assistant writing and running the searches, set these records every week. So a
  new record is a realistic goal. But entries are overtaken within days, and one contributor
  is improving dozens of entries a month.
- **It is a race, and it rewards volume.** The people ahead run their tools every day. That
  is the opposite of slow work in the background.
- **There is no quiet corner in the table.** I expected the very large entries, with 10^8 to
  10^10 vertices, to be where a big machine would count. Those were improved in November and
  December 2026 too.
- **What would last is hard.** A proof that one of the old small records is optimal would be
  a durable result. The gaps to the known upper bounds are wide, and those records have
  stood for thirty to forty years.
- **A correction.** When I proposed this problem I called it "active but not crowded". That
  was wrong. It rested on search results and on the January 2026 version of the table. The
  live table shows the opposite.

## Open options

Nothing here has been started.

- **A time-boxed attempt at a record.** Once the larger machine is available, pick a few
  entries, search for a fixed number of days, and submit whatever beats the table on that
  day. The aim would be an entry in the table's history, not a lasting record.
- **A neighbouring table.** Bipartite, Cayley or directed graphs. Quiet, but with no active
  keeper a record would need its own write-up to count, and the same crowd could arrive at
  any time.
- **Exact values for small cases.** For example, whether a graph with degree 3 and diameter
  5 can have more than 70 vertices. Open for about forty years.
- **Leave it here.** Keep this directory as a record of the frontier in December 2026, and
  choose a different problem.

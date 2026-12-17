# The degree–diameter problem: frontier check

Written 2026-12-17. This is a check of how far the problem has been taken, done in one
session by direct reading (the table's own pages, arXiv, two papers, a wiki). It is not a
full literature survey. Section 4 lists what was not checked.

Notation: N(Δ, D) is the largest order of a graph with maximum degree Δ and diameter at most
D, and M(Δ, D) = 1 + Δ + Δ(Δ − 1) + … + Δ(Δ − 1)^(D − 1) is the Moore bound.

## 1. How each claim was checked

| Label | Meaning |
|---|---|
| **read** | The statement was read in the source itself on 2026-12-17. |
| **via** | Reported by another source that was read. The original was not read. |
| **counted** | Counted or computed here from a source that was read. The table data are in [`../../data/record_table.csv`](../../data/record_table.csv). |

## 2. Sources

| Key | Source | How far it was read |
|---|---|---|
| Table | F. Comellas, "The (Degree, Diameter) Problem for Graphs", [web page](https://web.mat.upc.edu/francesc.comellas/delta-d/table_degree_diameter.html), last changed 2026-12-15 | The table, the list of updates since 1980 and the reference list |
| Desc | The nine pages behind the table's entries (`desc_g/desc_g2.html` to `desc_g10.html` on the same site), last modified between 2026-11-24 and 2026-12-15 | Searched by program for every current record; nine entries read |
| Co26 | F. Comellas, "Table of large graphs with given degree and diameter", [arXiv:2406.18994v2](https://arxiv.org/abs/2406.18994), 24 January 2026 | Whole paper |
| Data | F. Comellas, "Table of Large Degree/Diameter Graphs", Mendeley Data, version 11, [doi:10.17632/d75dzbjd4k](https://data.mendeley.com/datasets/d75dzbjd4k) | Description only; about 120 MB, not downloaded |
| LoSi08 | E. Loz, J. Širáň, "New record graphs in the degree-diameter problem", Australas. J. Combin. 41 (2008), 63–80. [PDF](https://ajc.maths.uq.edu.au/pdf/41/ajc_v41_p063.pdf) | Abstract, introduction, section 3 and the closing remarks |
| MiSi13 | M. Miller, J. Širáň, "Moore graphs and beyond: a survey of the degree/diameter problem", Electron. J. Combin., Dynamic Survey DS14, 2nd edition, 2013. [Journal page](https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS14) | Passages found by searching the text; not read through |
| Mi26 | R. Mizuno, "New lower bounds for the degree/diameter problem via interaction with a browser-accessible LLM", [arXiv:2606.15860](https://arxiv.org/abs/2606.15860), 14 June 2026 | Abstract |
| MathRSI | [github.com/lisresearchgroup/math-rsi](https://github.com/lisresearchgroup/math-rsi), cited on the table page as [Ma26] | Opening of the README |
| Wiki | Combinatorics Wiki, "The Degree/Diameter Problem" and its pages for general, bipartite, Cayley, vertex-transitive and directed graphs. [Main page](http://combinatoricswiki.org/wiki/The_Degree/Diameter_Problem) | The tables, their dates and the text on upper bounds |

## 3. Claims

### 3.1 The bound and where it is reached

| Claim | Source | Check |
|---|---|---|
| N(Δ, D) ≤ M(Δ, D); a graph reaching it is a Moore graph. | Co26, section 1; LoSi08 | read |
| The bound is reached only for D = 1, for Δ = 2, and for D = 2 with Δ = 3, 7 and possibly 57 (Hoffman and Singleton, 1960, for diameters 2 and 3). | LoSi08, introduction; MiSi13 | read |
| No Moore graph exists for Δ ≥ 3 and D ≥ 3 (Damerell; independently Bannai and Ito). | MiSi13 | read |
| A Moore graph of degree 57 would have 3,250 vertices. It cannot be vertex-transitive (Higman). Its automorphism group has order at most 375 if that order is odd and at most 110 if even (Mačaj, Širáň). | MiSi13 | read |
| N(3, 4) = 38: no graph of degree 3 and diameter 4 has defect 2 or 4 (Jørgensen) or 6 (Buset, 2000). | MiSi13 | read |
| N(6, 2) = 32, by computer generation (Molodtsov, 2006). | MiSi13 | read |
| For diameter 2, there is no graph of defect 2 with 5 < Δ < 50 (Conde, Gimbert). | MiSi13 | read |
| No graph has defect 1 when D = 2 and Δ ≠ 3 (Erdős, Fajtlowicz, Hoffman), or when Δ ≥ 3 and D ≥ 3 (Bannai and Ito; Kurosawa and Tsujii). No graph of degree 3 has defect 2 for D ≥ 4 (Jørgensen), and none of degree 4 has defect 2 for D ≥ 3 (Miller, Simanjuntak). | Wiki, general graphs | read |
| The table prints seven entries as optimal: (3, 2), (3, 3), (3, 4), (4, 2), (5, 2), (6, 2), (7, 2). | Table | read |
| Upper bounds listed for small open cases: 92 for (3, 5), 52 for (4, 3), 104 for (5, 3), 63 for (8, 2). The table holding them does not use every result quoted in the text of the same page: those give 91, 50 and 62 for (3, 5), (4, 3) and (8, 2). | Wiki, general graphs | read; counted |
| The record (8, 2) = 57 is from Delorme and Farhi (1984). (3, 5) = 70 is from von Conta (1983) and Alegre, Fiol, Yebra (1986). (4, 3) = 41 is from Allwright (1992). | Desc; Table; Co26 | read |

### 3.2 How the records were found before 2026

| Claim | Source | Check |
|---|---|---|
| In 1994 Dinneen and Hafner published a table up to degree 15 and diameter 10, with 48 new values from computer searches over Cayley graphs of semidirect products of (mostly) cyclic groups. | LoSi08, abstract | read |
| Loz and Širáň "substantially improved more than half of the values", by lifts ("voltage graphs") of quotients with at most four vertices, with voltage groups Z_m ⋊ Z_n and a random search that gives up on a group after a fixed number of attempts. | LoSi08, abstract and section 3 | read |
| Testing one candidate costs about (number of quotient vertices)² × (group order) steps. | LoSi08, section 3 | read |
| "Roughly half of the graphs in Table 1 correspond to Cayley graphs and voltage graphs based on a Cayley graph and have been found by computer methods". | Co26, section 1 | read |
| Twelve entries of the January 2026 table are Cayley graphs of Z_M ⋊ Z_N found by Comellas (dated January to June 2024 on the web page). | Co26, Table 1; Table | read; counted |
| Rodríguez and Canale set (9, 5), (6, 9) and (9, 8) in 2012. The reference is a master's thesis of 2013, "Búsquedas masivas de grafos de gran orden con grado y diámetro acotados". | Table; Co26 | read |
| Conder found (5, 5) = 648 in January 2026, in a search for optimal Cayley graphs of order less than 1000. | Co26, section 2.4; Table | read |

### 3.3 The table in January and in December 2026

| Claim | Source | Check |
|---|---|---|
| The values of January 2026 are those of Table 1 of Co26. | Co26 | read |
| The values of 15 December 2026 are those on the web page. | Table | read |
| 102 of the 126 entries differ. The median gain is 11%, the largest 153% at (10, 5). 24 entries are unchanged. | Table; Co26 | counted |
| Half of the December records are below 23% of the Moore bound. | Table | counted |
| The page's list of updates has 370 dated entries for 2026, from 22 people or teams: 1 in January, 1 in April, 5 in July, 48 in August, 77 in September, 113 in October, 63 in November and 62 up to 15 December. At least twelve are listed twice, so the README says "roughly 350". The counts were made by program from the page's text. | Table | counted |
| 72 of the 126 cells carry the colour of one contributor (D. Yugeswardeenoo), whose updates run from August to 14 December 2026. The next are R. Rajiv with 8 cells and N. Bhakar with 7. | Table | counted |
| History of (10, 4) as listed: 2,200 (Dinneen, Hafner, 1994), 2,211 (Hafner, 1997), 2,286 (Loz, 2006), 2,331 (Comellas, 2024), then in 2026: 2,485 (17 August), 2,556 (30 October), 2,557 (2 November), 2,566 and 2,612 (4 November), 2,614 (12 November), 2,629 (20 November), 2,632 (24 November), 2,699 (6 December), 2,702 (12 December). The ten records of 2026 are by Yugeswardeenoo (five), Comellas (four) and Rajiv (one). | Desc, diameter 4 | read |
| The description pages hold an entry matching the current table value for 78 of the 126 cells. The 48 without one all have diameter 6 or more. Of the 102 changed cells, 54 have a matching description, and 52 of those name an AI tool or say AI was used. | Desc | counted |
| Wording in those descriptions: "Results obtained by using a hybrid discovery framework in development: LLM-guided search over classical algebraic constructions, combined with local search and exact completion" (26 entries); "AI played a central role: all graphs were constructed using Claude Code and ChatGPT" (5 entries); "with the use of AI agentic coding systems" (6 entries). | Desc | read; counted |
| (10, 5) = 33,397 was obtained by R. Rajiv on 23 September 2026 "with the use of AI agentic coding systems", as a quotient of the incidence graph of the split Cayley hexagon H(9) by a duality of order four, with edges added. The entry it replaced, 14,047, was a Cayley graph of Z_11 ⋊ Z_1277 from August 2026. | Desc, diameter 5 | read |
| (5, 3) = 76 was obtained by M. de Messieres on 27 November 2026: "The search programs were written and run by an AI assistant (Anthropic's Claude) under the author's direction". The previous value, 72, was communicated by Exoo in 1998. | Desc, diameter 3 | read |
| (10, 4) = 2,702 was obtained by Comellas on 12 December 2026 "with the help of OpenAI GPT 6 Astra": "Added three vertices using targeted insertions followed by edge rematching by a guided local search." | Desc, diameter 4 | read |
| (15, 3) = 1,899 was "obtained from an earlier graph by adding vertices one at a time; after each insertion, edge switches restore the diameter". | Desc, diameter 3 | read |
| "View the June 2025 version of this table, from before AI use became widespread". | Table | read |
| "Warning: Table values will be updated as they arrive (it may take a few days). Details for the new updates will be available via each entry link around the 15th of each month." | Table | read |
| MathRSI describes itself as "a self-improving agent harness for mathematical discovery and proof" for Claude Code and Codex. | MathRSI | read |
| The 2026 record deposits are titled after their methods: Cayley graphs of metacyclic groups, coset graphs, orbit graphs, affine lifts, chart lifts, clique substitution, slack filling, edge pruning, generalised quadrangles and hexagons, folds of the split Cayley hexagon H(9). | Table, reference list | read (titles only) |
| A preprint of 14 June 2026 reports N(12, 5) ≥ 34,992 and N(16, 5) ≥ 147,456, from "a construction discovered through interaction with ChatGPT via its standard web interface" over about six days. Both have since been passed: the table has 43,740 and 172,032. | Mi26; Table | read |

### 3.4 The neighbouring tables

| Claim | Source | Check |
|---|---|---|
| The wiki lists versions of the problem for Cayley, circulant, bipartite, vertex-transitive, arc-transitive, planar and toroidal graphs, and for directed graphs. | Wiki, main page | read |
| Its tables are dated January 2012 (bipartite), September 2009 (Cayley and general) and October 2008 (directed). | Wiki | read |
| The pages were last edited on 18 February 2022 (main, general, bipartite, Cayley) and 3 January 2019 (vertex-transitive, directed). | Wiki | read |
| Two web searches on 2026-12-17 for 2026 records in the bipartite, Cayley, directed and mixed versions found none. | Web search | read |

## 4. What was not checked

- The 2026 record deposits themselves (Zenodo refused automated requests). None of the new
  graphs was downloaded or verified here.
- The description pages beyond a search by program and the nine entries read.
- The wiki pages for circulant, arc-transitive, planar and toroidal graphs, and the mixed
  and directed versions beyond one page.
- Whether anyone is working now on upper bounds or on proofs of optimality.
- MiSi13 beyond the passages listed above.
- The Wikipedia table of largest known graphs.

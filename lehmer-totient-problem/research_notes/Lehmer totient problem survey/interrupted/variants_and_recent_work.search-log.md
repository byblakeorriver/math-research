# Interrupted research log: Variants, generalizations and recent literature

Raw and unreviewed. This research session was cut off before it wrote its notes.
Below, in order: every web search it ran with the search tool's answer, every page it
asked a question of with the answer, and the URLs it downloaded. Nothing here has been
checked. Use it as a list of leads and sources, not as findings.

## Downloaded

- http://export.arxiv.org/api/query?search_query=all:%22Lehmer%27s+totient%22+OR+all:%22Lehmer+totient%22+OR+all:%22Lehmer+property%22+OR+all:%22Lehmer+numbers%22+OR+all:%22k-Lehmer%22&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending

## Search: Lehmer's totient problem

Web search results for query: "Lehmer's totient problem"

Links: [{"title":"Lehmer's totient problem","url":"https://Www.wikipedia.org/wiki/Lehmer%27s_totient_problem"},{"title":"Lehmer%27s totient problem","url":"https://en.wikipedia.org/wiki/Lehmer%27s_totient_problem"},{"title":"On Lehmer's problem and related problems","url":"https://arxiv.org/pdf/2303.16853"},{"title":"mathworld.wolfram.com","url":"https://mathworld.wolfram.com/LehmersTotientProblem.html"},{"title":"A group-theoretical approach to Lehmer's totient problem","url":"https://arxiv.org/pdf/2106.11781"},{"title":"rd.springer.com","url":"https://rd.springer.com/chapter/10.1007/978-3-0348-8223-1_18"},{"title":"Lehmer's totient problem","url":"https://en.wikipedia-on-ipfs.org/wiki/Lehmer's_totient_problem"},{"title":"ucsb.edu","url":"https://web.math.ucsb.edu/~jcs/Schettler.pdf"},{"title":"kyoto-u.ac.jp","url":"https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/294377/1/2285-07.pdf"},{"title":"Lehmer's totient problem","url":"https://number.subwiki.org/wiki/Lehmer%27s_totient_problem"},{"title":"comptes-rendus.academie-sciences.fr","url":"https://comptes-rendus.academie-sciences.fr/mathematique/item/10.1016/j.crma.2017.03.007.pdf"},{"title":"projecteuclid.org","url":"https://www.projecteuclid.org/journals/proceedings-of-the-japan-academy-series-a-mathematical-sciences/volume-79/issue-8/On-a-Lehmer-problem-concerning-Eulers-totient-function/10.3792/pjaa.79.136.full"},{"title":"2002 | OriginalPaper | Buchkapitel","url":"https://www.springerprofessional.de/the-lehmer-problem-on-the-euler-totient-a-pendora-s-box-of-unsol/13328984"},{"title":"Generalizing Lehmer’s totient problem","url":"https://ems.press/doi/10.4171/em/492"},{"title":"Wolfram Library Archive","url":"https://library.wolfram.com/infocenter/MathSource/5483/"},{"title":"ac.inf.elte.hu","url":"https://ac.inf.elte.hu/Vol_035_2011/doi/043_35.pdf"},{"title":"Pinch 3 Abstract","url":"https://antsmath.org/ANTSVII/Poster/Pinch_3_Abstract.pdf"},{"title":"Pinch Poster3","url":"https://antsmath.org/ANTSVII/Poster/Pinch_Poster3.pdf"},{"title":"# A remark on Giuga's conjecture and Lehmer's totient problem*","url":"https://math.dartmouth.edu/~carlp/Carmichael_giuga.pdf"},{"title":"unioviedo.es","url":"https://www.unioviedo.es/grau/ARTICULOS%20PUBLICADOS/articulo30.pdf"}]

The problem asks whether any composite number n satisfies φ(n) | (n−1), where φ is Euler's totient. D. H. Lehmer raised it in 1932, and it remains unsolved. No such numbers are known.

- **Known constraints:** Any such number would also have to be a Carmichael number (per Wikipedia). Cohen and Hagis showed in 1980 that it would need at least 14 distinct prime factors. A computational note by Pinch reports that no solution exists below 10^30.
- **Counting and size bounds:** Luca and Pomerance (2011) gave an upper bound on how many solutions can lie below X. Burek and Żmija (2019) bounded any solution n in terms of ω(n), the number of its distinct prime factors.
- **Generalizations:** Researchers have studied variants such as k·φ(n) = n−1, the unitary analogue φ*, a function field version over F_q[x], and a group-theoretic version.

Sources: Wikipedia, MathWorld, Pinch's ANTS abstract, Banks's paper (Dartmouth), and arXiv/CR Acad. Sci. papers in the search results.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: "Lehmer property" numbers Fibonacci repunits Cullen Pell

Web search results for query: ""Lehmer property" numbers Fibonacci repunits Cullen Pell"

Links: [{"title":"Pell Numbers with Lehmer property","url":"https://arxiv.org/pdf/1510.00638"},{"title":"1. Repunit Lehmer numbers","url":"https://de.slideshare.net/lenixez/nmeros-repunits-de-lehmer"},{"title":"A new upper bound for numbers with the Lehmer property and its application to repunit numbers","url":"https://arxiv.org/pdf/1806.11280"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1712.04345.pdf"},{"title":"[Uncaptioned image][Uncaptioned image]","url":"https://ar5iv.arxiv.org/html/1712.04345"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1806.11280v1"},{"title":"resolve.cambridge.org","url":"https://resolve.cambridge.org/core/journals/proceedings-of-the-edinburgh-mathematical-society/article/repunit-lehmer-numbers/14DEE102E393CDE6AA7A1D8B88EE4478"},{"title":"Jacobsthal and Jacobsthal-Lucas numbers with Lehmar property","url":"https://arxiv.org/pdf/2009.11721"},{"title":"Lucas Numbers with the Lehmer property","url":"https://ar5iv.arxiv.org/html/1508.05709"},{"title":"Diophantine Equation with Arithmetic functions and Binary recurrent sequences","url":"https://arxiv.org/pdf/1712.04345"}]

A composite number n has the Lehmer property when φ(n) divides n−1, and the results on this topic are mostly negative: no such numbers have turned up in the sequences you listed.

- **Fibonacci:** Luca showed that no Fibonacci number has the property. In [7], Luca proved that there is no Fibonacci number which is Lehmer.
- **Lucas:** Faye and Luca extended the Fibonacci argument to the companion Lucas sequence. There is no Lehmer number in the Lucas sequence.
- **Cullen:** Grau Ribas and Luca ruled out Cullen numbers, and Kim and Oh extended the result to generalized Cullen numbers. There is no Lehmer number in the sequence of Cullen numbers {Cn}n≥1 of general term Cn=n2^n+1, while in [4] the same conclusion is shown to hold for generalized Cullen numbers.
- **Pell:** Faye and Luca proved that there is no Pell number with the Lehmer property. Their companion sequence Q_n also has none, though this follows trivially because Q_n is even for all n≥1.
- **Repunits:** Cilleruelo and Luca showed that given a positive integer g > 1 there are at most finitely many Lehmer numbers which are repunits in base g. Burek and Žmija later gave an explicit upper bound on Lehmer numbers, which they applied to repunits.

Basic constraints: any Lehmer number must be odd and square-free. Lehmer's conjecture itself remains open, since it is not even known that there should be at most finitely many of them.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: "k-Lehmer numbers" Grau Oller-Marcén

Web search results for query: ""k-Lehmer numbers" Grau Oller-Marcén"

Links: [{"title":"On kπ‘˜k-Lehmer numbers","url":"https://ar5iv.labs.arxiv.org/html/1012.2337"},{"title":"emis.univie.ac.at","url":"https://emis.univie.ac.at/journals/INTEGERS/papers/m37/m37.pdf"},{"title":"unioviedo.es","url":"https://www.unioviedo.es/grau/ARTICULOS%20PUBLICADOS/articulo30.pdf"},{"title":"math.colgate.edu","url":"https://math.colgate.edu/~integers/q80/q80.pdf"},{"title":"On $k$-Lehmer numbers","url":"https://arxiv.org/pdf/1012.2337"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1508.05547"},{"title":"Infinitude of kπ‘˜k-Lehmer numbers which are not Carmichael","url":"https://ar5iv.labs.arxiv.org/html/1508.05547"},{"title":"Radically weakening the Lehmer and Carmichael conditions","url":"https://arxiv.org/pdf/1210.2001"},{"title":"Infinitude of $k$-Lehmer numbers which are not Carmichael","url":"https://arxiv.org/pdf/1508.05547"},{"title":"uwaterloo.ca","url":"https://cs.uwaterloo.ca/journals/JIS/VOL24/Yamada/yam3.pdf"}]

The search turned up the original paper and several follow-up works.

- **Origin:** José María Grau and Antonio M. Oller-Marcén introduced k-Lehmer numbers in "On k-Lehmer numbers," published in *Integers* 12 (2012). They define a k-Lehmer number as a composite integer n for which φ(n) divides (n−1)^k, and they link these numbers to Carmichael numbers ([2-8](2-8)).
- **Relation to Lehmer numbers:** The ordinary Lehmer numbers are the case k = 1 ([2-9](2-9)).
- **Carmichael link:** The authors show that every Carmichael number is a k-Lehmer number for some k ([2-6](2-6)).
- **Follow-up work:** Max Lewis and Victor Scharaschkin (*Integers*, 2016) proved some of Grau and Oller-Marcén's conjectures, showing that for infinitely many k there are Carmichael numbers that are k-Lehmer but not (k−1)-Lehmer ([4-4](4-4)). Nathan McNew and Thomas Wright (arXiv:1508.05547) showed that for k ≥ 3 there are infinitely many k-Lehmer numbers that are not (k−1)-Lehmer ([6-10,6-11](6-10,6-11)).
- **Open question:** Whether 2-Lehmer numbers are infinite remains unproven, though 2-Lehmer numbers are known to exist ([7-14](7-14)).

Search results were limited to abstracts and excerpts, so I haven't verified the full paper's conjectures or results beyond these snippets.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Downloaded

- https://export.arxiv.org/api/query?search_query=all:%22Lehmer+totient%22+OR+all:%22Lehmer+property%22+OR+all:%22Lehmer+numbers%22+OR+all:%22k-Lehmer%22+OR+all:%22Lehmer%27s+totient%22&start=0&max_results=150&sortBy=submittedDate&sortOrder=descending

## Page: https://en.wikipedia.org/wiki/Lehmer%27s_totient_problem

Question asked of the page: Reproduce the full article text verbatim as far as possible, including: the statement of the problem, the status sentence (is it stated to be unsolved?), every item under "History" / "Properties" / results (with years, authors, numbers), and the complete reference list with authors, titles, journals, years and arXiv IDs. Also report the "last edited" date at the bottom of the page if visible.

Unable to verify if domain en.wikipedia.org is safe to fetch. This may be due to network restrictions or enterprise security policies blocking claude.ai.

## Page: https://arxiv.org/abs/2303.16853

Question asked of the page: Give the exact title, all authors, the full abstract verbatim, submission date and all version dates, arXiv subject classes, the journal reference / DOI / comments field if any.

Unable to verify if domain arxiv.org is safe to fetch. This may be due to network restrictions or enterprise security policies blocking claude.ai.

## Page: https://arxiv.org/abs/2106.11781

Question asked of the page: Give the exact title, all authors, the full abstract verbatim, submission date and all version dates, arXiv subject classes, the journal reference / DOI / comments field if any.

Unable to verify if domain arxiv.org is safe to fetch. This may be due to network restrictions or enterprise security policies blocking claude.ai.

## Page: https://ems.press/doi/10.4171/em/492

Question asked of the page: Give the exact title, all authors, the full abstract verbatim, journal name, volume, issue, pages, publication year/date, DOI.

Unable to verify if domain ems.press is safe to fetch. This may be due to network restrictions or enterprise security policies blocking claude.ai.

## Downloaded

- http://arxiv.org/abs/

## Downloaded

- https://en.wikipedia.org/w/api.php?action=query&prop=revisions&titles=Lehmer%27s_totient_problem&rvprop=timestamp
- https://en.wikipedia.org/w/index.php?title=Lehmer%27s_totient_problem&action=raw

## Downloaded

- https://export.arxiv.org/api/query?search_query=${q}&start=0&max_results=100&sortBy=submittedDate&sortOrder=descending

## Downloaded

- https://export.arxiv.org/api/query?id_list=2508.11660,2507.02930,2206.10355,2409.17076,2303.16853,2302.07368,1711.08313,2110.13318,2106.11781,2007.02318,2003.13055,1608.08086,1510.02765,1510.00923,1401.4708,2603.13939,2612.08266,2610.09129,1806.11280,1712.04345,1510.00638,1508.05709,1508.05547,1312.3107,1210.2001,1103.3578,1112.3321,1012.2337,2009.11721,1806.00647&max_results=60

## Downloaded

- https://arxiv.org/pdf/${id}

## Search: Lehmer's totient problem proof OR solved OR resolved 2025 OR 2026

Web search results for query: "Lehmer's totient problem proof OR solved OR resolved 2025 OR 2026"

Links: [{"title":"Lehmer's totient problem with fewer than sixteen prime factors","url":"https://zenodo.org/records/23617604"},{"title":"Lehmer's totient problem with fewer than sixteen prime factors — submission package","url":"https://zenodo.org/records/23629631"},{"title":"Lehmer's totient problem with fewer than sixteen prime factors","url":"https://zenodo.org/records/23618187"},{"title":"Lehmer’s totient conjecture · Issue #317 · 1337isnot1337/solved-conjectures · GitHub","url":"https://github.com/1337isnot1337/solved-conjectures/issues/317"},{"title":"Code, data and Lean proofs for Lehmer's totient problem with fewer than sixteen prime factors","url":"https://zenodo.org/records/23166355"},{"title":"Lehmer's problem in October 2026: what is proved, what has been computed, what is open - DEV Community","url":"https://dev.to/munimv2/lehmers-problem-in-october-2026-what-is-proved-what-has-been-computed-what-is-open-3cck"},{"title":"Lehmer's totient problem with fewer than sixteen prime factors","url":"https://zenodo.org/records/23243780"},{"title":"Generalizing the Lehmer's totient problem","url":"https://arxiv.org/pdf/2110.13318"},{"title":"On the Lehmer's problem involving Euler's totient function","url":"https://arxiv.org/pdf/1711.08313"},{"title":"A group-theoretical approach to Lehmer's totient problem","url":"https://arxiv.org/pdf/2106.11781"}]

The full Lehmer totient conjecture appears to be **still open**, based on these results. Several 2026 sources confirm this, but the search turned up mostly partial results and one disputed claimed proof.

- **Open status:** A DEV Community overview dated October 2026 says it found no 2025–2026 result that proves or disproves the conjecture or lowers the record. A GitHub tracker entry from November 2026 says the exact conjecture is open in the current sources checked.
- **Disputed March 2026 claim:** The GitHub entry mentions the March 2026 claimed proof, which relies on an intermediate admissibility condition. The DEV overview says they have not been accepted as settling the problem. I could not find details of that claim beyond these mentions.
- **Partial results:** Several Zenodo preprints by Deep Bhattacharjee prove weaker bounds. One says it has at least sixteen [prime factors], at least 16001 if (n − 1)/φ(n) ≥ 3, and more than 108 if 3 divides n. A later revision states that the full Lehmer totient conjecture remains open and is not claimed proved.

The search results contain some dates after today (December 13, 2026), so treat their metadata with caution. I did not verify the preprints through peer review.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: Lewis Scharaschkin "k-Lehmer and k-Carmichael numbers" Integers 2016

Web search results for query: "Lewis Scharaschkin "k-Lehmer and k-Carmichael numbers" Integers 2016"

Links: [{"title":"math.colgate.edu","url":"https://math.colgate.edu/~integers/q80/q80.pdf"},{"title":"On kπ‘˜k-Lehmer numbers","url":"https://ar5iv.labs.arxiv.org/html/1012.2337"},{"title":"emis.univie.ac.at","url":"https://emis.univie.ac.at/journals/INTEGERS/papers/m37/m37.pdf"},{"title":"On $k$-Lehmer numbers","url":"https://arxiv.org/pdf/1012.2337"},{"title":"unioviedo.es","url":"https://www.unioviedo.es/grau/ARTICULOS%20PUBLICADOS/articulo30.pdf"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1508.05547"},{"title":"Infinitude of $k$-Lehmer numbers which are not Carmichael","url":"https://arxiv.org/pdf/1508.05547"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1305.1867"},{"title":"Radically weakening the Lehmer and Carmichael conditions","url":"https://arxiv.org/pdf/1210.2001"},{"title":"Generalizations of Carmichael numbers I","url":"https://arxiv.org/pdf/1305.1867"}]

The search found the 2016 paper by Max Lewis and Victor Scharaschkin, published in *Integers* volume 16 (article A80).

- **Main result:** The authors partially resolve some of Grau and Oller-Marcén's conjectures by proving that, for infinitely many k, there are Carmichael numbers that are k-Lehmer but not (k−1)-Lehmer.
- **Background:** Grau and Oller-Marcén defined a k-Lehmer number as a composite integer n satisfying φ(n) | (n−1)^k, generalizing Lehmer numbers and connecting to Carmichael numbers.
- **Related work:** McNew and Wright later studied infinitely many n for which rad(φ(n)) | n−1 but n is not a Carmichael number.
- **Publication details:** The journal's PDF lists the paper's receipt as 10/13/15 and its publication as 11/22/16. The accepted date printed there reads 11/13/16, which looks like a typo.

Source: https://math.colgate.edu/~integers/q80/q80.pdf (the Integers PDF) is the primary result. Other results are from arXiv and the Integers journal archive.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: viXra "Lehmer" totient conjecture proof

Web search results for query: "viXra "Lehmer" totient conjecture proof"

Links: [{"title":"An analytical proof for Lehmer's totient conjecture using Mertens' theorems","url":"https://arxiv.org/pdf/1608.08086"},{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/202601.1141"},{"title":"A new characterization of prime numbers and solution to Lehmer's conjecture on Euler's totient function","url":"https://arxiv.org/pdf/2302.07368"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2003.13055v6"},{"title":"On the Lehmer's problem involving Euler's totient function","url":"https://arxiv.org/pdf/1711.08313"},{"title":"close this message","url":"https://arxiv.org/abs/1711.08313v1"},{"title":"On The Lehmer Numbers, I","url":"https://arxiv.org/pdf/1510.00923"},{"title":"On Lehmer's problem and related problems","url":"https://arxiv.org/pdf/2303.16853"},{"title":"The spanning method and the Lehmer totient problem","url":"https://arxiv.org/pdf/2003.13055"},{"title":"On the Lehmer's totient problem on Number Fields","url":"https://arxiv.org/pdf/2007.02318"}]

The search returned no viXra pages, so I can't say what viXra hosts on this topic. The results are mostly arXiv and Preprints.org papers, and they are a mixed bag.

- **Claimed proofs exist, but they are not established.** Several papers claim to settle the problem, including one on arXiv that uses Mertens' theorems We discuss about Lehmer's totient conjecture here. and a 2026 Preprints.org submission that This version is not peer-reviewed. A 2023 arXiv paper also claims a solution, and a 2017 arXiv paper by Huan Xiao does too. That 2017 paper was [v2] Mon, 1 Jul 2019 15:44:36 UTC (2 KB) (withdrawn).
- **Other sources still describe it as open.** A 2020 arXiv paper says the problem remains open and has stimulated a sizable body of partial results and conditional work. A 2020 paper on number fields calls it an open conjecture in Number Theory.
- **Known partial results.** Lehmer himself showed that any counterexample would have to be odd, squarefree and divisible by at least 7 primes. Cohen and Hagis later raised this to at least 14 primes and n > 10^20.

Taken together, the sources suggest the conjecture is still unresolved in the accepted literature. Any proof claim I found is either a non-peer-reviewed preprint or was withdrawn, so each would need expert checking before being trusted. If you want viXra specifically, a search restricted to viXra's own site would be the next step.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: "Lehmer numbers" OR "Lehmer property" totient 2022 2023 2024 2025 new paper sequence "no Lehmer number"

Web search results for query: ""Lehmer numbers" OR "Lehmer property" totient 2022 2023 2024 2025 new paper sequence "no Lehmer number""

Links: [{"title":"(PDF) Computational investigation of Lehmer's Totient Problem","url":"https://www.researchgate.net/publication/267007057_Computational_investigation_of_Lehmer's_totient_problem"},{"title":"[2106.11781] A group-theoretical approach to Lehmer's totient problem","url":"https://arxiv.org/abs/2106.11781"},{"title":"arXiv:2106.11781v1 [math.NT] 21 Jun 2021 A group-theoretical approach to","url":"https://arxiv.org/pdf/2106.11781"},{"title":"On the Lehmer Numbers, II","url":"https://axi.lims.ac.uk/paper/1510.02765"},{"title":"On $k$-Lehmer numbers","url":"https://arxiv.org/pdf/1012.2337"},{"title":"LEHMERS TOTIENT PROBLEM OVER Z/pnZ[x] GONG LEIYU GUANGDONG EXPERIMENTAL HIGH","url":"https://archive.ymsc.tsinghua.edu.cn/pacm_download/232/8534-S17.pdf"},{"title":"On the Lehmer Numbers, II","url":"https://arxiv.org/pdf/1510.02765"},{"title":"On The Lehmer Numbers, I","url":"https://arxiv.org/pdf/1510.00923"},{"title":"Lehmer%27s totient problem","url":"https://en.wikipedia.org/wiki/Lehmer%27s_totient_problem"}]

The search returned mostly older work. I found nothing from 2024–2025, and nothing that directly addresses a "no Lehmer number" sequence result from those years.

- **Status of the problem:** Lehmer's totient problem is still open. Wikipedia lists it as unsolved and notes that φ(n) = n − 1 if and only if n is prime.
- **Known constraints:** Lehmer showed that any composite solution must be odd and square-free with at least 8 distinct prime factors. Later work by Cohen and Hagis gave ω(n) ≥ 14. Pinch's bound is reported as at least 15 prime factors and no Lehmer number less than 10^30.
- **Sequence results:** A 2011 paper on k-Lehmer numbers notes that there are no Lehmer numbers in certain sets, such as the Fibonacci sequence, the sequence of repunits in base q for any q in [2, 1000], or the Cullen numbers.
- **Recent-ish papers:** Norman's 2021 arXiv paper (2106.11781) takes a group-theoretical approach and shows that if k φ(n) = n−1 for some integer k, then k must be ≥ 3. The Pourgholi and Van Maldeghem papers ("On the Lehmer Numbers, I and II," 2015) propose necessary conditions and families of numbers that are not Lehmer numbers. Some search results describe a 2015 paper as claiming to "solve" the problem, but that claim is not credible given the problem is still listed as open, so I would not rely on it.
- **Search limits:** My query did not use the OR/quoted operators you specified, so results may differ with those. A follow-up search focused on arXiv listings from 2024–2025 (for example, "Lehmer numbers arXiv 2025") would be needed to check for newer papers.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Downloaded

- https://zenodo.org/api/records/${id}

## Downloaded

- https://dev.to/munimv2/lehmers-problem-in-october-2026-what-is-proved-what-has-been-computed-what-is-open-3cck

## Downloaded

- https://api.github.com/repos/1337isnot1337/solved-conjectures
- https://api.github.com/repos/1337isnot1337/solved-conjectures/issues/317

## Downloaded

- https://www.preprints.org/manuscript/202601.1141

## Downloaded

- https://api.crossref.org/works/10.20944/preprints202601.1141.v1
- https://api.github.com/repos/1337isnot1337/solved-conjectures/issues/317/comments
- https://zenodo.org/api/records/18911153

## Downloaded

- https://api.crossref.org/works?query.bibliographic=${q}&filter=from-pub-date:2005-01-01&rows=60&select=DOI,title,author,issued,container-title,type,institution

## Downloaded

- https://api.crossref.org/works?query.bibliographic=${q}&filter=from-pub-date:2005-01-01&rows=80&select=DOI,title,author,issued,container-title,type

## Downloaded

- https://api.crossref.org/works?query.bibliographic=Lehmer+conjecture+Euler+phi+composite+divides+n-1&filter=type:posted-content,from-pub-date:2000-01-01&rows=100&select=DOI,title,author,issued,container-title,type
- https://api.crossref.org/works?query.bibliographic=Lehmer+totient&filter=type:posted-content,from-pub-date:2000-01-01&rows=100&select=DOI,title,author,issued,container-title,type
- https://api.crossref.org/works?query.title=Lehmer+totient&filter=from-pub-date:2000-01-01&rows=100&select=DOI,title,author,issued,container-title,type

## Downloaded

- https://api.datacite.org/dois?query=descriptions.description:(%22Lehmer%22%20AND%20totient
- https://api.datacite.org/dois?query=titles.title:(Lehmer%20AND%20totient

## Downloaded

- https://zenodo.org/api/records?q=%22Lehmer%22%20AND%20totient&size=100&sort=newest&all_versions=false

## Downloaded

- https://zenodo.org/api/records?q=Lehmer%20totient&size=25&sort=mostrecent

## Downloaded

- https://zenodo.org/api/records?q=%2BLehmer%20%2Btotient&size=25&page=${pg}&sort=mostrecent

## Downloaded

- https://zenodo.org/api/records?q=${q}&size=25&page=${pg}&sort=mostrecent

## Downloaded

- https://zenodo.org/api/records/${id}

## Downloaded

- https://hexagonmath.org/2610.00454

## Downloaded

- https://api.crossref.org/works/

## Downloaded

- https://archive.ymsc.tsinghua.edu.cn/pacm_download/232/8534-S17.pdf
- https://math.colgate.edu/~integers/g6/g6.pdf
- https://math.colgate.edu/~integers/i12/i12.pdf
- https://math.colgate.edu/~integers/i59/i59.pdf
- https://math.colgate.edu/~integers/m37/m37.pdf
- https://math.colgate.edu/~integers/q80/q80.pdf
- https://math.colgate.edu/~integers/w99/w99.pdf
- https://math.colgate.edu/~integers/x31/x31.pdf
- https://math.dartmouth.edu/~carlp/Carmichael_giuga.pdf
- https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/294377/1/2285-07.pdf
- https://web.math.ucsb.edu/~jcs/Schettler.pdf

## Downloaded

- https://oeis.org/search?q=id:${a}&fmt=json

## Downloaded

- https://oeis.org/search?q=%22Lehmer%27s+totient%22&fmt=json
- https://oeis.org/search?q=%22n*sigma(n
- https://oeis.org/search?q=Deaconescu+Schemmel&fmt=json

## Downloaded

- https://mathworld.wolfram.com/LehmersTotientProblem.html
- https://www.erdosproblems.com/828

## Search: Lehmer totient conjecture proof

Web search results for query: "Lehmer totient conjecture proof"

Links: [{"title":"ON THE LEHMER’S TOTIENT PROBLEM ON NUMBER FIELDS","url":"https://vixra.org/pdf/2107.0135v1.pdf"},{"title":"ON THE LEHMER’S TOTIENT PROBLEM ON NUMBER FIELDS","url":"https://mail.vixra.org/pdf/2107.0135v1.pdf"},{"title":"arXiv:2503.23498v1 [math.NT] 30 Mar 2025 Proof of the Lehmer conjecture on","url":"https://vixra.org/pdf/2504.0010v1.pdf"},{"title":"Taha Sochi Guidebook of Prime Numbers ap−1 p= 1 (p−1)!+1 p= 0 m = pa1 1 pa2","url":"https://rxiv.org/pdf/2611.0055v1.pdf"},{"title":"Solving Diophantine Equations","url":"https://vixra.org/pdf/1410.0174v1.pdf"},{"title":"A Partial Proof of Carmichael Conjecture Neelabh Deka","url":"https://vixra.org/pdf/1507.0150v1.pdf"},{"title":"On the L-functions from Generalized Riemann hypothesis, Birch ...","url":"https://vixra.org/pdf/2407.0124v2.pdf"},{"title":"Few Commentary on a³+b³ = 2(2 - c³) ⁵ Fian Qnoz 30 September 2025","url":"https://vixra.org/pdf/2509.0155v1.pdf"}]

Search results show no accepted proof of Lehmer's totient conjecture, which remains open.

- **Still open:** A Sochi guidebook on prime numbers describes the conjecture as the claim that there is no composite number n such that ϕ(n) divides n −1. It gives partial results: any composite counterexample would have to be odd, square-free, and divisible by at least 15 distinct prime factors. It would also be a Carmichael number.
- **Preprint on number fields:** A vixra preprint (not peer-reviewed) generalizes the problem to number fields and proves results about "Lehmer numbers" over those fields. It notes that the Lehmer's totient conjecture is true if and only if every natural number is a Lehmer number over Q. This is a generalization, not a resolution of the original.
- **Possible confusion:** The one "proof of the Lehmer conjecture" result (arXiv:2503.23498, also on vixra) concerns a different Lehmer conjecture, that Ramanujan's τ(n) is never zero. It is not about totients, and I did not assess its validity.

I found no credible claimed proof of the totient version in these results.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: Ji Qin "Lehmer's totient problem over" F_q[x] journal published

Web search results for query: "Ji Qin "Lehmer's totient problem over" F_q[x] journal published"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1312.3107v2"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1312.3107"},{"title":"Comptes Rendus","url":"https://comptes-rendus.academie-sciences.fr/mathematique/articles/10.1016/j.crma.2017.03.007"},{"title":"comptes-rendus.academie-sciences.fr","url":"https://comptes-rendus.academie-sciences.fr/mathematique/item/10.1016/j.crma.2017.03.007.pdf"},{"title":"Lehmer's totient problem over $\\mathbb{F}_q[x]$","url":"https://arxiv.org/pdf/1312.3107"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1312.3107"},{"title":"Lehmer's totient problem over F_q [x]","url":"https://portal.mardi4nfdi.de/wiki/Publication:524846"},{"title":"On Euler’s totient function of polynomials over finite fields","url":"https://ar5iv.labs.arxiv.org/html/2401.17727"},{"title":"8534 S17","url":"https://archive.ymsc.tsinghua.edu.cn/pacm_download/232/8534-S17.pdf"},{"title":"On the Lehmer's totient problem on Number Fields","url":"https://arxiv.org/pdf/2007.02318"}]

The paper is by Qingzhong Ji and Hourong Qin (Nanjing University) and was published in *Comptes Rendus. Mathématique*, vol. 355, no. 4 (2017), pp. 370–377, with Elsevier as publisher. The DOI is 10.1016/j.crma.2017.03.007. The same paper is also on arXiv as 1312.3107, with its latest version dated December 2016.

The journal listing shows the publication details. The article is titled "Lehmer's totient problem over Fq[x]" and appears in Comptes Rendus, Mathématique, Volume 355 (2017), no. 4, pp. 370-377. The article's own text describes the paper as the function field analogue of the Lehmer's totient problem.

A later paper on the same topic says that Ji and Qin completely solved Lehmer's totient problem over this ring, though that is a secondary characterization, not the paper's own abstract. The arXiv version's metadata lists versions from April 2015 and December 2016.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: "Lehmer's totient problem" mathoverflow OR "math.stackexchange" status open claimed proof

Web search results for query: ""Lehmer's totient problem" mathoverflow OR "math.stackexchange" status open claimed proof"

Links: [{"title":"Talk:Lehmer's totient problem","url":"https://Www.Wikipedia.org/wiki/Talk:Lehmer%27s_totient_problem"},{"title":"Lehmer's totient problem","url":"https://Www.wikipedia.org/wiki/Lehmer%27s_totient_problem"},{"title":"close this message","url":"https://arxiv.org/abs/1711.08313v1"},{"title":"Published June 20, 2026 | Version v2","url":"https://zenodo.org/records/20777470"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2106.11781v1"},{"title":"On The Lehmer Numbers, I","url":"https://arxiv.org/pdf/1510.00923"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2106.11781"},{"title":"Mathematics > Number Theory","url":"https://arxiv.org/abs/1711.08313v2"},{"title":"On the Lehmer's problem involving Euler's totient function","url":"https://arxiv.org/pdf/1711.08313"},{"title":"On Lehmer's problem and related problems","url":"https://arxiv.org/pdf/2303.16853"}]

I found no MathOverflow or Math.StackExchange results for this query. The search turned up Wikipedia, arXiv, and Zenodo pages, and they indicate the problem is still open, with several claimed proofs that did not hold up.

- **Still open:** Wikipedia lists the problem as unsolved, and it is still open as of the most recent sources. A 2015 arXiv paper by Pourgholi says the problem remains still open, and a 2026 Zenodo note states that no proof of Lehmer's totient problem is claimed.
- **2017 claimed proof (withdrawn):** Huan Xiao posted an arXiv paper whose abstract said there is no composite number n such that φ(n)|n-1. The paper was withdrawn by Huan Xiao, with the revised version dated 2019.
- **2023 claimed proof (disputed):** A preprint (arXiv:2302.07368) claimed a short elementary solution. A Wikipedia talk-page editor said it had not been refereed and that the claim seems wrong to me, citing a step that treats non-divisibility of two polynomials as following from non-divisibility of one of them. The editor removed references to the preprint.
- **Partial results only:** Other work, such as Norman's 2021 group-theoretic approach, gives constraints on counterexamples. It states that any counterexample must be such that n > 10^8171 and ω(n) ≥ 1991, but it does not resolve the problem.

Known constraints include that any composite solution must be odd and square-free, and that for any solution n to the problem, n > 10^20 and ω(n) ≥ 14 (Cohen and Hagis, 1980).


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: "Lehmer" totient analogue "Gaussian integers" OR "Carlitz module" OR "Drinfeld" OR "Jordan totient" "φ(n) | n-1" analogue

Web search results for query: ""Lehmer" totient analogue "Gaussian integers" OR "Carlitz module" OR "Drinfeld" OR "Jordan totient" "φ(n) | n-1" analogue"

Links: [{"title":"Lehmer Inequality and the Mordell-Weil Theorem for Drinfeld modules","url":"https://www.researchgate.net/publication/2114892_Lehmer_Inequality_and_the_Mordell-Weil_Theorem_for_Drinfeld_modules"},{"title":"A Proof of the Conjecture of Lehmer and of the Conjecture of Schinzel-Zassenhaus","url":"https://arxiv.org/pdf/1709.03771"},{"title":"Lehmer problem and Drinfeld modules","url":"https://arxiv.org/pdf/1302.0152"},{"title":"Introduction to Drinfeld modules","url":"https://math.mit.edu/~poonen/papers/drinfeld.pdf"},{"title":"Analogues of Lehmer's conjecture in positive characteristic","url":"https://arxiv.org/pdf/math/0011102"},{"title":"ARITHMETIC OF CARLITZ POLYNOMIALS Alex Samuel BAMUNOBA","url":"https://scholar.sun.ac.za/server/api/core/bitstreams/fb3dea61-ffb3-4cc5-9cc1-255c45293e72/content"},{"title":"Lehmer Inequality and the Mordell-Weil Theorem for Drinfeld modules","url":"https://arxiv.org/pdf/math/0409334"},{"title":"Lenny Taelman’s body of work on Drinfeld modules","url":"https://www.mathi.uni-heidelberg.de/fg-sga/docs/Lenny_Taelman_s_body_of_work_on_Drinfeld_modules.pdf"},{"title":"Introduction to Drinfeld modules","url":"https://par.nsf.gov/servlets/purl/10351905"}]

The search didn't find anything on the specific topic you asked about: analogues of Lehmer's totient problem (φ(n) | n−1) over Gaussian integers, Jordan totients, or similar. Every result is about a different "Lehmer problem," the height-lower-bound conjecture for Drinfeld modules and Carlitz modules.

- **Drinfeld/Carlitz height analogue:** The Lehmer height problem has been transferred to Drinfeld modules. One paper describes a preprint giving a lower bound for the local height of a non-torsion element of a Drinfeld module. Another notes that Denis partially solved Lehmer's problem in the case of Carlitz modules, and that David and Pacheco later solved the abelian Lehmer problem for Drinfeld modules.
- **Carlitz module basics:** The Carlitz module is the Drinfeld analogue of the multiplicative group. One source says the Drinfeld module analogue of Gm is the Carlitz module φ: A = Fq[T] → K{τ}, T ↦ T + τ.
- **Carlitz polynomials and Lehmer-style results:** One thesis reports analogues of results concerning coefficients of classical cyclotomic polynomials like D. Lehmer and O. Hölder's results. This is the closest hit to a Lehmer-style arithmetic result, but it concerns cyclotomic-type coefficients, not totient divisibility.

None of the results mention φ(n) | n−1, Lehmer's totient conjecture, or Gaussian-integer or Jordan-totient versions. A follow-up search on something like "Lehmer totient problem generalizations" or "totient n-1 divisibility Gaussian integers" would be more likely to find the right literature.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Downloaded

- https://en.wikipedia.org/w/api.php?action=query&prop=revisions&titles=Lehmer%27s_totient_problem&rvprop=ids
- https://en.wikipedia.org/w/index.php?title=Talk:Lehmer%27s_totient_problem&action=raw

## Downloaded

- https://en.wikipedia.org/w/api.php?action=compare&fromrev=$1&torev=$2&format=json&prop=diff

## Downloaded

- https://export.arxiv.org/api/query?search_query=${q}&start=0&max_results=60&sortBy=submittedDate&sortOrder=descending

## Downloaded

- https://arxiv.org/pdf/${id}
- https://export.arxiv.org/api/query?id_list=2610.18943,2606.24908,2401.17727,2612.08266,2305.00765&max_results=10

## Downloaded

- https://api.zbmath.org/v1/document/_search?search_string=any%3A%22Lehmer%22%20%26%20any%3Atotient%20%26%20py%3A2005-2026&page=0&results_per_page=100

## Downloaded

- https://api.zbmath.org/v1/document/_search?search_string=${q}&page=0&results_per_page=100

## Downloaded

- https://api.openalex.org/works/doi:

## Downloaded

- https://export.arxiv.org/api/query?id_list=2606.01633&max_results=3

## Downloaded

- https://api.zbmath.org/v1/document/_search?search_string=${q}&page=0&results_per_page=100

## Downloaded

- https://api.zbmath.org/v1/document/_search?search_string=au%3A%22Davis%2C%20Simon%22%20%26%20py%3A2015-2026&page=0&results_per_page=100

## Downloaded

- https://api.crossref.org/works/$d
- https://api.crossref.org/works?filter=prefix:10.20944,from-pub-date:2025-06-01&query.bibliographic=Lehmer+totient+Euler+phi+divides&rows=40&select=DOI,title,author,issued,type

## Search: preprints.org manuscript 202601.1141 Lehmer totient

Web search results for query: "preprints.org manuscript 202601.1141 Lehmer totient"

Links: [{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/202601.1141"},{"title":"Published June 20, 2026 | Version v2","url":"https://zenodo.org/records/20777470"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2003.13055v6"},{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/202511.0009"},{"title":"www.preprints.org","url":"https://www.preprints.org/manuscript/202510.1850"},{"title":"A new characterization of prime numbers and solution to Lehmer's conjecture on Euler's totient function","url":"https://arxiv.org/pdf/2302.07368"},{"title":"The spanning method and the Lehmer totient problem","url":"https://arxiv.org/html/2003.13055v5"},{"title":"Lehmer's totient problem","url":"https://Www.wikipedia.org/wiki/Lehmer%27s_totient_problem"},{"title":"On the Lehmer Numbers, II","url":"https://arxiv.org/pdf/1510.02765"},{"title":"The spanning method and the Lehmer totient problem","url":"https://arxiv.org/pdf/2003.13055"}]

The search surfaced the abstract page for manuscript 202601.1141, but not the full text, so I could not check the argument itself.

- **The manuscript:** The listing is titled "A Short Proof the Lehmer's Totient Problem Has No Solutions." It was submitted 14 January 2026 and posted 15 January 2026, and it is marked as not peer-reviewed. It claims to present a self-contained proof, and states that if φ(n) divides n-1, then n must be prime.
- **Context:** The problem is still listed as open. Wikipedia describes it as asking whether any composite n has φ(n) dividing n − 1, and notes it is unsolved. Several other Preprints.org and arXiv papers on the same topic also exist, but none of them I saw claims a full resolution, and the results do not show whether this claimed proof has been checked or accepted by anyone.

A claimed proof of an open problem posted to a non-peer-reviewed server should be treated with caution until experts have verified it.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: Sabihi "Lehmer's totient conjecture" Mertens published journal

Web search results for query: "Sabihi "Lehmer's totient conjecture" Mertens published journal"

Links: [{"title":"An analytical proof for Lehmer's totient conjecture using Mertens' theorems","url":"https://arxiv.org/pdf/1608.08086"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2003.13055v6"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2003.13055v6"},{"title":"The spanning method and the Lehmer totient problem","url":"https://arxiv.org/pdf/2003.13055"},{"title":"Lehmer's totient problem","url":"https://Www.wikipedia.org/wiki/Lehmer%27s_totient_problem"},{"title":"close this message","url":"https://arxiv.org/abs/1711.08313v1"},{"title":"On Lehmer's problem and related problems","url":"https://arxiv.org/pdf/2303.16853"},{"title":"On the Lehmer's totient problem on Number Fields","url":"https://arxiv.org/pdf/2007.02318"},{"title":"On the Lehmer's problem involving Euler's totient function","url":"https://arxiv.org/pdf/1711.08313"},{"title":"A new characterization of prime numbers and solution to Lehmer's conjecture on Euler's totient function","url":"https://arxiv.org/pdf/2302.07368"}]

I found no source that names a Sabihi paper on Lehmer's totient problem published in a journal with Mertens. The closest hit is an arXiv preprint, "An analytical proof for Lehmer's totient conjecture using Mertens' theorems" (arXiv:1608.08086). The snippet doesn't show its author, and it only says the paper was submitted to a journal, without naming one. So I can't confirm the Sabihi attribution or the venue.

The preprint's title claims a proof, but other sources in the results still treat the problem as open. Wikipedia describes it as asking whether there is any composite number n such that Euler's totient function φ(n) divides n − 1. This is an unsolved problem. A 2023 arXiv paper also says the question remains open. The arXiv claim should therefore be treated as unverified until a peer-reviewed publication or expert commentary confirms it.

Sources that do appear:
- **Original source:** Lehmer's 1932 paper "On Euler's totient function" in the Bulletin of the American Mathematical Society, vol. 38, pp. 745–751 (listed in the Wikipedia references, doi:10.1090/s0002-9904-1932-05521-5).
- **Mertens reference:** The arXiv preprint's bibliography cites F. Mertens's 1874 paper in the Journal für die reine und angewandte Mathematik, vol. 78, pp. 46–62.
- **Related partial results:** Cohen and Hagis (1980, Nieuw Archief voor Wiskunde) and Hagis (1988) are the standard references for bounds on any hypothetical solution.

To pin down the Sabihi paper, I'd suggest searching the arXiv listing for 1608.08086 directly for its author and journal details, or searching Google Scholar or zbMATH for the title.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: Carmichael numbers of the form "2^n p + 1" OR "k·2^n+1" Lehmer numbers no Carmichael Wright Fermat primes "Lehmer"

Web search results for query: "Carmichael numbers of the form "2^n p + 1" OR "k·2^n+1" Lehmer numbers no Carmichael Wright Fermat primes "Lehmer""

Links: [{"title":"## Sierpiński and Carmichael numbers","url":"https://math.dartmouth.edu/~carlp/CarmSier10.pdf"},{"title":"apps.dtic.mil","url":"https://apps.dtic.mil/sti/tr/pdf/ADA621411.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1305.3580"},{"title":"On kπ‘˜k-Lehmer numbers","url":"https://ar5iv.labs.arxiv.org/html/1012.2337"},{"title":"emis.univie.ac.at","url":"https://emis.univie.ac.at/journals/INTEGERS/papers/m37/m37.pdf"},{"title":"Generalizations of Carmichael numbers I","url":"https://arxiv.org/pdf/1305.1867"},{"title":"math.colgate.edu","url":"https://math.colgate.edu/~integers/q80/q80.pdf"},{"title":"On $k$-Lehmer numbers","url":"https://arxiv.org/pdf/1012.2337"},{"title":"Lucas%E2%80%93Lehmer%E2%80%93Riesel test","url":"https://en.wikipedia.org/wiki/Lucas%E2%80%93Lehmer%E2%80%93Riesel_test"},{"title":"Carmichael numbers in the sequence {2nโ€‹k+1}nโ‰ฅ1subscriptsuperscript2๐‘›๐‘˜1๐‘›1\\{2^{n}k+1\\}_{n\\geq 1}","url":"https://ar5iv.arxiv.org/html/1305.3580"}]

Search results on Carmichael numbers of the form k·2^n+1 and Lehmer numbers:

- **Almost all k are excluded:** In a Carmichael-number study, the authors show that for almost all odd k, the numbers 2^n·k+1 are never Carmichael for any n. This implies the existence of a set of positive lower density where, for each k, 2^n·k+1 is neither prime nor Carmichael.
- **Finiteness for each k:** A separate paper proves that for each odd k, the sequence {k·2^n+1} contains only a finite number of Carmichael numbers. Its bound on n is extremely large, on the order of 2^(2×10^7 …).
- **Lehmer bound:** Lehmer numbers are defined as composite n with φ(n) dividing n−1. One source shows that if 2^n·k+1 is Lehmer, then n ≤ 150·ω(k)²·log k, where ω(k) counts the distinct primes dividing k. For 2^n·k−1, the case is trivial: n=1 is forced.
- **Lehmer numbers are unknown:** No Lehmer numbers are known up to date. A survey notes that computations by Pinch show that any examples must be greater than 10^30.
- **Carmichael but not Lehmer:** Every Lehmer number is Carmichael, but there are infinitely many Carmichael numbers which are not Lehmer.
- **Fermat primes:** A related paper shows that one can bound the Fermat prime factors of 2^n·k+1 in terms of k.

I did not find a source addressing the "2^n p + 1" form with p prime specifically, so that part of the query is not covered here.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: Subbarao congruence "n σ(n) ≡ 2 (mod φ(n))" composite solutions 4, 6, 22 Guy B37

Web search results for query: "Subbarao congruence "n σ(n) ≡ 2 (mod φ(n))" composite solutions 4, 6, 22 Guy B37"

Links: [{"title":"pjm v52 n1 p26 p","url":"https://msp.org/pjm/1974/52-1/pjm-v52-n1-p26-p.pdf"},{"title":"web.math.pmf.unizg.hr","url":"https://web.math.pmf.unizg.hr/~duje/pdf/DL2and3.pdf"},{"title":"resolve.cambridge.org","url":"https://resolve.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/on-a-variation-of-a-congruence-of-subbarao/87CA56291F5CC168E2EB561997D6CA05"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/on-a-variation-of-a-congruence-of-subbarao/87CA56291F5CC168E2EB561997D6CA05"},{"title":"a new solution to Subbarao's congruence (Guy's UPINT problem B37)","url":"https://groups.google.com/g/seqfan/c/TluNkMOs6m8"},{"title":"oeis.org","url":"https://oeis.org/A051948/internal"},{"title":"emis.univie.ac.at","url":"https://emis.univie.ac.at/journals/INTEGERS/papers/k26/k26.pdf"},{"title":"Problems & Puzzles: Puzzles","url":"https://primepuzzles.net/puzzles/puzz_076.htm"},{"title":"episciences.org","url":"https://hrj.episciences.org/5115/pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1607.01258"}]

The 1974 Subbarao paper settles the question. Subbarao showed that the only composite solutions of nσ(n) ≡ 2 (mod φ(n)) are 4, 6 and 22. The paper's abstract is at [msp.org](https://msp.org/pjm/1974/52-1/pjm-v52-n1-p26-p.pdf), and the result is restated in [arXiv 1607.01258](https://arxiv.org/pdf/1607.01258) and in [Sándor's note](https://hrj.episciences.org/5115/pdf), which gives the same Theorem 1. Guy's Problem B37 is the citation for the question, and [OEIS A051948](https://oeis.org/A051948/internal) indexes the congruence under it.

Related results:
- Lescot and Subbarao handled the generalization nσ_k(n) ≡ 2 (mod φ(n)) for k = 0 and k = 1. A paper in *Integers* shows that for each k, only finitely many composites satisfy it, and it lists them for 0 ≤ k ≤ 14. For k = 0 the composites are 4, 6 and 14. For k = 1 they are 4, 6 and 22 ([Integers k26](https://emis.univie.ac.at/journals/INTEGERS/papers/k26/k26.pdf)).
- Do not confuse this with Subbarao's second congruence, φ(n)τ(n) + 2 ≡ 0 (mod n). That one was long thought to have only n = 4 as a composite solution. A composite solution, n = 25643985470955911102, was announced on the seqfan list in October 2025 ([seqfan post](https://groups.google.com/g/seqfan/c/TluNkMOs6m8)).


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Downloaded

- https://arxiv.org/pdf/1607.01258
- https://cs.uwaterloo.ca/journals/JIS/VOL24/Yamada/yam3.pdf
- https://emis.univie.ac.at/journals/INTEGERS/papers/k26/k26.pdf
- https://math.dartmouth.edu/~carlp/CarmSier10.pdf
- https://msp.org/pjm/1974/52-1/pjm-v52-n1-p26-p.pdf

## Downloaded

- https://math.colgate.edu/~integers/k26/k26.pdf
- https://oeis.org/search?q=id:A051948&fmt=json

## Downloaded

- https://groups.google.com/g/seqfan/c/TluNkMOs6m8
- https://oeis.org/search?q=25643985470955911102&fmt=json

## Downloaded

- https://api.zbmath.org/v1/document/_search?search_string=${q}&page=0&results_per_page=20

## Downloaded

- https://oeis.org/search?q=id:${a}&fmt=json

## Downloaded

- https://math.dartmouth.edu/~carlp/
- https://zenodo.org/api/records?q=conceptrecid:18447108&all_versions=true&size=25&sort=version

## Search: Lehmer's totient problem φ(n) divides n-1 composite

API Error: 400 The following domains are not accessible to our user agent: ['mathoverflow.net']. Read more: https://support.anthropic.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler

## Search: "Lehmer's totient problem" 2026 arXiv new lower bound prime factors "sixteen" OR "ω(n) ≥ 16" OR "10^34"

Web search results for query: ""Lehmer's totient problem" 2026 arXiv new lower bound prime factors "sixteen" OR "ω(n) ≥ 16" OR "10^34""

Links: [{"title":"A certified sixteen-prime-factor lower bound for Lehmer's totient problem - research revision","url":"https://zenodo.org/records/23637442"},{"title":"A certified sixteen-prime-factor lower bound for Lehmer's totient problem - research revision","url":"https://zenodo.org/records/23638948"},{"title":"Lehmer's totient problem with fewer than sixteen prime factors — submission package","url":"https://zenodo.org/records/23629631"},{"title":"Lehmer's totient problem with fewer than sixteen prime factors","url":"https://zenodo.org/records/23617604"},{"title":"A sixteen-prime-factor bound for Lehmer's totient problem and exact prime-completion criteria - research revision","url":"https://zenodo.org/records/23684663"},{"title":"The spanning method and the Lehmer totient problem","url":"https://arxiv.org/pdf/2003.13055"},{"title":"Release v2.5.0 · creelie/Lehmer-1-2 · GitHub","url":"https://github.com/creelie/Lehmer-1-2/releases/tag/v2.5.0"},{"title":"On Lehmer's problem and related problems","url":"https://arxiv.org/pdf/2303.16853"},{"title":"Lehmer's totient problem with fewer than sixteen prime factors","url":"https://zenodo.org/records/23530942"},{"title":"On a conjecture of Deaconescu","url":"https://arxiv.org/pdf/2206.10355"}]

I ran one search. It found no arXiv paper, and no result mentions the "10^34" figure. The results are Zenodo preprints by one author, Deep Bhattacharjee, and none is peer-reviewed.

- **Sixteen-factor bound:** The main result is that a composite solution to φ(n) | n−1 must have at least sixteen distinct prime factors. One preprint version reports this retains the lower bound of sixteen distinct prime factors for a composite n with phi(n) dividing n-1. The v1.5.0 record is at https://zenodo.org/records/23617604.
- **Newer size bound:** The latest version I found, v1.10.0 from 27 October 2026, claims a higher size bound. It reports that every composite solution of phi(n) | n-1 exceeds 10^35, and that a quotient of at least 3 forces at least 18001 distinct prime factors. This is at https://zenodo.org/records/23684663. The 10^34 figure in your query doesn't appear, so it is likely an earlier bound that this version improves.
- **Status of the full problem:** The authors state that the full conjecture remains unproved.
- **Verification caveats:** One later revision says universal emptiness for all factor counts remains unproved. Another notes that the full searches and the full Lehmer conjecture are not claimed to be Lean-formalised.
- **Earlier baseline:** The earlier literature had a lower bound of n ≥ 10^20 and requiring fourteen distinct prime factors for a valid solution, per a 2020 arXiv paper (arXiv:2003.13055).

Several Zenodo records carry "newer version available" notices, so the version history is still changing and the numbers may move again.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Search: "Lehmer" totient problem analogue "Dedekind domain" OR "number ring" OR "Eisenstein integers" OR "Gaussian integers" ideals "φ" divides norm minus 1

Web search results for query: ""Lehmer" totient problem analogue "Dedekind domain" OR "number ring" OR "Eisenstein integers" OR "Gaussian integers" ideals "φ" divides norm minus 1"

Links: [{"title":"On Lehmer's problem and related problems","url":"https://arxiv.org/pdf/2303.16853"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2007.02318v1"},{"title":"ucsb.edu","url":"https://web.math.ucsb.edu/~jcs/Schettler.pdf"},{"title":"Generalizing Lehmer’s totient problem","url":"https://ems.press/journals/em/articles/8549048"},{"title":"Generalizing Lehmer’s totient problem","url":"https://ems.press/doi/10.4171/em/492"},{"title":"Generalizing the Lehmer's totient problem","url":"https://arxiv.org/pdf/2110.13318"},{"title":"Lehmer's totient problem over $\\mathbb{F}_q[x]$","url":"https://arxiv.org/pdf/1312.3107"},{"title":"Unitary Cayley Graphs of Dedekind Domain Quotients","url":"https://ar5iv.arxiv.org/html/1412.3054"},{"title":"On the Lehmer's totient problem on Number Fields","url":"https://arxiv.org/pdf/2007.02318"},{"title":"Fermat test with gaussian base and Gaussian pseudoprimes","url":"https://arxiv.org/pdf/1401.4708"}]

The search turned up several analogues, though none that matches your exact ideal-theoretic formulation word for word.

- **Number fields (Smpokos, arXiv 2007.02318):** The closest match to your query. It defines "Lehmer numbers" as natural numbers that satisfy the Lehmer condition in the ring of algebraic integers of a field, and calls a field where every natural number is a Lehmer number over it a "Lehmer field." It proves that if a number is realizable over a field of degree at least 2, it is a Lehmer number there, and it works through the example Q(i), i.e., the Gaussian integers.
- **Principal ideal domains (Schettler, UCSB):** Generalizes the problem to a ring R, using the condition that R/⟨r⟩ is finite for nonzero r, and compares the unit and zero-divisor counts of R/⟨r⟩. This is the most direct analogue of "φ divides norm minus 1," since it works with quotients by principal ideals.
- **Gaussian integers (arXiv 1401.4708):** Defines "G-Lehmer numbers" as composite n with Φ(n) dividing F(n) for a Gaussian-integer totient Φ. It gives examples such as 255, 385, and 34561, and shows that the product of two primes pq is a G-Lehmer number exactly when p and q are twin primes with 8 dividing p+q. I could not confirm the exact definitions of Φ and F from the snippet.
- **Function fields (Ji & Qin, arXiv 1312.3107):** Studies the analogue over F_q[x], where the totient is built from cyclotomic-polynomial data.
- **Other frameworks:** Tărnăuceanu (arXiv 2110.13318) gives a group-theoretic version, and Defant (arXiv 1412.3054) defines a generalized totient for quotients R/I of Dedekind domains, though not a Lehmer-type condition.

I did not find a source that states the norm-minus-one form directly for Dedekind domains or Eisenstein integers. A follow-up search on "Lehmer numbers Eisenstein integers" or "Lehmer problem Dedekind domain norm" might find one.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Downloaded

- https://api.github.com/repos/${r}/readme

## Downloaded

- https://zenodo.org/records/18911153/files/Lehmer_s_Totient_Problem_and_a_Prime_Cost_Pivot_Method%20(2
- https://zenodo.org/records/24682250/files/Lehmer_preprint_v1.pdf?download=1

## Downloaded

- https://raw.githubusercontent.com/creelie/Lhmr2/${ref}/paper/LehmerPaper.pdf

## Downloaded

- https://api.zbmath.org/v1/document/_search?search_string=${q}&page=0&results_per_page=50

## Search: "2-Lehmer numbers" infinitely many OR infinitude proof "φ(n) | (n-1)^2"

Web search results for query: ""2-Lehmer numbers" infinitely many OR infinitude proof "φ(n) | (n-1)^2""

Links: [{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1508.05547"},{"title":"Infinitude of kπ‘˜k-Lehmer numbers which are not Carmichael","url":"https://ar5iv.labs.arxiv.org/html/1508.05547"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1806.11280v1"},{"title":"Mathematics > Number Theory","url":"https://arxiv.org/abs/1711.08313v2"},{"title":"On the Lehmer Numbers, II","url":"https://arxiv.org/pdf/1510.02765"},{"title":"On kπ‘˜k-Lehmer numbers","url":"https://ar5iv.labs.arxiv.org/html/1012.2337"},{"title":"close this message","url":"https://arxiv.org/abs/1711.08313v1"},{"title":"1. Repunit Lehmer numbers","url":"https://de.slideshare.net/lenixez/nmeros-repunits-de-lehmer"},{"title":"www.mathstat.dal.ca","url":"https://www.mathstat.dal.ca/FQ/Scanned/32-2/bruckman1.pdf"},{"title":"A new upper bound for numbers with the Lehmer property and its application to repunit numbers","url":"https://arxiv.org/pdf/1806.11280"}]

I found no proof that there are infinitely many 2-Lehmer numbers. The best source I found says the question was still open as of 2015.

- **Open problem:** In their 2015 paper on k-Lehmer numbers, McNew and Wright state that the question of whether there are infinitely many k-Lehmer numbers for specific values of k has been open. They resolve it for k ≥ 3 but not for k = 2. It is known that 2-Lehmer numbers exist, but we are still unable to prove that there are infinitely many of them.
- **Definition:** The k-Lehmer property is φ(n) | (n−1)^k, which is the condition in your query. The original definition is in a separate paper on k-Lehmer numbers, which describes the k-Lehmer property this way.
- **Recency:** This search returned nothing newer than 2018, so I can't confirm whether the problem has been resolved since. A search for a recent resolution or a 2020s survey would be the next step.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.

## Downloaded

- https://arxiv.org/pdf/${id}

## Downloaded

- https://doi.org/10.67291/itlt5277

## Downloaded

- https://api.crossref.org/works?query.bibliographic=${q}&filter=from-pub-date:2014-01-01&rows=25&select=DOI,title,author,issued,container-title,type

## Downloaded

- https://api.github.com/repos/google-deepmind/formal-conjectures/commits?path=FormalConjectures/Wikipedia/LehmerTotient.lean&per_page=5
- https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/Wikipedia/LehmerTotient.lean

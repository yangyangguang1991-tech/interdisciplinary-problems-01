# Seven classes at shift seven

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-045](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-045)

The eventual count is $7\cdot2^{n-1}\varphi(2^n+7)$ under the odd-shift classification.

Use modulus $N=2^n+p$, $p$ a fixed odd prime. Compare the normal form with [Johnson's odd-shift classification](https://zenodo.org/records/24755355) in sufficiently large dimension. The normal form proved in the accompanying prefix argument states that each class under signs and a common unit has a unique reduced prefix, of length $h\le1+\lceil\log_2(p^2)\rceil$, with odd digits $1\le d_i\le p$. The prefix has weights $2^id_i$ for $0\le i<h$, then come the ordinary powers through $2^{n-1}$. A reduced nonempty form has first digit different from $p$ and last digit different from one. The prefix may be empty.

For $m=2^h$ the prefix sums give every residue modulo $m$ exactly once. Indeed at the first differing bit $i$ the difference has valuation exactly $i$. Write $b_r$ for the ordinary sum in residue $r$. The exact eventual test is
$$
 b_{r+p}\le b_r+p\quad\text{for all residues }r\bmod m .
$$
If it holds, a positive full difference $jN$ would have low difference at most $jp$ by iterating the test, and high difference at most $2^n-m$, a contradiction. A zero ordinary difference requires equal low sums modulo $m$, hence the same low subset and then identical high bits. If the test fails put $d=b_{r+p}-b_r-p\ge m$. This is a multiple of $m$. Once $2^n\ge d$, append tail sum $2^n-d$ to the larger low sum, and zero to the other. The resulting difference is $N$. This proves necessity, with a uniform threshold for the finitely many prefixes.

Start at the empty word with table $[0]$. At depth $i$, $m=2^i$, extend by each odd digit $d\in[1,p]$, except $p$ at depth zero. Place both $b_r$ and $b_r+md$ at their residues modulo $2m$. A failed test prunes the whole branch. Indeed the old offending $b_r$ persists at its exact residue in every longer table, while each extension aimed at its translate by $p$ has a nonnegative high part and low part $b_{r+p}$. Record each surviving word that is empty or ends in a digit different from one, but continue through internal ones. Stop at depth $1+\operatorname{bitlength}(p^2-1)$. Each word has a unique last deletion, so this recurrence omits and duplicates no reduced word.

To justify the orbit multiplier directly, write $[x]$ for a residue folded up to sign. For a fixed valid prefix all but boundedly many successive doublings run through $[2^h],\ldots,[2^{n-1}]$. The folded list has distinct entries by injectivity. Any folded doubling cycle touching this tail would require a return from $[p]$ through low weights to $[2^h]$, impossible since $p>1$ is odd and all these bounded congruences are integer equalities up to sign for large $n$. There is no cycle entirely among bounded low entries either, by strict increase of positive doubles. Therefore for large $n$ the tail belongs to a unique longest path in this directed graph, containing more than half the vertices. Every preserving unit fixes each of its positions, in particular $[2^h]$. Thus only $\pm1$ stabilize. Each class supplies $\varphi(N)/2$ folded sets and $2^n$ sign choices per set since $N$ is odd and admissibility forbids zero or opposite pairs.

For $p=7$ the reduced prefixes are $(),(1,3),(1,3,3),(3),(3,3),(3,5),(5)$. Thus the count is $7\cdot 2^{n-1}\varphi(N)$ in the stable range of [Johnson's shift-seven theorem](https://zenodo.org/records/24754114). No assertion at modulus 39 is needed.

[Source notes and prior work](references.md)

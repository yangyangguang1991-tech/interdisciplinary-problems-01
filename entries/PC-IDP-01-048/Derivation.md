# Normal forms at prime shift

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-048](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-048)

For fixed odd prime $p$ the classification uses a short odd perturbation followed by consecutive powers of two.

Use modulus $N=2^n+p$, $p$ a fixed odd prime. Compare the normal form with [Johnson's odd-shift classification](https://zenodo.org/records/24755355) in sufficiently large dimension. The normal form proved in the accompanying prefix argument states that each class under signs and a common unit has a unique reduced prefix, of length $h\le1+\lceil\log_2(p^2)\rceil$, with odd digits $1\le d_i\le p$. The prefix has weights $2^id_i$ for $0\le i<h$, then come the ordinary powers through $2^{n-1}$. A reduced nonempty form has first digit different from $p$ and last digit different from one. The prefix may be empty.

For $m=2^h$ the prefix sums give every residue modulo $m$ exactly once. Indeed at the first differing bit $i$ the difference has valuation exactly $i$. Write $b_r$ for the ordinary sum in residue $r$. The exact eventual test is
$$
 b_{r+p}\le b_r+p\quad\text{for all residues }r\bmod m .
$$
If it holds, a positive full difference $jN$ would have low difference at most $jp$ by iterating the test, and high difference at most $2^n-m$, a contradiction. A zero ordinary difference requires equal low sums modulo $m$, hence the same low subset and then identical high bits. If the test fails put $d=b_{r+p}-b_r-p\ge m$. This is a multiple of $m$. Once $2^n\ge d$, append tail sum $2^n-d$ to the larger low sum, and zero to the other. The resulting difference is $N$. This proves necessity, with a uniform threshold for the finitely many prefixes.

A trailing one merely reclassifies the first ordinary tail bit. A leading $p$ can be removed by multiplying all weights by the inverse of two. It goes to $[-2^{n-1}]$ modulo $N$ because $-2^n\equiv p$. After a sign change this is the last ordinary bit and the other positions shift down one. Iteration terminates by decreasing length. These normalizations and the finite test verify the individual templates. Exhaustion of all admissible systems is the external input stated above.

[Source notes and prior work](references.md)

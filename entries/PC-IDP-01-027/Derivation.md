# Counting solutions at shift four

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-027](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-027)

For $k=n-2\ge4$, $M=2^k+1$, the proposed count is $\varphi(M)(3\cdot8^k+4^k+4k2^k)/k$.

Write $L=2^k$, $M=L+p$ with $p$ positive odd, and $F_j$ for the number of ordinary sets of $k+j$ nonzero residues with distinct subset sums modulo $2^j M$. A repeat, an opposite pair or zero would give a collision. In particular we count actual signs and ignore order.

At level $j\ge1$ put $H=2^{j-1}M$. If $H$ occurs, remove it and reduce modulo $H$. A collision downstairs would give two upstairs sums differing by zero or $H$, and in the second case one adds the removed weight to get equality. Conversely any lower set gives two choices of lift per remaining weight, independently, and the bit at $H$ separates the two sums above each lower sum. Thus this branch gives $2^{k+j-1}F_{j-1}$.

If just one weight is odd, its bit separates parities. Dividing the even weights by two gives precisely a lower set, and any of the $H$ odd residues works. This branch gives $HF_{j-1}$. For $j=1$ the overlap fixes the unique odd weight to be $M$ and costs $F_0$. For $j\ge2$ the overlap fixes a half-modulus weight in the divided set and costs $H2^{k+j-2}F_{j-2}$. For $L>p$ all-even sets are impossible by $2^{k+j}>H$. Call the remaining sets exceptional.

For $M=L+p$ the binary list $B=(1,2,\ldots,2^{k-1})$ (successive powers of two) has subset sums $0,\ldots,L-1$. Multiplication by a unit preserves injectivity and changing a sign translates the subset-sum multiset. Fold each weight by identifying $x$ with $-x$, denoting the resulting class by $[x]$. On this odd modulus each folded solution unfolds to exactly $L$ different sets. For $p=1$, $2^k\equiv-1$ and $2^i\not\equiv\pm1$ for $0<i<k$. Thus the folded binary orbit has size $k$, and a stabilizing unit must send $[1]$ to one of those $k$ positions. Every such unit works, giving stabilizer size $2k$. For fixed $p>1$ and $L>p$, $[2^k]=[p]$ lies outside the list since $1<p<L$ is odd and $2^i+p<M$ for $i<k$. Therefore $[1]$ is the unique position with predecessor absent under doubling. A stabilizer fixes that position, giving just $\pm1$.

Use the shift-one classification of [Cambie, Gao, Kim and Liu](https://arxiv.org/abs/2308.03748) to exhaust the base by the binary orbit, giving $F_0=L\varphi(M)/(2k)$. Their shift-two count gives $F_1=2LF_0$. For the remaining input use [Johnson, shift four, Theorem 1](https://zenodo.org/records/24756450) in rank $k+2\ge6$, in its equivalent form giving $4L\varphi(M)$ beyond the elementary branches. Thus
$$
 F_2=(2L+2M)2LF_0-2MLF_0+4L\varphi(M)
 =(6L^2+2L)\frac{L\varphi(M)}{2k}+4L\varphi(M).
$$
Expanding yields the displayed formula. This is a derivation from the cited classifications. Rank five is excluded, since Johnson finds an additional class there.

[Source notes and prior work](references.md)

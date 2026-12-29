# The extra term at shift six

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-056](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-056)

For $k=n-1$, $M=2^k+3$, Johnson's shift-six analysis covers the formula $(2^k+M-1)2^{k-1}\varphi(M)+2^n\varphi(M)$ in its stable range.

Write $L=2^k$, $M=L+p$ with $p$ positive odd, and $F_j$ for the number of ordinary sets of $k+j$ nonzero residues with distinct subset sums modulo $2^j M$. A repeat, an opposite pair or zero would give a collision. In particular we count actual signs and ignore order.

At level $j\ge1$ put $H=2^{j-1}M$. If $H$ occurs, remove it and reduce modulo $H$. A collision downstairs would give two upstairs sums differing by zero or $H$, and in the second case one adds the removed weight to get equality. Conversely any lower set gives two choices of lift per remaining weight, independently, and the bit at $H$ separates the two sums above each lower sum. Thus this branch gives $2^{k+j-1}F_{j-1}$.

If just one weight is odd, its bit separates parities. Dividing the even weights by two gives precisely a lower set, and any of the $H$ odd residues works. This branch gives $HF_{j-1}$. For $j=1$ the overlap fixes the unique odd weight to be $M$ and costs $F_0$. For $j\ge2$ the overlap fixes a half-modulus weight in the divided set and costs $H2^{k+j-2}F_{j-2}$. For $L>p$ all-even sets are impossible by $2^{k+j}>H$. Call the remaining sets exceptional.

Use the shift-three count $F_0=L\varphi(M)/2$ from [Cambie, Gao, Kim and Liu](https://arxiv.org/abs/2308.03748) in its stable range. [Johnson, Theorem 1](https://zenodo.org/records/24756183) counts the shift-six systems in rank $n=k+1\ge7$. With $p=3$, subtract the elementary contribution from Johnson's total,
$$
 LM\varphi(M)-(L+M-1)L\varphi(M)/2
 =L\varphi(M)(M-L+1)/2=2L\varphi(M).
$$
This equals $2^n\varphi(M)$ and proves the stated decomposition wherever both input counts apply. The exceptional term belongs to the cited classification.

[Source notes and prior work](references.md)

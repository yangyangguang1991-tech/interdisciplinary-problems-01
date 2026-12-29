# The leading count at twice a prime

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-055](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-055)

For $M=2^k+p$, the two elementary branches together contribute $(2^k+M-1)C_p(k)$.

Write $L=2^k$, $M=L+p$ with $p$ positive odd, and $F_j$ for the number of ordinary sets of $k+j$ nonzero residues with distinct subset sums modulo $2^j M$. A repeat, an opposite pair or zero would give a collision. In particular we count actual signs and ignore order.

At level $j\ge1$ put $H=2^{j-1}M$. If $H$ occurs, remove it and reduce modulo $H$. A collision downstairs would give two upstairs sums differing by zero or $H$, and in the second case one adds the removed weight to get equality. Conversely any lower set gives two choices of lift per remaining weight, independently, and the bit at $H$ separates the two sums above each lower sum. Thus this branch gives $2^{k+j-1}F_{j-1}$.

If just one weight is odd, its bit separates parities. Dividing the even weights by two gives precisely a lower set, and any of the $H$ odd residues works. This branch gives $HF_{j-1}$. For $j=1$ the overlap fixes the unique odd weight to be $M$ and costs $F_0$. For $j\ge2$ the overlap fixes a half-modulus weight in the divided set and costs $H2^{k+j-2}F_{j-2}$. For $L>p$ all-even sets are impossible by $2^{k+j}>H$. Call the remaining sets exceptional.

Here $j=1$. Inclusion and exclusion gives $LF_0+MF_0-F_0$. Since $F_0=C_p(k)$ this is exactly the claimed contribution, even when $L\le p$ and additional all-even sets are possible.

[Source notes and prior work](references.md)

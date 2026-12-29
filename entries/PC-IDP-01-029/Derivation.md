# Eight holes with prescribed parity

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-029](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-029)

Separate solutions containing a half-modulus weight and solutions with a single odd weight at shift eight.

Write $L=2^k$, $M=L+p$ with $p$ positive odd, and $F_j$ for the number of ordinary sets of $k+j$ nonzero residues with distinct subset sums modulo $2^j M$. A repeat, an opposite pair or zero would give a collision. In particular we count actual signs and ignore order.

At level $j\ge1$ put $H=2^{j-1}M$. If $H$ occurs, remove it and reduce modulo $H$. A collision downstairs would give two upstairs sums differing by zero or $H$, and in the second case one adds the removed weight to get equality. Conversely any lower set gives two choices of lift per remaining weight, independently, and the bit at $H$ separates the two sums above each lower sum. Thus this branch gives $2^{k+j-1}F_{j-1}$.

If just one weight is odd, its bit separates parities. Dividing the even weights by two gives precisely a lower set, and any of the $H$ odd residues works. This branch gives $HF_{j-1}$. For $j=1$ the overlap fixes the unique odd weight to be $M$ and costs $F_0$. For $j\ge2$ the overlap fixes a half-modulus weight in the divided set and costs $H2^{k+j-2}F_{j-2}$. For $L>p$ all-even sets are impossible by $2^{k+j}>H$. Call the remaining sets exceptional.

At shift eight take $p=1$, $j=3$. The disjoint cases of a half-modulus weight, a single odd weight without the half-modulus, and the residual sets have sizes
$$
 4LF_2,\qquad 4M(F_2-2LF_1),\qquad F_3-(4L+4M)F_2+8MLF_1 .
$$
In the second case the half-modulus in the divided list would be $2M$. Its exclusion accounts for the term $2LF_1$ inside the parentheses. The residual count allows two or more odd weights.

[Source notes and prior work](references.md)

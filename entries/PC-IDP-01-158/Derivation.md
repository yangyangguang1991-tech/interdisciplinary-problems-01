# Even line sizes and loss of a binary layer

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-158](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-158)

## Counterexamples to two different implications

The four-point mask $(1+X^2)(1+Y)$ has even support in every nonempty row and column, yet at $X=-1$ it equals $2(1+Y)$. Thus line parity alone does not guarantee even the first horizontal root. To impose that root take instead
$$
 F=(1+X^3)(1+Y)=(1+X)(1-X+X^2)(1+Y).
$$
Rows and columns still have size two. At $X=-1$ the remaining factor is $3(1+Y)$, nonzero as a polynomial, proving that the horizontal root has order exactly one. The quotient has negative coefficients, excluding a direct unit horizontal summand. A horizontal summand of length three exists, so this example cannot exclude every binary translation.

The issue persists in larger even arrays. For any odd prime $p$, multiply the second mask by $\sum_{i=0}^{p^2-1}Y^{2i}$. The resulting support has $4p^2$ points in $2p^2$ rows of two, the columns have even size, and the horizontal derivative at $-1$ remains a nonzero polynomial. This construction isolates the missing multiplicity assumption. It makes no assertion about other required ternary or mixed-direction constraints.

[Sources and related work](references.md)

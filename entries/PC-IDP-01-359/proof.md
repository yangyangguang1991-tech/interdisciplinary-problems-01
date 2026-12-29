# A signed cut comparison

For every partition the sum of the matrix discrepancy on same-block ordered pairs is bounded in modulus by four times cut discrepancy.

Assign independent uniform signs to blocks and average the signed bilinear form. Cross-block terms disappear.

## Setting

What cut control transfers a mean-field transition and what can fail at individual vertices? Cut estimates are uniform over partitions but permit exceptional individual vertices.

## Selecting all same-block pairs

Let $D$ be a real matrix on a finite vertex set and $\Delta=\max_{S,T}|\sum_{i\in S,j\in T}D_{ij}|$. Assign each block $A$ of a partition an independent fair sign $\epsilon_A$, and put $s_i=\epsilon_{A(i)}$. Then $\mathbb E s_i s_j={\bf1}_{A(i)=A(j)}$. For fixed signs $\sum D_{ij}s_i s_j$ is the sum on the two diagonal sign rectangles minus the two off-diagonal rectangles. Each absolute rectangular sum is at most $\Delta$. Taking expectations therefore bounds the absolute sum on all same-block ordered pairs by $4\Delta$, independently of the number of blocks.

The same proof for a subcollection of blocks uses zero signs on omitted vertices. For a symmetric zero-diagonal matrix the unordered sum is one half of the ordered sum. For a random partition use auxiliary signs conditionally on its realization, so the estimate still holds pointwise. If the discrepancy is $o(n)$ and a bounded multiplier on pairs needs a constant correction on all large same-component pairs, the total correction against $D$ is consequently $o(n)$.

[Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

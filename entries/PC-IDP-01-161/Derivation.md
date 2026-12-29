# Equality in the minimum crossing count

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-161](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-161)

## Residues and means

For an odd prime $p$ index cells by $(i,j)$ modulo $p$. Points have integer coordinates $(s,t)$ divisible by $p^\alpha$, with respective residues $i,j$ after division. Put $x=s+t$. Within each cell let the mean of $s$ depend only on $i$, say $a_i$, and that of $t$ only on $j$, say $b_j$. Suppose the cells in each diagonal group $G_r$ with $i+j=r$ have equal positive size. Then the group mean of $x$ is
$$
 \mu_r=p^{-1}\sum_i(a_i+b_{r-i})=p^{-1}\sum_i(a_i+b_i)=\mu .
$$
This computation does not reduce modulo $p$, since the denominator might be divisible by $p$. If some other identity expresses $\mu$ as the mean of $m$ levels from $G_r$ with $p\nmid m$, then $\mu/p^\alpha$ is integral at $p$ and congruent to $r$ there, by reducing the latter identity.

## A conditional counting theorem

Take four points per cell and two perfect matchings. Assume that every group preserved by both matchings has either its mean given by the same four levels in each cell, or has two full levels $A,B$ and a double level $C_i$ in cell $i$ with $2\sum_i C_i=p(A+B)$. In the second case $4p\mu=p(A+B)+2\sum_i C_i$, hence $\mu=(A+B)/2$. In either case the preceding residue argument applies with $m=4$ or $m=2$, so at most one group is jointly preserved.

Contract groups and discard loops. At each group the degree in each color is $4p$ minus twice its internal edge count, hence even. Every group with positive total degree contributes at least two, so the number of crossing edges, counting colors, is at least $p-1$. If equality holds, exactly one group is isolated and every other group has degree two in exactly one color. Along any path all edges therefore have the same color. Each nonisolated component is a monochromatic cycle, allowing two parallel edges. For $p=3$ equality forces the other two groups to be connected by precisely two edges of one color, with the second color preserving every group. In particular, if both colors cross between groups then at least three edges cross. This conclusion concerns changes of group only. The two-level identity is an input to this count.

[Sources and related work](references.md)

# Paired levels with equal cell sums

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-159](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-159)

## Residues and means

For an odd prime $p$ index cells by $(i,j)$ modulo $p$. Points have integer coordinates $(s,t)$ divisible by $p^\alpha$, with respective residues $i,j$ after division. Put $x=s+t$. Within each cell let the mean of $s$ depend only on $i$, say $a_i$, and that of $t$ only on $j$, say $b_j$. Suppose the cells in each diagonal group $G_r$ with $i+j=r$ have equal positive size. Then the group mean of $x$ is
$$
 \mu_r=p^{-1}\sum_i(a_i+b_{r-i})=p^{-1}\sum_i(a_i+b_i)=\mu .
$$
This computation does not reduce modulo $p$, since the denominator might be divisible by $p$. If some other identity expresses $\mu$ as the mean of $m$ levels from $G_r$ with $p\nmid m$, then $\mu/p^\alpha$ is integral at $p$ and congruent to $r$ there, by reducing the latter identity.

## The obstruction and a necessary qualification

Suppose every cell of a group contains just two points, and the sum of their levels is a common $L_r$ in that group. The cell and group means agree with $L_r/2$. Since two is invertible modulo $p$, the residue of $\mu/p^\alpha$ identifies $r$. A second such group is impossible. The same proof covers any number of pairs in each cell if every pair has the same sum throughout the group.

Merely having even occupancy is insufficient. For $p=3$, $\alpha=0$, take in cell $(i,j)$ the points $(i,j)$ and $(i+3,j+3)$ using representatives $0,1,2$. The means are $a_i=i+3/2$, $b_j=j+3/2$. The three cells of $G_0$ have $x$ means $3,6,6$, averaging to five, also the mean on each other group. The pair sums vary within $G_0$. Thus the common-sum hypothesis must be obtained from the projected decomposition before applying the exclusion.

[Sources and related work](references.md)

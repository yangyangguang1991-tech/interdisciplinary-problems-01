# Two ordered scores for partition inversion

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-192](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-192)

Write $n=k+m$ for the number of vertices after the preliminary reductions, with $k$ distinct marked sites. For two colored copies write $X,U,I$ and $X',U',I'$ for their two connection indicators and exact crossing. The scores for the first marginal are
$$
 S_-=(X-X')(U-U')-XI'-X'I,\qquad
 S_+=2b(I+I')-t\big((X-X')(U-U')+XI'+X'I\big),
$$
where $b=1/q=1+t$. For copies sampled independently, the means are $2(c-xp)$ and $2b[2p-(1-q)(c+xp)]$. Exchange the two measured pairs to obtain the second marginal tests.

In an activity coefficient each singly used edge goes to one of the two colors. For partitions $\alpha,\beta$ on the distinct marks and $j$ unmarked components counted over both colors, the configuration factor is $b^{-|\alpha|-|\beta|-j}$. Thus either score after multiplication by $b^{2n-2}$ has contribution
$$
 b^{m-2}\left(b^{2k-|\alpha|-|\beta|}S_\pm\right)b^{m-j}.
$$
The middle expression is the desired function $W$ before inversion. The last factor splits over the interior pieces because an unmarked component cannot pass through a mark. This explains the extra power of $b$ in the unnormalized upper test and the common factors in the finite traversal. When forming a coefficient, retain any doubled edge as a contraction in both copies and any absent edge as a deletion. A loop then has its ordinary common factor.

### Ordering the Newton basis

The multiplicity $m_S$ enters through the power $\lambda_S^{m_S}$. It need not enter as a polynomial in $m_S$. The divided differences are taken in the node variable and the sign on evaluation uses the separate condition that $\lambda_j-\lambda_i$ has nonnegative coefficients for $j\ge i$. Indeed $N_l(\lambda_j)$ is zero for $j<l$ and is a product of such differences for $j\ge l$.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `interfaces/`, run `python -B run.py --full` to regenerate the tables and perform the signed traversal. This uses NumPy, PowerShell 7, 64-bit .NET 8 or later, permission for Add-Type and temporary disk space for the binary tables. The quick run omits the full traversal.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

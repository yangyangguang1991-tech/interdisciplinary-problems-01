# Uniqueness by a second moment

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-362](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-362)

## Quantifying imbalance between the two classes

Let $l_i,r_i$ be the fractions of the two equally sized classes in component $i$, and write $s_i=(l_i+r_i)/2$. The exact difference $\sum_i s_i^2-\sum_i l_i r_i=\sum_i(l_i-r_i)^2/4$ controls imbalance. If both sums tend to the same value in probability, then $\max_i|l_i-r_i|$ tends to zero in probability. This observation also works with convergence of their expectations to the same value by Markov's inequality. Thus once a single component has total fraction tending to $\theta$ and the two second moments agree asymptotically, its two side fractions each tend to $\theta$.

[Complete argument](proof.md) / [Sources and related work](references.md) / [Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

# Uniqueness by a second moment

If the total macroscopic mass tends to $\theta$ and its sum of squared fractions tends to $\theta^2$, it concentrates in one component for $\theta>0$.

The sum of squares is at most the largest fraction times their sum. The missing step in applying this criterion is convergence of the two statistics.

## Setting

What cut control transfers a mean-field transition and what can fail at individual vertices? Cut estimates are uniform over partitions but permit exceptional individual vertices.

## From a second moment to a single giant

For a finite list of nonnegative fractions $s_i$, let $T=\sum_i s_i$, $U=\sum_i s_i^2$ and $s_*=\max_i s_i$, taking zero for the empty list. Then $U\le Ts_*\le T^2$. Whenever $T>0$ we have $0\le T-s_*\le(T^2-U)/T$. Consequently convergence in probability of $T$ to $\theta>0$ and of $U$ to $\theta^2$ forces $s_*\to\theta$ and the sum of the remaining fractions to vanish. At zero use $s_*\le T$.

A weaker hypothesis also suffices. Let $s_i$ now count fractions above a fixed size cutoff $K$ and let $H$ be the sum of squared fractions over all components. In two classes of equal size $m$ one may instead take $H=\sum_C |C_L||C_R|/m^2$, bounded by that square sum by the arithmetic-geometric mean inequality. With $n$ the total population we have $H\le K/n+s_*T$. Suppose $\mathbb E H\to\theta^2$ and for every fixed $\epsilon>0$ one can take $K$ large enough that $T\le\theta+\epsilon$ with high probability. Let $s_1$ denote the largest fraction without a cutoff. If $s_1\le\theta-\delta$ with probability at least $b>0$ along a subsequence, boundedness would give $\limsup\mathbb E H\le(\theta+\epsilon)^2-b\delta(\theta+\epsilon)$ for every sufficiently small fixed $\epsilon$. This is impossible. The matching upper bound follows from $s_1\le T+K/n$. In the two-class case upper bounds $\theta+o_{\Pr}(1)$ for each side separately also give the matching side lower bounds, since their average for the largest component tends to $\theta$.

[Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

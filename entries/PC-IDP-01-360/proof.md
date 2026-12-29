# Transferring concentration by exponential moments

Upper and lower exponential moments transfer fixed-tolerance concentration of finite component statistics when the tilted free energies agree to $o(n)$.

Apply exponential Markov bounds with both signs. The largest component can change by linear size after one edge and requires a different argument.

## Setting

What cut control transfers a mean-field transition and what can fail at individual vertices? Cut estimates are uniform over partitions but permit exceptional individual vertices.

## Comparison of centered exponential moments

Let $Z_W(t)$ and $Z_B(t)$ be the partition sums of two finite weighted laws after multiplication of the original weight by $e^{tS}$. Assume $\log Z_W(t)-\log Z_B(t)=o(n)$ for every sufficiently small fixed positive and negative $t$ and for zero. Put $Y=S-ns$, with $|Y|\le nL$. For fixed $\epsilon>0$ suppose the reference probability $\Pr_B(|Y|>\epsilon n/2)$ is at most $\exp(-\delta n)$ for some $\delta>0$. Splitting the expectation gives $\mathbb E_B e^{\pm tY}\le e^{t\epsilon n/2}+e^{(tL-\delta)n}$ for $t>0$. Choose $t<\delta/(L+1)$ inside the allowed interval.

Subtracting the untilted log partition sums and the common centering term yields a difference $o(n)$ of log moments at each of the two tilts. Markov's inequality thus gives $\Pr_W(|Y|>\epsilon n)\le4\exp(-t\epsilon n/2+o(n))$. The tolerance is fixed before the tilt, and the tilt before the size limit. A component statistic with bounded support in the size variable and bounded value per component obeys the required linear bound. The largest component requires a separate comparison.

[Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

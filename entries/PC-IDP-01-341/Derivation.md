# Component counts controlled by a minimum cut

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-341](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-341)

## A comparison using merger times

Let an $n$-vertex graph have minimum edge cut at least $d$. Give each edge an independent exponential clock of rate one and open it permanently when it rings. At time $t=\log(1+v)$ this realizes independent edge probability $v/(1+v)$. If $k\ge2$ components remain, their cuts count at least $kd$ incidences. At least $kd/2$ distinct unopened edges can produce a merger. Conditional on the current partition and history their residual lifetimes are independent exponentials by memorylessness. Internal openings do not change the set capable of merging. Hence the holding time until $k-1$ components remain can be coupled from above by a fresh exponential of rate $kd/2$, using inverse distribution functions with the same uniform draw.

The dominating process stopped at one equals in law the maximum of one and the number of survivors among $n$ independent rate-$d/2$ lifetimes. Indeed the waiting rates agree at every level above one. For $J$ original components at time $t$ and $k\ge2$, the survivor count and a union bound over $k$ survivors give
$$
 \Pr(J\ge k)\le\binom nk e^{-tkd/2}\le z^k/k!,\qquad z=n(1+v)^{-d/2}.
$$

This estimate controls the entire tail for $k\ge2$. A bound on the probability of disconnection alone would be insufficient for a uniform tilt by $q^{J-1}$ when $q>1$. The minimum edge cut hypothesis follows from $d$-vertex connectivity by the standard connectivity inequalities.

[Sources and related work](references.md)

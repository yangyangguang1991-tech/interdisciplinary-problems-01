# A quadratic total variation bound near the independent law

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-342](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-342)

## A comparison using merger times

Let an $n$-vertex graph have minimum edge cut at least $d$. Give each edge an independent exponential clock of rate one and open it permanently when it rings. At time $t=\log(1+v)$ this realizes independent edge probability $v/(1+v)$. If $k\ge2$ components remain, their cuts count at least $kd$ incidences. At least $kd/2$ distinct unopened edges can produce a merger. Conditional on the current partition and history their residual lifetimes are independent exponentials by memorylessness. Internal openings do not change the set capable of merging. Hence the holding time until $k-1$ components remain can be coupled from above by a fresh exponential of rate $kd/2$, using inverse distribution functions with the same uniform draw.

The dominating process stopped at one equals in law the maximum of one and the number of survivors among $n$ independent rate-$d/2$ lifetimes. Indeed the waiting rates agree at every level above one. For $J$ original components at time $t$ and $k\ge2$, the survivor count and a union bound over $k$ survivors give
$$
 \Pr(J\ge k)\le\binom nk e^{-tkd/2}\le z^k/k!,\qquad z=n(1+v)^{-d/2}.
$$

## Tilting and measuring covariance

For $0\le q\le Q$ with fixed $Q\ge1$, multiply the independent weights by $q^{J-1}$, interpreting $0^0=1$. For $z\le1$ the normalizer is at least $1-z^2/2$. The tilted disconnection probability is at most
$$
 (1-z^2/2)^{-1}\sum_{k\ge2}Q^{k-1}z^k/k!\le Qe^Q z^2.
$$
The two laws agree conditional on connectivity, so they can be coupled to agree on the smaller connected mass. Their total variation distance is at most the larger disconnection probability, bounded by $Qe^Qz^2$. For two distinct edges the difference of joint probabilities is at most this distance and the difference of products of marginals at most twice it by telescoping. Since independent covariance is zero, an absolute covariance at least $\delta>0$ forces
$$
 n\ge (1+v)^{d/2}\sqrt{\delta/(3Qe^Q)}.
$$
For $z>1$ this inequality follows immediately from $\delta\le1$.

[Sources and related work](references.md)

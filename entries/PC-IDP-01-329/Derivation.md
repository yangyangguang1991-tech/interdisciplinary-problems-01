# What degree completion at a cut vertex preserves

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-329](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-329)

## Exact attachment

For connected graphs $H,B$ identified at one vertex and otherwise disjoint, the number of components on an arbitrary pair of internal states is $k_H+k_B-1$. The weights $q^{k-1}v^{|A|}$ on the union thus factor as $q^{k_H-1}v^{|A_H|}q^{k_B-1}v^{|A_B|}$, even at $q=0$. Summing over $B$ cancels the second factor from every normalized event in $H$. Repeating gives exact preservation for any finite sequence of such attachments. See [Tang and Zhang, Proposition 1.1](https://arxiv.org/html/2609.11578v2). When both parts contain a vertex beyond the joint, deletion of that joint disconnects them. Consequently the factorization alone cannot establish large vertex connectivity.

## A comparison using merger times

Let an $n$-vertex graph have minimum edge cut at least $d$. Give each edge an independent exponential clock of rate one and open it permanently when it rings. At time $t=\log(1+v)$ this realizes independent edge probability $v/(1+v)$. If $k\ge2$ components remain, their cuts count at least $kd$ incidences. At least $kd/2$ distinct unopened edges can produce a merger. Conditional on the current partition and history their residual lifetimes are independent exponentials by memorylessness. Internal openings do not change the set capable of merging. Hence the holding time until $k-1$ components remain can be coupled from above by a fresh exponential of rate $kd/2$, using inverse distribution functions with the same uniform draw.

The dominating process stopped at one equals in law the maximum of one and the number of survivors among $n$ independent rate-$d/2$ lifetimes. Indeed the waiting rates agree at every level above one. For $J$ original components at time $t$ and $k\ge2$, the survivor count and a union bound over $k$ survivors give
$$
 \Pr(J\ge k)\le\binom nk e^{-tkd/2}\le z^k/k!,\qquad z=n(1+v)^{-d/2}.
$$

## Reliability and scope

At $k=2$ the tail estimate gives disconnection probability at most $n^2(1+v)^{-d}/2$ for the independent process. This provides the scale needed for a high-connectivity obstruction. For the wider theory of random failures and small cuts see [Karger](https://people.csail.mit.edu/karger/Papers/reliability-journal.pdf). The displayed holding-time comparison derives the estimate under the minimum-cut hypothesis only.

[Sources and related work](references.md)

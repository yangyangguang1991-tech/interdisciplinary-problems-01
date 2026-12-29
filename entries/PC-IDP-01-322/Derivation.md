# Uniform decay at and below the branching threshold

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-322](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-322)

## Deletion formula for small activity

Fix $0<q<1$, $c>0$, $h=1-q$. On a simple graph of maximum degree at most $d$ give each edge activity $w=c/d$ and weight a subset by $w^{|A|}q^{k(A)}$. Delete the two disjoint measured edges $e,f$. Let $X,Y$ indicate connection within the respective endpoint pairs, set $K=\operatorname{Cov}(X,Y)$ and let $p$ be the probability their four endpoints form two distinct components each containing one endpoint of each edge. Write $Z_*$ for the partition function divided by that with both edges absent.

A single insertion multiplies the base mass by $w(1-hX)/q$ or $w(1-hY)/q$. The joint factor is their product less $w^2 h/q^2$ on the crossing event, since there the second merge is redundant. The normalized two-by-two table determinant consequently gives
$$
 d^2\operatorname{Cov}({\bf1}_e,{\bf1}_f)=\frac{c^2(h^2K-hp)}{q^2 Z_*^2},\qquad 1\le Z_*\le(1+w/q)^2.
$$

## Four simultaneous explorations

By the two possible conditional odds $w,w/q$, the probe-deleted law is dominated by independent percolation of parameter $a=c/(qd+c)$. This follows by sequential coupling with uniform random variables, since every partial conditional probability averages full ones. Put $\lambda=c/q$. The event that every endpoint connects to some other endpoint is increasing and contains both the joint connection and crossing events. A specified pair of labels has an open path of length at most $2l$ with probability at most $d^{-1}\sum_{j=1}^{2l}\lambda^j$, by counting at most $d^{j-1}$ simple paths of length $j$.

In the independent process explore simultaneously from the marks in breadth-first order, recording each vertex only on first discovery. For each vertex assign a fresh independent row of $d$ Bernoulli trials, using them for untested edges to undiscovered neighbors. Pad unused entries and continue missing children independently. This embeds the discovery trees into independent branching trees with offspring $\operatorname{Bin}(d,a)$. If no two marks are connected by paths of length at most $2l$, their balls of radius $l$ are disjoint, so a mark connected to any other must have a descendant at level $l$. Otherwise a competing discovery of a vertex on a shortest path from that mark within level $l$ gives a short connection. With $u_l$ the branching survival probability to level $l$,
$$
 \Pr(XY=1),p\le u_l^4+6d^{-1}\sum_{j=1}^{2l}\lambda^j,\qquad
 \Pr(X=1),\Pr(Y=1)\le u_l^2+d^{-1}\sum_{j=1}^{2l}\lambda^j .
$$
The latter uses just two explorations. The bounds hold uniformly. For fixed $l$ iterate $u_{j+1}=1-(1-a u_j)^d$, $u_0=1$, then take $d\to\infty$ and finally $l\to\infty$. The limit is the largest solution $\eta=1-\exp(-\lambda\eta)$. Hence $\limsup |K|,\limsup p\le\eta^4$, since $K$ is a difference of nonnegative quantities bounded separately. For $\lambda\le1$, $\eta=0$. For $\lambda>1$, the inequality $-\log(1-\eta)\ge\eta+\eta^2/2$ gives $\eta\le2(\lambda-1)$.

## Consequences

For $0<c\le q$ the displayed uniform bounds give $\sup d^2|\operatorname{Cov}({\bf1}_e,{\bf1}_f)|\to0$. For any fixed positive $c$ the elementary bounds $|K|,p\le1$ already give $O(d^{-2})$ for the unscaled covariance. The latter order also holds at any fixed $q\ge1$ by bounding the single-edge conditional open probabilities by $w$ and the joint probability by $w^2$. The argument uses $q>0$.

[Sources and related work](references.md)

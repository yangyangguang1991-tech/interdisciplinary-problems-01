# Two distinct clusters reaching the exterior

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-123](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-123)

## Exploration with free boundary conditions

Take a finite graph $D$, distinct vertices $x,y$, target sets $A,B$ and free random-cluster law with parameter $q\ge1$. Let $C$ be the exact vertex set of the open component of $x$. For $C=S$ the crossing edges are closed and the open graph on $S$ is connected. The weight $q^{k(\omega)}$ factors as $q$ times the component weight on $D\setminus S$, because the number of connected components is additive. The edge factors also separate. Thus
$$
 \Pr(x\leftrightarrow A,\ y\leftrightarrow B,\ x\not\leftrightarrow y)
 =\sum_{\substack{x\in S,\ y\notin S\\ S\cap A\ne\varnothing}}
 \Pr(C=S)\Pr_{D\setminus S}^{\rm free}(y\leftrightarrow B\setminus S).
$$
The last law is obtained by closing every edge touching $S$ and ignoring isolated vertices in $S$. Positive association bounds the increasing event by its free probability on $D$. Summing gives the product upper bound. To pass to an infinite free state, first require the two witnesses to stay inside a fixed box while testing disconnection in growing boxes. Alternatively explore in the infinite state up to the full cluster when it is almost surely finite. For a direct limit with fixed finite targets use the difference of two increasing event probabilities, the joint connections and the same joint connections with $x\leftrightarrow y$ added. Each converges by free monotonicity and exhaustion by cylinder witnesses.

In particular for neighboring origins and targets their respective distance-$R$ shells the product is the square of the free one-arm probability in a translation-invariant state. This bounds the distinct-cluster event. Disjoint paths lying in a single open cluster are outside that event.

[Sources and related work](references.md)

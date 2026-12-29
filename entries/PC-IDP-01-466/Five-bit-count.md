# A direct proof of the five-bit counting inequality

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · Interdisciplinary Problems, Volume I · PC-IDP-01-466

This note gives a proof by hand of the finite step in the five-edge survival comparison. The accompanying enumeration provides an independent check.

## The counting problem

Let $D$ have five elements and let $P$ be a simple graph on $U\subseteq D$ with $3\le |U|\le5$. Let $O\subseteq U$ satisfy the following condition. For each $i\in O$ the graph induced by $U\setminus\{i\}$ has no isolated vertex. Call an edge counted if it has an endpoint in $O$ or is disjoint from another edge. Let $b$ be the number of counted edges, $t$ the number of triangles, and $r=|O|$. Then

$$
 t+r\le\max\{2,2b\}.
$$

## Proof

Suppose first that every edge is counted. Each edge belongs to at most three triangles. Summing incidences gives $3t\le3b$. Also $r\le b$. For $r=0$ this is immediate. For $r=1$, deleting the specified vertex leaves at least two vertices and no isolates, hence at least one edge. For $r\ge2$ the graph has no isolated vertex because any vertex survives deletion of at least one specified vertex. Each connected component with a cycle has at least as many edges as vertices. Each tree component has a leaf, and the neighbor of this leaf cannot belong to $O$, since its deletion would isolate the leaf. A tree on $v$ vertices thus contains at most $v-1$ members of $O$. Summing over components proves $r\le b$.

Now choose an uncounted edge $xy$. Both endpoints lie outside $O$ and every other edge meets $xy$. Consequently $r\le3$ and every triangle contains $xy$, since a triangle omitting either endpoint would have an edge disjoint from $xy$. If there are at least two triangles, each third vertex $z$ contributes two counted edges $xz,yz$. Indeed they are disjoint from $yz',xz'$ respectively for another third vertex $z'$. Thus $b\ge2t$, and $t+r\le t+3\le 2b$. If $t\le1$ and $r\le1$, the bound by two suffices. If $t\le1$ and $r\ge2$, each member of $O$ has a neighbor and no two members of $O$ are adjacent. Each therefore supplies a distinct counted edge. It follows that $b\ge r$ and $t+r\le 2b$.

## Application to the complementary partition

For the residual gain on $D$, use as $U$ the singleton gains of one and as $P$ the pairs with gain two. Let $O$ consist of the singleton gains $i$ for which $D\setminus\{i\}$ gives at least three. When the unbalanced count is positive, the disjoint augmenting paths in the main proof give $|U|\ge3$. Fix $i\in O$ and $j\in U\setminus\{i\}$. From the state with $j$ present, the other three bits in $D\setminus\{i,j\}$ permit a further gain of at least two. Two disjoint witnesses on three bits include a singleton, which supplies the required neighbor of $j$ after deleting $i$.

An ordered partition with gains at least one and three contributes at most one count per omitted singleton or per triangle. Its count $R$ is at most $t+r$. Every counted edge has a complement of gain at least two. For an endpoint in $O$ use the four-set of gain three and remove one bit. For a disjoint edge use monotonicity. Both orders work, giving at least $2b$ balanced partitions. If $R>0$, splitting the two integral flows as in the main proof also gives at least two. Thus the balanced count dominates $R$ in every case.

The code [flow_five.py](flow_five.py) runs over all choices of $P$ and $O$ after fixing labels for $U$ and checks this same inequality. The counts for $|U|=3,4,5$ are 27, 378 and 14,917 respectively.

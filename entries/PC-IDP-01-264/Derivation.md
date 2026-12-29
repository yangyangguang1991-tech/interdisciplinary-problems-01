# Ten vertices and cycle rank

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-264](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-264)

## Statement

A connected ten-vertex graph with at most fourteen actual edges has cycle rank at most five.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Relating the finite census to a cycle-rank claim
The augmented graph has two formal probes that are absent in the ordinary support tested for its cycle rank. In a three-vertex-connected simple augmentation, deleting two edges cannot disconnect the graph because edge connectivity is at least three. Thus the ordinary ten-vertex support needs nine tree edges. At most five further edges remain under the fourteen-edge budget. This places the required core inside a reported rank-six range when the same weights and marks are admitted. It establishes overlap of the hypotheses without treating a report as an independent rerun.

## Application

After both probes are removed, a spanning tree on ten vertices has nine edges. At most $14-9=5$ edges remain, one for each independent cycle. If the graph were disconnected the subtraction would instead use the number of edges of a spanning forest.

## Derivation for the stated claim

Deleting the probes from a simple three-connected augmentation preserves connectedness by the edge version of Menger's theorem, since edge connectivity is at least vertex connectivity. For the stated connected ordinary graph choose a spanning tree. Each remaining edge forms a fundamental cycle containing that edge and otherwise only tree edges. These cycles are independent by their distinct non-tree edges and span by removing all non-tree edges of any even subgraph, leaving an even forest, hence nothing. Their count is at most $14-(10-1)=5$. This bound does not apply unchanged to a disconnected support.


[Sources and related work](references.md)

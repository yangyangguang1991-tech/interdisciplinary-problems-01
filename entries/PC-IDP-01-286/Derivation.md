# Reducing while keeping terminal degrees

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-286](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-286)

## Statement

Deletion, contraction of a doubled internal edge, parallel reduction and elimination of degree at most two are proposed to preserve the terminal degree budget.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Scope of the argument

Suppression of a degree-two internal vertex replaces two incident links by at most one edge at either endpoint. Contraction of a higher-degree vertex can raise terminal degree, so it needs the specific doubled-edge restriction and the prescribed degree accounting.

## Tracking a degree deficit under reductions
Write $D=\sum_{j=0}^3(2-d_j)_+$ for the terminal deficit and $r$ for the actual edge count. Deleting an edge increases $D$ by at most two and increases $2(15-r)$ by two. Contracting a terminal with an internal vertex can remove one original incidence at that terminal, while contracting two internal vertices leaves every marked incidence unchanged until loops or parallel edges are removed. Each further removal pays for at most two lost incidences. Suppression of a degree-two internal vertex with different neighbors preserves their degrees while decreasing $r$. If both neighbors coincide, reduce the parallel edges first. These operations preserve the necessary budget.

## Application

In contracting a doubled edge with an internal endpoint, label any merged terminal by its original mark. No two distinct marks are identified in this step. Suppressing an unmarked degree-two vertex replaces its two incidences by at most one edge at each neighbor. Parallel reduction can only lower the number of distinct endpoint pairs.

## Derivation for the stated claim

Track $2(M-r)-\sum_j(2-d_j)_+$ for budget $M$. Deleting one edge gains two in the first term and loses at most two in the second. Contracting an edge with at most one marked endpoint loses at most that one marked incidence before simplification. Treat any loop or redundant parallel edge as a subsequent deletion for counting purposes. At a degree-two suppression with distinct neighbors each neighbor loses one link and gains one, and the edge count decreases by one. For equal neighbors first use parallel reduction. These operations leave the displayed quantity nonnegative and never identify distinct marks.


[Sources and related work](references.md)

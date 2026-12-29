# Three-connected augmented cores

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-271](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-271)

## Statement

The proposed reduction uses persistence of a common cycle after deleting or contracting an actual edge of a simple three-connected augmented graph.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Scope of the argument

Separate the two probes from the eligible operations. A connected augmentation obtained by deleting an edge need not keep the probes on one cycle. The needed persistence is a statement about the chosen pair in at least one eligible minor.

## Retaining both probes in a two-connected minor
Let $e=ab$ be an ordinary edge. In the deletion minor, removing $a$ or $b$ simply leaves a connected original vertex deletion. Removing any other vertex first leaves a two-connected graph, so removal of $e$ cannot disconnect it. In the contraction minor deletion of the merged vertex is original deletion of $a,b$, while deletion of another vertex preserves a connected contraction. Simplicity rules out a probe parallel to $e$ and hence a probe loop after contraction. Two surviving distinct edges in a two-connected graph lie on a common cycle, allowing a two-edge cycle if the contraction creates parallel edges.

## Application

For deletion of an ordinary edge $e$, removing any one vertex leaves a connected graph even after deleting $e$, since before deletion it was two-connected and had no bridge. After contraction of $e$, deleting the merged vertex removes both old endpoints and leaves a connected graph by three-connectivity. Deleting another vertex commutes with contraction. Both probes survive as nonloops by simplicity, hence belong to a common circuit in these two-connected minors.

## Derivation for the stated claim

Let $e$ be an ordinary edge. Removing any vertex first leaves a two-connected graph by the definition of three-connectivity. If $e$ survives there, it is not a bridge, so deleting it keeps that graph connected. Hence the deletion is two-connected. For contraction, deleting the new vertex removes two original vertices. Deletion of any other vertex commutes with contraction and preserves connectivity. Simplicity excludes loops at the probes. In each minor subdivide the probes once. Two internally disjoint paths between the subdivision vertices now make a cycle through both probes. The three-vertex or parallel-edge base cases must be handled before using this simple-graph argument.


[Sources and related work](references.md)

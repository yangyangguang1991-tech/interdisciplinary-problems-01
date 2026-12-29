# A path criterion for equality

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-198](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-198)

## Statement

Under the stated coefficient bounds and $c>0$, the proposed criterion for $c=xp$ is that every path joining the second pair visits both vertices of the first.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Scope of the argument

A path avoiding one first-pair terminal produces a configuration violating the asserted path property. For the equality test that configuration must also put positive weight in the correct slack. The hypothesis $c>0$ excludes vacuous equality when no second-pair connection exists.

## The two directions of the path criterion
Assume $c>0$ and coefficient nonnegativity of the cleared lower comparison. Choose disjoint crossing paths $P$ from $2$ to $0$ and $Q$ from $1$ to $3$, swapping $2,3$ if needed. Join them by a path internally avoiding both. In the resulting tree let $w$ be the probability of the joining path opening, $a$ the probability of both outer segments toward $0,1$ opening and $d$ the corresponding probability toward $2,3$. Then $x=aw$, $u=dw$, $p=ad(1-w)$ and $c=adw(1-w)$. The lower slack is $adw(1-w)(1-a)$, positive unless both attachments are precisely $0,1$. A positive specialization persists on restoring the omitted edges by coefficient nonnegativity. Every path from $2$ to $3$ contains such a join between its last exit from $P$ before its first visit to $Q$ and that visit. Equality thus requires both marked vertices.

Conversely the component of $2$ after deleting $0$ contains neither $1$ nor $3$, since $Q$ avoids $0$. Similarly the far component beyond $1$ contains neither $0$ nor $2$. These two outside pieces are disjoint and attach to the middle only at their respective cut vertices. The three edge laws factor by the component count. If the two outside connections have joint probability $d_0$, then $u=xd_0$, $p=(1-x)d_0$ and $U$ implies $X$. Hence $c=u(1-x)=xp$.

## Application

The two implications use different facts. A tree specialization gives necessity by nonnegativity of the coefficients of the lower slack. The converse uses independence across the two cut vertices to compute the exact crossing probability.

## Derivation for the stated claim

Assume four distinct marks and finite weights. The disjoint crossing paths exist by the separator argument and $c>0$ implies a single support component containing the marks. In the tree specialization each retained edge has open probability strictly between zero and one. Thus the factor $1-a$ vanishes precisely when both outer segments are empty. On an arbitrary simple path from 2 to 3, stop at its first visit to the second disjoint path, then take the last prior vertex of the first one. This forces the two prescribed attachments on that path. In the converse the two exterior pieces cannot overlap, since overlap would join the far ends while avoiding a compulsory vertex. Their internal edges are disjoint from the intervening piece and the component-count correction at the two cut vertices is constant. Writing the exterior success probabilities as $s,t$ gives $u=stx$, $\mathbb E[XU]=stx$, $p=st(1-x)$ and $c=xp$.


[Sources and related work](references.md)

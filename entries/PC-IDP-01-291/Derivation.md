# A separating interval for heterogeneous scales

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-291](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-291)

## Statement

Among $m+1$ disjoint scale intervals one is empty. It divides weights into an interior range $[a,1/a]$ and extreme coordinates bounded by $\lambda a^{5m}$ after inversion where necessary.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Scope of the argument

For $m$ coordinates place the smaller of each weight and its reciprocal in the scale intervals. Use half-open intervals with a specified endpoint convention. At most $m$ disjoint intervals can be occupied. The numerical gap comes from the construction of the intervals, not from pigeonhole alone.

## The vacancy argument with exact endpoints
For $m\ge1$, $0<\lambda<1$ and $0<\delta_j\le1$ imply $\delta_{j+1}<\delta_j$. Assign each positive activity its folded value $\min(w,w^{-1})$ and assign zero the value zero. The $m+1$ half-open intervals are disjoint, so at least one contains none of the $m$ coordinates. For an empty interval at $j$ every folded value is greater than $a=\delta_j$ or at most $\delta_{j+1}=\lambda a^{5m}$. When $j=0$ the interior is empty. Zero weights simply lie on the deletion face.

## Application

Use half-open intervals $(\delta_{j+1},\delta_j]$ to assign a coordinate on a boundary to exactly one interval. At most $m$ intervals contain coordinates, so one of the $m+1$ intervals is empty. With $a=\delta_j$, every positive coordinate after folding is then at least $a$ or at most $\delta_{j+1}=\lambda a^{5m}$.

## Derivation for the stated claim

For $m>0$, $0<\lambda<1$ and $\delta_0=1$, the positive recursion gives $\delta_{j+1}<\delta_j$. The half-open intervals $(\delta_{j+1},\delta_j]$ are disjoint even at shared endpoints. With $m$ folded coordinates one interval is empty. Coordinates above its upper endpoint lie in $[a,1/a]$ before folding, and the others are at most $\lambda a^{5m}$ after folding. Zero weights may be removed first. The interval with $a=1$ simply has no interior coordinates. No uniform choice of index across different graphs is required.


[Sources and related work](references.md)

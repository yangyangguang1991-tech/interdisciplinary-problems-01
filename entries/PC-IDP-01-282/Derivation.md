# At most eleven vertices in an irreducible core

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-282](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-282)

## Statement

A simple three-connected augmentation with fifteen actual edges and two formal tests has at most eleven vertices.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Scope of the argument

The augmented graph has at most seventeen edges. Minimum degree three gives $3n\le34$ by summing degrees, hence $n\le11$. This concerns the simple three-connected augmentation, not an arbitrary representation with series vertices.

## The last two possible core orders
For a simple three-connected augmentation the minimum degree is at least three. The ordinary budget plus the two formal edges gives at most $34$ incidences, hence $3n\le34$. For $n=11$ the degree sum is even and at least $33$, so it equals $34$: exactly one vertex has degree four and ten have degree three. For $n=10$ the excess over three-regularity is at most four. Removing four distinct marks therefore leaves seven or six vertices in these two cases. All smaller orders are covered by the nine-vertex comparison.

## Application

The sum of degrees is at most $2(15+2)=34$ when both probes count. Minimum degree three gives $n\le\lfloor34/3\rfloor=11$. At eleven vertices there is at most one unit of degree in excess of three, a restriction on any candidate for the last layer.

## Derivation for the stated claim

In a simple three-connected graph each vertex has at least three neighbors, since deleting at most two neighbors of a deficient vertex isolates it. Count each of the two probes once in the edge set. Then $3n\le34$ and $n\le11$. If $n=11$, the even degree sum is exactly 34. Ten vertices have degree three and one has degree four. Removing the two disjoint probes costs exactly one degree at each of their four endpoints. This gives the initial terminal deficit constraint for subsequent edge deletions.


[Sources and related work](references.md)

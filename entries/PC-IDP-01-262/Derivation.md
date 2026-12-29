# An equivalent normalized ratio

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-262](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-262)

## Statement

For $p>0$ both bounds are equivalent to $\lvert1-hc/p\rvert\le1-h\max(x,u)$.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Equivalence on the positive-crossing domain
Set $m_0=\max(x,u)$. The inequality $1-hc/p\le1-hm_0$ reduces to $c\ge pm_0$ since $h,p>0$. The other half $1-hc/p\ge-1+hm_0$ gives $hc\le p(2-hm_0)$. The proposed radius $1-hm_0$ lies in $[q,1]$ and both equivalences are reversible. At $q=1$ the ratio loses all information about $c$, and at $p=0$ the ratio is undefined. These endpoints must be decided with the unscaled tests.

## Application

Multiply the absolute-value inequality by $p>0$. Its upper half is $hc\ge hp\max(x,u)$ and its lower half is $hc\le p(2-h\max(x,u))$. Cancel $h$ only for $q<1$. At $q=1$ the absolute-value identity loses the lower comparison.

## Derivation for the stated claim

Set $a=\max(x,u)$. For $p>0$ the two inequalities are $ha\le hc/p\le2-ha$. Subtracting from one reverses both orders and yields $-(1-ha)\le R\le1-ha$. Since $1-ha\ge q>0$, this is equivalent to the asserted absolute bound. Conversely multiply by $p$ and divide the lower inequality by $h>0$. At $p=0$ the original pair of comparisons forces $0\le c\le0$. There is then no quotient to estimate.


[Sources and related work](references.md)

# Strict covariance in the tested class

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-197](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-197)

## Statement

With the lower bound in force, strict positivity requires all four terminals in one support component and two vertex-disjoint crossing paths.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Scope of the argument

Strict positivity deduced from a lower bound needs a strictly positive relevant marginal and a realizable crossing. In finite positive support a prescribed configuration has positive mass. Necessity requires the separate vanishing argument in the absence of a witness.

## A support characterization for strict covariance
Exact crossing has positive probability precisely when there are two vertex-disjoint support paths between the two tested sets. A crossing configuration supplies the paths in distinct components, while opening just the paths supplies the configuration. If there is no such pair, a separator of size at most one gives independence by the component factorization. If the four marks are in different support components, one event is impossible or the two events are functions of separate components. Conversely in a single component $x,u>0$, and two disjoint paths give $p>0$. The assumed lower bound then yields $c>0$. This proof of necessity does not require an upper comparison.

## Application

A pair of disjoint paths in the positive support can be opened with every other edge closed at positive probability for finite weights and $q>0$. This gives $p>0$. In a common support component the relevant marginal is positive, so the lower comparison forces $c>0$. Distinct support components instead give a product law.

## Derivation for the stated claim

Use the support after deleting all zero-weight edges. If one marked pair has no path, its indicator is constant zero. If each has a path but the pairs are in different components, component counts and weights split, giving covariance zero. In the remaining case the separator argument below proves necessity of two disjoint paths. Conversely open exactly such a path pair and close every other edge. Its weight is positive and it gives exact crossing. One positive path for the first marginal then yields $c\ge xp>0$. This converse uses only the lower comparison.


[Sources and related work](references.md)

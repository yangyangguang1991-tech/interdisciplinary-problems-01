# Normalizing a mixed boundary

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-292](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-292)

## Statement

Extract the square of each strong weight from the two-sample numerator and use its reciprocal as the small coordinate.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Scope of the argument

Each of two copies contributes degree at most one per edge. For a strong variable $z$, dividing by $z^2$ turns exponents $0,1,2$ into degrees $2,1,0$ of $1/z$. The removed factor is positive. This reversal explains why contraction is the constant term.

## Recovering the precise contraction factor
In the scaled law the exponent of $q$ is the nullity $|A|-r(A)$. For a compulsory strong set $T$ and a remaining set $B$, the rank identity $r(T\cup B)=r(T)+r_{/T}(B)$ gives nullity $|T|-r(T)+|B|-r_{/T}(B)$. Factoring out the product of the strong weights in each sample and setting their reciprocals to zero therefore multiplies the contracted two-sample expression by $q^{2(|T|-r(T))}$. This applies even if $T$ contains cycles. Dropping that factor would affect the numerical lower estimate.

## Application

In a two-copy expression an edge has exponent $e\in\{0,1,2\}$. Extracting $w^2$ changes its residual monomial to $(1/w)^{2-e}$. The constant term therefore corresponds to inclusion in both copies, so both contractions must be performed. Treating the reciprocal as an ordinary deletion variable would reverse the boundary state.

## Derivation for the stated claim

For a strong set $T$ the terms surviving at zero reciprocal weights are precisely those with both samples containing $T$. In one sample the rank identity $r_G(T\cup S)=r_G(T)+r_{G/T}(S)$ splits the nullity as $|T|-r_G(T)+|S|-r_{G/T}(S)$. Multiplying the two weights yields the constant $q^{2(|T|-r_G(T))}$. A missing weak edge produces an ordinary deletion instead. Loops in the contraction are counted in the new nullity and cause no exception.


[Sources and related work](references.md)

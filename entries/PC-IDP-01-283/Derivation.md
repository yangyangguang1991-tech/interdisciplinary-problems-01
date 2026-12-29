# Transmission of a ratio margin

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-283](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-283)

## Statement

The proposed two-piece argument bounds each local absolute ratio by the interface normalizer $K$.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Composition and coefficient tests

For a two-terminal replacement with isolated-network masses $S$ for separation and $T$ for connection, attachment multiplies weights by $S/q^2$ and inserts a virtual edge of activity $qT/S$. Indeed separation removes two components on identification. Connection removes one when the host is already connected at the terminals and two otherwise. Parallel bundles have effective activity $\prod(1+z_e)-1$ by summing nonempty configurations.

Glue two blocks on a pair of vertices tested in both. Denote their interface probabilities by $u,v$, their exterior probabilities by $x,y$, their crossing probabilities by $p_1,p_2$ and their covariances by $c_1,c_2$. Put $K=1-huv$, $D_i=p_i-hc_i$. Under the product law the gluing density is $(1-hUV)/K$ for interface indicators $U,V$. The new first event is $X+I_1 V$ and the second $Y+I_2 U$. Here crossing in a block means the exterior components are distinct and each touches one interface vertex. This also shows that the new exact crossing requires both old crossings. Consequently

$$
x'=x+vD_1/K,\quad y'=y+uD_2/K,\quad p'=p_1p_2/K .
$$

For the product event multiply the two indicator formulas, using $I_1U=I_2V=0$. Its expectation after gluing, times $K$, is

$$
xy-h(xu+c_1)(yv+c_2)+p_1(yv+c_2)+p_2(xu+c_1).
$$

Subtract the product of the marginals to obtain $K^2(p'-hc')=D_1D_2$. Thus $R'=R_1R_2/K$ where defined. Under both local ratio bounds $\lvert R_i\rvert\le K$, hence $\lvert R'\rvert\le\min_i\lvert R_i\rvert$. For fixed $q<1$, if $\lvert R'\rvert\to1$ then $u,v\to0$. The stronger normalized comparison additionally needs a bound on the new exterior margins.

## Scope of the argument

A bound on each local modulus by $K$ bounds their product by $K^2$. Check the number of copies of $K$ in the global denominator before inferring contraction. The limiting case of a zero denominator cannot be treated by division.

## A sharp use of the interface denominator
The local estimates imply $|R_1|\le1-hu\le K$ and $|R_2|\le1-hv\le K$ with $K=1-huv\ge q$. Consequently $|R'|=|R_1R_2|/K\le\min(|R_1|,|R_2|)$. The loss on either side is retained, since replacing the other modulus by $K$ cancels the denominator exactly. This also shows why merely bounding both initial ratios by one would be insufficient when $K<1$. To include the new exterior marginals one must additionally use the nonnegative gluing remainder.

## Application

Since $u,v\le1$, both $1-hu$ and $1-hv$ are at most $K=1-huv$. If $|R_1|\le K-\delta$ and $|R_2|\le K$, the identity $R'=R_1R_2/K$ gives $|R'|\le K-\delta$ as $K\ge q>0$. The interface normalization therefore retains this absolute slack.

## Derivation for the stated claim

For the first piece $|R_1|\le1-hu\le K$, and analogously $|R_2|\le1-hv\le K$. Hence a local deficit $\eta=K-|R_1|$ gives $|R'|\le K-\eta$. To keep the margin at the changed exterior probability, when $R_1>0$ use $p_1\le1-u$ to get $|R_1R_2|+hv p_1R_1\le R_1(1-hv+hv p_1)\le K(1-hx)$. For $R_1\le0$, $x'\le x$ suffices. Exchanging the pieces gives the other bound. If a local crossing has zero probability the local comparisons imply zero covariance there, and the undivided product identity gives zero covariance after gluing.


[Sources and related work](references.md)

# A limitation on a five-vertex complete graph

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-278](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-278)

## Statement

Five of six tested placements on the modified complete graph give a negative formal coefficient in the chosen transform.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## What a failed coefficient test rules out
Write $ij$ for the edge $\{i,j\}$, and let $E$ consist of $02,03,04,12,13,14,23,24,34$ in this order. For $A,B\subseteq E$ form the partitions $P$ into components of $A$ with $0,1$ identified, and $Q$ into components of $B$ with no identifications. Count isolated vertices. Put $k=|P|+|Q|-2$ and $\alpha_e={\bf1}_{e\in A}+{\bf1}_{e\in B}$. All sums below run over ordered pairs of subsets.

For a partition $D$ let $D_i$ denote the block of $i$. The ordered mark $S=(s,r)$ gives three sets of blocks with polynomial weights

$$
 (\{D_s\},x^2),\qquad(\{D_r\},H),\qquad
 (\{D_s,D_r\},x(1+H)).
$$

Use the same rule for $T=(t,v)$ with $y$ replacing $x$. Retain repeated list entries. Define $F_D$ as the sum of products of weights over pairs of entries whose block sets intersect, one entry from each list. Add $xyH(1+H)$ once if the two last block sets are equal and have size two. With $I={\bf1}_{s=0}$ and $J={\bf1}_{t=0}$ the precise test polynomial is

$$
 \sum_{A,B}\;\sum_{a,b,u=0}^{2}
 [x^a y^b H^u]\,(F_P-F_Q)\,
 x^a y^b w^\alpha z^k(1+z)^{11-k-u-Ia-Jb}.
$$

Here $w^\alpha=\prod_{e\in E}w_e^{\alpha_e}$. Every contributing term has $k\le7$ and $u+a+b\le4$, so no inverse powers are required.

For each of $(S,T)=(02,03),(02,13),(02,23),(02,34),(23,24)$, reading each mark in the displayed order, $r,v$ are distinct members of $\{2,3,4\}$. The coefficient of $x^0y^0$ in $F_D$ is $H^2{\bf1}_{D_r=D_v}$. Extract the square-free monomial on the four edges $0r,0v,1r,1v$ with exponent zero elsewhere. Now $B$ must complement $A$ on this square. A singleton $A$ contributes $-1$ at $k=3$ in each of four ways. Of the six two-edge choices, the two matchings give $+1$ at $k=3$. Two edges sharing $0$ or $1$ connect $r,v$ in both samples, and two sharing $r$ or $v$ connect them in neither. Empty $A$ contributes $-1$ at $k=4$, the four triples give $+1$ each at $k=4$, and full $A$ gives $+1$ at $k=5$. The unused fifth vertex is isolated in both samples. The resulting coefficient polynomial is

$$
 -2z^3(1+z)^6+3z^4(1+z)^5+z^5(1+z)^4.
$$

Thus the coefficient at $z^3$ is $-2$ in all five cases. This rejects a termwise certificate and leaves numerical signs at admissible arguments undecided.

For $(02,12)$ the previous slice vanishes identically. To check all slices, encode $\alpha$ by $\sum_{j=0}^8\alpha_{e_j}3^j$ with the edge order above. The program computes both partitions by graph traversal for every one of the $512$ masks. For fixed $a,b,u$ it accumulates the score differences from all $512^2$ ordered pairs by this code and $k$. For each bin of sum $c$ and exponent $d=11-k-u-Ia-Jb$, it adds $c\binom{d}{j}$ at degree $k+j$ for every $0\le j\le d$. Combine all $u$ before counting signs. No two distinct edge words collide in base three. Each score has at most $18$ monomials counted with multiplicity. Even the sum of absolute expanded contributions is at most $2^{18}\cdot36\cdot2^{11}<2^{45}$, within signed 64-bit arithmetic. The numbers of negative coefficients in the five cases in order are $57511$, $29545$, $24891$, $38556$ and $31614$. The remaining case $(02,12)$ has $412084$ positive coefficients and zero negative ones. The supplied program `placement.py` checks both the complete census and the displayed coefficient polynomial.

## Application

The five failing placements refute a universal coefficientwise sign for the indicated transform by one negative term in each. The sixth placement gives no such obstruction in the test. Even a polynomial like $(1-x)^2$ has a negative coefficient while staying nonnegative at positive inputs.

## Derivation for the stated claim

In a two-copy expansion the multiplicity sequence takes values zero, one or two. Encoding by $\sum_i e_i3^i$ is injective by successive remainders modulo three. Hence cancellation across distinct monomials cannot account for a negative position in the final array. The sign of one position concerns coefficientwise certification only. At a given point all monomials with nonnegative inputs contribute simultaneously and their sum may still be positive. The six placements must be kept distinct until a permutation preserving both the underlying graph and the test pattern has been proved.


[Sources and related work](references.md)

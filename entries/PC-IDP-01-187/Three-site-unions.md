# Random-cluster inequalities under unions along three sites

Yang-Guang Yang | [ORCID](https://orcid.org/0000-0001-9236-7544)

[Typeset paper](Three-site-unions.pdf) / [Source](Three-site-unions.tex) / [Exact arithmetic](unions.py) / [Output](unions.txt) / [Independent check](interpolate.py) / [Output](interpolate.txt)

## Statement

Give each spanning edge set $F$ of a finite undirected multigraph weight $q^{k(F)}\prod_{e\in F} y_e$, where the component count includes isolated vertices, $0<q<1$ and the edge variables are distinct. Write $h=1-q$. Of three distinct sites, choose two as ordered roots and one as a mark. Denote the five partition sums by $N,A,B,C,D$ in the order all separate, first root with mark only, second root with mark only, roots together only, all together. Put
$$
 T=N+A+B+q(C+D),\qquad P=AT,\qquad Q=BT,\qquad R=DN-C(A+B),
$$
$$
 E=A^2+B^2,\qquad M=P+Q-E,\qquad F_0=AB.
$$
A triple $(p,b,z)$ belongs to the cone $\mathcal K$ if
$$
 0\le hz\le\min(p,b),\qquad 4pb\ge hz\{2(p+b)+qz\}.                     \tag{1}
$$
At any single activity monomial use lower case $p,b,z,e,m,f$ for the coefficients of $P,Q,R,E,M,F_0$. Say that the network admits an allocation if at every such monomial we can find $p'\le p$, $b'\le b$ with
$$
 p'+b'=m,\qquad (p',b',z)\in\mathcal K,\qquad p',b'\ge hf.              \tag{2}
$$
In particular the two deductions sum to $e$. They can vary with the monomial and with $q$.

**Theorem.** Suppose two networks admit allocations for the same choice of roots and mark. Identify the three corresponding sites, making no other identifications and keeping the edge sets disjoint. The union admits an allocation. The result can be iterated, and applies to every orientation if the initial hypotheses hold for every orientation.

For example the three sites can be the hubs of $K_{3,n}$ for arbitrary $n$. Each star centered at one of the other vertices is a starting network. A direct verification for a star is given below. The conclusion here concerns the fixed three hubs. General four-vertex queries on arbitrary graphs require additional arguments.

## A linear test for the allocation

Take $u+v=1$ and $u\ge v\ge0$. Use the following tests and their images under exchange of $p,b$.
$$
 (u-v)p+vm\ge tz.                                                       \tag{3}
$$
Use $(u,v,t)=(1,0,h)$ and all
$$
 t=h/2+\sqrt{huv}\quad\text{with}\quad t\ge h.
$$
We claim that (2) is equivalent to $z\ge0$ and these tests. First, the quadratic bound on a nonnegative triple satisfying the linear bounds of (1) is equivalent to positive semidefiniteness of
$$
 \begin{pmatrix}2p-hz&-\sqrt h\,z\\-\sqrt h\,z&2b-hz\end{pmatrix}.
$$
Indeed its determinant is $4pb-2hz(p+b)-hqz^2$. It suffices to evaluate on nonnegative unit vectors $(\sqrt u,\sqrt v)$ because the off-diagonal entry is nonpositive. This gives $up+vb\ge tz$. Values $t<h$ follow from the two linear bounds. Thus any feasible allocation gives (3) by replacing $p'$ with the larger $p$ in $(u-v)p'+vm$.

Conversely $p,b\ge f$ and $m\ge2f$ by multiplication. Choose $p'$ as close to $m/2$ as possible in $[m-b,p]$ and put $b'=m-p'$. Both are at least $f$. When the midpoint is feasible the test at $u=v=1/2$ gives (1), since $(h+\sqrt h)/2\ge h$ and this is the largest required $t$. Otherwise the smaller retained coordinate is $p$ or $b$. Giving it the larger weight minimizes each weighted sum and (3) gives exactly the needed bound. This proves the claim. In particular $\mathcal K$ is closed under addition and nonnegative scaling.

## The three identifications

Write
$$
 J=N+qC,\quad W=A+B+qD,\quad H=J+qW,\quad T=J+W.
$$
Use subscripts 1 and 2 for the factors. Decorate the state sums of the union with a star and multiply them all by $q^3$. If the terminal ranks of two states are $i,j$ and that of their joined partition is $l$, a pair of states acquires the factor $q^{i+j-l}$ after this scaling. The rank is three minus the number of classes on the sites. Indeed there are $3-i$ and $3-j$ terminal components before identification and $3-l$ afterwards. Consequently
$$
 N_* =N_1N_2,\qquad A_* = A_1N_2+N_1A_2+qA_1A_2
$$
with the corresponding rules for $B,C$. Also $H_*=H_1H_2$ by weighting the joined partition by $q^l$, and $J_*=J_1J_2$ by restricting to states where the mark is separate on both sides. Thus
$$
 W_*=W_1J_2+J_1W_2+qW_1W_2 .
$$
A coefficient of any starred quadratic has the common positive factor $q^6$ relative to the actual union.

Fix one activity monomial in each network. Their product has a unique restriction to each side. In the remaining algebra symbols for quadratic polynomials denote their coefficients at these monomials, including the following abbreviations on each side.
$$
 s_0=NJ,\quad d=NW,\quad x=AJ,\quad y=BJ,\quad c=qR,\qquad d=x+y+c,
$$
$$
 g_A=qAW=q(P-x),\quad g_B=qBW=q(Q-y),\quad
 l_A=qA^2,\quad l_B=qB^2,\quad L=g_A+g_B-l_A-l_B .
$$
The identity for $d$ uses $qR=NW-J(A+B)$. All quantities are nonnegative, including $L=q(M-x-y)$ since $g_A\ge l_A$ and $g_B\ge l_B$.

From each starred quadratic $V_*$ remove $V_1s_{0,2}+s_{0,1}V_2$ and denote the remainder by $V_\circ$. These removed terms already pass (3) and have nonnegative $R$ by the input hypotheses. Multiplication gives
$$
\begin{aligned}
 R_\circ&=d_1d_2-x_1x_2-y_1y_2,\\
 P_\circ&=(x_1+g_{A,1})d_2+(x_2+g_{A,2})d_1\\
 &\quad+qx_1x_2+x_1g_{A,2}+g_{A,1}x_2+g_{A,1}g_{A,2}.
\end{aligned}                                                            \tag{4}
$$
For $R_\circ$ substitute into $qR_*=N_*W_*-J_*(A_*+B_*)$. For $P_\circ$ use $T_*=J_1J_2+W_1J_2+J_1W_2+qW_1W_2$ and the three terms of $A_*$. Exchanging $A,x$ with $B,y$ gives $Q_\circ$. In particular $R_\circ\ge0$.

## Paying the combined deduction

Consider just the $A^2$ part of $E_\circ$. Set $n_i=A_iN_i$, again a coefficient. Its value is
$$
 A_1^2(N_2^2-s_{0,2})+(N_1^2-s_{0,1})A_2^2
 +2n_1n_2+2l_{A,1}n_2+2n_1l_{A,2}+l_{A,1}l_{A,2}.
$$
The first two terms are nonpositive and $0\le n_i\le x_i$. In (4) the last three terms cover $x_1l_{A,2}+l_{A,1}x_2+l_{A,1}l_{A,2}$. To pay the remaining linear terms use $d_i\ge x_i$ in $l_{A,1}d_2+d_1l_{A,2}$. This leaves the lower bound
$$
 \begin{aligned}
 P_\circ-(A^2)_\circ\ \ge{}&
 x_1d_2+d_1x_2-(2-q)x_1x_2\\
 &+(g_{A,1}-l_{A,1})d_2+d_1(g_{A,2}-l_{A,2}).
 \end{aligned}
$$
Add its $B$ counterpart. Writing $I=x_1y_2+y_1x_2$ gives
$$
\begin{aligned}
 M_\circ\ge{}&2I+q(x_1x_2+y_1y_2)+(x_1+y_1)c_2+c_1(x_2+y_2)\\
 &+L_1d_2+d_1L_2.
\end{aligned}                                                           \tag{5}
$$
Only the sum is used in (5). Subtracting $A^2$ from $P$ and $B^2$ from $Q$ as a prescribed final allocation would require a separate justification and can fail.

## Reduction to six rays

Fix a test in (3), put $w=u-v$ and write on either side
$$
 a=qx,\qquad b_0=qy,\qquad \lambda=w g_A+vL.
$$
In this section use $b_0$ for the scaled $y$ coefficient to avoid confusion with the coefficient of $Q$. We have
$$
 \lambda\ge\max\{0,\ t c-u a-vb_0,\ w(hc-a)\}.                          \tag{6}
$$
The middle expression follows by multiplying (3) for the input by $q$ and subtracting $ua+vb_0$. The last follows from $P\ge hR$, hence $g_A\ge hc-a$.

For the next formula denote the two vectors $(a,b_0,c,\lambda)$ by $(a,b,c,l)$ and $(d,e,f,g)$ locally. By (4), dropping the nonnegative second line of the formula for $P_\circ$, and by (5), $q^2(wP_\circ+vM_\circ-tR_\circ)$ is bounded below by
$$
\begin{aligned}
 B={}&(2w+qv)ad+(1-t)(ae+bd)+qvbe\\
 &+q\{(u-t)(af+cd)+(v-t)(bf+ce)-q t cf\\
 &\hspace{29mm}+l(d+e+qf)+g(a+b+qc)\}.
\end{aligned}                                                           \tag{7}
$$
Here $qvbe$ is the product $q\cdot v\cdot b\cdot e$. In particular the coefficient $1-t$ uses $w+2v=1$. Increasing either last coordinate can only help.

For $v>0$ the following six rays suffice to test (7).
$$
\begin{array}{ll}
 V_1=(1,0,0,0), & V_2=(0,1,0,0),\\
 V_3=(0,0,1,t), & V_4=(t/u,0,1,0),\\
 V_5=(0,(t-wh)/v,1,wh), & V_6=(h,(t-uh)/v,1,0).
\end{array}
$$
Indeed $c=0$ reduces to the first two rays after lowering the last coordinate to zero. Otherwise scale to $c=1$. On $0\le a\le h$ the lower surface of (6) is split by $b=(t-wh)/v-a$ into two planar regions. On $a\ge h$ the split is along $b=(t-ua)/v$ as far as $a=t/u$. To avoid introducing an artificial vertex at $(h,0)$, combine the two regions on which $t-ua-vb$ is largest. This polygon has successive corners $(0,0),(t/u,0),(h,(t-uh)/v),(0,(t-wh)/v)$. The region where $w(h-a)$ is largest is the segment between the latter two lifted corners plus the positive $b$ direction. The zero region is the segment joining the lifted corners at $a=h,t/u$ plus the positive $a,b$ directions. This description also works for $w=0$ by subdivision. Thus bilinearity reduces the claim to the 21 unordered pairs.

## A small integer certificate

At the endpoint $(u,v,t)=(1,0,h)$, (6) reduces to $\lambda\ge\max(0,hc-a)$. Use $V_1$ and $V_2$ followed by $(0,0,1,h)$ and $(h,0,1,0)$. The upper triangle of (7) in this order is
$$
 \begin{pmatrix}
 2&q&q&2h+q^2\\
  &0&0&0\\
  & &q^2h&qh\\
  & & &2h^2+q^2h
 \end{pmatrix}.
$$
For the curved tests let $r=2v$, $s=\sqrt{h/(4uv)}$. Both are in $(0,1]$ since $t\ge h$. Then
$$
 u=1-r/2,\quad w=1-r,\quad h=r(2-r)s^2,\quad t=r(2-r)s(1+s)/2.
$$
In $V_4,V_5,V_6$ replace the three fractions in order by
$$
 rs(1+s),\quad (2-r)s(1-s+2rs),\quad (2-r)s(1-s+rs).
$$
Now $8B(V_i,V_j)=\sum C_{kl}r^ks^l$ has integral coefficients and degrees at most seven and six respectively. Indeed the first two ray coordinates have degrees at most $(2,2)$, the third is constant and the fourth has degrees at most $(3,2)$. The denominators are powers of two canceled by the factor eight.

Substitute $r=X/(1+X)$, $s=Y/(1+Y)$ and multiply by $(1+X)^7(1+Y)^6$. Each resulting coefficient is
$$
 D_{mn}=\sum_{k=0}^m\sum_{l=0}^n
 C_{kl}\binom{7-k}{m-k}\binom{6-l}{n-l}
 \quad(0\le m\le7,\ 0\le n\le6).
$$
The table gives the count of strictly positive coefficients for each pair. The minimum is zero in every cell. Of the 1176 coefficients, 956 are positive and 220 vanish.
$$
\begin{array}{c|rrrrrr}
 i\backslash j&1&2&3&4&5&6\\ \hline
 1&55&54&54&55&54&55\\
 2&  &47&47&47&47&47\\
 3&  &  &36&40&40&40\\
 4&  &  &  &40&40&41\\
 5&  &  &  &  &36&40\\
 6&  &  &  &  &  &41
\end{array}
$$
For a reproducible finite proof, form the coefficient arrays of the six displayed rays by the substitutions above. For each $1\le i\le j\le6$ substitute their arrays in (7), using ordinary convolution for multiplication. Multiply by eight and apply the displayed binomial sum for $m=0,\ldots,7$ and $n=0,\ldots,6$. Count the positive entries and take the minimum over these 56 integers. For instance $B(V_1,V_2)=1-t$, so the scaled numerator before transformation is $8-4r(2-r)s(1+s)$. The formula gives 54 positive coefficients, with zeros at $(7,6)$ and $(6,6)$.

This proves nonnegativity on the open unit square. Polynomial continuity includes the edges $r=1$ or $s=1$. Equation (7) now gives (3) for the remainder, also with the roots reversed. Restoring the terms removed before (4) and using the linear test proves (2). This completes the proof of the theorem.

## Starting networks and four-site consequences

For a single star give its three edges to the ordered roots and mark activities $qi,qj,qk$. Divide all state sums by $q^4$. The tree rule gives
$$
 N=1+i+j+k,\quad A=ik,\quad B=jk,\quad C=ij,\quad D=ijk.
$$
Then $R=ijk(1+k)$, and $P-A^2$ and $Q-B^2$ each dominate $R$ and $AB$ coefficientwise. Indeed the two terms of $R$ occur from the other root edge in $N$ and from $AB$. The triple $(z,z,z)$ belongs to (1) for $z\ge0$ by the linear tests, and increasing either first coordinate preserves membership. This proves (2). Repeated union gives the assertion for $K_{3,n}$ without a size restriction.

More generally one may interleave these unions with the site transfers and two-terminal attachments proved in [the attachment theorem](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-249/Extensions.md). For example, take two fans of arbitrary numbers of independent stars on triples $(o,i,v)$ and $(o,i,w)$ respectively, with all centers distinct. Identify just $o,i$ between the fans. Each side satisfies (2) in all orientations by the star calculation and the theorem. Thus the separate four-site gluing theorem in [the coefficient paper](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-249/Coefficient-cone.md) applies.

Specifically, for any pairing of $o,i,v,w$, write $X,Y$ for the two connection indicators, $\gamma$ for their covariance and $\pi$ for the probability of exactly two terminal components each containing one endpoint of each pair. For either marginal $\mu$ and partition function $Z$, that theorem gives nonnegative coefficients for
$$
 Z^2(\gamma-\mu\pi),\qquad Z^2\{2\pi-h(\gamma+\mu\pi)\}.
$$
The two operations are distinct. Each fan is built by identifying three sites. The two completed fans meet only at the roots. The four-site assertion uses the all-orientations hypothesis at this last step.

## Reproduction and relation to prior results

With Python 3.11 or later run **python -B unions.py** and **python -B interpolate.py** without optimization. Compare the output with **unions.txt** and **interpolate.txt**. The first uses exact sparse convolution. The second evaluates the lower bounds in (4) and (5) before collecting them into (7) and recovers the transformed coefficients by rational interpolation. Its grid has eight by seven points, sufficient by the degree bounds. It separately computes the join of all pairs of site partitions and tests the quadratic identities on a basis of input evaluations. The article uses only the small integer certificate for the sign in (7).

The general problem is [Ciceksiz and Ravichandran, Conjecture 6.3](https://arxiv.org/html/2610.00549v1#S6). Related arguments include Liuning Peng's [three-terminal analysis](https://gist.github.com/Magicalliuning/c77dc85412d5c822276663fd6b92236f) and [two-separator operator closure](https://gist.github.com/Magicalliuning/7d89a95eb7ef1bdac18d25c8a1d4859a). The latter concerns two shared vertices. Here the invariant is a coefficient inequality with a movable deduction, and all three sites are shared. No general solution or claim of priority is implied. The two companion papers by Yang-Guang Yang used for the additional applications accompany this paper in the same entry.

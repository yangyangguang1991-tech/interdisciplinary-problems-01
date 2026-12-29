# Three-terminal inequalities under repeated attachments

Yang-Guang Yang | [ORCID](https://orcid.org/0000-0001-9236-7544)

[Typeset paper](Extensions.pdf) / [Source](Extensions.tex) / [Exact calculation](extensions.py) / [Output](extensions.txt) / [Finite starting classes and gluing theorem](Coefficient-cone.md)

## Statement

Use the random-cluster weight $q^{k(F)}\prod_{e\in F}y_e$ on spanning subgraphs $F$ of a finite undirected multigraph, counting all isolated vertices in $k(F)$. Fix $0<q<1$, let $h=1-q$ and use distinct indeterminates for all edge activities. In a network with three distinct sites take two as roots and the third as a mark. Write $N,A,B,C,D$ for the five state sums in the order all separate, first root with mark only, second root with mark only, roots together only, all together. Define
$$
 U=A+B,\quad S=N+U,\quad L=C+D,\quad T=S+qL,\quad Z=S+L,
$$
$$
 P=AT,\quad Q=BT,\quad R=DN-CU,\quad E=A^2+B^2,\quad F=AB .
$$

At each activity exponent let $p,b,z,e,f$ be the coefficients of $P,Q,R,E,F$. Require that one can deduct a total $e$ from the first two coordinates, by some $0\le\delta\le e$, leaving $p'=p-\delta$, $b'=b-e+\delta$ with
$$
 p',b'\ge hf,\qquad 0\le hz\le\min(p',b'),\qquad
 4p'b'\ge hz\{2(p'+b')+qz\}.                                 \tag{1}
$$
Require this for every choice of mark. The companion paper proves this property for networks of cycle rank at most six or at most sixteen edges. The preservation theorem below does not require a size bound.

**Theorem.** Start with any network satisfying (1). Repeat the following operations in any order. One may attach an arbitrary two-terminal network between any two of the three current sites. One may also transfer a site to a fresh vertex by joining the old and new vertices with a two-terminal network. All other vertices of a new network must be fresh. The resulting three sites satisfy (1) after every operation, for each choice of mark. The choice of $\delta$ can depend on the exponent, the orientation and $q$.

For instance take vertices $1,\ldots,n$ and connect every pair at distance at most three in this order. With the last three vertices as sites, (1) holds for all $n\ge3$. Begin with the triangle, transfer the oldest site to the new vertex by a single edge and add the other two edges to the two retained sites. The cycle rank is $2n-5$ and the number of edges is $3n-6$. Arbitrary independent replacements of the edges by networks with disjoint interiors are allowed. Edges can also be omitted by setting their activities to zero.

## Coefficient rules

Write $X\succeq Y$ when $X-Y$ has nonnegative coefficients. The last two requirements of (1) on a triple $(a,b,z)$ describe a convex cone. Under the linear constraints the quadratic inequality is equivalent to
$$
 \sqrt{(a-b)^2+hz^2}\le a+b-hz .
$$
The triangle inequality gives closure under addition. Increasing either first coordinate preserves membership, since adding a triple with nonnegative first coordinates and zero third coordinate is permitted. Thus valid deductions may be added, scaled by nonnegative constants, or reduced if a smaller total is required. The resulting five-coordinate condition is also closed under nonnegative combinations. For $w\ge l\ge0$ the triple $(w,hl,l)$ belongs to the cone, since its quadratic slack is $hl(2w-(2-q)l)$. The same holds with the first two coordinates exchanged.

In particular $R\succeq0$ and $DN\succeq AC+BC$ initially in any orientation. For all calculations below compare one coefficient in the new variable at a time and then each old activity monomial separately.

## Adding an edge between current sites

Give the edge activity $qt$. If the ends are separate, opening it reduces the number of components by one and contributes a multiplier $t$. Otherwise the multiplier is $qt$.

**Two roots.** Only $C,D$ change, to $(1+qt)C+tN$ and $(1+qt)D+tU$. Therefore $(P,Q,R)$ is multiplied by $1+qt$, whereas $E,F$ are unchanged. Keep the old deductions in the constant term and use the undeducted triple scaled by $q$ in the linear term.

**First root and mark.** Only $A,D$ change, to $A+t(N+qA)$ and $D+t(B+C+qD)$. Set
$$
 K=N+qC,\qquad G=N+q(U+C)+q^2D=qT+hK,\qquad J=N+qA .
$$
The new $T$ is $T+tG$. The linear term of $R$ is $(B+C+qD)N-CJ=qR+BK$. Thus the constant term is unchanged and the linear and quadratic terms of the five coordinates are
$$
\begin{aligned}
 t^1&:\quad q(P,Q,R,0,0)+(W,hY,Y,2AJ,BJ),\\
 t^2&:\quad (JG,0,0,J^2,0),\\
 W&=NT+AG,\qquad Y=BK.
\end{aligned}
$$
In the quadratic term deduct $J^2$ since $G-J=q(B+C)+q^2D$. In the linear term begin with the old deductions scaled by $q$. If $2AJ$ requires a smaller total, restore the excess. Otherwise charge the increase to $W$ alone. The increase is bounded coefficientwise by $2AN+qA^2$ since $2AJ-qE=2AN+qA^2-qB^2$. Now
$$
 W-2AN-qA^2-Y=N^2+qNC+q(ND-BC)+qA(B+C)+q^2AD\succeq0 .
$$
Thus the remaining increment has the form $(w,hl,l)$ with $w\ge l$, at the coefficient of $Y$ denoted by $l$. Its first two coordinates both dominate $hBN$. Since $BJ=qF+BN$, this supplies the required increase in the product bound as well. Interchanging the roots proves the other case. The distinction between a root pair and an incident pair is needed even though the hypothesis is symmetric in the three sites.

## Transferring a site

For a new leaf of edge activity $qt$, divide the five state sums by the common factor $q$ for the following calculations. Opening the edge gives $t$ times the old state vector. If the mark moves, the closed part is $(S,0,0,L,0)$, so $(P,Q,R)$ becomes $t(1+t)(P,Q,R)$ and $(E,F)$ becomes $t^2(E,F)$. The assertion follows by taking no deduction in the linear term.

If the first root moves, the closed vector is $(N+A+C,0,B+D,0,0)$. The constant term has only second and fourth coordinates nonzero, $(B+D)Z$ and $(B+D)^2$. The latter can be deducted from the former. The quadratic term is the old five-tuple. For the linear term one obtains
$$
 (P,Q,R,0,0)+(hM,W,M,2B(B+D),A(B+D)),
 \quad M=AL,\quad W=Q+DT+hBL.
$$
Indeed the linear terms of $P,Q,R$ are $AZ,(B+D)T+BZ,R+AL$. Start with the old deductions. Restore any excess or charge the increase to the second coordinate of the increment. The increase is at most $B^2+2BD$, and
$$
 W-B^2-2BD=BN+AB+BC+DN+AD+qDL\succeq AL,
$$
since $DN\succeq AC$. The remaining increment belongs to the cone and both coordinates dominate $hAD$. Together with the old product bound this gives $hA(B+D)$. The other root follows by exchange.

## Arbitrary networks in place of a single edge

For an attached network sum over separated and connected terminal states with powers $q^{k-2}$ and $q^{k-1}$ respectively, retaining all activity factors. Denote these sums by $J_0,J_1$. The powers count exactly the components internal to the attached network. On the host the second state joins the ends and reduces the component count by one only if they were separate. Thus an affine state sum $a+yb$ in an edge activity $y$ becomes $J_0a+J_1b$. For each of our quadratic expressions a polynomial with coefficients $g_0,g_1,g_2$ in powers of $y$ becomes
$$
 J_0^2g_0+J_0J_1g_1+J_1^2g_2 .
$$
The change from $qt$ to $y$ only rescales coefficients by positive constants. All multipliers are coefficientwise nonnegative and the cone is closed under the resulting sums. For a site transfer regard the new vertex as present before substituting for its incident edge. No division by a state sum is needed. This completes the proof of the theorem.

## Consequences for four tested vertices

Take two such networks and identify their corresponding roots, with no other common vertices. One may attach arbitrarily many further two-terminal networks between the roots by including them on the first side. For any pairing of the roots and two marks, let $X,Y$ denote the two connection indicators, $c$ their covariance, and $p$ the probability that the two pairs occupy the same two distinct components with one vertex from each pair in each component. For either $x=\mathbb E X$ or $x=\mathbb E Y$, both
$$
 Z_{\rm total}^2(c-xp),\qquad Z_{\rm total}^2\{2p-h(c+xp)\}
$$
have nonnegative activity coefficients. Indeed (1) holds in every orientation, and restoring the deductions also gives its undeducted version. These are exactly the hypotheses used in the three pairings and the second upper margin of the companion paper. Its factor $q^4$ relating squared partition sums is positive. In particular one can glue two arbitrarily long graphs of the ordered form in the theorem using their last two vertices as roots. This does not impose the same inequalities on arbitrary four vertices in a general graph.

## Reproduction and references

Run **python -B extensions.py** with Python 3.11 or later. The code checks the four edge and leaf maps on the five quadratic expressions at three edge arguments, fifteen mass vectors and four values of $q$. This suffices for the identities since the degree in the edge argument is at most two and in $q$ at most three. For a homogeneous quadratic in five masses the vectors $2e_i$ give the diagonal coefficients and $e_i+e_j$ then give all cross coefficients. The inequalities concerning the deductions require the argument above.

For the general correlation question see [Ciceksiz and Ravichandran, Conjecture 6.3](https://arxiv.org/html/2610.00549v1#S6). The finite starting classes, the leaf formulas and the four-site gluing argument are from Yang-Guang Yang, [three-terminal coefficients](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-249/Coefficient-cone.md) and [connectivity margins](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261). The preservation statement uses the allocation separately after every attachment. It does not assert a priority claim for special graph families.

# A forest limit of cluster coefficient bounds

**PC-IDP-01-187** / Yang-Guang Yang

## The forest limit and an explicit case with sharp constants

Fix a finite graph on $n$ vertices. At cluster weight $q>0$ substitute edge activities $qw_e$ with $w_e\ge0$. An edge set $A$ contributes
$$
 q^{k(A)+|A|}\prod_{e\in A}w_e=q^n q^{\nu(A)}\prod_{e\in A}w_e,
 \qquad \nu(A)=|A|-n+k(A).
$$
A spanning tree in each component uses $n-k(A)$ edges in total. Thus $\nu(A)$ is nonnegative and vanishes exactly on forests. For every event determined by the open set, divide its mass by $q^n$. The resulting finite polynomial at zero is exactly its forest mass, counting each forest once with its product of weights. Root choices would insert extra factors and are absent here. The normalized partition sum at zero is at least one.

Take two connection indicators with means $x,y$, covariance $c$ and exact crossing probability $p$, meaning that the two unordered pairs of endpoint components agree and have size two. For a partition sum $Z$ write $C=Z^2c$, $P=Z^2p$, $L_z=Z^2 pz$ for $z=x,y$. Each is a linear combination of products of two event masses. Substitute $qw_e$, divide by $q^{2n}$, and let $q$ tend to zero coefficient by coefficient. For each fixed monomial a nonnegative quantity stays nonnegative in the limit. This proves transfer of the cleared polynomial comparisons along any sequence tending to zero on which they hold, including additional scalar multipliers continuous at zero. It does not transfer a theorem restricted to a neighborhood of one.

For the class in the proof below one consequently has $L_z\preceq C$, $C+L_z\preceq2P$ and $C\preceq2P$ in the forest model. Here $\preceq$ denotes coefficientwise order. At actual nonnegative weights the stronger bound $c\le p$ holds by the limit of $c\le(1+q)p$. Neither upper multiplier for comparison with crossing alone can be reduced. The square with diagonal tests has full square-free coefficients four and two for $C,P$, respectively, by the complementary count below and cancellation of $q^8$ after the four substitutions. In the three-edge path example the ratio $c/p$ tends to one as the middle edge probability tends to one. The distinction between numerical and coefficientwise positivity survives the forest limit.

## Sharp crossing bounds on cactus graphs

For two connection events in a random-cluster model on a cactus, the best uniform upper multiplier of the exact crossing probability is $1+q$. Requiring the cleared polynomial to have nonnegative coefficients raises the optimal multiplier to $2+q/2$. We also give a two-sided comparison involving either marginal and prove that the bounds persist under arbitrary substitutions of unmarked two-terminal networks. The four-cycle gives both sharp upper constants in different ways.

## 1. Statement

A cactus here is a finite graph built by joining edges and simple cycles at single vertices and taking disjoint unions. Two parallel edges may form a cycle. Loops can be discarded because summing out a loop multiplies the partition sum by one plus its activity. Give a set $A$ of open edges mass $q^{k(A)}\prod_{e\in A}v_e$, with $k$ counting all components, $0<q\le1$ and finite nonnegative activities. Write $Z$ for the total mass.

For two marked vertex pairs let $X,Y$ be their connection indicators, let $x,y$ be the respective means and let $c$ be their covariance. In the event $J$ each pair has endpoints in distinct components and the two unordered pairs of components agree. Write $p=\Pr(J)$. Endpoints may coincide. For polynomials write $F\preceq G$ when every coefficient of $G-F$ in the edge activities is nonnegative.

**Theorem.** Put $C=Z^2c$, $P=Z^2p$ and $L_z=Z^2pz$ for $z=x,y$. On a cactus, for either choice of $z$,

$$
 L_z\preceq C,\qquad C+L_z\preceq(2+q)P,\qquad
 C\preceq (2+q/2)P,\qquad c\le (1+q)p.
$$

All four statements persist if edges are replaced by arbitrary networks meeting the rest only at the two endpoints, with the marked vertices retained on the original graph. The lower multiplier one and all three upper multipliers are optimal for each fixed $q$. In particular

$$
 (1-q)(C+L_z)\preceq 2P,\qquad (1-q)c\le (1-q^2)p.
$$

Indeed $(1-q)(2+q)\le2$. The stronger coefficient statement $(1-q)C\preceq P$ holds on this entire class exactly when $q\ge(\sqrt{17}-3)/2$. This follows from the optimal coefficient multiplier. None of these conclusions asserts a sign on every finite graph with unrestricted terminal positions.

**Context.** The deleted-edge formulation and the opposite-edge example on the complete graph with four vertices appear in [Çiçeksiz and Ravichandran, Example 6.4](https://arxiv.org/pdf/2610.00549#page=35). They exhibit a negative coefficient of the forest Rayleigh difference, distinguish it from connectivity covariance and discuss the analogous random-cluster calculation. The four-cycle obtained by deleting the two probes is the same example here. We derive the dependence on $q$, separate the optimal multipliers and give the composition argument. No priority claim is needed for these comparisons.

## 2. Reducing a coefficient to a smaller graph

Use two independent samples, red and blue. Then $C$ has integrand $X_r(Y_r-Y_b)$ in the unnormalized sum over ordered pairs. The integrands for $P,L_x$ are $J_b,X_rJ_b$, respectively. The other marginal follows by interchanging the pairs. Every variable has degree at most two. With one monomial fixed, delete edges of exponent zero and contract edges of exponent two, retaining the marks. In both samples the component count is unchanged by contracting a present edge, including the convention that contracting a loop removes it. The remaining edges have exponent one, so the blue set is the complement of the red set. The resulting coefficient is the full square-free coefficient of the reduced problem.

Deleting or contracting on a cactus leaves another cactus, allowing isolated vertices, parallel pairs and loops. This follows block by block. A deleted cycle edge leaves a path and a contracted one shortens the cycle. An isolated loop in the coefficient calculation merely doubles the sum over assignments. We first establish rules for composing known bounds, then do the cycle calculation.

## 3. Composition at a single vertex

Write $R=Z^2\Pr(XY=1)$ and $D=Z^2xy$, so $C=R-D$. All products of event probabilities below are interpreted with the common factor $Z^2$ cleared. In a union of graphs 1 and 2 at a vertex $o$, the component counts add with one subtracted. The laws on the two sides are independent. When multiplying their cleared polynomials suppress the common positive factor $q^{-2}$. For a disjoint union there is no such factor.

If a test is constant then $C=L_z=0$. Indeed an identically true test excludes $J$. A pair disconnected in the underlying graph could still have a crossing if the other pair also spans its two components. In that case the second test is identically false as well. If the two tests lie on separate sides, $C=0$ and a crossing would require two distinct components through $o$, which is impossible. In a disjoint union, tests inside one component are unaffected by the rest.

Suppose one mark lies on side 1, the other three on side 2. Assign a mark at $o$ to either side. Take $X=A_1X_2$ where $A_1$ tests the lone mark against $o$, and $X_2$ uses $o$ in place of that mark. Then $Y=Y_2$ and $J=A_1J_2$. Consequently $C$ and $P$ acquire the same factor $Z_1^2\Pr(A_1)$ from side 1, as does $L_y$. For $L_x$ the factor is $Z_1^2\Pr(A_1)^2$, bounded coefficientwise by the former since one sample constraint can be dropped. This proves every required inequality in the one-mark case. If all marks are on one side, excursions on the other side cannot change a connection.

In the remaining split each side contains one end of each pair. Let $A_i,B_i$ test the respective ends on side $i$ against $o$ and let $T_i$ test the two ends against one another. Then $X=A_1 A_2$, $Y=B_1 B_2$, and $J_i=T_i-A_iB_i$ is the local crossing. A matching of opposite sides would require two components passing through $o$. Hence a crossing must join the two outer marks on each side separately, excluding the case in which both groups reach $o$. This gives

$$
 J=J_1T_2+A_1B_1J_2,\quad
 P=P_1R_2+R_1P_2+P_1P_2,\quad
 C=C_1R_2+D_1C_2.
$$

The last formula follows by subtracting $D_1D_2$ from $R_1R_2$. For $L_x$, the first term of $J$ gives $L_{x_1}$ times the cleared expectation of $A_{2,r}T_{2,b}$. This expectation is at most $R_2$ coefficientwise by the lower sign for the pair $A_2,T_2$ on side 2, since $A_2T_2=A_2B_2$. The second term gives $L_{x_2}$ times the cleared expectation of $A_{1,r}A_{1,b}B_{1,b}$, bounded by $D_1$ on dropping $A_{1,b}$. Thus

$$
 L_x\preceq L_{x_1}R_2+D_1L_{x_2}\preceq C.
$$

Here $x_i=\Pr(A_i)$. Apply the same argument to $y$. Since $0\preceq D_1\preceq R_1$, adding the formula for $C$ proves the bound on $C+L_z$. Any common upper multiplier for $C$ against $P$ propagates by the same formula, both coefficientwise and at positive evaluations. These arguments use the assertions on smaller graphs for all placements of their marks.

## 4. Edge substitution and the short cycles

Replace one edge by a graph with terminals at its ends. Let $S,T$ be the network masses with terminals separated and joined. For a fixed outside state, the two vertex identifications reduce the sum of component counts by two except when both sides already connect the terminals. In this last case the reduction is one. Thus, for every external event, the mass equals $S/q^2$ times the corresponding host mass at activity $qT/S$. For example the total factors relative to $S/q^2$ are $1+T/S$ for outside separation and $1+qT/S$ for outside connection. Both give the stated substitution. The empty state ensures $S>0$. In a cleared polynomial each power $v^j$ of the replaced activity is therefore replaced by

$$
 q^{j-4} S^{2-j} T^j,\qquad j=0,1,2.
$$

These are polynomials with nonnegative coefficients. Thus substitution preserves both types of bound. Repeating it permits networks with disjoint interiors. In particular a cycle with $k$ distinct marked vertices can be reduced to a cycle of length $k$ for $2\le k\le4$, then expanded by path substitutions. With fewer than two marked vertices the tests are trivial.

It suffices to handle a bridge, a parallel pair, a triangle and a square. One can proceed by induction on the edge count. For a single block, any coefficient other than the full square-free one reduces to a smaller cactus by Section 2. For several blocks use Section 3. Longer unmarked arcs are handled by the preceding substitution from a shorter cycle. If the marked pairs are the same unordered pair of distinct vertices, then $c=x(1-x)$ and $p=1-x$, giving $L_x=C\preceq P$ directly. The same applies to a bridge. Thus the only short cycles needing a count are a triangle and a square with all vertices marked.

On a cycle of length $n$, every proper set is a forest. After division by $q^n$ every complementary pair of proper sets has weight one, and each of the two monochromatic colorings has weight $q$. The following table gives full square-free coefficients in these units. The two entries for the marginals agree by symmetry.

$$
\begin{array}{l|rrr}
 & C & P & L_x=L_y\\\hline
 \text{Triangle, two distinct tests} &1+q&1&1\\
 \text{Square, two opposite sides as tests}&1+q&1&1\\
 \text{Square, two diagonals as tests}&4+q&2&0
\end{array}
$$

For the triangle take the two incident sides as tests. The red sample connects both pairs in the three two-edge states and the full state. A red first connection and blue second connection require their direct edges in the respective colors, with two choices for the last edge. Subtraction gives $3+q-2$. Only the blue third edge alone gives a crossing and then the red first connection holds.

For opposite sides on the square, both red connections require both tested sides red or a red three-edge path missing one tested side. This gives $3+q+2$ in weighted units. Opposite colors for the two connections require the two direct edges in those colors, giving four choices. Only the other two edges blue, with both tested sides red, give a blue crossing.

For diagonals at least three red edges are needed for both connections. Every path of the first pair meets every path of the second in an edge, so opposite colors are impossible. The two perfect matchings give the two blue crossings and neither leaves a red first connection. This proves the table. Each row satisfies the three coefficient bounds. For the diagonal square the full square-free coefficient of $P-(1-q)C$ is

$$
 q^4\{2-(1-q)(4+q)\}=q^4(q^2+3q-2).
$$

The table also proves sharpness of $2+q/2$ and $2+q$ in their respective coefficient statements. A negative coefficient here says nothing by itself about a negative value at positive activities.

## 5. The sharp bound at actual activities

Except in the diagonal square, the short-cycle calculation already gives $C\preceq(1+q)P$. Indeed proper coefficients reduce to smaller graphs, where the diagonal square cannot occur. For the remaining case take positive activities and put $a,b,c_0,d$ equal to $q/v_e$ in cyclic order. Use $c_0$ to distinguish an edge parameter from covariance. Divide every mass by the product of the four activities. A proper open set then has mass equal to the product over its missing edges of the corresponding parameters, and the full set has mass $q$. Define

$$
\begin{aligned}
 s&=a+b+c_0+d,\qquad W=q+s,\qquad H=ac_0+bd,\\
 U&=ab+c_0d,\qquad V=bc_0+da,\qquad M=abc_0d,\\
 T&=ac_0(b+d)+bd(a+c_0),\qquad Z_0=W+H+U+V+T+M .
\end{aligned}
$$

The two connections occur together with mass $W$. The two single-connection masses are $U,V$ in some order. The mass of neither is $H+T+M$, of which precisely $H$ gives a crossing. Thus $Z_0p=H$ and

$$
 N=Z_0^2 c=W(H+T+M)-UV
   =WH+qT+H(U+V)+(4+q)M+sM.
$$

To check the last equality, $UV=ac_0(b^2+d^2)+bd(a^2+c_0^2)$ and $sT-UV=H(U+V)+4M$. We have $WH\ge T$, $H^2\ge4M$ and $HT\ge sM$, the last by retaining the two mixed products in $HT$. Consequently

$$
\begin{aligned}
 (1+q)Z_0H-N
 &=q(WH-T)+qH(U+V)+(1+q)H^2-(4+q)M\\
 &\quad +(1+q)HT-sM+(1+q)HM\ge0.
\end{aligned}
$$

This proves the last comparison for the square and hence for the full class by composition. Zero activities follow by continuity. For sharpness take $a=c_0=1/t$, $b=t$, $d=t^{-5}$ as $t$ tends to infinity. Then $H\sim t^{-2}$, $T\sim t^{-1}$, $Z_0\sim W\sim t$, $M=t^{-6}$ and $U+V$ stays bounded. The formula gives $N/(Z_0H)\to1+q$. This is $c/p$ at strictly positive activities.

Finally, on a path of three edges with independent opening probabilities $a_1,a_2,a_3$ in $(0,1)$, test the central edge and the full path. These probabilities are realized by activities $q a_i/(1-a_i)$ since every subgraph is a forest. Here $p=a_1(1-a_2)a_3$ and $c=a_2p=xp$, proving sharpness of the lower multiplier even with distinct marks. This completes the proof of the theorem.

**Reproduction.** The program `cactus_check.py` computes the cleared coefficients directly by summing ordered pairs of edge sets. It also evaluates the sharpness family by summing single states. These finite tests do not enter the induction.

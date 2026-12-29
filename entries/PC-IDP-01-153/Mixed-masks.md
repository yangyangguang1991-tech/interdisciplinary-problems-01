# Small mixed-prime masks and exchanges of projected sides

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Entry](README.md) / [Paper](Mixed-masks.pdf) / [TeX](Mixed-masks.tex) / [Sources](references.md)

[Program](mixed_boxes.py) / [Output](mixed_boxes.txt)  
[Program](twelve_words.py) / [Output](twelve_words.txt)  
[Program](eighteen.py) / [Output](eighteen.txt)  
[Program](normal_forms.py) / [Output](normal_forms.txt)  
[Program](six_by_six.py) / [Output](six_by_six.txt)  

## Mixed binary and ternary sides after a saturated deletion

The following test settles the finite mask question for this deletion, including collisions after projection. It does not assume that the projection is injective on a box.

Let $m=2$ or $3$. Let $u,v,w$ be nonzero pairwise nonparallel integral vectors spanning a rational plane. For a finite set $W$ of $6m$ distinct lattice points let its mask be $\sum_{x\in W}X^x$, and put $B_j(z)=1+X^z+\cdots+X^{(j-1)z}$. Suppose the mask is divisible over the integer Laurent ring by
$$
 B_2(u)B_3(v)B_m(w).
$$
Assume exactly $m$ cosets of $H=\mathbb Z u+\mathbb Z v$ meet $W$. This is saturation for the deletion of $w$. Write
$$
 Au+Bv+Cw=0
$$
for a primitive integral relation. Its coefficients are nonzero and are unique up to simultaneous sign.

**Theorem.** The support is a translate of a direct sum of three sets of sizes $2,3,m$ on the respective lines $\mathbb Z u,\mathbb Z v,\mathbb Z w$, unless
$$
 2\nmid A,\qquad 3\nmid B,\qquad m\mid C.
$$
In every exception to this product conclusion the projection along $w$ is a six-term arithmetic progression, each position occurring $m$ times. Two different decompositions of this progression occur among the boxes. Conversely, whenever the three congruence conditions hold, there is such a saturated mask with no nontrivial line summand in any direction. A line summand here means a set of at least two collinear points occurring as one factor in a direct sum of finite sets. The converse concerns divisibility and saturation alone.

**The boxes.** Group the Laurent product by cosets of $H$. Each occupied coset has size divisible by six by evaluating its two retained factors at one. Thus all $m$ cosets have size six. On any occupied coset of $\mathbb Z u$ the parameter counts agree modulo two in the sense of equal numbers of even and odd parameters. Indeed group by that subgroup and reduce its univariate mask modulo $T^2-1$. The binary factor gives a constant coefficient in both residues. The same argument applies to $v$ modulo three and $w$ modulo $m$. In each $H$-coset every line along $u$ therefore has at least two points when occupied, and every occupied line along $v$ at least three. The two coordinate projections have at most two and three values respectively. Their product must reach six, so the coset is a full two-by-three box. Each parameter set represents every residue of its prime once.

The support lies in one coset of the lattice of the three steps by grouping with all three factors and counting multiples of $6m$. Translate a point to zero. Project by a rational linear functional with kernel the line of $w$, taking nonzero integral values $a,b$ on $u,v$. Every projected multiplicity is divisible by $m$, since each fiber is a union of cosets of $\mathbb Z w$. Each box has simple minimum and maximum in projection. Thus the global minimum and maximum belong to every box. Subtract the minimum. The projected multiset of each box has the form
$$
 P=\{0,d\}+\{0,p,q\},\qquad d>0,\quad 0<p<q,\quad d+q=D.
$$
Here addition counts representations and $D$ is common to all boxes. Denote the valuation at a prime $l$ by $v_l$. Every box satisfies
$$
 v_2(d)=t=v_2(a),\qquad
 v_3(p)=v_3(q)=v_3(q-p)=s=v_3(b).
$$
All multiplicities are at most two. A collision means that the binary length $d$ is one of $p,q,q-p$, so in a colliding box $v_3(d)=s$.

**A two-box parity lemma.** If two boxes with these fixed parameters $D,t,s$ have the same projected multiplicities modulo two, then their projected multisets coincide. Equal parity data distinguish zero, one and two double positions because the number of simple positions is respectively six, four and two. Without doubles the conclusion follows at once. Two doubles force $p=d,\ q=2d,\ D=3d$, so that the multiset is again determined.

With one double let $i<j$ be the two simple interior positions, common by parity. The following list is exhaustive.

- If $d=p$, the simple interior positions are $2d,q$ and $i+j-D=d$.
- If $d=q-p$, they are $p,d$ and $i+j-D=-d$.
- If $d=q$, they are $p,p+d$ and $j-i=D/2=d$.

Within any case the data determine the multiset. The first two cases are disjoint by sign. For the first and third to overlap one needs $|2d-q|=(d+q)/2$ in the first case. This gives $q=d$ or $q=5d$. The former is impossible and the latter gives binary length $3d$ in the third case, contradicting the equality of the two binary lengths' valuations at three. Reflection about $D/2$ exchanges the first two cases and preserves the third, completing the proof.

## Three projected boxes

Let $Q$ be the average of the $m$ projected masks, regarded as a multiset. Its coefficients are nonnegative integers, its mass is six, its endpoints are simple and its multiplicities are at most two. For $m=2$ integrality gives precisely the parity hypothesis above. Suppose $m=3$.

A double position of $Q$ must be double in all three boxes. If two such positions occur there is nothing left to determine. If there is just one such position, the remaining two interior positions have average multiplicity one. For any variation one box must double the first of these and another must double the second. But the unique two-double pattern at fixed $D$ has doubles at $D/3,2D/3$. Thus the remaining positions cannot vary in this way.

We may now assume $Q$ has four simple interior positions. All boxes are supported on these and the endpoints. If one box has no doubles, it equals $Q$, and the other two sum to $2Q$. The parity lemma gives equality of all three. For the rest of the proof every box has a collision, so $v_3(d)=s$ in every box.

Write $[x]$ for unit mass at $x$. In a box with one double, $P-Q=[x]-[y]$ where $x$ is doubled and $y$ missing. Then
$$
 x\equiv y\pmod {2^{t+1}},\qquad x\equiv y\pmod {3^{s+1}}.
$$
For the first congruence group coefficients by residues modulo $2^{t+1}$. Residues differing by $2^t$ have equal mass in each box, since the binary length has valuation $t$. The same balance holds for the average and the difference. A nonzero vector with just one positive and one negative unit cannot be constant on each two-element orbit. For the second congruence, all three ternary positions represent the multiples of $3^s$ modulo $3^{s+1}$ once. Since $d$ is divisible by $3^s$, each box and the average have mass two at each of these three residues and zero elsewhere. The congruence follows by subtraction.

If all three boxes have one double, draw an arrow $y\to x$ for each. The sum of the differences vanishes, so the three arrows form a directed triangle. Indeed the directed multigraph is balanced, has three edges and has no loops. All three positions of this triangle are congruent modulo $3^{s+1}$, whereas $Q$ has mass at most two in one residue. This is impossible.

At most one box can have two doubles since two such boxes would double the same positions and exceed the total multiplicity three there. Let that box have binary length $e$, so $D=3e$. Its double positions are $e,2e$ and call the other two interior positions $y,z$. To balance the differences, one of the remaining boxes must miss $e$ and double $y$, and the other must miss $2e$ and double $z$, after possible relabeling. Indeed the two positive units must fill the deficits at $y,z$ and the two negative units must cancel those at $e,2e$. Hence $y\equiv e$ and $z\equiv2e$ modulo $2^{t+1}$.

The box missing $e$ has interior terms $y,y,2e,z$. Its binary length must be $y$, the only interior value of valuation $t$ at two. The mate of $3e$ is $3e-y$. This cannot be $y$ by its residue modulo $2^{t+1}$, or $2e$ since $y\ne e$. Thus it is $z$. After pairing $0$ with $y$ and $3e$ with $z$, the last pair is $y,2e$. Its gap must be $y$, forcing $y=e$ or $e=0$, a contradiction. This proves equality of all projected multisets.


## The progression and its lift

For fixed binary length $d$, cancellation of $1+T^d$ in the projected mask recovers the ternary side. For a common multiset with a collision the parity lemma's case analysis already fixes the binary length. If two lengths $d<e$ occur, there are therefore six distinct positions. The decompositions pair these positions by edges of lengths $d$ and $e$ respectively. The perfect matchings have no common edge, so their union is an alternating six-cycle. Summing signed displacements around the cycle gives $i d+j e=0$ with $i,j$ in $\{-3,-1,1,3\}$. Thus $e=3d$. Orient the cycle so that all short steps are positive. One long step is positive and two are negative. Starting immediately before the short step followed by the positive long step gives successive positions
$$
 0,\ d,\ 4d,\ 5d,\ 2d,\ 3d
$$
up to translation. The minimum is already normalized to zero. The only two decompositions are
$$
 \{0,d\}+\{0,2d,4d\},\qquad
 \{0,3d\}+\{0,d,2d\}.
$$
There is no third possible binary length, since every two distinct lengths have ratio three.

In all cases the projected minimum has exactly $m$ lifts. They form one coset slice along $\mathbb Z w$ with all $m$ parameter residues distinct, by the line balance for $w$. If the ordered projected sides agree, division by the signed projection values $a,b$ recovers identical parameter lists up to translation. The lifts of the minimum give the translations, proving the direct sum.

Suppose instead both decompositions occur. Translate a minimum corner to zero, and denote the minimum corners by $t_iw$ for integers $t_i$ distinct modulo $m$. The short binary length and the ternary gap in the other decomposition show that
$$
 U=\alpha u,\qquad V=\beta v,\qquad
 \alpha=d/a,\qquad\beta=d/b
$$
have integral multipliers with $\alpha$ odd and $3\nmid\beta$. The lifts of $d$ are $t_iw+U$ in the short boxes and $t_iw+V$ in the long boxes. Again these $m$ lifts lie in one coset of $\mathbb Z w$, so $U-V=\lambda w$ for an integer $\lambda$. Relative to $V$ the short residues have all been shifted by $\lambda$ while the long residues have stayed fixed. Since the resulting residues are still all distinct, the nonempty proper subset of short residues is invariant under this shift. The prime order of $\mathbb Z/m\mathbb Z$ forces $m\mid\lambda$. Now $(\alpha,-\beta,-\lambda)$ is an integral multiple of $(A,B,C)$, since the relation is primitive. The multiplier is prime to six, so the three stated congruence conditions follow.

## Sharpness for every exceptional triple of directions

Assume $A$ is odd, $3\nmid B$ and $m\mid C$. Put $U=A u,\ V=-Bv$ and reverse $w$ if necessary so that $U=V+Lw$ with $L=|C|\ge m$. Reversing $w$ multiplies its factor by a Laurent unit and leaves its subgroup unchanged. Use coordinates $(x,y)$ for $xV+yw$. For each integer $0\le j\le5$ take the points
$$
 \begin{aligned}
 &(j,t+L(j\bmod2)) &&(0\le t\le m-2),\\
 &(j,m-1+3L\lfloor j/3\rfloor). &&
 \end{aligned}
$$
All are distinct, as their second coordinates at fixed $j$ represent all residues modulo $m$. Translate all points together if nonnegative ambient coordinates are needed. The first $m-1$ boxes have sides $\{0,U\}$ and $\{0,2V,4V\}$. The last has sides $\{0,3U\}$ and $\{0,V,2V\}$. This gives the binary and ternary factors in every box by the unit conditions modulo two and three. Indeed $1+T^k$ is divisible by $1+T$ for odd $k$, and $1+T^k+T^{2k}$ vanishes at both primitive cube roots for $3\nmid k$. Negative exponents are allowed. The residue balance at each $j$ supplies the $w$ factor. The factors are pairwise coprime in the Laurent ring. Over the complex numbers split each into binomials along its primitive direction. Each binomial is prime by an integral change of variables, and nonparallel directions cannot give associates. The product divisibility over the integers follows from primitivity and Gauss's lemma. The order of $w$ modulo $H$ equals $L$, since the integral relations are the multiples of the primitive one. The indicated $m$ boxes thus occupy distinct cosets.

The convex hull in these coordinates has consecutive vertices
$$
 (0,0),\ (4,0),\ (5,L),\ (5,M),\ (3,M),\ (0,m-1),
 \qquad M=3L+m-1 .
$$
Indeed all six occur and the bounds $0\le x\le5$, $0\le y\le M$, $-4L\le y-Lx\le m-1$ follow immediately from the formula. Their intersection is this hexagon.

A nontrivial line summand must be parallel to an edge of the hull. Maximizing a linear functional constant in its direction leaves at least a translate of that summand in the maximizing face. In this direction each occupied parallel line in the finite set is a disjoint union of translates of the summand. Two lines of the same prime cardinality must therefore be translates. All three possible directions fail this test.

- At $y=0$ and $y=m-1$ the respective lists of first coordinates are $\{0,2,4\}$ and $\{0,1,2\}$.
- At $x=0$ the second coordinates are $0,\ldots,m-1$. At $x=3$ they are $L,\ldots,L+m-2$ together with $3L+m-1$. The spans differ.
- At $y-Lx=0$ and $y-Lx=m-1$ the respective lists of first coordinates are $\{0,1\}$ and $\{0,3\}$. No other points occur there since $L\ge m$.

This proves sharpness and excludes a hidden direct rectangular factor in any other line directions for these masks. For concrete nonnegative steps take $v=(1,1),\ w=(m,2m),\ u=v+mw$. The two steps of the repeated prime have distinct valuations in each coordinate. These examples are obstructions to a deduction from the finite divisibilities. They do not provide approximating sequences of integer sets.

## Three directions at mass twelve without assuming saturation

Let $u,v,w$ be pairwise nonparallel integral vectors spanning a rational plane. Let $W$ be a set of twelve distinct lattice points whose mask $\sum_{z\in W}X^z$ is divisible over the integer Laurent ring by
$$
 (1+X^u)(1+X^v)(1+X^w+X^{2w}).
$$
Translate one point to zero. The entire set lies in the lattice of the three steps by grouping the mask product into cosets of this lattice. Each nonempty coset contributes a positive multiple of twelve at one. Choose rational plane coordinates, clearing denominators, with
$$
 u=(a,0),\qquad v=(0,b),\qquad w=(c,-c).
$$
By changing signs of the steps if necessary take $a,b,c$ positive. Sign changes preserve divisibility up to Laurent units. All points have integer coordinates. Write $d=x+y$.

**Classification.** One of the following holds, up to a common translation and interchange of the binary steps.

- The support is a direct sum of three line sets of sizes two, two and three parallel to $u,v,w$.
- The support consists of three boxes with minimum corners $(t_i,-t_i)$, where the $t_i$ represent the three multiples of $c$ modulo $3c$. The side lengths in the two coordinate directions are $X,Y$ or $Y,X$ for fixed $0<X<Y$, and both orders occur. Each length is a multiple of $3c$ and an odd multiple of both $a$ and $b$.
- The support consists of two boxes along the second binary direction and the ternary direction. The projection along the first binary direction is a common six-term arithmetic progression. In units of its spacing the two projected decompositions are $\{0,1\}+\{0,2,4\}$ and $\{0,3\}+\{0,1,2\}$ in binary and ternary order. This is precisely the possible mixed exchange in the saturated deletion test above.

Here direct sum means unique representations, and each box is a Cartesian product of its two indicated coordinate lists in its own directions. The first conclusion is a sufficient rectangular obstruction in the approximation problem with nonnegative step directions. The other alternatives describe the remaining finite masks. Their occurrence does not establish approximability.

**Line counts and matching.** Grouping by cosets of each step separately and reducing its univariate mask modulo $T^p-1$ for the corresponding prime $p$ shows equality of the $p$ residue counts on each occupied step coset. Thus on each horizontal line we can pair the points with differences odd multiples of $u$, and similarly on vertical lines with $v$. Each occupied $d$-level has size a positive multiple of three. A level of size three occupies a single coset of $\mathbb Z w$ and its three $x$-coordinates have all three parameter residues. In particular their nonzero pairwise differences all have the same valuation at three as $c$.

There are at most four levels. The two perfect matchings form alternating cycles, since no edge can be in both. A single level is impossible. With just two levels, following a horizontal edge from the lesser level and then a vertical edge back always increases $x$ by the same positive amount, which is impossible on a cycle.

**Three levels.** All horizontal and vertical lines contain at most three points and an even number, hence exactly two when occupied. There are six values of each coordinate. The level sizes are $6,3,3$ in some order. Let $h$ be the level of size six. It uses every coordinate value once. Starting on this level, following a horizontal edge and returning by a vertical edge induces a permutation of the six $x$-values. The displacements are the two other levels minus $h$, each used three times. Their sum vanishes, so these displacements are $l$ and $-l$ for some $l>0$. A permutation of a finite subset of the line with displacements $\pm l$ is a union of adjacent transpositions. The minimum must exchange with its only possible neighbor, after which one repeats on the remaining set. The matching cycles thus give three squares of side $l$. Their minimum corners lie on the least level and form the ternary line set. This gives the first conclusion.

## Four levels with unequal binary valuations

Each level now has three points. Suppose $v_2(a)=t<v_2(b)$ after interchanging axes and possibly reversing the ternary step. On levels, horizontal edges interchange the two residues in a pair differing by $2^t$ modulo $2^{t+1}$, while vertical edges preserve each residue. Every occupied residue must contain at least two distinct levels by the vertical matching. Consequently there are exactly two residues, with two levels each.

Within each residue the vertical matching gives identical lists of $x$-coordinates on its two levels. Each list is a full ternary set along $w$ in the line coordinates described above. The vertical displacements between the two levels are constant and are odd multiples of $b$. Thus the six points in the residue form a two-by-three box in the directions $v,w$. The residues correspond to different cosets of $\mathbb Z v+\mathbb Z w$ because both these steps preserve $d$ modulo $2^{t+1}$. Hence deletion of $u$ is saturated. The mixed binary and ternary test proves the first or third conclusion, including the case of projected collisions.

## Four levels with equal binary valuations

Assume $v_2(a)=v_2(b)=t$. Give a level the sign $(-1)^{\lfloor d/2^t\rfloor}$. Both matchings reverse sign. The sum of the signs vanishes, as does the signed sum of $x$ by the vertical matching and the signed sum of $y$ by the horizontal matching. Hence two levels have each sign and the signed sum of the four level values is zero, since all have size three. The two extreme levels must have the same sign. After translation the four levels are
$$
 0,\quad X,\quad Y,\quad X+Y,\qquad 0<X<Y.
$$
Call the extreme levels positive and the two others negative, changing all signs if needed.

Orient any alternating cycle to leave positive vertices horizontally. The horizontal displacements are odd multiples of $a$ with sum zero. Their number must be even, so the cycle has length $4k$ with $1\le k\le3$. Each cycle uses $k$ vertices on each level. Indeed on a four-cycle the two positive and two negative level values have equal sums by horizontal closure. These sums can agree only when each level occurs once. An eight-cycle leaves a four-cycle, and a twelve-cycle exhausts all levels.

**A finite word calculation.** Within one cycle, use $A,B,C,D$ for the multisets of $x$-coordinates at levels $0,X,Y,X+Y$ respectively. For a list $A$ write $A+l$ for its translate by $l$. Every cycle satisfies one of
$$
 \begin{aligned}
 &B=A+X,\quad C=A,\quad D=A+X,\\
 &B=A,\quad C=A+Y,\quad D=A+Y .
 \end{aligned}
$$
Thus the cycle vertices can be partitioned into boxes of a single order. This statement concerns the vertex set, and does not require the original matching edges to be exactly the sides of those boxes.


Here are the complete details of the finite calculation. Encode each cycle by two binary words $P,N$ of length $2k$, both of weight $k$. At index $j$ the positive starting level is $0$ or $X+Y$ according as $P_j=0$ or $1$, and the negative horizontal endpoint level is $X$ or $Y$ according as $N_j=0$ or $1$. All pairs of such words are allowed in the test. The vertical move to the next positive level leaves the horizontal coordinate unchanged. Subtract the initial horizontal coordinate and represent a value $iX+lY$ by the pair $(i,l)$, without evaluating $X,Y$. Use $L_0,L_1,L_2,L_3$ for the four lists in increasing level order. The recurrence is
$$
 \begin{aligned}
 &z=(0,0),\qquad L_0=L_1=L_2=L_3=\varnothing,\\
 &\text{for }j=1,\ldots,2k\text{ in order},\\
 &\qquad\text{append }z\text{ to }L_{3P_j},\\
 &\qquad z\gets z+(1-N_j-P_j,N_j-P_j),\\
 &\qquad\text{append }z\text{ to }L_{1+N_j}.
 \end{aligned}
$$
The update is the negative level minus the positive level. Balanced counts give $z=(0,0)$ at termination. Discard a pair of words if any single list repeats a formal pair. This would put two points at the same level and the same horizontal coordinate for every choice of $X,Y$. Next compare the sorted lists with the two translate patterns above, using $(1,0)$ for translation by $X$ and $(0,1)$ for translation by $Y$. For every remaining pair take all within-list differences, with both signs allowed, and check inclusion of
$$
 (1,0),\ (0,1),\ (1,1),\ (1,-1).
$$
The counts in order of word pairs, discarded pairs, first pattern, second pattern and remaining pairs passing this inclusion test are
$$
 \begin{array}{c|rrrrr}
 k&\text{all}&\text{discarded}&\text{first}&\text{second}&\text{remaining}\\
 1&4&0&2&2&0\\
 2&36&20&8&8&0\\
 3&400&316&36&36&12
 \end{array}
$$
There are no unclassified pairs. The last column is impossible in an actual cycle. The inclusion would force $X,Y,X+Y,X-Y$ all to have the valuation of $c$ at three. After division by that common power of three, two units modulo three are equal or opposite, so their difference or sum vanishes modulo three. This contradiction proves the two-pattern assertion. The calculation uses only formal integer pairs. Any additional coincidences after substituting actual lengths either preserve the indicated multiset identities or invalidate distinctness of the points. No cutoff on the size of the lengths is used.

**The two orders.** Each point $(x,-x)$ at the lowest level supplies a box. In the first pattern the two coordinate lengths are $X,Y$, and in the second they are $Y,X$, by taking $y=d-x$ at the other three levels. The three minimum corners represent all ternary residues along the line of $w$. If the order is common, the first conclusion follows.

Suppose both orders occur. Translate a minimum corner to zero. At level $X$ the $x$-coordinates of the first-order boxes have increased by $X$, while those of the second order are unchanged. Since both levels occupy single cosets of $\mathbb Z w$ and some first coordinate is unchanged, the projected lists represent the same three multiples of $c$ modulo $3c$. Hence $c$ divides $X$, and translation by $X/c$ modulo three preserves a nonempty proper subset of the residues. This forces $3c\mid X$. At level $Y$ the two orders exchange roles, giving $3c\mid Y$. All points of each box now have the same $x$ residue and the same $y$ residue modulo $3c$ as its own minimum corner. Different boxes have different residues in each coordinate. The horizontal and vertical matchings must stay inside each box. The two lengths are therefore both odd multiples of both step sizes. This gives the second conclusion.

In particular this second alternative is saturated after a possible change of the binary steps. Take $g=\gcd(X,Y)$. The lengths divided by $g$ are odd, so the boxes still supply binary factors with steps $(g,0),(0,g)$ in the chosen coordinates. These are integral multiples of the original binary steps. Since $3c$ divides $g$, the three minimum corners are distinct modulo the lattice of the new binary steps. This observation concerns the finite box decomposition and does not require changing the original analytic hypotheses.

## A finite classification for the eighteen-point mask

Take nonparallel integral steps in a rational plane, two ternary steps and one binary step. Let the mask of eighteen distinct lattice points be divisible by the product of their three geometric sums in the integer Laurent ring. Translate one point to zero. All points then lie in the step lattice by grouping the product into cosets and counting multiples of eighteen. By a rational coordinate change and clearing denominators, take the steps to be $(a,0),(0,b),(c,-c)$ with positive integers $a,b,c$, with $(c,-c)$ binary. Reversing any step changes its factor by a Laurent unit. All point coordinates are integral.

**Result.** The support either is a union of two three-by-three boxes, has the mixed two-by-three form described below, or is a connected six-by-six incidence array from one of 124 retained matching systems. The first alternative gives a direct product or a possible exchange of projected ternary sides. The second gives a direct product or the mixed progression exchange. In the last case the two ternary steps have equal valuations at three in the displayed coordinates. The systems are homogeneous linear equations with the indicated noncoincidence and residue conditions. The reduction is finite even though there is no bound on the coordinates. A row means all points with a given first coordinate and a column means all points with a given second coordinate. Labels of rows and columns in this argument do not prescribe numerical order.

**Row and column constraints.** On each occupied coset of a step, the counts of its integer parameters are equal in every residue modulo its factor length. This follows by grouping the Laurent product by that step subgroup and reducing its univariate mask modulo $T^p-1$ for the corresponding length $p$. Hence each row and column has size a positive multiple of three. The binary factor supplies a perfect matching along diagonals of constant $x+y$ by odd multiples of $(c,-c)$. Both row and column coordinates change in every matched pair.

There are at most six rows and six columns. Each has size three or six. If one axis has only three values, the support is the full three-by-six rectangle. Its diagonal minimum is simple, impossible for the binary matching. If one axis has four or five values, at least one fiber on that axis has size six, so the other axis has six values. By symmetry take the number of rows to be $n=4,5,6$ with six columns. Every column has size three, and its three row coordinates represent all parameter residues in a single coset of $a\mathbb Z$. The analogous property for any row of size three uses $b\mathbb Z$.

Form the bipartite incidence graph with rows and columns as its two classes and points as edges. If disconnected, each component needs at least three vertices on each side. Consequently both sides have size six, and the graph is the union of two complete three-by-three graphs. The support is then two boxes with the ternary residue properties in both directions. For the rest of the reduction suppose the graph is connected. All row coordinates lie in one coset of $a\mathbb Z$, by following column incidences. For $n=6$ all columns likewise lie in a single coset of $b\mathbb Z$.

Call a row positive or negative according to the parity of $\lfloor x/c\rfloor$, and define a column sign by $\lfloor y/c\rfloor$. Either sign convention can be reversed. A matched pair has opposite signs on both axes. In each direction the total mass of each sign is nine. Thus there are three positive columns. Along the row axis each of the three ternary residue groups, after subtracting a common origin and dividing by $a$, contributes six points, one in every column. Such a group is a full row or a pair of size-three rows with complementary neighborhoods.

**Four rows.** Two rows are full, necessarily of opposite sign. Call them $0,2$, with row zero positive. The other rows $1,3$ have opposite signs, with row one positive. Number the columns so their respective neighborhoods are $\{0,1,2\}$ and $\{3,4,5\}$. Write $x_i,y_j$ for coordinate values and subtract $x_0,y_0$ to set both to zero. The incidence test below gives
$$
 x_1=2x_2,\qquad x_3=-x_2 .
$$
This forces a product. To see it, put $z=x_2$, and let $P,Q$ be the Laurent masks of the two complementary column lists. Balance of positive and negative rows on each diagonal gives
$$
 (1-T^z)(P+Q)+T^{2z}P-T^{-z}Q=0 .
$$
Hence $(1-T^z+T^{2z})(P-T^{-z}Q)=0$, giving $Q=T^zP$. Thus the two boxes are translates by $(-z,z)$ with the same ternary sides.

**Five rows.** Take the full row $0$ positive, and the other positive row $1$ with neighborhood $P=\{0,1,2\}$. Its ternary partner $2$ has neighborhood $R=\{3,4,5\}$. The last two rows have complementary neighborhoods $Q,S$. By interchanging these rows arrange that $|P\cap Q|\ge2$. If $Q=P$, the support already splits into two boxes with row lists $0,1,3$ and $0,2,4$ over $P,R$ respectively. In the other case permute labels within $P,R$ so that
$$
 Q=\{0,1,3\},\qquad S=\{2,4,5\}.
$$
The four size-three rows link all column values in one coset of $b\mathbb Z$. After setting $x_0=y_0=0$, divide all coordinates by the greatest power of three common to them. Reduction modulo three then has the form
$$
 (0,r,r,-r,-r),\qquad (0,s,-s,-s,hs,(1-h)s)
$$
on rows and columns, with $r,s$ not both zero and $h=0$ or $1$. Indeed the two column lists $P,Q$ share their first two values, so the last residues agree. In $R$ the other two residues are zero and $s$. One of the axes may have reduced entirely to zero if its step has higher valuation. A common sign change allows $s$ to be zero or one. The test below excludes this case.


## Six rows and six columns

Assume the incidence graph is connected and all fibers have size three. Each axis now has three ternary residue groups of two coordinate values each. Between any row group and column group there is a perfect matching of size two, since each row sees every column residue and conversely.

**Unequal valuations.** Suppose $v_3(a)>v_3(b)$, interchanging the two axes if necessary. Every displacement in $x$ is a multiple of $a$, so a diagonal match changes $y$ by a multiple of $3^{1+v_3(b)}$. Since the $y$-values lie in one coset of $b\mathbb Z$, the matching preserves each of the three column groups. In each group the two columns must match to one another with constant displacement. Hence each group gives a box with a two-element side in the diagonal direction and a three-element side in the row-coordinate direction. Project to $x$. Each group contains every row once, so the projected six-term sets coincide without collisions. For a binary pair and ternary triple the progression argument above now applies. Either the ordered sides agree and the boxes are translates along the remaining direction, or the six-term progression admits the two indicated decompositions. Thus the latter case has the mixed exchange form even without assuming saturation.

**Equal valuations.** Label the three residue groups on each axis by $0,1,2$ and their two members by bits. The row with index $2i+e$ is incident in column group $j$ to the column of index
$$
 2j+(e+\epsilon_{ij}\bmod 2).
$$
Encode the nine bits by $b_*=\sum_{i,j=0}^2 2^{3i+j}\epsilon_{ij}$. One can permute the three groups and interchange the two members independently in each, separately on both axes. These permutations split the 512 matrices into orbits with least codes $0,1,10$ and sizes $32,288,192$. Code zero gives two disjoint complete boxes. Conversely, a disconnected incidence graph has a decomposition into two complete boxes, each selecting one member of every group, so it can be relabeled to code zero.

Number rows and columns from zero and use a six-bit integer $k$ whose bit $i$ is one for a positive row. Under row permutations induced by the stabilizer of the matrix and simultaneous reversal of all row signs, the ten sign choices with the first bit positive reduce to
$$
 \begin{array}{c|l}
 b_*& k\\ \hline
 1&7,\ 13,\ 21,\ 25,\ 41\\
 10&7,\ 21,\ 37 .
 \end{array}
$$
For exact reproduction of both orbit counts, generate the 48 permutations of three pairs on each axis. For permutations sending $2i$ to $2i'+e_i$ and $2j$ to $2j'+f_j$, map bit $(i,j)$ to $(i',j')$ after adding $e_i+f_j$ modulo two. Choose the least unvisited matrix each time. For each connected representative apply the permutations returning that matrix to itself to the row sign masks, complementing any image with first bit zero.

Translate to $x_0=y_0=0$. On dividing by the largest common power of three and possibly reversing the sign of all coordinates, the residues are
$$
 (0,0,1,1,-1,-1),\qquad (0,0,s,s,-s,-s),\quad s\in\{1,-1\}.
$$
Here both axes must have a nonzero residue since the two step valuations agree and both full residue systems occur.

## Exact elimination of matching patterns

**Enumeration and tests.** For each of the indicated incidence and row sign choices, choose three positive columns containing column zero. Match the nine points in positive rows bijectively to the nine in negative rows, reversing column sign as well. This amounts to two independent permutations of the two sets of targets of the required sizes. For every matched pair $(i,j),(k,l)$ impose the homogeneous equation
$$
 x_i+y_j=x_k+y_l .
$$
Keep $x_0=y_0=0$ and compute a rational basis of solutions. Clear denominators in each basis vector. Reject a system if two different rows or two different columns have identical coordinate forms on the space. For four rows the only further step is to check $x_1=2x_2$ and $x_3=-x_2$ on every basis vector.

For five and six rows test whether the rational solution space permits one of the indicated residue vectors modulo three. Then map that space to the nine matched differences $x_i-x_k$. Test whether the image permits the all-ones vector modulo two. This is necessary since dividing all binary displacements by their common power of two gives odd integers. One does not require all point coordinates divided by that power to be integral.

For clarity, a rational space permits a residue at a prime $p$ when some vector in it with denominators prime to $p$ represents that residue. The following procedure decides this using only integers. Start with a spanning list of integral vectors and replace each nonzero vector by its primitive version. Take any such vector $z$ and a coordinate $i$ with $p\nmid z_i$. Replace each remaining vector $v$ and each candidate residue $r$ by
$$
 z_i v-v_i z,\qquad z_i r-r_i z,
$$
respectively. Discard the chosen vector and zeros in the spanning list. Divide the new nonzero spanning vectors by their coordinate gcds, leaving the target residues unscaled. Iterate. Acceptance means some final residue vanishes modulo $p$. Indeed the displayed map from the current space onto its section with coordinate $i$ equal to zero preserves integrality at $p$. Conversely, from a lift $v'$ of the transformed target one recovers $(v'+r_i z)/z_i$ in the original space. The denominator is a unit at $p$, so this lifts $r$. Passing to primitive spanning vectors preserves the rational section, proving the recursion.


**Counts.** The successive columns count sign-restricted matching words, systems where distinct coordinate values are possible, systems passing the ternary test, and systems also passing the binary test. The four-row case uses the direct linear identity above instead of the residue tests. The last two columns for that row are inapplicable.
$$
 \begin{array}{rrr|rrrr}
 n&b_*&k&\text{words}&\text{distinct}&\text{ternary}&\text{binary}\\ \hline
 4&0&0&30240&132&-&-\\
 5&0&0&30240&412&8&0\\
 6&1&7&30240&2280&6&0\\
 6&1&13&30240&2960&12&0\\
 6&1&21&79200&9984&0&0\\
 6&1&25&30240&2960&0&0\\
 6&1&41&41760&4480&0&0\\
 6&10&7&30240&3572&23&12\\
 6&10&21&41760&5236&98&82\\
 6&10&37&30240&3204&80&30
 \end{array}
$$
Thus only code ten remains in the connected equal-valuation case. The 124 words may overlap as solution spaces. They count sign and matching choices after the indicated reductions, without any assertion of pairwise inequivalence.

For reproduction, run **python -B eighteen.py** with Python 3.11 or later and assertions enabled. Compare **eighteen.txt**. The first row prints zeros for both unused tests. The program uses exact integer elimination and no coordinate cutoff. To reconstruct the retained systems, the list named **results** contains for each the code, the row sign mask, the nine pairs of incident cells and an integral basis spanning the rational solution space. In each basis vector the six row coordinates precede the six column coordinates.

**Realizations of the retained systems.** The last two residue tests for six rows are sufficient for existence of some admissible integer coordinates with equal ternary valuations, allowing the step sizes to vary. They need not characterize a prescribed triple of steps. To see sufficiency, a rational lift at three can be made integral by clearing denominators prime to three. Call the resulting solution $z_3$. Its ternary residue conditions still hold up to simultaneous sign. Take a lift of the binary target in the difference image and any rational preimage. Clear its coordinate denominators, obtaining an integral solution $z_2$ whose nine differences have one common finite valuation $t$ at two. Then
$$
 3z_2+2^{t+1}z_3
$$
satisfies both tests. Perturb by a multiple of $3\cdot2^{t+1}$ of an integral linear combination of the basis vectors to avoid coincident coordinates on either axis. This is possible since every forbidden equality is a proper hyperplane. For instance use the successive positive powers of an integer parameter as coefficients. Each equality excludes only finitely many parameters.

Using steps $(1,0),(0,1),(2^t,-2^t)$, the three residue systems and the selected matching give the required factors. Each line mask has balanced parameter residues and so is divisible by its geometric sum by reduction modulo $T^p-1$. The nonparallel directions give relatively prime factors in the Laurent ring, so their product divides. If nonnegative ambient steps are desired, send $(1,0),(0,1)$ to $(3,6),(1,1)$ respectively. These vectors are independent and the third step becomes $2^t(2,5)$. Translate all points to nonnegative coordinates. The selected signs only organize the search. A realization need only retain the matching and the residue properties, regardless of its resulting labels.

**A connected example without any line summand.** Use code ten and take the two coordinate lists in index order to be
$$
 (0,-3,-11,1,-4,-7),\qquad (0,3,4,-8,-4,-1).
$$
Each list has three pairs with common residues modulo three and the three residues distinct. On each diagonal the first-coordinate counts agree at residues $r,r+4$ modulo eight. Thus the steps above work with $t=2$. The following finite test rules out every line summand. From the point $(-11,-4)$ take the directions to each of the other points. Any nontrivial line summand would supply another point on such a parallel line through this point. Of the fifteen different directions only the two coordinate axes and the direction of slope minus one have a nontrivial gcd of occupied line sizes. In those directions the gcds are prime. A line summand's size would divide the gcd, so all parallel fibers of that prime size would have to be translates.

For the vertical lines at $x=0,1$ the three-point lists have gaps $4,4$ and $7,1$. For the horizontal lines at $y=0,3$ the gaps are $4,1$ and $4,4$. On diagonals $x+y=1,-7$ the two-point lists of first coordinates have gaps four and twelve. This excludes every direction. The calculation is a finite obstruction to product factorization. It supplies no approximating sequence.

## Recovering projected ternary sides in the two-box case

Write each box as a Cartesian product of triples. On projecting to $x+y$, the two projected multisets have equal parity of multiplicities at each integer by the diagonal matching. Each has a unique minimum and a unique maximum, so their minima agree and their maxima agree. Translate all four side lists to minimum zero. Each now gives all three parameter residues times its axis step. These properties hold in the disconnected case and for the explicit boxes over complementary neighborhoods, by the column and short-row constraints. The four-row case already gives translates as shown above.

If the ternary valuations of $a,b$ differ, all nine sums in each box are distinct. Indeed, remove the smaller common power of three. Only the lower-valuation side supplies different residues. Thus parity gives the entire sumset. Grouping by residue recovers the higher-valuation side by subtracting the minimum in each group. Those minima give the lower-valuation side.

Suppose now that the valuations agree. Their projected multiplicities agree modulo two, so again the simple extrema are common. Subtract the minimum and divide by the common power of three in $a,b$. Each box now has projected multiset
$$
 \{0,x,L\}+\{0,y,M\},\qquad 0<x<L,\quad 0<y<M ,
$$
where each summand represents all three residues. In any residue there are three sums. Their sum is $x+L+y+M$, independent of the residue, because each term of either summand is used once. If some residue has three values of odd multiplicity, its three values coincide between boxes and give this sum. In each remaining residue the parity information and the sum then determine the multiset. Indeed a single odd value leaves two equal terms after one occurrence has been removed.

Otherwise each residue has one odd value. The extreme values $0$ and $L+M$ must have different residues. Hence $L,M$ have the same nonzero residue, and $x,y$ have its negative. In the residue of $L+M$ the other terms are $x,y$, forcing $x=y$. In the zero residue the other terms are $x+M,L+y$, forcing $L=M$. The last odd value is $2x$, so the boxes again agree after projection.

**Recovering two triples.** For either projected triple give its three values equal mass and center by subtracting the mean. Call the resulting variable $Z$ and write $A=\mathbb E Z^2$, $B=\mathbb E Z^3$. Its three values are the roots of
$$
 T^3-3AT/2-B=0,
$$
since their sum is zero, their squared sum is $3A$ and their product is one third of their cubed sum. Multiplying by successive powers and averaging gives moments of orders four to six equal to $3A^2/2,5AB/2,9A^3/4+B^2$. The coefficients of $\log\mathbb E\exp(tZ)$ multiplied by the respective factorials, for orders two to six, are therefore
$$
 A,\quad B,\quad -3A^2/2,\quad -15AB/2,\quad 39A^3/4-9B^2 .
$$
Indeed for moments $m_j$ the last three expressions before substitution are $m_4-3A^2$, $m_5-10AB$ and $m_6-15Am_4-10B^2+30A^3$ by expansion of the logarithm.

The common sum multiset gives the distribution of the sum of two independent uniform choices, and centering commutes with addition. Its logarithmic coefficients give the sums of the displayed quantities for the two triples. The sums of $A$ and $A^2$ determine both variances as an unordered pair. If they differ, the sums of $B$ and $AB$ fix the third moments in the corresponding order. If they agree, order six gives the sum of the squares of the third moments, so their sum fixes the unordered pair. The cubics recover the centered triples. Shifting each minimum to zero finishes the proof.

When the order agrees, the two minimum corners are matched by an odd diagonal step multiple since they are the only points at that level. This gives a direct sum. When the order differs, the interchange alternative remains.

**Relation to the approximation problem.** For a union of two three-by-three boxes as above, projection along the binary step gives equal parity of the projected multiplicities. Both boxes have complete ternary residues on each side. The two-triple argument therefore recovers their projected sides up to interchange, with the same order giving the direct product. For the unequal-valuation six-row case the two-by-three argument gives the possible mixed progression exchange. The connected equal-valuation case requires the remaining linear systems. The product cases feed into the rectangular obstruction under its usual hypotheses. Neither the exceptional exchanges nor the connected realizations establish a failure of the proposed analytic classification.

## Prime factors in an additive decomposition

Let $W$ be a finite set of distinct points in $\mathbb Z^d$, with mask $F_W=\sum_{w\in W}X^w$. Suppose that for pairwise nonparallel nonzero integral steps $u_i$ and primes $p_i$ we have
$$
 \prod_{i=1}^m B_{p_i}(u_i)\mid F_W,\qquad
 B_p(u)=\sum_{j=0}^{p-1} X^{ju},\qquad
 |W|=\prod_{i=1}^m p_i .
$$
Divisibility is in the integer Laurent ring. Write $W=A\oplus B$ when every sum of one point from each set gives a different point of $W$ and these are all the points. A nontrivial decomposition requires $|A|,|B|>1$. Although the factors can initially be translated sets of real vectors, translating the first by a point of the second and the second by the negative of that point gives integral factors. The conclusions below are invariant under such translations.

**Allocation lemma.** If $W=A\oplus B$ nontrivially, the indices split into nonempty parts $I_A,I_B$ such that
$$
 |A|=\prod_{i\in I_A}p_i,\qquad
 \prod_{i\in I_A}B_{p_i}(p_i^{e_i}v_i)\mid F_A,
 \qquad u_i=t_iv_i,\quad e_i=v_{p_i}(t_i),
$$
and likewise for $B$. Here $t_i>0$ and $v_i$ is the primitive integral vector along $u_i$. Each part with linearly independent directions gives exactly a direct sum of line sets of the indicated prime sizes, up to translation. These line sets need not be arithmetic progressions.

Indeed $B_p(t v)$ contains the factor $\Phi_{p^{e+1}}(X^v)=B_p(p^e v)$, where $\Phi$ is the cyclotomic polynomial and $p^e$ is the exact power of $p$ dividing $t$. This follows by raising a primitive $p^{e+1}$-th root to the power $t$, yielding a primitive $p$-th root. The indicated factor is prime. In fact a unimodular change sends $v$ to a coordinate vector, by integral Euclidean reduction. In this coordinate, replacing $T$ by $1+T$ in $B_p(p^e v)$ gives a monic polynomial with constant term $p$ and reduction $T^{p^e(p-1)}$ modulo $p$, so Eisenstein's criterion applies. The quotient by the original polynomial embeds into a cyclotomic field with the remaining Laurent variables adjoined, hence is a domain. These primes are pairwise nonassociate since their support lines differ. Assign each to a factor in $F_W=F_AF_B$ that it divides. Each assigned product then divides that mask. Setting all variables to one gives divisibility of the two cardinalities by the two prime products. Multiplying forces equality in each, hence neither part is empty. This argument does not assign any of the remaining cyclotomic factors by evaluating them at one.

For an independent part put $d_i=p_i^{e_i}v_i$. Group monomials by cosets of $\sum_i\mathbb Z d_i$ for its assigned indices. Each nonempty coset has size divisible by the full assigned product, so there is just one coset. After translation use the $d_i$ as integer coordinates in their own lattice. On any nonempty fiber obtained by fixing coordinate $i$, the product of the remaining factors still divides the fiber mask by grouping the corresponding monomials. Thus this coordinate takes at most $p_i$ values. Since the product of the upper bounds equals the actual cardinality, all the bounds are equalities and every combination occurs. This proves the lemma.

**A circuit obstruction.** Suppose $m\ge3$ and every proper subset of the directions is linearly independent. This includes a minimally dependent family, also called a circuit. Then any nontrivial additive decomposition gives a direct sum of $m$ line sets. The converse is immediate for a direct sum of nontrivial line sets. For valuation vectors with all directions orientable into the nonnegative orthant, this excludes approximation whenever such a decomposition exists. To apply the rectangular obstruction, orient the parameters of two nonparallel line sets to start at zero. The corresponding products of coordinate primes to their primitive powers are multiplicatively independent integers greater than one. Fixing the other line parameters at each possible choice gives the same list of additional positive integer multipliers for every pair of exponents. Those multipliers come from actual coefficient magnitudes at the two minima. Only the rectangular obstruction uses the analytic hypothesis.

In particular, for the four directions of lengths $2,2,3,3$ of rank three with no dependent triple, it is enough to exhibit **any** nontrivial additive decomposition to exclude approximation. The part sizes need not be specified in advance. For three distinct directions in a plane the same lemma applies at both masses twelve and eighteen. In the rank-three case with one dependent triple, the planar factor in the existing splitting must therefore be additively indecomposable if approximation is to hold.

**Four directions in a plane.** Suppose instead the four directions lie in one plane and are pairwise nonparallel. If a nontrivial decomposition allocates two indices to each part, both parts split into line sets. If the allocation is one against three, the single-index part is a line set of prime size. The other part is divisible by the entire original product of the other three factors. To see this, the first mask, up to a monomial, depends only on the primitive variable along its own line. Each other factor is coprime to it. Over the complex Laurent ring their irreducibles have the form $X^v-\zeta$ for primitive directions $v$ and roots of unity $\zeta$, and distinct directions yield nonassociate factors. Over the integer Laurent ring the same conclusion follows by primitivity, since all these masks have coefficient content one. Unique factorization now gives the asserted divisibility. If that other part decomposes further, the three-direction result applies again. Consequently for orientable directions the only decomposable candidates still requiring an analytic test consist of a single prime line factor and an indecomposable twelve- or eighteen-point planar factor. This is a necessary condition, without any sufficiency assertion.

## Connected prime fibers forbid decomposition

The following elementary test uses only the sizes of the fibers. It applies whether or not any diagonal divisibility is known. For a finite planar integer set, its incidence graph has one vertex for each distinct first coordinate, one for each distinct second coordinate, and an edge for each occupied pair.

**Theorem.** Suppose each first coordinate occurs exactly $p$ times and each second coordinate exactly $q$ times, where $p,q$ are primes, possibly equal. If the incidence graph is connected and the set is a nontrivial direct sum, then the set is a complete rectangle with $q$ distinct first coordinates and $p$ distinct second coordinates.

Write $W=A\oplus B$. Projecting onto the first coordinate gives the Laurent identity
$$
 p\sum_{x\in\operatorname{pr}_1 W}T^x
   =\left(\sum_{a\in A}T^{a_1}\right)
    \left(\sum_{b\in B}T^{b_1}\right).
$$
Reduction modulo $p$ takes place in a domain. Thus one factor has every multiplicity divisible by $p$. Since the coefficients are nonnegative and every positive product coefficient is exactly $p$, that factor has multiplicity exactly $p$ at each occupied coordinate. The other factor has multiplicity one. Moreover, distinct pairs of occupied coordinate values must have distinct sums. The identical argument applies to the second coordinate with $q$.

If the same factor carries both prime multiplicities, the other is injective on both coordinates. Its different points translate the first factor to sets with disjoint first-coordinate projections and disjoint second-coordinate projections. This disconnects the graph. Thus we may suppose $A$ carries $p$ in the first coordinate and $B$ carries $q$ in the second. A first-coordinate sum specifies the first coordinate $a_1$ and the entire point $b$ by uniqueness and injectivity. A second-coordinate sum specifies the entire point $a$ and $b_2$. Hence each incidence vertex determines the pair $(a_1,b_2)$, and the pair agrees across every edge. All such pairs occur. Connectedness forces a single pair, so $A$ is a vertical set of $p$ points and $B$ a horizontal set of $q$ points, as claimed.

For the connected six-by-six case of the eighteen-point problem the two primes are both three. The complete rectangle would have nine points, a contradiction. Thus **every** realization of the retained systems is additively indecomposable, with no restriction to line summands. In particular, there is no need to check any further possible line direction for a new realization.

In the corresponding rank-three, thirty-six-point case the only nontrivial two-factor decomposition is the original planar set plus the external binary pair, up to translation of the factors and their interchange. Indeed the linear functional vanishing on the plane and nonzero on the external direction has two values on the full set. In a direct sum at least one factor must have constant projection since two real sets each of size at least two give at least three distinct sums. The planar layer at each of the two heights is the direct sum of this constant-projection factor with a fiber of the other. Indecomposability forces both fibers of the latter to be singletons. The difference of their two points must equal the original separation of the layers, after ordering the heights, since a nonempty finite set has no nonzero translational period.

## Exact criterion for a connected six-by-six support

Let $a,b,c$ be positive integers. In the coordinates of the eighteen-point theorem, use ternary steps $(a,0),(0,b)$ and binary step $(c,-c)$. Require an eighteen-point set with exactly six values of each coordinate, connected incidence graph, and mask divisible by the product of the three geometric sums.

**Theorem.** Such a set exists for the prescribed steps if and only if
$$
 v_2(c)\ge\max\{v_2(a),v_2(b)\},\qquad
 v_3(c)\le\max\{v_3(a),v_3(b)\}.
$$
Every such set is indecomposable by the preceding theorem.

**Necessity.** Each first coordinate occurs three times and each second coordinate occurs three times, by the ternary divisibilities. Within a fixed second coordinate the three first coordinates lie in one coset of $a\mathbb Z$ and represent the three distinct parameter residues modulo three. Propagating along the connected graph puts all first coordinates in one such coset. The analogous statement holds with $b$ for the second coordinates. Translate the axes to make these cosets subgroups. The binary matching has first- and second-coordinate displacements equal in magnitude to odd multiples of $c$, hence divisible by both $a$ and $b$. This proves the condition at two.

Divide the six first coordinates into three pairs by their residues after division by $a$. Each second coordinate sees one member of each pair, so each residue occurs in six points and hence in two first-coordinate values. The same argument gives the three second-coordinate pairs. In the subarray indexed by any pair on each axis there are exactly two points in opposite cells. Write their indices as
$$
 (2i+e,\ 2j+(e+\epsilon_{ij}\bmod2)),\qquad e=0,1.
$$
If the condition at three fails, every binary match stays within one such subarray. Indeed its first displacement is divisible by $3a$ and its second by $3b$. Thus the two opposite cells in each subarray have the same coordinate sum. For lists $x_i,y_j$ put $d_i=x_{2i+1}-x_{2i}$ and $f_j=y_{2j+1}-y_{2j}$. We obtain
$$
 d_i+(-1)^{\epsilon_{ij}}f_j=0\qquad(0\le i,j<3).
$$
After ordering each pair increasingly, the two differences in this equation are positive. Hence every bit is one. The two parity classes of the first-coordinate indices then have disjoint second-coordinate neighborhoods, contradicting connectedness.

**Sufficiency with equal ternary valuations.** Set $D=\operatorname{lcm}(a,b,c)$. Then $D/c$ is odd and $D/a,D/b$ are units modulo three. Take the bit matrix with decimal code ten, meaning $\epsilon_{01}=\epsilon_{10}=1$ and all other entries zero. Use the lists
$$
 (x_i)=D(0,3,1,-2,-4,-7),\qquad
 (y_j)=D(0,-3,1,4,-10,-7).
$$
The two lists each have six distinct values. The three consecutive pairs have residues $0,1,2$ before multiplication by $D$, so the ternary tests hold. First-coordinate indices zero and one are linked by second-coordinate vertices through the walk with alternating indices $0,0,3,5,1$. Every other first-coordinate vertex has a neighbor among the two second-coordinate vertices of group zero, giving connectedness. The nine binary pairs below use the notation $ijkl$ for the cells $(i,j)$ and $(k,l)$.
$$
 0011,\ 0312,\ 0451,\ 1540,\ 2130,\ 2233,\ 2435,\ 4253,\ 4455 .
$$
In each pair the coordinate sums agree and the first displacement has magnitude $3D$ or $7D$, as desired.

**Sufficiency with unequal ternary valuations.** Interchange the axes if necessary so $v_3(a)>v_3(b)$. Then $D/c$ is odd, $D/a$ is a unit modulo three and $3b\mid D$. For $j=0,1,2$ choose $(u_j,v_j)=(2,1),(2,1),(1,3)$ respectively. Use the points
$$
 \big(D(u_jk+v_je),\ jb-Dv_je\big),
 \qquad 0\le k\le2,\quad 0\le e\le1 .
$$
For fixed $j$ the six first coordinates are exactly $0,D,\ldots,5D$. The two second coordinates for this $j$ are different and have common residue $jb$ modulo $3b$. Thus all six second-coordinate values are distinct and every first-coordinate fiber passes the ternary test. For fixed $j,e$ the first-coordinate step is $Du_j$, giving the other ternary test. Changing $e$ gives a binary match. For $j=0$ the two second-coordinate vertices connect the even and the odd first-coordinate indices within their respective classes. For $j=2,e=0$ the first-coordinate indices are $0,1,2$, linking the classes. Hence the graph is connected.

In both constructions, balanced residues on each occupied coset of a step give the corresponding mask divisibility by reduction modulo $T^p-1$ on that coset. Since the three directions are nonparallel their factors are pairwise coprime, giving the product. All constructed points lie in the lattice generated by $(a,0)$ and $(0,b)$, so the construction also lifts through the rational coordinate change when the original steps are integral. A final translation can make all coordinates nonnegative. This is an existence criterion for finite masks, without a converse to the analytic reduction.

## Eight maximal linear families

For the connected six-by-six case with equal ternary valuations the 124 records in the incidence calculation admit a smaller description. Normalize $x_0=y_0=0$ after any relabeling. Use the fixed incidence matrix of code ten as above. Allow permutations of the three residue pairs on each axis, swaps within each pair and interchange of the axes, retaining the incidence matrix. On interchange, also exchange the two ternary steps. A family below is a rational linear space of coordinate lists together with the stated tests on its integral points.

**Classification.** Up to these relabelings the eight rows in the following table suffice. Each row specifies a space by nine equations $x_i+y_j=x_k+y_l$, one for each four-digit word $ijkl$. The first column is a label and the second is its dimension. Each space is maximal among those obtained by the 124 records, up to the permitted symmetries. No inequivalence under arbitrary affine transformations of the ambient plane is asserted.
$$
\begin{array}{rr|rrrrrrrrr}
 & &\multicolumn{9}{c}{\text{pairs of cells}}\\ \hline
0&4&0011&0312&0451&1540&2130&2233&2435&4253&4455\\
1&4&0011&0312&0451&1540&2130&2233&2453&3542&4455\\
4&3&0053&0330&0451&1124&1221&1522&3340&3542&4455\\
5&3&0035&0312&0415&1124&2144&2233&3055&4051&4253\\
8&3&0053&0312&0451&1142&1540&2144&2233&2435&3055\\
9&3&0024&0321&0451&1153&1230&1522&3340&3542&4455\\
10&2&0053&0330&0415&1142&1244&2155&2251&2435&3340\\
15&2&0035&0330&0415&1124&1221&2251&3340&4253&4455
\end{array}
$$

**Exact tests.** Require each axis to have six distinct integers. Require $a\mid x_i$ and $b\mid y_j$, with the lists of residues of $x_i/a$ and $y_j/b$ modulo three each equal to $(0,0,1,1,2,2)$ or $(0,0,2,2,1,1)$. Finally on each occupied diagonal $x+y=d$, for every residue $r$ modulo $2c$, the number of first coordinates congruent to $r$ must equal the number congruent to $r+c$. This last test is on the points themselves. A given coordinate list can lie on several matching spaces, and the matching printed in the table need not provide the prescribed odd displacements. Only residues represented by points and their partners need checking. These tests give the required mask divisibilities by the one-variable reductions on cosets. Conversely all required sets satisfy them in the indicated coordinates. Thus the table, with the tests, describes exactly the connected equal-valuation branch.

**Finite reduction.** Represent each rational space by the reduced row echelon form of a spanning list, retaining its nonzero rows with coordinate order $x_0,\ldots,x_5,y_0,\ldots,y_5$. Use the exact rational solutions from the earlier elimination. Generate the $48$ permutations of three pairs on each side. For every pair of permutations keep it if it preserves all eighteen occupied cells. Include transposition, which preserves code ten. There are $24$ operations. Apply a permutation to both coordinate lists, subtract each list's new initial value and optionally interchange the lists. This is a linear transformation on the spaces with the two initial values fixed to zero. For a matching, relabel the indices by the inverse permutations, optionally transpose and sort each pair and then the list of pairs.

Of the 124 records, removing order and signs gives 107 distinct matchings. Taking the lexicographically least image of each gives 27 matching classes. Differing matchings can impose identical spaces. For spaces take the lexicographically least reduced basis among all images and sort these bases by decreasing dimension and then lexicographically, labeling them from zero. To check inclusion in a larger class, append the smaller basis to each image of the larger one and test whether row reduction gives the same rank as for the larger space. The counts are
$$
\begin{array}{c|rrr}
 \text{dimension}&2&3&4\\ \hline
 \text{distinct spaces before symmetry}&63&27&3\\
 \text{classes}&10&8&2\\
 \text{maximal classes}&2&4&2
\end{array}
$$
For the discarded labels $2,3,6,7,11,12,13,14,16,17,18,19$, one larger label in each case is respectively $0,1,0,0,4,0,0,0,1,5,5,1$. Every included rational subspace is therefore covered without removing any actual set. This explains why the diagonal test was retained.

**Attainment and nonredundancy.** For each of the eight labels in order the following two coordinate lists solve the printed system when $a=b=c=1$. Initial zeros are omitted.
$$
\begin{array}{r|rrrrr|rrrrr}
 &x_1&x_2&x_3&x_4&x_5&y_1&y_2&y_3&y_4&y_5\\ \hline
0&3&1&-2&2&-1&-3&1&4&-4&-1\\
1&3&2&-1&-2&1&-3&-4&-1&-2&-5\\
4&3&2&-1&-2&1&3&2&-1&4&1\\
5&3&2&-1&1&-2&3&-1&2&4&1\\
8&3&1&-2&2&-1&-3&-2&1&-4&-1\\
9&6&1&-5&-10&5&-6&-11&-5&-1&-16\\
10&3&-2&1&2&-1&3&4&1&5&2\\
15&3&2&-1&-2&1&3&2&-1&4&1
\end{array}
$$
In each row the first-coordinate differences of the nine listed pairs are odd and the two lists pass the ternary tests. For any prescribed steps satisfying the criterion with equal ternary valuations, multiply both lists by $D=\operatorname{lcm}(a,b,c)$. This retains all the tests since $D/a,D/b$ are units at three and $D/c$ is odd.

Furthermore, add $6D$ times any integral combination of an integral spanning list for that rational space. The matching equations, residues and odd displacements persist. Distinctness excludes only finitely many proper affine hyperplanes in the parameter space. Intersections with any image of any other maximal class are proper linear subspaces by the rank tests, and can be avoided simultaneously. In fact each proper affine subspace is contained in the zero set of a nonzero affine form. Choosing the successive powers of an integer parameter as the coefficients of a basis produces only finitely many forbidden integers for each such form. Thus each family is necessary even for fixed admissible steps with equal valuations. The displayed witnesses themselves need not be exclusive to one family.

**Reproduction.** Run **python -B normal_forms.py** alongside **eighteen.py** and compare **normal_forms.txt**. The program recomputes the three code-ten cases, canonical bases, all inclusions and the witnesses. It uses exact rational arithmetic and ordinary integer residue checks. Run **python -B six_by_six.py** and compare **six_by_six.txt** for the independent construction tests on all admissible triples of steps between one and 24, including both unequal-valuation orders. These programs use Python 3.11 or later with assertions enabled. The finite existence theorem and the additive indecomposability argument require no computational hypotheses. The eight-family refinement uses the earlier finite incidence calculation. None of the exceptional supports supplies an approximating sequence.

## Reproduction

Run **python -B mixed_boxes.py**, **python -B twelve_words.py** and **python -B eighteen.py** with Python 3.11 or later and assertions enabled. Compare with the corresponding text files. The projected-box sample has span at most 36. The eighteen-point program checks 374,400 matching words. The twelve-point calculation exhausts the three symbolic cycle sizes without any bound on the integral steps. See also the construction and classification commands above. Keep **eighteen.py** in the same directory as **normal_forms.py**.

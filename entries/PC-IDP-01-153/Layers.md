# Binary matchings across rectangular layers at arity thirty-six

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Entry](README.md) / [Setup and inputs](proof.md) / [References](references.md)

## Statement

Let $W$ be a set of 36 distinct nonnegative integer valuation vectors in an affine three-dimensional rational space. Suppose four nonzero nonnegative integral steps $e_1,e_2,e_3,e_4$ span the difference space, with every three independent. Suppose the points admit two perfect matchings in which each edge difference is an odd integral multiple of $e_1$ and $e_2$, respectively. On every occupied line parallel to $e_3$ or $e_4$ assume there are at least three points.

**Theorem.** The set $W$ is the direct sum of a four-point set and two three-point sets on the respective lines of $e_3,e_4$. Consequently the coefficient list falls under the rectangular obstruction with a common list of four additional multipliers.

The hypotheses hold for the rank-three case of the prime-valuation mask reduction at arity 36 when the primitive dependence involves all four columns. In fact suppose the zero-one mask is divisible by the four factors
$$
 1+X^{e_1},\quad 1+X^{e_2},\quad
 1+X^{e_3}+X^{2e_3},\quad 1+X^{e_4}+X^{2e_4}.
$$
For a factor of length $p$ with step $e$, separate the Laurent product by cosets of $\mathbb Z e$. Within each occupied coset reduce the univariate identity modulo $T^p-1$. The $p$ coefficients on the support side are equal, since the multiplier $1+T+\cdots+T^{p-1}$ gives equal coefficients after reduction. For $p=2$ match the two parameter residues by a bijection. For $p=3$ each occupied coset contains at least three points. Reversing the sign of every exponent does not change the test, since it multiplies each factor by a Laurent unit.

This argument uses no assumption on the sizes of the primitive relation coefficients. In particular it includes the case in which all points lie in a single coset after each deletion.

## The two ways to read a layer

Use rational affine coordinates $(x,y,z)$ in the basis $e_1,e_3,e_4$. Write $e_2=(\alpha,\beta,\gamma)$. Every entry is nonzero because every three steps are independent. Set $v=(\beta/\alpha,\gamma/\alpha)$. Let $L$ be the set of first coordinates and $S_x$ the set of remaining coordinate pairs in layer $x$. Write $\tau_u$ for translation of a set or its counting measure by $u$. The two matching directions preserve, respectively,
$$
 (y,z)\qquad\text{and}\qquad (y,z)-xv .
$$
Thus define the two lists of planar sets
$$
 S_x^{(1)}=S_x,\qquad S_x^{(2)}=\tau_{-xv} S_x.
$$

For color $c$ partition $L$ by the parity of $\lfloor x/a_c\rfloor$ where $a_1=1$ and $a_2=\alpha$. Crossing an edge changes this integer by an odd number, even when $a_c<0$ or $x/a_c$ is nonintegral. Hence for each color the sum of the counting measures of its planar sets on one side of the partition equals the sum on the other side. Each side has 18 points with multiplicity. An edge never stays in one layer.

Each layer has at least nine points. Indeed it has at least three occupied $y$ values and at least three points over each, by the two line bounds. At equality its two coordinate projections both have size three, so the layer is a Cartesian product. It follows that $2\le |L|\le4$.

## Two and three layers

Two layers must agree in both readings. The first gives identical nonempty finite sets and the second would make such a set invariant under a nonzero translation, impossible.

For three layers each color must separate a single layer of 18 points from two of nine each. The large layer is the same for both colors. Denote its height by $h$ and the others by $a,b$. Identify sets with counting measures. The two identities give
$$
 S_h=S_a+S_b
     =\tau_{(h-a)v}S_a+\tau_{(h-b)v}S_b.
$$
Taking vector first moments gives $9(2h-a-b)v=0$. Thus $2h=a+b$. With $w=(h-a)v\ne0$, subtraction gives
$$
 (1-\tau_w)(S_a-\tau_{-w} S_b)=0 .
$$
No nonzero finitely supported signed measure on the rational plane is invariant under a nonzero translation. Hence $S_b=\tau_w S_a$. The first identity makes $S_h$ a disjoint union of the same two translates. Since $S_a$ is a three-by-three box, the full support consists of four disjoint translates of that box.

## A two-box identity

For $i=1,2,3,4$ let $A_i,B_i$ be three-element sets in the respective coordinate lines. Suppose the counting measures satisfy
$$
 A_1\otimes B_1+A_2\otimes B_2=A_3\otimes B_3+A_4\otimes B_4.
$$
Then all the $A_i$ coincide, or all the $B_i$ coincide, or the boxes occur in equal pairs across the identity.

Indeed taking marginals gives $A_1+A_2=A_3+A_4$ and likewise for $B$. Subtracting the product of these common marginals from twice the original sum on each side gives
$$
 (A_1-A_2)\otimes(B_1-B_2)=(A_3-A_4)\otimes(B_3-B_4).
$$
If $A_1=A_2$, the indicator identity $2A_1=A_3+A_4$ forces equality of all four. The same applies to $B$. Otherwise the two nonzero simple tensors agree, so the first factors are proportional and the second factors inversely proportional, as follows by fixing a nonzero coordinate in one factor. All nonzero entries of the differences are $1$ or $-1$. The proportionality is therefore $1$ or $-1$. Recombining with the common sums gives the asserted pairing.

## Four layers

All four layers have size nine and both readings give Cartesian boxes. In each reading there is a two-against-two identity of the preceding kind.

Suppose in one reading the first coordinate sets of all four boxes are equal. In the other reading they are four distinct translates, since the four heights are distinct and the first entry of $v$ is nonzero. The two-box identity in that other reading then forces all its second coordinate sets to be equal. Returning to the original reading, its second coordinate sets are consequently four translates of a single finite nonempty set by distinct amounts, since the second entry of $v$ is also nonzero. Their marginals cannot balance across a partition of the four heights. The smallest element among the four translates occurs in just one translate. This contradiction also excludes a common second coordinate set, and applies with either reading first.

It follows that each reading pairs the four layers into two equal pairs of boxes. The two pairings cannot share an edge. Otherwise $S_x=S_{x'}$ and $\tau_{-xv}S_x=\tau_{-x'v}S_{x'}$ for distinct heights, again giving a nonzero translation period. The union of two edge-disjoint perfect matchings on four vertices is a connected four-cycle. Along each edge the original planar sets are translates. Thus all four are translates of the same three-by-three box.

## Return to the integer coefficients

In either surviving case there are four disjoint translates of one box in the $e_3,e_4$ plane. Normalize the two planar coordinate lists to minimum zero, and take the four actual minimum corners as the four offsets. In ambient integer coordinates each side displacement is integral and lies on the rational line of the corresponding step. Hence it is an integral multiple of the nonnegative primitive direction on that line by Bezout's identity. The two resulting exponent lists $I,J$ have three nonnegative integers each and contain zero. The corresponding integer bases $P,Q$ are multiplicatively independent by unique prime factorization. The four corners supply actual coefficient magnitudes $g_t$, and the list is exactly
$$
 \{g_t P^i Q^j:1\le t\le4,\ i\in I,\ j\in J\}.
$$
The rectangular obstruction applies with arbitrary signs. This excludes the rank-three branch with a four-term relation. A relation on only three columns need not have both nonzero shear components and requires a separate argument.

## A necessary linear dependence in the nine-cell array

Consider the labelled array of four points in each residue cell $(s,t)\bmod3$. Here $s,t$ are the actual integer coordinates of a label and cells are indexed by their residues. Assume the first-coordinate multiset depends only on the row, the second-coordinate multiset only on the column, and the labels partition into constant-$s+t$ pairs in one cell and constant-$s+t$ triangles across all three cells with the given sum residue. Assume odd-multiple perfect matchings for nonparallel integral steps $(a,b),(c,d)$ with $abcd(a+b)(c+d)\ne0$.

Choose any partition into triples with a fixed integer $s$ meeting each $t$ residue once and any partition into triples with a fixed integer $t$ meeting each $s$ residue once. These exist by the multiset hypotheses. Seek a rational height $h$ on each label, constant within each chosen triple of either type. Impose height differences $nH$ on every oriented first matching edge of displacement $n(a,b)$ and $mK$ on every oriented second matching edge of displacement $m(c,d)$.

**Corollary.** For each choice of the triples and matchings, the space of feasible $(H,K)$ lies in a single one of the four lines
$$
 H=0,\qquad K=0,\qquad aK=cH,\qquad bK=dH.
$$

Indeed, outside these lines use coordinates $x=h/H,\ y=s-ax,\ z=t-bx$. The first matching step becomes $(1,0,0)$, the second becomes $(K/H,c-aK/H,d-bK/H)$, and the two triple directions are the planar coordinate axes. Every occupied line of either type has at least three distinct positions. The layer proof above applies to labelled multisets as well. At nine labels the projection bounds force the full three-by-three box with multiplicity one everywhere. In the three-layer case the large layer is a sum of two translates as counting measures, with overlap allowed. All other steps use only the nine-point layers or counting measures.

Project back to $(s,t)$. Each layer projects by a translation. The conclusion on the four boxes gives a factorization of the Laurent mask over the integers
$$
 F(X,Y)=\sum_{\text{labels}} X^sY^t=A(X)B(Y)C(X,Y)
$$
where $A,B$ record three distinct positions each and $C$ records four offset labels. The positions can be taken integral by using the minimum corner of each projected box. The first matching gives divisibility by $1+X^aY^b$ via the factorization of $1+T^n$ for odd $n$, including negative $n$ in the Laurent ring. This binomial is coprime to both univariate factors. Indeed over the complex numbers each univariate Laurent polynomial splits into linear factors up to units, and specializing either variable at any nonzero constant leaves a nonzero binomial in the other variable. Thus the binomial divides $C$. The argument also gives divisibility by $1+X^cY^d$.

The coset argument with $p=2$ now provides two matchings of the four offsets, since equal residue counts are exact even over the complex numbers. They share no edge by nonparallelism and hence form a four-cycle. Closure forces the two steps of each color around this cycle to cancel separately. Consequently $C$ is a monomial times
$$
 (1+X^{na}Y^{nb})(1+X^{mc}Y^{md})
$$
for odd nonzero $n,m$. Let $\omega$ be a primitive cube root in the field of four elements. The pieces of constant sum give $F(\omega Z,Z)=0$ in characteristic two, since a pair cancels and each triangle contributes a multiple of $1+\omega+\omega^2=0$. Yet $A(\omega Z)$ and $B(Z)$ are both nonzero by distinctness. Each binomial in $C$ also remains nonzero since both step sums are nonzero. This is a contradiction. Finally the feasible parameter pairs form a rational vector subspace by linearity. A plane over the rationals cannot be covered by four lines, proving the claim.

The corollary supplies a linear consistency test on a proposed configuration. It leaves the indicated exceptional slopes and the possibility of only constant heights unchanged.

## Further exclusion of the two nonzero exceptional slopes

**Strengthening.** In fact the feasible pairs lie in $H=0$ or $K=0$.

Suppose $HK\ne0$ and just one shear coordinate is zero. In the layer proof two and three layers still give contradictions, as do four layers paired in both readings. In a degenerate reading a common coordinate set on the axis of nonzero shear would give four distinct translates of that same set in the other reading, contradicting marginal balance by the unique minimum. Thus the zero-shear axis has a common three-element set. Interchange coordinates to make that axis the $s$ axis. On projection to the original plane we obtain
$$
 F(X,Y)=A(X)D(X,Y).
$$
Here $D$ has four distinct integral first coordinates, each with three distinct second coordinates. Indeed the first coordinates of its offsets are a constant plus $ax$ at layer $x$, using the minimum of the common first-coordinate set. As above both binary binomials divide $D$, giving perfect matchings, and $D(\omega Z,Z)=0$.

Write $r=s$ and $y=s+t$ on the twelve points of $D$. Evaluating at $Z=1$ shows that the numbers of points in each residue of $r$ have equal parity, hence are even. Each height $r$ contributes three, so among four heights at least one residue is absent. At each $y$ the same parity test then forces an even number of points. In particular there is no singleton on any occupied horizontal line. The two binary directions have distinct nonzero slopes in these coordinates.

Consider the lower and upper polygonal boundaries of the convex hull as graphs over $r$. Each boundary contains an edge of each of the two binary slopes and of slope zero. Indeed an extreme line of each slope contains at least two points by the matchings or even counts. There are only four heights. Thus each boundary consists of exactly three edges, with the three slopes in increasing order below and decreasing order above. The vertical widths at heights two and three are equal and strictly larger than either outer width.

For each binary color let its level be the two-adic valuation of its first step coordinate. In each residue class modulo two to that level the matching balances heights of opposite next bit, since each height contributes three points. If levels differ, the higher color must pair the heights in two blocks of two within residue classes modulo two to its level. A single block would prohibit the lower color. Inside each pair the layers are exact translates along the higher slope by matching. Equal widths force pairs $(1,4),(2,3)$. The two outer widths then agree, so the three successive height gaps are $p,q,p$ by the boundary slopes. Both $2p+q$ and $q$ must have the higher valuation, while $p$ has the lower valuation since the lower matching crosses blocks. This is impossible since the difference of two integers of the same valuation has strictly greater valuation and the difference is $2p$.

For equal levels a split into two blocks would force both colors to translate the same two layers by distinct amounts, impossible. Thus there is one block. Both colors balance the same partition of heights into two pairs by next bit. Summing $y-\lambda r$ on either side for both binary slopes $\lambda$ shows that the two height sums agree. The partition is therefore outer against inner with successive gaps $p,q,p$ and $v_2(q)>v_2(p)$. The middle boundary slope must be zero. Otherwise its extreme edge joins only the two inner heights, violating the binary partition.

Reflect $y$ if necessary to denote the slopes by $-u,0,v$ with $0<u\le v$. Center the heights at $-R,-S,S,R$, where $R=p+q/2$ and $S=q/2$. Translate the common lower inner ordinate to zero and write $L$ for the upper one. Let $M_i$ denote the set of three ordinates at height $i$ in increasing height order, also denoting its mask by $M_i(X)$. The outer spans are $[h,L-k]$ and $[k,L-h]$ with $h=up,k=vp$. The sum of all four masks is zero modulo two.

If $u=v$, add the two projection identities balancing outer and inner layers for $y\pm ur$ modulo two. We obtain
$$
 (X^{uR}+X^{-uR}+X^{uS}+X^{-uS})(M_1+M_4)=0.
$$
Rational exponents here and below can be cleared by one common positive multiplier. Thus $M_1=M_4$ and $M_2=M_3$ as sets. Over the integers this gives
$$
 (X^{uR}+X^{-uR})M_1=(X^{uS}+X^{-uS})M_2.
$$
After clearing denominators the exponent gaps $2uR,2uS$ have different two-adic valuations since $v_2(q)>v_2(p)$. For a gap of valuation $j$ a primitive root of order $2^{j+1}$ annihilates just that binomial. Neither three-term mask vanishes there, since the cyclotomic polynomial $X^{2^j}+1$ takes value two at one. This contradicts the identity.

If $u<v$, the two inner layers share their extremes. Thus parity requires the outer layers to share at least two points. Their exclusive extremes are $h,L-h$, forcing
$$
 M_1=\{h,k,L-k\},\qquad M_4=\{k,L-k,L-h\}.
$$
In particular $k<L-k$. The inner middle ordinates are $h,L-h$ in some order. Form the sum of $(y-\lambda r)^2$ over outer points minus that over inner points. It has roots $-u,v$, leading coefficient $6p(p+q)$, constant $-4k(L-k)$ and linear coefficient $-2(R\mp S)(L-2h)$, with minus inside the parentheses when $M_2$ contains $h$. Comparing coefficients gives
$$
 L=k+3u(p+q)/2,\qquad
 (R\mp S)(L-2h)=3p(p+q)(v-u).
$$
The first matching by slope $-u$ gives
$$
 M_1+X^{u(2p+q)}M_4=X^{up}M_2+X^{u(p+q)}M_3.
$$
Compare the second smallest exponent on either side. If $M_2$ contains $h$ then $k=\min(2h,u(p+q))$. Otherwise $k=u(p+q)$ since the other candidate is $L>k$. With $x=q/p>0$ the coefficient equations now give respectively
$$
 (5+9x)/(4+6x)=\min(2,1+x),\qquad
 (5+3x)/4=1+x.
$$
The only positive possibilities are $1/3$ and $1$, contradicting $v_2(q)>v_2(p)$. This proves the strengthening. The result allows configurations admitting only constant heights or only heights with one vanishing binary increment.

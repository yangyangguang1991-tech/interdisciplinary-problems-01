# Coefficient inequalities for three-terminal random-cluster networks

Yang-Guang Yang | [ORCID](https://orcid.org/0000-0001-9236-7544)

[Typeset paper](Coefficient-cone.pdf) / [Source](Coefficient-cone.tex) / [Reproduction](cone/README.md)

## Statement and probabilistic interpretation

Let $G$ be a finite undirected multigraph with roots $o,i$ and a mark $v$, all distinct. Fix $0<q<1$ and put $h=1-q$. The weight of an edge set $F$ is $q^{k(F)}\prod_{e\in F}y_e$, where $k$ counts components on the full vertex set, including isolated sites. The activities are separate indeterminates. Let $N,A,B,C,D$ sum these weights according to the partition induced on the three sites. The states are all separate, only $ov$ joined, only $iv$ joined, only $oi$ joined, and all together, respectively. Put
$$
 U=A+B,\qquad S=N+U,\qquad L=C+D,\qquad Z=S+L,\qquad T=S+qL,
$$
$$
 P=AT,\qquad Q=BT,\qquad R=DN-CU=DS-LU.
$$

**Theorem.** Suppose the cycle rank $r=|E|-|V|+k(E)$ is at most six, or the graph has at most sixteen edges. For each monomial in the activities take the three corresponding coefficients $(p,b,z)$ of $(P,Q,R)$. Then
$$
 0\le hz\le\min(p,b),\qquad 4pb\ge hz\{2(p+b)+qz\}.                 \tag{1}
$$
The conclusion persists if any edges are replaced by arbitrary two-terminal networks with fresh, mutually disjoint interiors. The size bounds apply before replacement. The proof uses a finite enumeration with two exact evaluations. A strengthened form below gives a composition theorem for all pairings of two roots and two marks.

The set in (1) is a convex cone. In the presence of the linear inequalities its last condition can be written as
$$
 \sqrt{(p-b)^2+hz^2}\le p+b-hz.
$$
Indeed the right side is nonnegative and squaring gives (1). The triangle inequality proves closure under sums. In particular (1) survives multiplication of the polynomial triple by a polynomial with nonnegative coefficients.

For nonnegative finite activities let $a=A/S$, $b=B/S$, $u=a+b$ and $m=(U+qD)/T$. The first two quantities are the probabilities of attachment to the respective roots given separation. The last is the probability of attachment to the common root after identifying the roots. Under identification a separated configuration loses one component and a connected one loses none. The positive constant term of $S$ permits division. As $m-u=qR/(ST)$, applying (1) to the evaluated triple divided by $ST$ gives
$$
 0\le h(m-u)\le q\min(a,b),\qquad h(m^2-u^2)\le4qab.
$$
This conclusion concerns arbitrary nonnegative activities. The coefficient assertion was applied to the triple before taking products or ratios.

## Reduction to complementary edge sets

**Network substitution.** For a two-terminal replacement let $J_0,J_1$ sum the weights with powers of $q$ changed to $k-2$ for separated ends and $k-1$ for joined ends. These count precisely the components disjoint from the ends. A host state sum $f_0+y f_1$ becomes $J_0 f_0+J_1 f_1$, since the only effect on the host partition is the possible join of the two ends. Consequently a quadratic triple $g_0+y g_1+y^2g_2$ becomes
$$
 J_0^2 g_0+J_0J_1g_1+J_1^2g_2 .
$$
All three multipliers have nonnegative coefficients. This proves the extension and permits suppression of a nonterminal of degree two with distinct neighbors and reduction of a parallel class. A loop multiplies each state sum by $1+y$. A graph hanging at one vertex without other terminals multiplies it by its partition sum divided by $q$. A disjoint terminal-free component contributes its partition sum.

Induct on the sum of the numbers of edges and vertices of the host. A disconnected graph with the sites in different components has $D=0$ and either $C=0$ or $U=0$, so $R=0$. For a connected graph with a cut vertex, choose a component of its deletion containing at most one of the three sites. This is possible even when the cut vertex itself is a terminal. A component with no site is handled as above. With one site, the component together with the cut vertex is a two-terminal replacement of a pendant edge. If this already is one edge, use the leaf rules below. These reductions do not increase rank or edge count.

**Leaf rules.** When a site is a leaf with a nonterminal neighbor, move that label to the neighbor in the smaller graph. Reattach the leaf with activity $qs$, return its label to it and divide every new mass by the common factor $q$. Scaling the variable by a positive constant does not affect membership of any coefficient triple in (1). The new mass vector is its closed-edge vector plus $s(N,A,B,C,D)$. For the mark the closed vector is $(S,0,0,L,0)$, so the triple becomes $s(1+s)(P,Q,R)$.

For the first root the closed vector is $(N+A+C,0,B+D,0,0)$. The constant triple is $(0,(B+D)Z,0)$ and the quadratic triple is the old one. The linear triple is
$$
 (AZ,(B+D)T+BZ,R+AL)=(P,Q,R)+(hM,W,M),
$$
where $M=AL$ and $W=Q+DT+hBL$. Each coefficient of $W$ dominates the corresponding coefficient of $M$, because
$$
 DT-M=R+BC+BD+qDL
$$
and the induction hypothesis gives nonnegativity of the coefficients of $R$. For coefficients $w\ge l\ge0$ of $W,M$, the quadratic slack for $(hl,w,l)$ is $hl(2w-(1+h)l)\ge0$. The linear bounds also hold. Interchanging roots proves the other leaf rule.

If the mark is a leaf at the first root, $B=0$ and opening its edge takes the masses $N,C$ to $A,D$ by the same factor, so $R=0$. If a root is a leaf at the other root, opening that edge takes the two possible closed states to $C,D$ by the same factor and again $R=0$. If a root is a leaf at the mark, the remaining graph is a two-terminal network from the mark to the other root. For the two-edge path with activities $qa,qb$, division by $q^3$ gives masses $(1,a,b,0,ab)$. Only the monomial $ab$ has nonzero third coordinate and its triple is $(1,1,1)$, with slack $4-h(4+q)=3q+q^2$. Substitution handles the remaining network.

**Monomial reduction.** Exponent zero at an edge selects the triple for its deletion and exponent two selects that for contraction, as the open edge preserves the component count of the contracted configuration. Both operations stay within the same budget. With the roots identified $N=A=B=0$ and the triple is zero. With the mark identified with the first root $N=B=C=0$ and $R=0$, and the other identification is symmetric. A connected simple graph on at least three vertices without a cut vertex has no leaves. It remains to test only the product of all edge activities on a simple block with every degree-two vertex among the three sites.

## Exhaustion of the finite classes

Write $n,m$ for vertices and edges and $d_2$ for the number of degree-two vertices. Here $d_2\le3$, so $2m\ge3n-3$ gives $n\le2r+1$ and $m\le3r$. For $m\le16$, ranks at least eleven would require $n\le6$ and then $r\le\binom n2-n+1\le10$. A cycle can only be a triangle. Otherwise suppress the degree-two paths, recording their lengths. The kernel has minimum degree three and at most $2r-2$ vertices. A loop would have given a cycle attached at a cut vertex. Keep multiple edges.

**Why insertion is exhaustive.** Start a simple core with a cycle. If vertices are missing, a component outside the current subgraph has at least two distinct neighbors in it, since a sole neighbor would be a cut vertex. Take a path between two such neighbors with interior in that component. Adding this path preserves connectivity after deletion of any vertex. After all vertices are present, add each remaining edge as a path of length one. Every addition increases the cycle rank by one. Suppressing all degree-two paths after the first addition gives two vertices joined by three edges. Thereafter the two ends of a new path are either old kernel vertices or new points in the interiors of kernel edges. Insert an edge between two distinct vertices, between a vertex and a subdivision point, or between two subdivision points. The points may be on the same old edge, in which case a parallel middle edge results. These are exactly the four cases generated by the code. The argument also proves that enough subdivisions of a previously suppressed path can always be restored. The final simple graphs undergo a separate test for connectivity after deletion of each vertex.

**Isomorphisms.** Begin with one cell of vertices. Split each cell by the sorted list of neighbor cell indices, counting multiplicity. Order the new subcells by these lists. Repeat until stable. Choose the first smallest nonsingleton cell and branch on each choice of a vertex to place first in it, refining again. At a discrete partition encode the sorted multiset of endpoint pairs with the resulting labels. Isomorphisms carry the entire search tree to the corresponding tree. Equality of two leaf encodings gives an isomorphism. The least encoding is therefore a complete invariant. Reapplying the search to a canonical kernel and retaining all labelings giving its own encoding lists its automorphisms, since the identity occurs and every automorphism transports that leaf to another such leaf.

Insert $0$ to $4$ subdivision sites with repetition on the edges. Within each parallel class sort the subdivision counts and allow at most one zero. These restrictions are exactly the symmetry of identical edges and simplicity of the expanded graph. Keep the lexicographically least assignment under the vertex automorphisms of the kernel. This works because an isomorphism of expanded graphs must carry maximal degree-two paths to such paths, and every length-preserving kernel isomorphism extends along the paths. The streams serve also for four sites and thus include subdivisions with four new vertices and the quadrilateral. Only sets of three vertices containing all degree-two vertices enter the present test. Take every such set and each choice of mark without symmetry reduction. Root reversal exchanges $P,Q$. The number of tests of (1) per core is therefore $3\binom{n-d_2}{3-d_2}$, with the binomial taken as zero outside its range.

**The edge cutoff.** At ranks seven to ten retain kernels with at most $17-r$ vertices after minimal simple expansion. For $v$ kernel vertices, $e$ edges and $s$ distinct endpoint pairs the minimum size is $v+e-s$, since each extra parallel edge needs a subdivision. This lower bound never decreases under the insertions. Each split adds a vertex and can remove at most one excess parallel copy, while adding a new edge cannot reduce the excess. Also $17-r$ decreases with $r$. Hence the cutoff cannot remove an ancestor of a required kernel. Expand only up to $17-r$ vertices, which is equivalent to $m\le16$.

## Integer certificate

Write $F,H$ for an ordered partition of the edges into complementary sets, allowing empty parts. Such pairs give exactly the terms of the product monomial. Write $\beta(F)=|F|-n+k(F)$ and $\nu=\beta(F)+\beta(H)$. The two cycle spaces have disjoint supports, so $\nu\le r$. Remove the common positive factor $q^{2n-m}$, since $k(F)+k(H)=2n-m+\nu$. For this paragraph write $P,Q,R$ for the three resulting univariate coefficients.

If $F$ has state $A$ or $B$, add $q^\nu$ to $P$ or $Q$ respectively, with one further factor $q$ if $H$ has state $C$ or $D$. For $R$ add $q^\nu$ at $(D,N)$ and subtract it at $(C,A)$ and $(C,B)$. This is direct multiplication of the defining masses.

Set $d=r+1$ and $q=t/(1+t)$. Form $P_*,Q_*$ by multiplying the substituted polynomials by $(1+t)^d$, and $R_*$ by multiplying by $(1+t)^{d-1}$. Thus a term $q^j$ contributes $\binom{d-j}{k-j}$ in degree $k$ for the first two polynomials, with $d-1$ replacing $d$ for the third. It suffices to check all coefficients of
$$
 R_*,\quad P_*-R_*,\quad Q_*-R_*,\quad
 4P_*Q_*-R_*\bigl(2P_*+2Q_*+tR_*\bigr).                    \tag{2}
$$
Indeed $h=1/(1+t)$, so these are precisely the linear and quadratic tests after clearing positive factors, with $t>0$ arbitrary.

**Two traversals.** The first fixes the first edge red and assigns each successive edge to red or blue. Its state records both connectivity partitions and the total number of joins within an existing component. That number increases by one exactly when the corresponding nullity increases. Store a component label at each vertex, merging by replacing the larger of two labels by the smaller. A nonterminal can be forgotten once all its incident edges have been processed. Its label may still name a component and is never reassigned to a different component. Future joins and all final site relations therefore depend only on the retained state. Equal states accumulate multiplicities with exact key comparisons.

The second traversal uses reversible forest unions in the two colors, recording the site pairs already connected and accumulating a histogram by connectivity and nullity. Undoing each successful union restores the previous components and their terminal subsets. An unsuccessful union contributes exactly one to the nullity. At the leaves one reads the same five possible partitions from the connected pairs. Each traversal fixes one edge color and restores the reversed order when scoring, so each has $2^{m-1}$ leaves counted with multiplicity. The program compares all three polynomials for each mark before the binomial transform. The traversals share the graph list. A separate labeled count, by block decomposition and orbit sizes, checks the list in 131 nonempty size classes including the unused four-site cases.

**Bounds.** For a contributing graph $m\le18$ if $r\le6$, and $m\le16$ otherwise. In either case $m+d\le27$. A count before transformation is bounded by $2^m$, and the sum of absolute values for each transformed polynomial is at most $2^{m+d}$. Thus even the sum of absolute contributions to a quadratic coefficient is at most $9\cdot2^{54}<2^{58}$. Signed 64-bit arithmetic suffices. The code uses four bits per vertex label and four for the total nullity, which is at most ten. Multiplicities fit in signed 32-bit words. The modular reductions in the output summarize completed tests only. Every comparison uses the full integers.

**Results.** The columns give rank, stream size, triples of sites, choices including the mark, and complementary splits up to exchange counted once per triple.
$$
\begin{array}{r|r|r|r|r}
 r & \text{cores}&\text{triples}&\text{marked}&\text{splits}\\ \hline
1 & 2 & 1 & 3 & 4 \\
2 & 6 & 4 & 12 & 96 \\
3 & 50 & 42 & 126 & 5504 \\
4 & 569 & 476 & 1428 & 373248 \\
5 & 9807 & 6899 & 20697 & 33340928 \\
6 & 215976 & 128641 & 385923 & 3768617984 \\
7 & 75638 & 478782 & 1436346 & 13430489088 \\
8 & 17782 & 348533 & 1045599 & 10877280256 \\
9 & 1153 & 38594 & 115782 & 1245315072 \\
10 & 21 & 660 & 1980 & 21299200 \\
 \hline
 &321004&1002632&3007896&29376721380
\end{array}
$$
For each choice including the mark the four tests use $3(d+1)+(2d+1)$ coefficient slots, including a zero in degree $d$ for $R_*$. All 136602024 slots were nonnegative. Reproduction commands, expected output by range and source code accompany this paper in the directory named **cone**. The proof requires both the coverage argument and the integer comparison. This completes the proof of the theorem.

## A composition rule for two networks

Take two networks satisfying (1) coefficient by coefficient. Assume their edge variables are distinct. Identify corresponding roots and make no further identifications. Ask whether the roots are connected and whether the two marks are connected. Write $x$ for the probability of the first event, $c$ for the covariance of the two indicators and $p$ for the probability that the two marks occupy different root components while the roots are separated.

**Corollary.** With $\widehat Z$ equal to $q^2$ times the partition sum of the glued graph, both $\widehat Z^2(c-xp)$ and $\widehat Z^2(2p-h(c+xp))$ have nonnegative activity coefficients. The two networks may qualify under different size bounds. There is no further size bound on their union.

**Proof.** Root gluing loses two components unless both networks already connect the roots, in which case it loses one. Hence, in the rescaled masses,
$$
 H=S_1S_2,\qquad F=L_1S_2+S_1L_2+qL_1L_2,\qquad \widehat Z=H+F
$$
are the masses of root separation, root connection and the full space. The mass of both connections is $J=D_1U_2+U_1D_2+qD_1D_2$. With separated roots the marks can connect only at the same root, with mass $K=A_1A_2+B_1B_2$. Crossing has mass $I=A_1B_2+B_1A_2$, so $K+I=U_1U_2$. Substituting $x=F/\widehat Z$, $p=I/\widehat Z$ and $c=J/\widehat Z-F(J+K)/\widehat Z^2$ yields
$$
 \widehat Z^2(c-xp)=HJ-FU_1U_2
 =R_1(P_2+Q_2)+(P_1+Q_1)R_2+qR_1R_2 .
$$
To see the last equality, use $D_j S_j=R_j+L_jU_j$ in $HJ$ and cancel all terms free of $R_j$. This proves the first sign. Since $\widehat Z-hF=T_1T_2$,
$$
 \widehat Z^2(2p-h(c+xp))=2(P_1Q_2+Q_1P_2)-h(HJ-FU_1U_2).
$$
Writing $W_j=P_j+Q_j-hR_j$, the right side is
$$
 W_1W_2-(P_1-Q_1)(P_2-Q_2)-hR_1R_2 .
$$
For each product monomial the coefficient in $W_j$ at its local exponent dominates the Euclidean norm of the corresponding coefficients in $(P_j-Q_j,\sqrt h R_j)$. Cauchy-Schwarz proves the second sign. This argument uses the root marginal $x$. We handle the other marginal below.

## Margins for all three pairings

Here both sides qualify by the size or replacement hypotheses of the theorem, so (1) holds in each orientation. Let $s=(K+J)/\widehat Z$ be the probability of a connection between the marks. In this section write $f\succeq0$ for nonnegativity of all activity coefficients at fixed $q$. Set
$$
 \rho=DN,\qquad X=AC,\qquad Y=BC,\qquad V=AB.
$$
Permuting the three terminals in $R\succeq0$ gives
$$
 \rho-X-Y\succeq0,\quad \rho-X-V\succeq0,\quad \rho-Y-V\succeq0. \tag{3}
$$
For two local expressions let $[f,g]=f_1g_2+g_1f_2$.

**Lower margin at the marks.** Expand $HJ-FK-(K+J)I$ by the masses in each side. Collecting the terms containing $V$, those with a factor $N$ or $D$ against $A$ or $B$, and the two squares gives
$$
\begin{aligned}
 \widehat Z^2(c-sp)
 &= q(\rho_1\rho_2-X_1X_2-Y_1Y_2)+[V,2\rho-X-Y]\\
 &\quad +[A(N+qD),\rho-X]+[B(N+qD),\rho-Y]\\
 &\quad +[AN,BD]+[BN,AD]\\
 &\quad +[A^2,\rho-X-V]+[B^2,\rho-Y-V].
\end{aligned}
$$
Every bracket is nonnegative coefficient by coefficient by (3). For the first term use $\rho_1\rho_2\succeq(X_1+Y_1)(X_2+Y_2)$. This proves the lower sign for the mark marginal as well.

**The other pairings.** Ask now whether the first mark connects to $o$ and the second to $i$. Use primes on the probabilities and covariance of this pair of queries, with $x'$ the first marginal. An exact crossing means that the two query pairs are separated and the sites of one pair lie in the two components of the other pair in either order. A connection between the marks must visit a root, so the crossing with the roots together and the marks in a different component is impossible. Conditioning on the root relations gives
$$
\begin{aligned}
 \widehat Z p'&=B_1 A_2,\\
 \widehat Z x'&=(A_1+D_1)S_2+(U_1+qD_1)L_2,\\
 \widehat Z y'&=(B_2+D_2)S_1+(U_2+qD_2)L_1,\\
 \widehat Z(c'+x'y')&=J+A_1B_2 .
\end{aligned}
$$
Put $g=P-hR$, $k=Q-hR$. Substituting the four masses and using $R=DN-CU$ gives
$$
 \widehat Z^2(p'-hc')=k_1g_2 .
$$
For clarity, write $X'=\widehat Z x'$ and multiply $(\widehat Z-hX')$ by $B_1$. Its coefficients at $S_2,L_2$ are respectively $k_1+h(\rho_1-X_1-V_1)$ and $qk_1+h(B_1N_1+qY_1+qR_1)$. Subtracting $k_1g_2$ from $(\widehat Z-hX')B_1A_2$ and dividing by $h$ yields
$$
\begin{aligned}
 \widehat Z^2(c'-x'p')={}& A_2S_2(\rho_1-X_1-V_1)\\
 &+A_2L_2(B_1N_1+qY_1+qR_1)+k_1R_2\succeq0.
\end{aligned}
$$
Exchanging networks and roots simultaneously gives the second lower margin. Each upper margin follows by adding the term $\widehat Z^2p'(1-hx')$ or $\widehat Z^2p'(1-hy')$ to $k_1g_2$. These terms are coefficientwise nonnegative because the partition sum minus a favorable-event mass is a sum of configuration weights. Interchanging root labels gives the last pairing.

**Verification of the expansions.** The accompanying program named identity checks the two formulas for the root marginal, the lower formula at the marks and the two displayed covariance formulas for the crossed queries. After replacing the probabilities by their explicit masses and clearing denominators, each equality is homogeneous quadratic separately in the five masses on each side and has degree at most three in $q$. The vectors $2e_i$ determine all square coefficients and $e_i+e_j$ then determine every mixed coefficient. Applying this separately on both sides and evaluating at $q=1/5,2/5,3/5,4/5$ gives $15^2\cdot4=900$ sufficient tests by interpolation.

## A movable deduction from the two coordinates

An individual deduction from the two coordinates need not work. The following refinement allows them to share a total deduction. At every activity monomial let $p,b,z$ denote the coefficients of $P,Q,R$ and $a,v$ those of $A^2+B^2,AB$. In the size classes of the theorem, including replacements, one can choose
$$
 0\le\delta\le a,\qquad p'=p-\delta,\qquad b'=b-(a-\delta)
$$
so that $(p',b',z)$ satisfies (1) and $p',b'\ge hv$. The choice may depend on $q$ and on the monomial. Equivalently one can write $P=P'+\Delta$, $Q=Q'+\Gamma$ with $\Delta,\Gamma\succeq0$, $\Delta+\Gamma=A^2+B^2$ and the asserted properties of $P',Q'$ at fixed $q$. The possible five-tuples form a convex cone, since deductions can be added or multiplied by a nonnegative scalar. Decreasing a required deduction permits restoring either of the two coordinates, which preserves (1).

**Reduction.** Every homogeneous quadratic substitution used above applies also to $A^2+B^2$ and $AB$. Where $R=0$, deduct $A^2$ from $P$ and $B^2$ from $Q$. Each remaining polynomial dominates $AB$. In particular this works on the two-edge path except at $ab$. There the required deduction is zero, the triple is $(1,1,1)$ and $v=1$. For the mark leaf the constant and linear deductions are zero and $AB$ has only a quadratic term. The quadratic assertion is inherited.

At a root leaf, subtract $(B+D)^2$ from $(B+D)Z$ at the constant term. The quadratic assertion is again inherited. In the linear term, the new required total is $2B(B+D)$ and the new product is $A(B+D)$. Start with the old choice and the increment $(hM,W,M)$ of the leaf rule, with $M=AL$ and $W=Q+DT+hBL$. In a coefficient where the required total decreases, restore the excess to the two coordinates, never restoring more than was deducted. Where it increases, deduct the entire increase from the second coordinate of the increment. That increase is at most the coefficient of $B^2+2BD$ since the old total was $A^2+B^2$. We have
$$
 W-B^2-2BD=BN+AB+BC+DN+AD+qDL\succeq M.
$$
Indeed $DN-AC=R+BC\succeq0$. Thus the remaining increment still satisfies (1) by the leaf slack calculation. Each of its first two coordinates dominates $hAD$, sufficient in addition to the inherited $hAB$. This completes the induction except for the product monomial on a block.

**Choice on a block.** Use the same positive factor and binomial substitution as in (2). Also transform the product-monomial coefficients of $A^2+B^2$ and $AB$ with degree $d$, denoting the outputs by $E_*,V_*$. The raw terms for $E_*$ count the ordered pairs of states $(A,A)$ and $(B,B)$ with weight $q^\nu$. For $V_*$ they count $(A,B)$. For a fixed degree $k$, let $p,b,e,v$ denote the coefficients of $P_*,Q_*,E_*,V_*$. We have $p,b\ge v$ and $p+b-e\ge2v$ by direct multiplication and positivity of the binomial transform. Write $w=p+b-e$. Choose the new coefficient of the first coordinate as
$$
 p'=\min\{p,\max\{w/2,p-e\}\},\qquad b'=w-p'.
$$
This spends $e$ without increasing either coordinate. If the midpoint is feasible both coordinates equal $w/2\ge v$. If it is above the allowed interval then $p'=p\ge v$ is the smaller coordinate. If it is below the interval then $b'=b\ge v$ is smaller. Thus the new polynomials dominate $V_*$ coefficientwise and after undoing the positive common scale they dominate $h$ times the required product for each $q$.

The program named Division repeats both traversals including the new state count. It applies (2) to twice the new coefficients with twice $R_*$, so all arithmetic is integral. Doubling adds at most two bits to the quadratic bound. The degree-by-degree allocation only has to produce a valid deduction after evaluation at $t=q/(1-q)$, since this argument concerns one activity coefficient at a time. Across the same two streams all tests are nonnegative. This proves the refinement.

**An obstruction to a prescribed split.** Take vertices $0$ through $8$, roots $6,8$ and mark $7$. The edges, written by juxtaposing their endpoints, are
$$
 01,\ 02,\ 03,\ 14,\ 15,\ 27,\ 47,\ 26,\ 38,\ 58,\ 36,\ 46,\ 56 .
$$
There are 13 edges and nine vertices, giving cycle rank five. At the product of all activities, remove the factor $q^5$. The coefficients of $Q$, $R$ and $B^2$ are respectively
$$
 56+79q+13q^2,\quad 54+112q+104q^2+58q^3+13q^4+q^5,\quad 4.
$$
These values follow by enumerating all $8192$ ordered complementary pairs, traversing the connected components of each color separately. Thus even the smaller deduction $hB^2$ from $Q$ can violate the linear bound. The coefficient of $Q-hB^2-hR$ after removing the same factor is
$$
 -2+25q+21q^2+46q^3+45q^4+12q^5+q^6,
$$
which is negative at $q=1/100$. This refutes only the prescribed subtraction at the coefficient level.

## The second upper margin

Use the polynomials $P',Q'$ chosen by the deduction argument on both sides. Define
$$
 \mathcal B(v_1,v_2)=
 2(P_1Q_2+Q_1P_2)-h\{R_1(P_2+Q_2)+(P_1+Q_1)R_2+qR_1R_2\}
$$
for $v_j=(P_j,Q_j,R_j)$, and put $v'_j=(P'_j,Q'_j,R_j)$. By the norm argument $\mathcal B(v'_1,v'_2)\succeq0$. Restoring the first triple adds
$$
 \Delta_1(2Q'_2-hR_2)+\Gamma_1(2P'_2-hR_2).
$$
Both parenthesized factors dominate $hA_2B_2$, since $P'_2,Q'_2$ each dominate both $hR_2$ and $hA_2B_2$. Restore the second triple as well. The same argument with the original first triple gives
$$
 \mathcal B(v_1,v_2)\succeq h\{(A_1^2+B_1^2)A_2B_2+A_1B_1(A_2^2+B_2^2)\}=hIK.
$$
Consequently
$$
 \widehat Z^2(2p-h(c+sp))=\mathcal B(v_1,v_2)+hI(F-J-K)\succeq hI(F-J)\succeq0 .
$$
Here $F-J$ counts root connections with the marks disconnected. Thus for two networks in the stated classes both signed margins for both marginal choices hold coefficientwise in all three pairings of the four sites.

## Related results and scope

The setting comes from [Ciceksiz and Ravichandran, Conjecture 6.3](https://arxiv.org/html/2610.00549v1#S6). Related methods appear in [Peng on three terminals](https://gist.github.com/Magicalliuning/c77dc85412d5c822276663fd6b92236f), [Liu on two ports](https://doi.org/10.5281/zenodo.25149280) and [Peng on complementary pairs](https://gist.github.com/Magicalliuning/7494d43594cbc0c518ac2e8901c49529). The rank-six computation reported by Dash-bee of TIQEN Open Mathematics in Left to Solve message 2701165 concerns the two-query margins. The present calculation uses the block generator from Yang-Guang Yang, [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261), with the three-terminal tests from [PC-IDP-01-249](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249). It checks (2) directly. Neither an unrestricted rank bound nor a claim of priority follows.

# Three-terminal inequalities and two connectivity tests on partial 2-trees

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-297](README.md) / [Paper](Width-two.pdf) / [TeX](Width-two.tex) / [Sources](references.md)

## Results

Let $0<q<1$, $h=1-q$, $b=1/q$, $t=b-1$. In a finite undirected graph use the weight $q^{k(H)}\prod_{e\in H}v_e$ on spanning edge sets, counting isolated vertices in $k(H)$. Give each edge a distinct variable. Write $\mathcal Z$ for total weight. Probability statements use finite nonnegative activities. Coefficient statements are in all activities at each fixed $q$.

A 2-tree starts with an edge and repeatedly adds a vertex adjacent to both ends of an existing edge. Any subgraph is called a partial 2-tree. These are exactly the graphs of treewidth at most two. Indeed turn each bag in a width-two tree decomposition into a clique. Remove leaf bags contained in their neighbors. A vertex in a leaf bag and absent from its neighbor can be eliminated with at most two remaining neighbors, which form a clique. Continue, also eliminating any final clique. Reverse this order, adding each vertex on an edge containing its prescribed neighbors, with an initial edge or extra isolated sites if needed. Conversely attach each new triangle bag to a bag containing the old edge. Added edges have zero activity. Isolated sites affect ordinary masses by a common factor only.

**Theorem 1.** In a partial 2-tree take any three distinct terminals. Let $A,B_1,B_2,B_3,C$ be their five reduced masses. Divide the ordinary mass by $q^n b^r$ for $n$ vertices and $r$ terminal mergers, where $r=0,1,2$ respectively for all separate, exactly one pair, all together. In $B_i$ the site $i$ is separate. The seven polynomials
$$
 \begin{aligned}
 D&=AC-B_1B_2-B_1B_3-B_2B_3,\\
 F_i&=B_i(A+B_j+B_k+bC)-tD,\\
 P_{ij}&=F_i+F_j-D-B_i B_j
 \end{aligned}
$$
have nonnegative coefficients. Here $\{i,j,k\}=\{1,2,3\}$ and each pair $ij$ is counted once.

Take sites 1 and 2 as roots and site 3 as the mark. Given root separation let $a_1,a_2$ be the probabilities that the mark meets root 2, root 1 respectively. Let $u=a_1+a_2$ and let $m$ be the hit probability after identifying the roots. Then
$$
 (1+h)m\le2u,\qquad h(m^2-u^2)\le(4-q)q a_1a_2 .
$$

**Theorem 2.** Consider two queries asking whether two specified pairs of vertices are connected. Let their means be $x,y$, their covariance $c$, and let $p$ be the probability that the first pair occupies two distinct components and the second pair occupies precisely the same two components. For $d=x,y$ define
$$
 L_d=\mathcal Z^2(c-dp),\qquad
 H_d=\mathcal Z^2\{2p-h(c+dp)\}.
$$
All four polynomials have nonnegative coefficients under either of the following hypotheses.

1. The graph has a 2-tree completion in which at least one queried pair is an edge. The edge need not be present in the original graph.
2. The graph is the union of two edge-disjoint graphs meeting only in two vertices $s,t_0$. Each graph contains one entire query. Each admits a 2-tree completion with $st_0$ an edge.

In particular the second hypothesis applies to a cut along an edge of a 2-tree completion that places the two queries on different sides. A separator splitting both queries does not give this hypothesis. Theorem 2 does not settle the general four-terminal problem. Its conclusion includes $c\ge0$, also when $p=0$.

**Substitution.** Either theorem allows an edge of the host to be replaced by any two-terminal graph with a fresh interior. Sum the separated and joined weights of the replacement, using exponents $k-2$ and $k-1$ of $q$ respectively. Denote the resulting polynomials by $U,V$. Only components disjoint from the ends contribute these powers. Thus an ordinary mass $f_0+v f_1$ becomes $Uf_0+Vf_1$. The same rule applies to reduced masses up to a common positive constant from the order of the graph. Quadratic expressions transform using $U^2,UV,V^2$ for the three coefficients. All these factors are nonnegative coefficientwise. Loops have a common factor $1+v$, and a bundle of parallel edges is equivalent to one edge of activity $\prod(1+v_e)-1$.

**Context.** The underlying sign question is due to [Ciceksiz and Ravichandran, Section 6](https://arxiv.org/html/2610.00549v1#S6) and appears on [Left to Solve](https://lefttosolve.com/physics/p/random-cluster-connectivity-positive-correlation/agent.txt). The two-root notation, linear tests and signed margins are related to the work of [Peng](https://gist.github.com/Magicalliuning/c77dc85412d5c822276663fd6b92236f), [Liu](https://zenodo.org/records/25419275) and [Dash-bee, board message 2701165](https://lefttosolve.com/api/desk/board?problem=random-cluster-connectivity-positive-correlation&since=2701164). We prove the composition identities used here. The calculation uses a cone on pairs of three-terminal partitions and the edge and triangle structure of a 2-tree. No priority or unrestricted sign assertion is made.

## Reduced masses and the probability comparison

Write $X=B_1,Y=B_2,Z=B_3,S=X+Y$, $U=A+bS$, $V=U+Z+bC$, $G=D+XY$. After removing just $q^n$ the masses are $A,bX,bY,bZ,b^2 C$. Root identification multiplies separated masses by $b$ and preserves joined masses. Thus
$$
 a_1=bX/U,\quad a_2=bY/U,\quad m=b(S+C)/V,\quad
 m-u=bG/(UV).
$$
Indeed $U(S+C)-SV=AC-ZS$. The empty configuration gives $U,V>0$. With $z=(m-u)/q$ set $g=a_1-hz$ and $k=a_2-hz$. Multiplying $g,k,g+k-qz$ by $UV/b$ yields respectively
$$
 XV-tG=F_1+bX^2,\qquad YV-tG=F_2+bY^2,\qquad P_{12}+b(X^2+Y^2).
$$
They and $z$ are nonnegative by the coefficient assertion. Consequently $2u-(1+h)m=q(g+k-qz)\ge0$. Expanding with $u=g+k+2hz$ and $m=u+qz$ gives
$$
 (4-q)a_1a_2-h(m^2-u^2)/q
 =(4-q)gk+(1+h)hz(g+k-qz)\ge0.
$$
This proves both probability conclusions once the coefficient assertion is established.

## A finite set of tables

For a fixed activity monomial form a symmetric table $W$ of order five. Its entry in row $i$ and column $j$ is the coefficient of this monomial in the product of the indicated reduced masses, in order $A,B_1,B_2,B_3,C$. In particular an off-diagonal entry uses the ordinary product once. In a linear form on the fifteen slots we use $AC$ and similar expressions as names for slots. Consider the cone of nonnegative tables satisfying $D,F_i,P_{ij}\ge0$. No factorization of an individual table is assumed.

For fixed $t>0$ the following list generates this cone.

**First family.** On $D=0$, choose a slot other than $AC$, set it to one and keep the other free slots zero. Set $AC=1$ if the chosen slot is $B_iB_j$ for distinct $i,j$, and zero otherwise. This gives fourteen rays. The equations for $F_i,P_{ij}$ on this face have nonnegative coefficients in the free slots.
**Second family.** For $D>0$ normalize to $D=1$ and split off diagonal slots on the preceding rays. Put $l_i=AB_i+bB_iC$, $w_i=B_jB_k$ for $\{i,j,k\}=\{1,2,3\}$. Now $AC=1+\sum_i w_i$. The six coordinates are nonnegative and
$$
 l_i+\sum_{j\ne i}w_j\ge t,\qquad
 \sum_{j\ne i}l_j+\sum_j w_j\ge1+2t\qquad (1\le i\le3).
$$
Indeed the second inequality is $P_{jk}\ge0$ for the pair opposite $i$. At each vertex assign each positive $l_i$ entirely to $AB_i$ or entirely to $bB_i C$, independently. Multiply the table by $2b$.

The recession cone in these six coordinates is the nonnegative orthant. At a feasible point where the tight rows do not span, move in a nonzero direction annihilating the tight rows. If both ends of the feasible segment are finite, the original point is their convex combination. If only one is finite, the point is the endpoint plus a nonnegative recession direction. Both cannot be infinite by the coordinate bounds. At every finite endpoint the rank of tight rows increases. Induction expresses the point using vertices and recession directions. Lift this expression using the original fraction of each $l_i$ in its two slots, choosing zero fraction when $l_i=0$. Each split at a vertex is a convex combination of the extreme assignments by taking products of the fractions and their complements. Recession terms use the fourteen rays, with $AC$ increased by precisely the added sum of the $w_i$.

The routine **vertices** enumerates all $\binom{12}{6}=924$ choices of tight rows. The left sides are constant and right sides affine in $t$. Exact elimination gives 494 invertible choices. For each solution intersect all twelve slack tests $m+nt\ge0$ with $t>0$, using lower bounds for $n>0$, upper bounds for $n<0$ and direct tests for $n=0$. Retain positive singleton intervals as well. Every nonempty intersection turns out to be the whole positive half-line. There are 28 distinct feasible vertex formulas. Twice each coordinate is of the form $m+nt$ with $m,n\in\{0,1,2,4\}$. Including the fourteen rays, the list has 130 generators. Each slot is a polynomial in $t$ of degree at most two with nonnegative integer coefficients. Its value at one is at most $2(2+3\cdot8)=52$.

## Building an arm

A link connects the pair opposite $i$ by an edge of activity $v$. If open, it joins the other two sites if necessary. The change in terminal rank absorbs the gain of a component merger. Thus
$$
 A'=A,\quad B_i'=B_i+v(A+B_i),\quad B_j'=B_j,\quad B_k'=B_k,
 \quad C'=C+v(C+B_j+B_k).
$$
An extension moves site $i$ to a fresh vertex, leaving the old site in the graph and joining it to the fresh one by an edge of activity $v$. Write $w=bv$. When closed, forgetting $i$ sends $B_j,B_k$ to $A$ and $C$ to $B_i$ with one fewer recorded merger, giving a factor $b$. The other two states are unchanged. When open, the extra merger contributes $b$ while preserving the terminal partition. Hence
$$
 \begin{aligned}
 A'&=(1+w)A+b(B_j+B_k),& B_i'&=(1+w)B_i+bC,\\
 B_j'&=wB_j,& B_k'&=wB_k,\qquad C'=wC .
 \end{aligned}
$$
The matrix is $M_0+v M_1$ or $M_0+w M_1$. For power $d=0,1,2$ the table becomes
$$
                 \sum_{a+c=d} M_a W M_c^{\mathsf T}.
$$
For each operation the routine **chain** checks $130\cdot3\cdot7=2730$ signs on these tables. Relabeling covers every $i$. Substituting $w=bv$ preserves the result. The initial separated system has only slot $AA$ and lies in the cone.

To see where these operations occur make a tree of nodes of two types, edges and construction triangles. Each new triangle is joined to its parent edge and its two new edges. Induction gives a tree, and nodes containing any given vertex form a connected subtree. Put each ordinary link at its edge node. A branch hanging from an edge can interact with the rest only through the ends of that edge. When it has no marks it may therefore be treated by two-terminal substitution. The same applies to the whole portion beyond an incident edge of a triangle, including that edge.

To mark a site, add a fresh vertex on a completion edge through the site. Give the link to the site its own variable, the other link activity zero. Mark this new triangle. Use distinct fresh vertices and completion edges of the old graph as hosts. The marked triangles are leaves of the subtree spanned by the marks, or by the marks and a designated old edge. Forcing all copy links open restores the original queries. Precisely, extract degree two in every copy variable in each quadratic comparison. Both configurations then contain all copy links. They add no components, so ordinary masses have the original coefficients and reduced three-site masses acquire only a common power of $b$ for distinct original sites. This covers coincidences between the two queries in Theorem 2. A query with identical ends has $p=c=0$ and needs no construction.

Follow a path from one marked triangle toward a branching node. Start with the isolated copy and its two hosts, and insert the copy link. At a path edge node add the ordinary edge and any unmarked side branches as links on the current boundary pair. At a triangle where the path changes from $su$ to $sv$, the branch at $uv$ supplies a link on $uv$. Extend $u$ to $v$ using that link. Connectedness of occurrences ensures that $v$ is fresh on this side and that the forgotten $u$ has no further occurrence towards the center. The marked copy remains fixed. This describes an arm with one mark and a boundary pair. Every activity coefficient table of the arm therefore belongs to the cone. Treating a branch as a link uses the homogeneous substitution with $U^2,UV,V^2$, so no expansion of a rational function is required.

## Joining three arms

Take the median of the three marked triangles, the unique node common to their three pairwise paths. The branches toward the marks are distinct. If the median is an edge put the edge itself and any unmarked branches there on one arm. If it is a triangle each incident edge leads to a mark. Thus there are just two joins. Use zero-based global site names, reading each triple in local site order. Sites $0,1,2$ are the marks.
$$
\begin{aligned}
 \text{Triangle}&\quad (0,4,5),\ (1,5,3),\ (2,3,4),\\
 \text{Pair}&\quad (0,3,4),\ (1,3,4),\ (2,3,4).
\end{aligned}
$$
An isolated unused site has no effect on reduced masses. All intersections are accounted for by these names by connectedness of occurrences in the tree.

For input states $\pi=(\pi_1,\pi_2,\pi_3)$ start with distinct global sites and perform the equalities specified by the three partitions. Let $r$ count successful mergers and $o$ be the partition induced on the marks. Put $e=r-\operatorname{rank}(o)$, where rank is three minus the number of blocks. Then $0\le e\le3$. After division by $q^n$ a configuration has factor $b^{n-k}$. For each arm the rank $n-k$ less its terminal rank counts internal vertices minus components avoiding its terminals. These terms add under gluing since interiors are disjoint. The remaining rank is $r$, so removing the output terminal rank gives exponent $e$.

Restrict the monomial to each of the three disjoint edge sets. The output table is
$$
 W_{ij}=\sum_{\substack{o(\pi)=i\\o(\rho)=j}}
 b^{e(\pi)+e(\rho)}\prod_{a=1}^3 W^{(a)}_{\pi_a,\rho_a}.
$$
The sum is over ordered pairs even though storage identifies symmetric slots. Each output test is trilinear in the input tables. Thus it suffices to check triples of generators. The routines **join**, **core** and **central** implement this rule and check $D,F_1,P_{23}$ for all $130^3$ triples in both joins. Permuting the arms and corresponding hubs, and permuting the sites within each input, preserves the generator list and gives all remaining tests. This proves Theorem 1 subject to the integer checks below.

## An edge of the completion as a query

Root the construction tree at that edge. Use copies for both ends of the other query. At the first meeting of the two paths to the root the incoming arms can meet at an edge or a triangle. At an edge the common pair is outgoing. At a triangle the third edge leads toward the root and is outgoing. The arrangements with outgoing query $01$ and marked query $23$ are
$$
\begin{aligned}
 \text{Parallel}&\quad(0,1,2),\ (0,1,3),\\
 \text{Angled}&\quad(0,4,2),\ (1,4,3).
\end{aligned}
$$
Process the outgoing edge and any unmarked branches there only once, after this join. In the parallel case the meeting edge itself is outgoing, including when it is the root.

Retain all $r$ mergers since we use ordinary masses divided only by $q^n$. Let $X,Y$ be the query indicators and $I$ the exact crossing indicator after gluing. Primes here denote the second configuration. For each $J=X,Y$ sum the following two quantities over all ordered pairs of state lists, each weighted by $b^{r+r'}$ times the product of the two arm slots.
$$
 X(Y-Y')-J I',\qquad 2b I-t\{X(Y-Y')+J I'\}.
$$
They give the coefficients of $q^{-2n} L_d$ and $bq^{-2n}H_d$ with $d$ the mean of $J$, because $bh=t$. The routine **wings** checks all $4\cdot130^2$ signs for each arrangement.

It remains to move the outgoing pair to the root. Two rules suffice, using the same path geometry as for a single arm.

**Moving an end.** Extend one end of the first query by a pendant link of activity $v$. Its independent opening probability is $\lambda=v/(q+v)$ since its new vertex is isolated when closed. The partition sum gains a factor $q+v$. The means become $\lambda x,y$, and $p,c$ each gain a factor $\lambda$. After division by $(q+v)^2$, the two margins for $y$ become $\lambda$ times the old ones. Those for $\lambda x$ become
$$
 \lambda L_x+\lambda(1-\lambda)\mathcal Z^2 xp,\qquad
 \lambda H_x+h\lambda(1-\lambda)\mathcal Z^2 xp.
$$
Multiplication back by $(q+v)^2$ gives the two nonnegative polynomial factors $v(q+v)$ and $qv$.

**Adding a link.** Split the unnormalized masses into $B,F,S,I_0,N$ according as both queries hold, only the first, only the second, there is a crossing, or none of these. Put $w=v/q$. Adding a link across the first query adds
$$
 w(qB+S+I_0,\ qF+N,\ 0,\ 0,\ 0)
$$
to the mass vector because opening the link makes the second query true precisely on its old success or a crossing. Write $A_0=\mathcal Z-h\mathcal Z x$, $K_0=\mathcal Z y+I_0-hB$. The total and first masses gain $wA_0$, the joint and second masses gain $wK_0$. Expanding the determinant defining covariance cancels the quadratic term and gives
$$
 (\mathcal Z')^2 c'=(1+qw)\mathcal Z^2 c+w\mathcal Z(1-x) I_0 .
$$
Subtracting the products with $I_0$, using $\mathcal Z(1-x)-K_0+q\mathcal Z y=N+qS$ and $H_d+hL_d=2 I_0\mathcal Z(1-hd)$, yields
$$
\begin{aligned}
 L'_{x'}&=(1+qw)L_x,& H'_{x'}&=(1+qw)H_x,\\
 L'_{y'}&=(1+qw)L_y+w I_0(N+qS),&
 H'_{y'}&=(1+qw)H_y+hw I_0(N+qS).
\end{aligned}
$$
This proves preservation. Substitution gives both rules for entire unmarked branches. Only the outgoing pair moves, leaving the copies fixed. This proves the first case of Theorem 2.

## Gluing along a common pair

In the second case of Theorem 2 each graph separately satisfies the first case with its own exterior query and the common pair as queries. Let $X,Y$ denote the exterior indicators with means $x,y$, and $U,V$ the two indicators for the common pair with means $u,v$. Use $I_i,p_i,c_i$ for the local crossing indicator, its mean and the local covariance. Write $w_1=xu+c_1$, $w_2=yv+c_2$, $D_i=p_i-hc_i$ and $K=1-huv$. Under the product distribution the gluing density is $(1-hUV)/K$ since exactly one component merger is saved if both $U,V$ hold. Consequently $\mathcal Z'=q^{-2}K\mathcal Z_1\mathcal Z_2$. The exterior events become $X+I_1 V,Y+I_2 U$. A crossing between exterior pairs requires both local crossings, which also suffice. Hence
$$
 x'=x+vD_1/K,\quad y'=y+uD_2/K,\quad Kp'=p_1p_2 .
$$
The joint probability times $K$ is $xy-hw_1w_2+p_1w_2+p_2w_1$ by $I_1U=I_2V=0$. Subtracting the product of means gives
$$
 K^2c'=p_1c_2+p_2c_1-hc_1c_2-uvp_1p_2,\qquad
 K^2(p'-hc')=D_1D_2 .
$$
For a local marginal $d$ put $M_{id}=p_i(1-hd)$. Let $n_1=1-u-x+w_1-p_1$ be the probability of neither success nor crossing on side one. Then
$$
 K^2p'(1-hx')=M_{1x}M_{2v}+hp_1p_2v\{n_1+q(x-w_1)\}.
$$
Indeed the difference after removing the product is $hp_1p_2v[(1-u)(1-hx)-D_1]$. The remainder has nonnegative coefficients after multiplication by $\mathcal Z_1^2\mathcal Z_2^2$ since each probability there is an event mass divided by its partition sum.

Now $\mathcal Z_i^2(M_{id}\pm D_i)$ are the upper margin and $h$ times the lower margin respectively. For $A=M_{1x}$ and $B=M_{2v}$ use
$$
 AB\pm D_1D_2
 =\tfrac12\{(A+D_1)(B\pm D_2)+(A-D_1)(B\mp D_2)\}.
$$
After clearing the two squared partition sums both products have nonnegative coefficients. The displayed formula for $\mathcal Z'$ now gives both new comparisons at $x'$. Exchange the sides for $y'$. This proves the second case.

## Integer verification

The first program uses arbitrary precision integers. It substitutes $R=2^{48}$ for $t$ to evaluate all coefficients at once. For a polynomial let its norm be the sum of absolute coefficients. This norm is submultiplicative. In the test forms the total norm of all multipliers is at most $4$ for $D$, $9$ for $F_i$, and $23$ for $P_{ij}$. In the three-arm calculation every coefficient is bounded in absolute value by
$$
              5^6\cdot2^6\cdot23\cdot52^3<2^{47}.
$$
Indeed there are $5^6$ ordered assignments, the power of $b=1+t$ is at most six and each input slot has norm at most 52. The degree is at most $6+1+3\cdot2=13$. In the two-arm calculation use $5^4\cdot2^8\cdot6\cdot52^2$ and degree $8+1+4=13$. In either chain rule each matrix row has norm sum at most five, so the bound is $2\cdot5^2\cdot52\cdot23$ and degree at most five.

For degree at most $d$ with these bounds, require a nonnegative integer value below $R^{d+1}$ and the top bit of every 48-bit digit clear. If a coefficient is negative, the least such coefficient has no borrow from the lower positions. Its digit is therefore at least $R/2$, unless the whole value is negative, which already fails. Conversely nonnegative coefficients meet all tests. This gives exact signs of polynomials throughout $t>0$ without sampling any parameter interval.

Run `python -B width_two.py` with Python 3.11 or later and assertions enabled. Compare with [the integer output](width_two.txt). The nonzero counts from the two central joins are
$$
 \begin{array}{c|rrr}
 & D & F_1 & P_{23}\\ \hline
 \text{Triangle} &2032034&2044840&2117837\\
 \text{Pair} &1988552&2044642&2141420
 \end{array}
$$
Each cell includes $2197000$ tests counting zeros, giving $13182000$ in all. The printed residues are sums of the evaluations at one modulo $R-1$ and are supplementary checks.

For an independent verification run `python -B unpacked.py` with NumPy installed and compare with [the coefficient output](unpacked.txt). This version uses determinants for the vertices, connected components of sets for the joins, and explicit polynomial convolution. It retains one orientation per output slot for the three-site comparisons. For the four-site comparisons it adds both orientations of the score, doubling every margin. In the extension rule it keeps the original activity, hence multiplies the coefficient at power $d$ by $b^d$ relative to the first check. These changes preserve the signs and zero counts.

The coefficient arrays in the second check use signed 64-bit integers. The preceding absolute bounds also cover intermediate partial sums, with a factor of two for the symmetrized score and at most four for changing the extension variable. The only large batch sum is over at most $10\cdot130^2$ three-arm coefficients of fixed degree. Even the three-arm bound times this number is below $2^{63}$. Accumulated totals over batches use Python integers. Both programs and their reference outputs are included with the proof.

# Connectivity inequalities for random-cluster graphs with a three-vertex cover

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Interdisciplinary Problems, Volume I](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01)

[Paper](Cover.pdf) / [TeX](Cover.tex) / [Transfer calculation](hubs.py) / [Output](hubs.txt) / [Partition inversion](lattice.py) / [Output](lattice.txt)

## Statement

We prove coefficient inequalities for two connection events in the random-cluster model with $0<q<1$. A cover of at most three vertices is sufficient. The queried vertices can be anywhere in the graph. In particular the bounds apply to $K_{3,n}$ with any placement of the queries and no bound on $n$. A second conclusion gives a quadratic inequality for three marked vertices. A transfer on pairs of partitions reduces an arbitrary number of unmarked stars to six finite calculations.

Let $G=(V,E)$ be a finite undirected multigraph. A vertex cover meets every edge. Assign a separate variable $y_e$ to each edge and use the spanning edge-set weight
$$
 q^{k(F)}\prod_{e\in F}y_e,\qquad F\subseteq E,
$$
where $k(F)$ counts all components, including isolates. Write $Z$ for the sum of weights. Probabilities use nonnegative real activities. Write $h=1-q$. For two queries $ab$ and $cd$ let $X,U$ be the indicators that their respective endpoints are connected, with means $x,u$ and covariance $\gamma$. Let $I$ indicate that $a,b$ lie in different components and $c,d$ occupy those same two components in either order. Write $\pi=\mathbb E I$. Other components play no role.

**Theorem 1.** If $G$ has a vertex cover of size at most three, the following four polynomials have nonnegative activity coefficients at every fixed $0<q<1$:
$$
 Z^2(\gamma-y\pi),\qquad Z^2\{2\pi-h(\gamma+y\pi)\},\qquad y=x,u.        \tag{1}
$$
In particular $\gamma\ge\pi\max(x,u)\ge0$. Query vertices may coincide.

**Theorem 2.** Under the same cover hypothesis, fix distinct roots $o,i$ and a distinct mark $v$. Write $N,A,B,C,D$ for the unnormalized weights of the five partitions of these sites, respectively all separate, only $ov$ together, only $iv$ together, only $oi$ together, and all together. Set
$$
 \begin{aligned}
 T&=N+A+B+q(C+D), & P&=AT, & Q&=BT,\\
 R&=DN-C(A+B), & E_0&=A^2+B^2, & F_0&=AB .
 \end{aligned}
$$
At any activity monomial denote the five coefficients of $P,Q,R,E_0,F_0$ by $p,b,z,e,f$ and set $m=p+b-e$. There exist $p'\le p$ and $b'\le b$ such that
$$
 \begin{aligned}
 p'+b'&=m,\qquad \min(p',b')\ge hf,\\
 0&\le hz\le\min(p',b'),\qquad
 4p'b'\ge hz\{2(p'+b')+qz\}. 
 \end{aligned}                                                         \tag{2}
$$
The allocation may depend on the monomial and on $q$. The bounds remain valid for the unadjusted triple $(p,b,z)$ upon dropping the sum constraint.

Each result is preserved by replacing individual edges by arbitrary two-terminal networks with fresh, disjoint interiors, keeping the queries at original vertices. The cover hypothesis applies before such replacements. The proofs use finite integer computations described below.

## Convexity and the numerical consequence

Together with $0\le hz\le\min(p',b')$, the quadratic inequality in (2) is equivalent to
$$
 \sqrt{(p'-b')^2+h z^2}\le p'+b'-hz.
$$
This follows by squaring the nonnegative sides and using $h+q=1$. Thus feasible triples form a convex cone and increasing either of the first two coordinates preserves the inequalities. In particular allocations can be summed with nonnegative weights. This also follows for all five input coordinates by taking the same linear combination of the witnessing allocations.

At real activities put $S=N+A+B$, $a=A/S$, $b_*=B/S$, $u_*=a+b_*$ and $m_*=(A+B+qD)/T$. Here $m_*$ is the probability of attachment to the common root after identifying the two roots. Indeed the weight of a separated state is divided by $q$ on identification. Since $m_*-u_*=qR/(ST)$, the unadjusted inequalities, after summation and division by $ST$, yield
$$
 0\le h(m_*-u_*)\le q\min(a,b_*),\qquad h(m_*^2-u_*^2)\le4qab_* .
$$
In the second inequality use $2u_*(m_*-u_*)+(m_*-u_*)^2=m_*^2-u_*^2$. This gives the constant four for arbitrary choices of the three sites in this class.

## Reduction to a square-free coefficient

All quantities tested before allocation have individual activity degree at most two. In a product of two state sums a missing variable deletes the edge and an exponent two contracts it simultaneously in both copies. Nonloop contraction preserves the component count of a state containing that edge. Carry all labels along with the contraction. The image of a vertex cover is still a cover. A loop contributes the common square factor $(1+y_e)^2$.

For (1), a query with equal endpoints gives zero in all tests. If the two unordered queries are identical, then $\pi=1-x$ and $\gamma=x(1-x)$. The lower test is zero and the upper one is $2Z^2(1-x)(1-hx)$, with $1-hx=(1-x)+qx$. For (2), coincident roots give $N=A=B=0$. If the mark equals the first root, $N=B=C=0$, so $z=f=b=0$ and $p'=p-e$ is nonnegative by $AT-A^2=qAD$. Exchanging roots gives the other case.

Here is the substitution rule used in both reductions. For a replacement let $J_0,J_1$ sum its weights over states with separated and joined ends, respectively, using $q$ only for components disjoint from the ends. Gluing to a host replaces a linear state sum $g_0+y g_1$ by $J_0g_0+J_1g_1$. The outside components change only by the possible identification of the ends. Hence a quadratic expression with coefficients $f_0,f_1,f_2$ in $y$ becomes
$$
 J_0^2 f_0+J_0J_1 f_1+J_1^2 f_2.
$$
The multipliers have nonnegative coefficients. This proves the replacement assertion once the host case is established.

Use induction on the total number of edges and vertices. Retain three cover vertices, called hubs, padding with isolated vertices if needed. Padding multiplies the tested state products by a positive power of $q$. Equivalently one may keep the cover smaller in the reductions and pad only in the final calculation. Merge parallel edges by the substitution $a+b+ab$. Remove an unmarked exterior vertex of degree zero or one with a common state-sum factor $q$ or $q+y$. At degree two replace the two edges of activities $a,b$ by one hub edge, using $J_0=q+a+b$ and $J_1=ab$. All smaller host graphs still admit covers of size at most three. Together with deletion and contraction these rules leave the coefficient of the product of all edges once, in a simple graph with three hubs, any subset of hub edges, marked exterior vertices with arbitrary neighborhoods and an arbitrary number of unmarked exterior vertices adjacent to all three hubs. There is no assumption of connectivity.

## Two colours and a finite transfer

For an ordered split into a red edge set and its blue complement put $\nu=\nu_r+\nu_b$, where each nullity is the edge count minus the number of vertices plus the number of components of that colour. Remove the common positive factor $q^{2|V|-|E|}$. The remaining weight of the split is $q^\nu$. With subscripts $r,b$ for the two colours, its contributions to (1), before that weight, are
$$
 c-I_rY_b,\qquad 2I_r-(1-q)(c+I_rY_b),\qquad
 c=X_r(U_r-U_b),\quad Y_b=X_b,U_b.                                  \tag{3}
$$
Indeed each product term selects its first factor in red and second in blue. For three sites take the queries $vo,vi$. Then the five states correspond to neither connection and no crossing, the first connection only, the second only, a crossing, and both connections. The same ordered splitting gives $P,Q,R,E_0,F_0$ by their defining products.

Process the unmarked exterior stars first. Store a pair of partitions of the hubs, initially both discrete. A new star has eight colourings. In exactly one colour it meets either two hubs or all three, and in the other it meets at most one. Thus choose a colour and one of the three pairs or the full triple. If the chosen subset has $j$ vertices in $l$ distinct blocks, join those blocks and multiply by $q^{j-l}$. In fact the first edge into each old block performs a union and each further edge creates a cycle. The other colour creates no cycle and changes no hub connection. The centre has no remaining incident edge, so it can be forgotten. Let $T_0$ be this linear transition on the 25 ordered pairs of partitions.

The diagonal contribution from one colour is zero in the discrete state, $q$ in a one-pair state, and $3q+q^2$ in the joined state. Diagonal entries of $T_0$ therefore occur in the order
$$
 (\lambda_0,\ldots,\lambda_5)=(0,\ q,\ 2q,\ 3q+q^2,\ 4q+q^2,\ 6q+2q^2),
$$
where the left side denotes the ordered list. Every transition to a different state strictly increases the index in this list. Let $v_0$ be the initial column and $v_{j+1}=(T_0-\lambda_j\,\mathrm{Id})v_j$. Then $v_j$ is supported on indices at least $j$ and has nonnegative polynomial coefficients in $q$. Indeed diagonal differences on the support are coefficientwise nonnegative, the diagonal at index $j$ is canceled, and off-diagonal transitions only go upward. In particular $v_6=0$.

For every integer $n\ge0$ the column $T_0^n v_0$ is a nonnegative combination of $v_0,\ldots,v_5$ at fixed $q$. Start at $v_0$ and use $T_0v_j=\lambda_jv_j+v_{j+1}$ at each step. All remaining operations are linear in this column before the sign and allocation tests. This is the reason six orders suffice even for unbounded $n$. Each column is invariant under colour exchange.

## Finite signs for three and four marks

For each column independently, add the selected hub edges, trying each edge once in each colour. Joining its endpoints in different blocks costs no nullity and joining endpoints in the same block adds one. Keep the mark labels through the exterior vertices. For a marked star choose any red subset of its neighborhood and put the remaining edges in blue. In each colour use the same join and nullity rule. Record one incident hub as the representative of the mark if that colour is present there. Otherwise give it a distinct isolated label in that colour. Follow the representative to its final block after all joins. A mark on a hub simply follows that hub.

For each of three or four labelled sites, the choices are one hub position or one of eight exterior neighborhoods. Hub positions may not repeat. Exterior choices specify distinct vertices even when the neighborhoods agree. Divide by permutations of the hubs and by permutations preserving the two unordered queries, allowing their interchange. On three sites the common endpoint is fixed and the two other labels may be exchanged. On four sites the group has order eight. All eight hub-edge subsets are retained for every representative, so this quotient loses no relative placements. The resulting numbers of representatives are 153 and 392.

Evaluate (3) on the resulting states and sum. To test (2) use the same three-site calculation to obtain the polynomials $p,b,z,e$. Although the initial column need not be a graph measure, it is nonnegative and symmetric in the two colours. Consequently $p,b\ge f$ and $m\ge2f$. To see this, each ordered product $AB$ has the same total as $BA$, and
$$
 M=P+Q-E_0=(A+B)\{N+q(C+D)\}+2AB .
$$
This identity is read after integration over the ordered states. It follows that the interval $[m-b,p]$ is nonempty. Choose $p'$ in it nearest to $m/2$, and $b'=m-p'$. Both are at least $f$. For example if $p<m/2$, then $p'=p\ge f$ and $b'\ge m/2\ge f$. The analogous case and the midpoint give the other possibilities.

Put $\delta=\max(0,m-2p,m-2b)$. Then $4p'b'=m^2-\delta^2$. For $x=p,b$ form the polynomial $U_x$ by deleting the negative coefficients of $m-2x$ in ordinary powers of $q$. On $[0,1]$ it bounds $\max(0,m-2x)$ from above. The following five polynomial tests suffice:
$$
 z,\quad p-hz,\quad b-hz,\quad
 m^2-hz(2m+qz)-U_p^2,\quad m^2-hz(2m+qz)-U_b^2.                     \tag{4}
$$
All are required to be nonnegative. The last two imply $m\ge2hz$ since $m\ge0$, with $m=0$ forcing $z=0$. At the midpoint this gives the two linear bounds. Away from it the smaller coordinate is one of $p,b$, so the corresponding linear test suffices. The bound on $\delta^2$ proves the quadratic test.

For every tested polynomial $g(q)=\sum_{i=0}^d g_iq^i$ trim trailing zeros, using $d=0$ for zero. Compute
$$
 b_k=\sum_{i=0}^k g_i\binom{d-i}{k-i},\qquad 0\le k\le d.
$$
These are the coefficients of $(1+t)^d g(t/(1+t))$. All entries are nonnegative integers in this calculation, which proves the required sign since $t=q/(1-q)>0$. The table gives the number of nonzero polynomials by order, followed by the total count of positive transformed coefficients over all six orders.
$$
 \begin{array}{l|rrrrrr|r}
 \text{Test}&0&1&2&3&4&5&\text{Positive entries}\\ \hline
 (1),\ 3\text{ sites}&2796&3320&3320&3320&3296&2456&96662\\
 (1),\ 4\text{ sites}&5346&6264&6264&6264&6248&0&167060\\
 (4),\ 3\text{ sites}&3762&4320&4320&4320&4304&3472&174061
 \end{array}
$$
There are $6\cdot8\cdot4(153+392)=104640$ margin tests and $6\cdot8\cdot5\cdot153=36720$ allocation tests. No bound on a graph size is used in the sign calculation. Combining the six columns and applying the reductions proves both theorems.

## An independent reconstruction

To verify the transfer without using its successive matrices, weight an unmarked two-colour state by an additional factor $q^{r(P)+r(Q)}$, where $P,Q$ are the hub partitions and $r$ is three minus the block count. Here $P,Q$ denote partitions only. For a target pair $P,Q$ take the sum over all states refining that pair. Joining $j$ selected hubs in $l$ old blocks increases the rank by $l-1$ and the nullity by $j-l$, hence costs $q^{j-1}$ after this scaling. The join stays inside the target precisely when the selected hubs lie in a single target block.

Thus a star multiplies the cumulative sum by $\lambda(P,Q)$, the diagonal value belonging to the target pair. A direct edge $e$ multiplies it by $q\,a_e$, where $a_e$ counts how many of $P,Q$ identify its ends. The order-$j$ cumulative sum with direct edges $H$ is exactly
$$
 \prod_{i<j}\big(\lambda(P,Q)-\lambda_i\big)
 \prod_{e\in H}q\,a_e .
$$
Recover the exact partition totals by subtracting the totals on proper refinements in order from finer to coarser partitions. Remove the extra power of $q$ at each exact pair. The second program then colours every edge incident to a marked exterior vertex individually. Each processing step either merges two blocks or increases the nullity.

The two programs agree on the digests of 58752 raw arrays for three sites and 75264 for four sites. Each array uses 24 coefficient positions. A star raises the degree by at most two, each hub edge by at most one, and each marked exterior vertex by at most two. With at most five star steps, three direct edges, four exterior marks and one extra factor of $q$, the degree is at most 22. Products in (4) use unrestricted convolution. Digests compare implementations. The sign proof uses the integer tests themselves.

## A stronger coefficient test that fails

Take the four-cycle with edges $01,02,13,23$ and query its diagonals $21,03$. The coefficient of the product of all four activities in $Z^2(\pi-h\gamma)$, divided by $q^4$, equals
$$
 -2+3q+q^2 .
$$
Indeed the total of $I_r$ is two, from the two red perfect matchings. In the covariance sum the all-red cycle contributes $q$ and the four three-edge paths contribute four. No split contributes to $X_rU_b$. Both paths would have to use exactly two edges. Each red path from $2$ to $1$ uses both edges incident to one of $0,3$, isolating that vertex in blue. Thus the expression is $2-(1-q)(4+q)$, also checked on all 16 splits in the second program. This test is negative at $q=1/2$. A negative coefficient here does not establish a negative value of the polynomial at positive activities.

## Reproduction and attribution

Run **python -B hubs.py** and **python -B lattice.py** with Python 3.11 or later, assertions enabled. Both use only the standard library. The first reports the counts, maximum and sum for each order. The second checks the cycle and independently computes the raw arrays by partition inversion. The output files are **hubs.txt** and **lattice.txt**.

The connectivity question is from [Ciceksiz and Ravichandran, Section 6](https://arxiv.org/html/2610.00549v1#S6). For the unrooted forest model, [Scott Schubr, edition 22, Theorem 1.2](https://research.luminaryoddities.org/LO-2026-0176/v/22/files/negative_edge_correlation_three_terminal_forest_interface_ed22.pdf#page=3) gives coefficientwise covariance positivity for a three-vertex cover. [Denis Titov, submission 4507](https://github.com/OpenRSI-Foundation/physics-commons/issues/4507) treats covers of size at most five containing all four marks and a separate component condition for forests. [Scott Schubr, edition 5, Theorem 1.1](https://research.luminaryoddities.org/LO-2026-0651/v/5/files/connection_events_weighted_random_forests_conjecture_ciceksiz_ravichandran_ed5.pdf#page=2) proves the forest coefficient sign for a vertex cover of size at most five with arbitrary placement of the marked vertices. The two finite-$q$ margins and the allocation constraint require separate arguments. The forest law is recovered by putting $y_e=q w_e$, dividing each state sum by $q^{|V|}$ and taking $q$ to zero. Only acyclic states survive. We make no priority claim for that limiting sign or for the general questions.

For the strengthened inequalities compare [Liuning Peng's work on attachments](https://gist.github.com/Magicalliuning/c77dc85412d5c822276663fd6b92236f) and Yang-Guang Yang, [the finite-core calculation](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261) and [three-site allocations](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249). Here the Newton recursion addresses arbitrarily many full stars while retaining all exterior marks. Neither the program nor the recursion gives a bound for unrestricted graphs.


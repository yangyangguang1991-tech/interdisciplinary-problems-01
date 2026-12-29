# Random-cluster connection inequalities for four covering vertices with at most one exterior query site

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Interdisciplinary Problems, Volume I](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01)

[Paper](Marked.pdf) / [TeX](Marked.tex) / [Transfer](marked.py) / [Output](marked.txt) / [Independent checks](spectra.py) / [Output](spectra.txt)

[Additional linear test](linear.py) / [Output](linear.txt) / [One exterior site](exterior.py) / [Output](exterior.txt) / [Score verification](scorecheck.py) / [Output](scorecheck.txt)

## Statement

We consider two connection events at cluster weight $0<q<1$. Suppose that some set of at most four vertices meets every edge and contains every query endpoint. We first give four coefficient inequalities and a three-site allocation for this class. Theorem 3 then allows one distinct site outside the cover and improves the three-site constant from $4$ to $4-q$. The number of unmarked vertices and the cycle rank are unrestricted. For example, the result covers all queries on the four-vertex side of $K_{4,n}$, including a mixture of stars with three or four neighbours on that side.

Let $G=(V,E)$ be a finite undirected multigraph. A vertex cover meets every edge. Assign a separate variable $y_e$ to each edge and use the spanning edge-set weight
$$
 q^{k(F)}\prod_{e\in F}y_e,\qquad F\subseteq E,
$$
where $k(F)$ counts all components, including isolates. Write $Z$ for the sum of weights. Probabilities use nonnegative real activities. Write $h=1-q$. For two queries $ab$ and $cd$ let $X,U$ be the indicators that their respective endpoints are connected, with means $x,u$ and covariance $\gamma$. Let $I$ indicate that $a,b$ lie in different components and $c,d$ occupy those same two components in either order. Write $\pi=\mathbb E I$. Other components play no role.

**Theorem 1.** If $G$ has a vertex cover of size at most four containing all query endpoints, the following four polynomials have nonnegative activity coefficients at every fixed $0<q<1$:
$$
 Z^2(\gamma-y\pi),\qquad Z^2\{2\pi-h(\gamma+y\pi)\},\qquad y=x,u.        \tag{1}
$$
In particular $\gamma\ge\pi\max(x,u)\ge0$. Query vertices may coincide.

**Theorem 2.** Suppose a vertex cover of size at most four contains the two distinct roots $o,i$ and a third site $v$. Write $N,A,B,C,D$ for the unnormalized weights of the five partitions of these sites, respectively all separate, only $ov$ together, only $iv$ together, only $oi$ together, and all together. Set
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
In the second inequality use $2u_*(m_*-u_*)+(m_*-u_*)^2=m_*^2-u_*^2$. This gives the constant four for three sites in the specified cover.

## Reduction to a square-free coefficient

All quantities tested before allocation have individual activity degree at most two. In a product of two state sums a missing variable deletes the edge and an exponent two contracts it simultaneously in both copies. Nonloop contraction preserves the component count of a state containing that edge. Carry all labels along with the contraction. The image of a vertex cover is still a cover. A loop contributes the common square factor $(1+y_e)^2$.

For (1), a query with equal endpoints gives zero in all tests. If the two unordered queries are identical, then $\pi=1-x$ and $\gamma=x(1-x)$. The lower test is zero and the upper one is $2Z^2(1-x)(1-hx)$, with $1-hx=(1-x)+qx$. For (2), coincident roots give $N=A=B=0$. If the mark equals the first root, $N=B=C=0$, so $z=f=b=0$ and $p'=p-e$ is nonnegative by $AT-A^2=qAD$. Exchanging roots gives the other case.

Here is the substitution rule used in both reductions. For a replacement let $J_0,J_1$ sum its weights over states with separated and joined ends, respectively, using $q$ only for components disjoint from the ends. Gluing to a host replaces a linear state sum $g_0+y g_1$ by $J_0g_0+J_1g_1$. The outside components change only by the possible identification of the ends. Hence a quadratic expression with coefficients $f_0,f_1,f_2$ in $y$ becomes
$$
 J_0^2 f_0+J_0J_1 f_1+J_1^2 f_2.
$$
The multipliers have nonnegative coefficients. This proves the replacement assertion once the host case is established.

Induct on the number of edges plus vertices. The image of the cover still contains the queries under contraction. Merge parallel edges via the substitution $a+b+ab$. Remove a vertex outside the cover of degree zero or one with a common factor $q$ or $q+y$. At degree two use a single edge between its two neighbours, with $J_0=q+a+b$ and $J_1=ab$. Every smaller host retains the cover property. This suffices by the substitution rule and convexity. Pad the cover by isolated vertices if necessary only after the reductions. Padding multiplies each product by the same positive constant. We are left with the coefficient of the product of all edge activities in a simple graph with four hubs, any set of direct hub edges and any number of unmarked stars on each of the four triples and the full set of hubs.

## Two colours and a finite transfer

For an ordered split into a red edge set and its blue complement put $\nu=\nu_r+\nu_b$, where each nullity is the edge count minus the number of vertices plus the number of components of that colour. Remove the common positive factor $q^{2|V|-|E|}$. The remaining weight of the split is $q^\nu$. With subscripts $r,b$ for the two colours, its contributions to (1), before that weight, are
$$
 c-I_rY_b,\qquad 2I_r-(1-q)(c+I_rY_b),\qquad
 c=X_r(U_r-U_b),\quad Y_b=X_b,U_b.                                  \tag{3}
$$
Indeed each product term selects its first factor in red and second in blue. For three sites take the queries $vo,vi$. Then the five states correspond to neither connection and no crossing, the first connection only, the second only, a crossing, and both connections. The same ordered splitting gives $P,Q,R,E_0,F_0$ by their defining products.

Store the ordered partitions $(P_r,P_b)$ of the four hubs induced by the two colours, starting with both discrete. In this section $P_r,P_b$ denote partitions only. Multiply the weight of each state by $q^\rho$ with $\rho=8-|P_r|-|P_b|$, using block counts. There are $15^2=225$ states. A star with neighbour set $A$ assigns a subset to red and the rest to blue. In a colour receiving $j>0$ hubs in $\ell$ old blocks, join those blocks. The nullity increases by $j-\ell$ and the rank by $\ell-1$. The combined exponent therefore increases by $j-1$. A colour receiving nothing adds zero. After removing a common factor $q^{|A|-2}$ the weight is $q$ for a monochromatic star and one for every other split. A direct edge assigns its pair to just one colour. It always adds one to the combined exponent, so remove a common factor $q$ and keep both colour choices with weight one.

The resulting linear maps commute. A prescribed split acts by joining the old partitions with two fixed partitions, with weight independent of the old state. The joins are associative and commutative. At the end we will undo the factor $q^\rho$, up to one scalar independent of the state.

## Arbitrary multiplicities of five kinds of star

Write $T_A$ for one star transition. Its diagonal at a state is $a+bq$, where $a$ counts the mixed splits preserving both partitions and $b$ counts the monochromatic ones doing so. A split preserves the state when in each colour all its selected hubs are in one block, allowing also the empty set. Listing this predicate on the 225 pairs gives the following possible pairs $(a,b)$ in order.
$$
\begin{aligned}
 |A|=4:\ & (0,0),(1,0),(2,0),(4,0),(4,1),(5,1),(6,1),(8,1),(14,2),\\
 |A|=3:\ & (0,0),(1,0),(2,0),(3,1),(4,1),(6,2).
\end{aligned}
$$
The program obtains these lists by enumeration. They are ordered in both coordinates. Along every off-diagonal transition the index strictly increases. Indeed every preserving split still preserves the coarser state, and the split just applied becomes a new preserving split.

For the list of diagonal values $\lambda_0,\ldots,\lambda_{r-1}$ define $B_0=I_{\rm op}$, the identity map, and
$$
 B_{j+1}=(T_A-\lambda_j I_{\rm op})B_j.
$$
Each $B_j$ sends nonnegative input to a nonnegative vector supported at indices at least $j$. Induction uses the ordered diagonal differences and the strict increase off the diagonal. Thus $B_r=0$. Since $T_AB_j=\lambda_jB_j+B_{j+1}$, every power of $T_A$ is a nonnegative combination of $B_0,\ldots,B_{r-1}$ at fixed $q$. This applies separately to each of the five commuting transitions. It suffices by linearity and convexity to test the products of one such map per type applied to the initial vector. All these vectors are symmetric in the two colours.

The four triples are complements of singletons. Relabelling hubs induces all permutations of them. Sort their four orders while retaining all direct edge subsets and all query placements. Hence the number of product columns is $9\binom{9}{4}=1134$. On four distinct sites take the three unordered pairings. Interchanging the queries leaves the covariance sum invariant by colour exchange, and both marginal versions are tested. For three sites choose a common vertex in four ways and its two partners in three ways. In (2) interchanging the partners interchanges the two allocated coordinates. All remaining coincidences were dealt with above.

## Integer sign certificates

Set $t=q/(1-q)$ and $Y=1+t$. Scale each Newton step by $Y$, replacing every mixed split weight by $Y$, every monochromatic one by $t$, and its subtracted diagonal value by $aY+bt$. Write $s$ for the sum of the five orders. Direct edges require no further scaling. At every final state multiply by $t^{6-\rho}Y^\rho$. This is $t^6 q^{-\rho}$. The weight of the resulting state is thus a polynomial of degree at most $D_*=s+6$, with all omitted factors common and positive for $t>0$.

Write $C_*,I_*,W_*$ for the weighted totals of $c,I_r,I_rY_b$ in (3), where $Y_b$ is either marginal indicator, distinct from the scalar $Y$. Test both polynomials
$$
 C_*-W_*,\qquad 2YI_*-C_*-W_*.
$$
For three sites form the coefficients $p,b,z,e,f$ with these same state weights. For example, a red state of type $A$ contributes to $p$ with factor one for a blue state of type $N,A,B$ and with factor $q$ for $C,D$. Thus $\widehat p=Yp$ and $\widehat b=Yb$ are polynomials of degree at most $D_*+1$. Put $\widehat m=\widehat p+\widehat b-Ye$. The other totals $z,e,f$ have degree at most $D_*$.

Although the product column need not be a graph measure, it is nonnegative and symmetric in the two colours. Consequently $p,b\ge f$ and $m\ge2f$. To see this, each ordered product $AB$ has the same total as $BA$, and
$$
 M=P+Q-E_0=(A+B)\{N+q(C+D)\}+2AB .
$$
This identity is read after integration over the ordered states. It follows that the interval $[m-b,p]$ is nonempty. Choose $p'$ in it nearest to $m/2$, and $b'=m-p'$. Both are at least $f$. For example if $p<m/2$, then $p'=p\ge f$ and $b'\ge m/2\ge f$. The analogous case and the midpoint give the other possibilities.

Put $\delta=\max(0,m-2p,m-2b)$. Then $4p'b'=m^2-\delta^2$. For $x=p,b$ let $U_x$ be the coefficientwise positive part of $\widehat m-2\widehat x$ in powers of $t$. For $t>0$ this bounds $\max(0,Y(m-2x))$. We test
$$
 z,\qquad \widehat p-z,\qquad \widehat b-z,\qquad
 \widehat m^2-z(2\widehat m+tz)-U_x^2\quad (x=p,b).                   \tag{4}
$$
The last two imply $\widehat m\ge 2z$ because $\widehat m,z\ge0$ and $t>0$. At the midpoint this gives both linear bounds in (2). Away from the midpoint the smaller coordinate is either $p$ or $b$, for which the corresponding linear test suffices. Using $Y\delta\le\max(U_p,U_b)$ and dividing the quadratic test by $Y^2$ gives the last bound in (2), since $h=1/Y$.

All tested polynomials have nonnegative coefficients. The integer counts below include zero polynomials.
$$
 \begin{array}{lrr}
 \text{Family}&\text{Tests}&\text{Nonzero}\\ \hline
 \text{Four distinct sites, (1)}&870912&328792\\
 \text{Three distinct sites, (1)}&3483648&1470656\\
 \text{Three distinct sites, (4)}&4354560&2184784
 \end{array}
$$
The counts are $1134\cdot64$ times $3\cdot4,12\cdot4,12\cdot5$, respectively. This proves the signs subject to the integer implementation justified next. Together with the positive combinations and the reductions it proves both theorems.

## Exactness of the implementation

Use ordinary Python integers to evaluate the polynomials at $X_0=2^{320}$. In this paragraph $X_0$ is a base for coefficient storage. The test is coefficientwise and does not approximate the model by a single value of $q$. Write $\|v\|_1$ for the sum of absolute coefficients, summing also over the states of a vector. Up to the final signs the state vector has nonnegative coefficients. At $t=1$ the maximum column sum of a scaled star step is at most 32 on the full set and 16 on a triple. Subtracting a diagonal can only reduce this on the current support. Each direct edge contributes a factor of two. The final state-dependent factor is at most $2^6$. Thus the sum of state norms is at most
$$
 L=32^8\,16^{20}\,2^6\,2^6=2^{132}.
$$
Each raw total used for the tests has norm at most $L$, since the signed indicators have absolute value at most one. The two hatted coordinates have norms at most $3L$, their adjusted sum at most $8L$ and each $U_x$ at most $14L$. The quadratic test has norm at most $(64+17+196)L^2<2^{273}$. The linear tests obey the same bound.

For a polynomial of degree at most $d$ evaluated to $v$, add the guard integer
$$
 G_d=(X_0/2)\sum_{j=0}^{d}X_0^j.
$$
Every digit of $v+G_d$ is the corresponding signed coefficient plus $X_0/2$, without a carry or borrow. The integer fits in $320(d+1)$ bits. All coefficients are nonnegative exactly when every guard bit is set. To retain only positive coefficients, extract the guard bits, shift right by 319 and multiply by $X_0/2-1$. This creates 319 low bits of ones for each nonnegative digit, and zeros elsewhere. Bitwise intersection with $v+G_d$ produces the positive part, with zero digits for zero coefficients too. The degree bounds are $D_*$ for the raw sums, $D_*+1$ for the linear tests using $Y$ or $t$, and $2D_*+2$ for the quadratic tests.

## Verification by refinement sums

For a pair of target partitions, sum each column over all states refining the target. A join ends inside this set precisely when the initial state refines the target and the assigned hubs of each colour lie in one target block. Consequently an ordinary scaled star multiplies this cumulative weight by $aY+bt$ using the target diagonal. The Newton step with pole $(a_j,b_j)$ multiplies it by $(a-a_j)Y+(b-b_j)t$. The initial cumulative value is one. Taking the product over all steps gives an independent formula for the cumulative sum. It determines every exact state weight by subtraction, starting with the finest partitions. The degree and norm bounds above ensure uniqueness of the packed result. For the product formula, a factor with index equal to the target gives zero before any negative factors can affect that product.

The second program compares all $1134\cdot225=255150$ such sums. It also checks the 1350 single-edge transitions, the 3375 state and query vectors, and the state-dependent rescaling factors. The coefficient routines are tested separately on mixed-sign input. This is a check of the transfer and its observable weights. The polynomial inequalities themselves are enumerated by the first program.

## A single marked vertex outside the cover

The cover hypothesis in Theorems 1 and 2 can be weakened. Here is a finite verification together with a stronger linear form of the three-site estimate.

**Theorem 3.** Suppose a vertex cover of at most four vertices contains all but at most one of the distinct sites in the queries. Then all four coefficient inequalities (1) hold. With three distinct sites under the same condition, the allocation (2) holds and satisfies the additional bound
$$
 m=p'+b'=p+b-e\ \ge\ (1+h)z.                                      \tag{5}
$$
If there is a cover of at most three vertices, (5) holds without any restriction on the three site positions. The conclusions persist under the same two-terminal replacements as in the other two theorems. The condition is imposed on the host graph.

For example the four-site statement includes queries on $K_{4,n}$ with three sites in the four-vertex part and one in the other part. The three-site conclusion includes the case where the exterior site is a root. The argument makes no assertion about a case in which every cover of size at most four misses two or more sites and no three-vertex cover exists.

## The stronger linear condition and its consequence

At a fixed monomial let $p,b,z,e,f$ be the coefficients defined in Theorem 2. The tests used for the three-site part are
$$
 z\ge0,\qquad p-hz\ge0,\qquad b-hz\ge0,\qquad
 m-(1+h)z\ge0.                                                     \tag{6}
$$
The same tests apply to a positive symmetric total on ordered state pairs. In both situations $p,b\ge f$ and $m\ge2f$, as proved above from symmetry. Project $m/2$ to the interval $[m-b,p]$ for $p'$ and take $b'=m-p'$. The interval is nonempty since $e\ge0$. At the midpoint both coordinates are at least $f$ and at least $hz$ by (6). If a cap is active, the smaller coordinate equals the corresponding cap and satisfies the same two bounds. Write $g=p'-hz$ and $k=b'-hz$. Then $g+k\ge qz$. Expansion gives
$$
 (4-q)p'b'-hz\{2(p'+b')+qz\}
 =(4-q)gk+(1+h)hz(g+k-qz)\ge0.
$$
This proves (2) even with $4$ replaced by $4-q$. Increasing either coordinate preserves the inequality because the other is at least $hz$. The same argument applies after summing (6) with any nonnegative weights. In particular at nonnegative real activities the notation from the numerical consequence gives
$$
 h(m_*^2-u_*^2)\le (4-q)q a b_*,
 \qquad 2u_*\ge(1+h)m_*+q\frac{A^2+B^2}{ST}.                       \tag{7}
$$
For the second bound divide (5) at real activities by $ST$ and use $(m_*-u_*)/q=R/(ST)$. In particular $u_*\ge(1+h)m_*/2$.

## Sharp first-order dependence of the adjusted sum

The coefficient $1+h=2-q$ in (5) cannot be increased to $2-cq$ for any fixed $c<1$ uniformly over $0<q<1$. Use $K_{2,3}$ with the three sites in its part of size three. At the product of all six activities remove the common factor $q^{2|V|-|E|}=q^4$. The resulting coefficients are
$$
 p=b=4+5q,\qquad z=2+6q+q^2,\qquad e=4,\qquad m=4+10q .
$$
To check $p$, a red $A$ state needs a star with exactly the two neighbours joined in $A$. The second red subset is empty, a singleton, or that same pair. Including both orders when different, the empty choice gives $2q$ because blue connects all sites. The singleton choices give $4+2q$ because two orders have a blue root pair. The repeated pair gives $q$ by the red cycle. Exchange roots for $b$. For $e$, either site pair $A$ or $B$ must occur in both colours, with two orders each and no cycle.

For $D^rN^b$ each red subset has at least two sites. Two distinct pairs contribute six, a pair and a full star contribute $6q$ and two full stars contribute $q^2$. Subtract four for $C^r(A^b+B^b)$, where the red root pair is accompanied by a red singleton whose complement is the required blue pair. Thus
$$
 m-(2-q)z=4q^2+q^3,\qquad m-2z=-2q(1+q).
$$
Since $z$ tends to two, subtracting a further $(1-c)qz$ makes the first expression negative for all sufficiently small positive $q$. This concerns the adjusted coefficient sum. It does not prove optimality of the numerical constant in (7).

## A mixed comparison at a two-vertex separator

Take any two graphs with exactly the two roots in common and with disjoint edge sets. Give each a separate mark. On the first side assume the three-site hypothesis of Theorem 3. The second side is assumed to satisfy $z_2\ge0$ and $hz_2\le\min(a_2,b_2)$ in the following notation. For side $j$ write $a_j,b_j,u_j,m_j$ for its two attachment probabilities given root separation, their sum and the wired hit probability. Put $z_j=(m_j-u_j)/q$, $g_j=a_j-hz_j$, $k_j=b_j-hz_j$. Use the positive normalizer $S_jT_j$ on each side. Dividing $P_j,Q_j,R_j$ by this quantity gives $a_j,b_j,z_j$, respectively. Hence (6) passes from coefficients to these numerical values by summation at nonnegative activities. Equation (7) gives $g_1+k_1\ge qz_1$, since $g_1+k_1-qz_1=u_1-(1+h)z_1$ and (6) gives $z_1,g_1,k_1\ge0$.

In the union let $r$ be the probability the roots connect, $\gamma$ the covariance of that event with the connection of the marks, and $\pi$ the crossing probability. We claim
$$
 r\pi\le\gamma,\qquad h(\gamma+r\pi)\le 2\pi.
$$
Given root separation the two laws conditioned on separation are independent. Gluing then identifies two pairs of components, giving a constant factor. When wired, the two graphs meet only at the identified vertex and again the laws factor. Write $U=u_1u_2$, $W=m_1m_2$ and $T_1=a_1b_2+b_1a_2$. Exact crossing requires opposite attachments, so $\pi=(1-r)T_1$. Conditional on separation the marks connect with probability $U-T_1$. After wiring the marks connect with probability $W$. If $J$ is the probability that both queries hold, then
$$
 (1-hr)W=(1-r)U+qJ,\qquad
 \gamma=(1-r)\{rT_1+(1-hr)(W-U)/q\}.
$$
Indeed identification divides the weight of a separated state by $q$, and makes the two marks connected there precisely if both attach. Substituting $J$ in the covariance gives the second formula. Since $W\ge U$, the lower bound follows. For the upper bound use
$$
\begin{aligned}
 2T_1-h(W-U)/q
  &=2(g_1k_2+k_1g_2)\\
  &\quad+h\{(g_1+k_1-qz_1)z_2+(g_2+k_2)z_1\}\ge0.
\end{aligned}
$$
Multiplying by $(1-r)(1-hr)$ gives the upper slack. This calculation uses the root marginal in the upper estimate. It does not assume or prove the unrestricted four-site sign. The separator calculation is included to identify the role of the stronger input (5).

## Reduction and the new finite test

Use the deletion, contraction, loop and parallel reductions above. The linear tests (6) are preserved because all substituted coefficients are nonnegative combinations. When the roots coincide $z=p=b=e=0$. When the mark is the first root $z=b=0$ and $p-e$ is the coefficient of $qAD$, with the symmetric formula for the other root. After trivial queries are handled as above, a query using an isolated endpoint fails, so $\gamma=0$. If only one query uses it, crossing is impossible. If both use it, $x=u=0$ and crossing means the other endpoints connect. Both lower tests vanish and both upper tests are $2Z(Z\pi)$ with nonnegative coefficients. In the three-site test, an isolated mark makes both attachments zero. An isolated root leaves at most one of $A,B$ in addition to $N$, with $z=0$ and $m$ the coefficient of that attachment mass times $N$. This covers the empty neighbourhood.

For the additional bound with three covering vertices use the transfer in the accompanying paper on three-vertex covers. Its six orders, eight direct-edge choices and 153 representatives of three-site placements give 7,344 tests. If $p,b,z,e$ are interpreted as polynomials of $q$ on such an input, apply the same coefficient transformation as in that paper to $p+b-e-2z+qz$. The transformed coefficients are nonnegative in all 7,344 cases, of which 6,076 polynomials are nonzero. The extra factor of $q$ increases the degree by at most one. The other three tests in (6) were established in that paper.

For four covering vertices with all three sites on the cover, the extra polynomial is $Y(p+b-e)-(2+t)z$ in the scaled notation above. The 1,134 columns, 64 direct-edge subsets and twelve triples give 870,912 tests, including 537,336 nonzero polynomials. All coefficients are nonnegative. The first three signs in (6) were proved in (4). These two additional calculations are in **linear.py**.

For the remaining cases use four hubs, padding by isolated vertices if needed. Keep the unique exterior site to the end even if its degree is small. Suppress or remove only unmarked exterior vertices as before. Contraction never increases the number of exterior sites. Thus the square-free calculation starts with the same 1,134 product columns and direct edges as before.

Label the exterior site by $4$ and the hubs by $0,1,2,3$. Choose one of the 15 nonempty exterior neighbourhoods. Assign a colour to each of its edges. In one colour let $j$ neighbours meet $\ell$ old hub blocks. The new site begins isolated, then joins these blocks through $\ell$ successful unions. All remaining edges in that colour contribute nullity. The exponent increment is $j-\ell$, also valid for the empty subset. Let $d$ be the sum of these increments over the two colours, so $0\le d\le3$. The earlier hub weight has already been multiplied by $t^{6-\rho}Y^\rho$ to remove the rank correction. The additional factor after multiplying by $Y^3$ is simply $t^d Y^{3-d}$. The new partition label is the minimum representative among the touched blocks, or $4$ if there are none.

For four distinct sites write the queries as $(4,b),(c,d')$ with $c<d'$, choosing three different hubs. There are twelve placements. On three sites the exterior mark can be the common endpoint in six placements. A hub can be the common endpoint with the other two endpoints the exterior site and another hub in twelve placements. These lists test both marginal choices and are closed under relabelling up to the allowed exchanges. For each fixed graph input this gives $15(12\cdot4+18\cdot8)=2880$ signs, using (1) and (6).

For each split work first in the variable $q$. Both signs of (1) for each marginal use the two expressions in (3). The extra signs in (6) use the following red and blue state indicators. Superscripts label the colour. Put $L=C^b+D^b$, $a_0=A^r$, $b_0=B^r$ and
$$
 z_0=D^rN^b-C^r(A^b+B^b),\qquad
 e_0=A^rA^b+B^rB^b.
$$
The contributions to $p,b,z,e$ are $a_0(1-L+qL)$, $b_0(1-L+qL)$, $z_0,e_0$. All eight signs are therefore affine in $q$. After summing the exterior splits, any one sign for a fixed initial ordered state is a sum of terms $q^d(c_0+c_1q)$. Pair the two orders of distinct hub partitions using their equal weights. Swapping colours complements the set of red exterior edges. Complementation permutes the full list of splits, so this pairing counts both orders once. For identical partitions use just one order. Multiplication by $Y^4$ gives terms
$$
 c_0t^dY^{4-d}+c_1t^{d+1}Y^{3-d}.
$$
The exponent $d$ refers to the new star only. The full degree bound including the hub scaling and the orders is $s+10$. If the five coefficients on $t^jY^{4-j}$ are all nonnegative at each state pair in the support, the sign follows directly. Otherwise the program adds all state contributions and checks the coefficients in powers of $t$ using the guard bits described above.

The ordering of the four triple orders still allows permutations of equal orders. Retain one direct-edge subset per orbit of this stabilizer, testing every placement and neighbourhood afterwards. Independently the number of product and direct-edge orbits is
$$
 \frac{9}{24}\sum_{\sigma\in S_4}6^{v(\sigma)}2^{e(\sigma)}=40014,
$$
where $v(\sigma)$ counts cycles on the hubs and $e(\sigma)$ cycles on their unordered pairs. Indeed a fixed assignment of triple orders is constant on each cycle of omitted hubs, and a fixed edge subset is constant on each pair cycle. The full-star order is unrestricted. Counting fixed assignments and dividing by the group size counts each orbit once.

The upper coefficient bound for the scaled hub vector was $2^{132}$. Each exterior neighbourhood has at most 16 splits. The scaled nullity factor has coefficient sum at most eight. Before clearing the last denominator the two integer coefficients of each affine score have absolute value at most eight, by the displayed state formulas. After clearing, their total absolute coefficient sum is at most 24. Thus the final norm is at most $2^{132}\cdot16\cdot8\cdot24<2^{144}$, safely below the guard threshold. The check is exact.

## Reproduction of the extension

Run **python -B linear.py**, **python -B exterior.py** and **python -B scorecheck.py** in this directory with Python 3.11 or newer and assertions enabled. The files **hubs.py** and **marked.py** must be present. The expected transcripts are **linear.txt**, **exterior.txt** and **scorecheck.txt**. The independent score check builds partitions by edge insertion and compares 345,600 vectors of five ordinary coefficients, counting both orders where necessary. It also derives the orbit count by fixed points. The full enumeration verifies 115,240,320 signs. Of these, 104,057,891 follow directly from nonnegative basis coefficients on the support. The remaining tests expand 4,834,465 four-site signs, 2,695,608 three-site margins and 3,652,356 three-site allocation signs. All pass. Each count refers to formal transfer tests. The graph size is unbounded.

## Reproduction and attribution

Use Python 3.11 or later with assertions enabled. Run **python -B marked.py** and **python -B spectra.py** in the same directory. The only import outside the standard library is the included first program. Compare the complete outputs with **marked.txt** and **spectra.txt**. A block in the output is one product column. A graph count in the output counts a column and one direct edge subset. These counts do not count isomorphism types of graphs.

The connectivity question is from [Ciceksiz and Ravichandran, Section 6](https://arxiv.org/html/2610.00549v1#S6). For the unrooted forest model, [Scott Schubr, edition 22, Theorem 1.2](https://research.luminaryoddities.org/LO-2026-0176/v/22/files/negative_edge_correlation_three_terminal_forest_interface_ed22.pdf#page=3) gives coefficientwise covariance positivity for a three-vertex cover. [Denis Titov, submission 4507](https://github.com/OpenRSI-Foundation/physics-commons/issues/4507) treats covers of size at most five containing all four marks and a separate component condition for forests. [Scott Schubr, edition 5, Theorem 1.1](https://research.luminaryoddities.org/LO-2026-0651/v/5/files/connection_events_weighted_random_forests_conjecture_ciceksiz_ravichandran_ed5.pdf#page=2) proves the forest coefficient sign for a vertex cover of size at most five with arbitrary placement of the marked vertices. The two finite-$q$ margins and the allocation constraint require separate arguments. The forest law is recovered by putting $y_e=q w_e$, dividing each state sum by $q^{|V|}$ and taking $q$ to zero. Only acyclic states survive. We make no priority claim for that limiting sign or for the general questions.

For the strengthened inequalities compare [Liuning Peng's work on attachments](https://gist.github.com/Magicalliuning/c77dc85412d5c822276663fd6b92236f) and Yang-Guang Yang, [the finite-core calculation](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261) and [three-site allocations](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249). For three covering vertices and unrestricted marks see [the companion proof](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-261/Cover.md), included here. The extension in Theorem 3 uses a single exterior query vertex and an extra three-site test. The general connectivity problem remains outside the scope of these calculations. No claim of priority is made.

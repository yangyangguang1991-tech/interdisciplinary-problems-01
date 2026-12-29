# All terminal positions on complete bipartite graphs with three hubs

On $K_{3,n}$, $n\ge3$, both the log-concavity and inferred Poisson parameter comparisons hold for every pair of terminals, including after replacing edges by internally disjoint paths with the original terminals retained. Cao and Xiao prove log-concavity in general. Does the inferred Poisson parameter comparison hold on every network?

Two columns suffice for the small part. A weighted bound on simultaneous residual pairs gives three trials on the large part. For opposite parts the degree-two comparison follows by differentiation and the disjoint-occurrence inequality. Adding the direct edge is justified by finite-trial approximation. A further composition argument reduces the first Poisson comparison across a cut of size two to the two smaller networks with identified exits. Its scalar inequality has a rational interval certificate. A variational reduction to truncated binomial laws proves closure under independent addition with the sum of the two trial budgets. Approximation gives all Poisson comparisons under both independent addition and minima without a mass assumption. Survival log-concavity itself is preserved under both series and parallel composition. For independent integer capacities obeying the trial comparisons, an induction on clipped laws proves closure for a common tail or common head in directed networks, with all other arcs fixed. The Poisson version follows by approximation. For independent edge sampling the augmentation argument gives the finite comparison through matching number five. The accompanying paper extends it through seven with finite certificates. A projection bound for events differing in at least two coordinates holds for every finite dimension $d\ge2$. It gives the last gain comparison for fixed matching size $d$ when no single addition improves the fixed matching. For $d=4$ it completes all indices under that hypothesis, including instances of final matching number eight. The general Poisson comparison remains open here. The strict log-concavity result concerns the survival probabilities.

## Proofs and computations for this entry

All fitted binomial and Poisson comparisons hold for a simple middle layer with at most one cycle, which if present must have length four. Parallel terminal bundles may have arbitrary sizes. The highest-tail comparison extends to larger layers with balanced supply degrees.

[Fitted flow tails for a four-arc middle layer and a highest-tail comparison for larger layers](Layer.md) / [PDF](Layer.pdf) / [TeX](Layer.tex)

[layer.py](layer.py) / [Output](layer.txt)  
[stationarity.py](stationarity.py) / [Output](stationarity.txt)

## Setting

How sharply can consecutive distance tails be compared with binomial and Poisson laws? The sharp trial budget for distance and the additional two-column representation for flow have distinct proofs.

## Binary passage times and disjoint paths

Let $S,T$ be nonempty sets in a finite directed or undirected graph with $m$ independent lengths in $\{0,1\}$, with arbitrary individual probabilities. Put $D=d(S,T)$, taking infinity if unreachable, and $F_k=\Pr(D<k)$. Set $F_0=B_0=0$ and

$$
B_k(u)=e^{-u}\sum_{j=0}^{k-1}u^j/j!,\qquad B_k(\lambda_k)=F_k\quad(k\ge1).
$$

Use extended endpoints at probabilities zero and one. We prove $F_{k+1}\ge B_{k+1}(\lambda_k)$, equivalently $\lambda_{k+1}\le\lambda_k$, strictly when $0<F_k<1$. For $m\ge1$ and a reachable underlying graph we first prove the following comparison and then sharpen the trial count to $m$ for $k\le m$

$$
F_{k+1}\ge U_{m+k-1,k}(F_k),\qquad
 U_{n,k}(A_{n,k}(p))=A_{n,k+1}(p),\quad
 A_{n,k}(p)=\Pr(\mathrm{Bin}(n,p)<k).
$$

Here $1\le k\le n$, $A_{n,0}=0$, $A_{n,n+1}=1$. The map $p\mapsto A_{n,k}(p)$ decreases strictly from one to zero.

For an undirected plane network with cofacial terminals, add a new edge joining the terminals inside the face, then remove its dual. Give each remaining dual edge length equal to the open indicator of its primal edge. A simple path between the two newly separated faces closes with the removed dual edge to form a cycle. Cycle-bond duality identifies these cycles with minimal separating cuts after undoing the augmentation. By integral max-flow min-cut the dual distance equals the largest number of edge-disjoint open paths. Work in the terminals' component, padding the trial count by the monotonicity proved below. If the terminals belong to different components the count is zero. This gives the cofacial case of Gladkov's Conjecture 10.2. The weak Poisson inequality passes to increasing finite cofacial exhaustions by finite witnesses. No plane restriction is needed for the distance theorem.

### Exploring a single zero cluster

Assume first that both outcomes have positive probability on each edge. Starting at $C=S$, inspect only unread edges leading from $C$ to a vertex outside it. Add that vertex if the length is zero. Stop on hitting $T$ or exhausting eligible edges. Resolve ties deterministically. In the undirected case use the outward direction. Let $S'$ be the final $C$ and all its immediate forward neighbors regardless of length. All inspected edges have both ends in $S'$.

On a miss, every first exit from $C$ costs one, and every vertex in $S'$ is reachable at cost at most one. Thus $D=1+d(S',T)$. In the residual distance one can discard all inspected edges by starting a path at its last visit to $S'$. The unread lengths still have their product law. Define leaf values

$$
X=\Pr(D<k\mid\text{leaf}),\qquad Y=\Pr(D<k+1\mid\text{leaf}).
$$

At a hit both values are one. At a miss they are $F_{k-1}(S')$ and $F_k(S')$ on the residual graph. At a node $v$ put $x_v=\mathbb E(X\mid v)$. For every leaf below a query with children $v_0,v_1$ we have

$$
Y\ge\max(x_{v_0},x_{v_1}). \tag{1}
$$

Indeed fix the enlarged source set from the leaf under consideration. Use this same fixed set at either child. Enlarging the original sources can only help the event below $k$. All previously queried edges, the current query and even the edges queried later on the chosen leaf have both endpoints in this fixed set. They can be ignored under either child law. Integrating all remaining edges gives $F_k(S')=Y$, without conditioning the child on future answers.

### A direct Poisson proof

Write $p=F_k=B_k(L)$ with $0<p<1$. The endpoints are immediate. Equation (1) at the root gives $Y\ge p$ everywhere, including the trivial case when the root is a leaf. For $p\le z\le1$,

$$
\mathbb E[(z-X)\mathbf 1_{\{Y\ge z\}}]\ge0. \tag{2}
$$

Stop before the first query with either child mean at least $z$. The entire stopped subtree has $Y\ge z$ by (1), and its root has $x_v\le z$ since either it is the root or the preceding query did not stop. These subtrees are disjoint. An unstopped leaf has $X\le z$.

Write $Y=B_k(V)$, so $0\le V\le L$. Induct on $k$. We have $V(B_{k-1}(V)-X)\ge0$ on each leaf. Indeed $Y=1$ gives $V=0$, and a miss at $k=1$ gives $X=0$. Otherwise apply induction on the residual graph with $X=B_{k-1}(l)$ to obtain $Y\ge B_k(l)$ and hence $V\le l$. The case $X=0$ is automatic. The exact decomposition is

$$
\begin{aligned}
 k\{\mathbb E Y-B_{k+1}(L)\}
 &=\mathbb E[V(B_{k-1}(V)-X)]\\
 &\quad+\int_0^L\mathbb E[(B_k(u)-X)\mathbf 1_{\{Y\ge B_k(u)\}}]\,du.
\end{aligned}
$$

To verify it, the indicator restricts the integral to $[V,L]$. Use $(kB_k(u)-uB_{k-1}(u))'=-B_k(u)$, then $\mathbb E X=p$ and $L(p-B_{k-1}(L))=k(B_{k+1}(L)-p)$. Both terms are nonnegative by induction and (2). This proves the weak Poisson inequality.

## A finite comparison

### Curves for neighboring trial counts

For $n>k$ differentiating the two binomial polynomials gives $U'_{n,k}(x)=(n-k)s/(k(1-s))$ at $x=A_{n,k}(s)$. Thus $U$ is increasing and strictly concave. For $n=k$ it is identically one. At $0<M<1$, take $A_{n,k}(s)=M$, $a=A_{n,k-1}(s)$. Define

$$
L_{n,M}(x)=M+\frac{n-k+1}{k}\frac{s}{1-s}(x-a).
$$

The ratio of successive masses shows that the line joins $(a,M)$ to $(M,U_{n,k}(M))$. A further trial gives the convex combination with weights $s,1-s$, whose abscissa is $A_{n+1,k}(s)<M$. At that point the derivative formula makes this line tangent to $U_{n+1,k}$. Consequently

$$
U_{n,k}(M)>U_{n+1,k}(M)>B_{k+1}(B_k^{-1}(M)). \tag{3}
$$

The strict second inequality follows by taking the decreasing limit. In fact when $A_{n,k}(s_n)=B_k(l)$, comparison with $(l\pm\epsilon)/n$ and the Poisson limit give $ns_n\to l$. Substitution gives the claimed limit.

A diagonal comparison, for $n\ge k\ge2$, is

$$
U_{n-1,k-1}(x)\ge U_{n,k}(x). \tag{4}
$$

When $k=n$ both sides equal one. Otherwise take $0<x<1$, $r=n-k+1$ and compare failure counts $R\sim\mathrm{Bin}(n,u)$, $T\sim\mathrm{Bin}(n-1,v)$ with $\Pr(R\ge r)=\Pr(T\ge r)=x$. Then $0<u<v<1$. The ratio of their masses on the common range is

$$
\frac{c}{n-j}\left(\frac{u(1-v)}{v(1-u)}\right)^j,\qquad c>0,
$$

a log-convex sequence. The extra mass at $n$ forces the ratio below one somewhere on $r,\ldots,n-1$. If it exceeded one at $r-1$, log-convexity would make every earlier ratio exceed one, contradicting equality of the lower sums. This gives $\Pr(R=r-1)\le\Pr(T=r-1)$, as required. Endpoints follow by continuity.

### A bound that survives a query

With $k$ fixed put $L_{n,1}=1$, $\Psi_n(M,x)=\max\{M,L_{n,M}(x)\}$ on $0\le x\le M$ for $M>0$, and $\Psi_n(0,0)=0$. This is convex in $x$ and at most one. For $n>k$,

$$
\Psi_{n-1}(W,x)\ge\Psi_n(M,x),\qquad 0\le x\le M\le W\le1. \tag{5}
$$

The cases $M=0$, $W=1$ or $x\le a$ are immediate. On $[a,M]$ compare lines. At $M$ the left line is tangent to $U_{n,k}$ and thus dominates $U_{n,k}(M)$. At $a$, write $W=A_{n-1,k}(t)$, $0\le t\le t_0$, $A_{n-1,k}(t_0)=M$. The contact coordinate is $b(t)=A_{n,k}(t)$. Differentiating the tangent ordinate at $a$ gives the slope derivative times $a-b(t)$. The minimum occurs at an endpoint or $b(t)=a$. At zero the value is one. At contact the value $A_{n,k+1}(t)$ is at least $A_{n-1,k}(t)\ge M$ by adding one trial. At $t_0$ it suffices that $A_{n-1,k-1}(t_0)\le a$. Both sides vanish for $k=1$. Otherwise (3) gives $U_{n-1,k-1}(a)\ge U_{n,k-1}(a)=M$, and strict increase proves the assertion. This establishes (5).

### Counting unread edges

Start the record at $M=x_{\rm root}$. Give both children the new record $W=\max\{M,x_{v_0},x_{v_1}\}$. Then $x_v\le M$ and every descendant has $Y\ge M$ by (1). At a node with $r$ unread edges set $n=r+k-1$. By induction on $k$ and backward induction on nodes we have

$$
\mathbb E(Y\mid v)\ge\Psi_n(M,x_v)\qquad(r\ge1).
$$

With no unread edge $Y=1$ since a path in the underlying graph exists. Reachability survives expansion of the sources by truncating a path at its last visit to $S'$.

At a hit the claim holds. On a miss with $k=1$ we have $X=0=a$ and use $Y\ge M$. Otherwise the lower threshold on the residual network yields $Y\ge U_{n-1,k-1}(X)$. For $X\le a$ use the record. On $[a,M]$ the concave curve dominates the line since at $a$ it is at least $M$ by (3), and at $M$ at least $U_{n,k}(M)$ by (4). The endpoint records zero and one are immediate.

If an internal node has $n=k$, both children have $Y=1$. For $n>k$ average the two lower bounds with the same record $W$. Convexity gives at least $\Psi_{n-1}(W,x_v)$, then (5) gives the claim. At the root $F_k>0$ under interior parameters, so $\Psi_{m+k-1}(F_k,F_k)=U_{m+k-1,k}(F_k)$. Take limits for deterministic lengths by continuity. Formula (3) supplies strictness of the Poisson inequality. If the underlying graph is unreachable then all finite left tails vanish and the weak Poisson assertion holds directly.

### A sharp edge budget

We claim that on every reachable network with $m\ge 1$ edges the count $m$ suffices simultaneously for all $1\le k\le m$. We give the argument separately because a terminal node must be treated differently from an internal node. Throughout, assume first that both possible lengths have positive probability on every edge. Write $y_v=\mathbb E(Y\mid v)$ and $x_v=\mathbb E(X\mid v)$ in the exploration above. The zero child has the larger or equal value of $x$: fixing the other lengths, reducing one cost cannot increase the distance. We continue to use the record $M$, initially $x_{\rm root}$, updated for both children to $W=\max(M,x_{v_0},x_{v_1})$. At every node $x_v\le M$ and $y_v\ge M$ by (1), or by $Y\ge X$ if the root is already a leaf.

**What one query buys.** 
At an internal node with $n$ unread edges there is an unread edge out of the current reached set $C$. Put $C^+$ equal to $C$ and all its immediate forward neighbors, irrespective of the lengths. Every vertex of $C^+$ costs at most one to reach. All previously read edges, and the edge about to be read, have both endpoints in $C^+$. Take any simple underlying path to the target and truncate it at its last visit to $C^+$. Its remaining edges are unread and exclude the new query, so $D\le 1+(n-1)=n$. This gives $y_v=1$ for $n\le k$.

If the zero child is a miss leaf, the final enlarged set is the same under both answers. The one child need not be a leaf when several edges lead to the newly reached vertex. To see this without any assumption on parallel edges, call the new vertex $u$. Once $u$ is reached there is no unread exit from $C\cup\{u\}$, and every already read edge leaving that set has length one, with its tail in $C$. Thus on the one branch the only further tests can go from $C$ to $u$. Their results cannot change the final enlarged set, since $u$ is included as a neighbor even on failure. For the residual law we can ignore all edges between $C$ and $u$. It follows that both conditional pairs $(x_{v_i},y_{v_i})$ coincide.

**The internal-node induction.** 
At internal nodes only, we prove

$$
y_v\ge \Psi_n(M,x_v),\qquad n\ge k.
$$

Induct on $k$, using backward induction on the tree for fixed $k$. The base $n=k$ follows from the support estimate. A hit gives $(X,Y)=(1,1)$. A miss immediately after the next query has $n-1$ unread edges. When $k=1$ it gives $X=0$. For $k\ge2$, by the already established comparison at threshold $k-1$ on that residual network, it gives

$$
Y\ge V(X),\qquad V=U_{n-1,k-1}.
$$

Indeed the residual graph is reachable by truncation and all $n-1$ unread lengths retain their original product law. The induction statement at a lower threshold is available on any network: at its root it gives the claimed comparison since $\Psi_n(M,M)=U_{n,k}(M)$ for $M>0$. A reachable root with interior length probabilities has $F_k>0$. A root already meeting the target has distance zero.

Assume $n>k$ and $0<M<1$; the record endpoints are immediate. Write $x_i=x_{v_i},y_i=y_{v_i}$ so $x_1\le x_v\le x_0$. Whenever a child has $x_i\le M$ it satisfies $y_i\ge\Psi_n(M,x_i)$. For an internal child this is (5) and induction. For a miss use $y_i\ge M$ up to $a_M=A_{n,k-1}(s)$ where $A_{n,k}(s)=M$. For $k\ge2$ the concave function $V$ lies above $L_{n,M}$ between $a_M$ and $M$: at the left endpoint (3) gives $V(a_M)\ge M$, and at the right endpoint (4) gives $V(M)\ge U_{n,k}(M)$. A miss at $k=1$ needs only the record. If $x_0\le M$, convexity gives the result by averaging.

It remains to treat $w=x_0>M$. The case $w=1$ follows from (1). The zero child cannot be a miss leaf by the identical-pair observation above. Thus it is internal and

$$
y_0\ge\Psi_{n-1}(w,w)=U_{n-1,k}(w).
$$

If the one child is internal too, average their bounds with the common record $w$ and use (5). Suppose instead it is a miss. Set

$$
w=A_{n-1,k}(t), \quad a=A_{n-1,k-1}(t),\quad b=A_{n,k}(t).
$$

The line $\ell=L_{n-1,w}$ joins $(a,w)$ to $(w,U_{n-1,k}(w))$ and is tangent to $U=U_{n,k}$ at $b$. Here $a<b<w$ since $0<t<1$ and $b=ta+(1-t)w$.

We show that the chord between $(x_1,y_1)$ and $(w,y_0)$ lies above $U$ on $[x_1,w]$. If $x_1\le a$, then $y_1\ge w\ge\ell(x_1)$ by (1). If $a<x_1\le b$, necessarily $k\ge2$. Now $V(a)=w$ and $V(b)\ge U(b)=\ell(b)$ by (4), so concavity gives $y_1\ge V(x_1)\ge\ell(x_1)$. In both cases the chord dominates $\ell$, which dominates $U$. Finally if $x_1>b$, then $k\ge2$ and $y_1\ge V(x_1)\ge U(x_1)$. Take the tangent to $U$ at $x_1$. At $w$ its value is at most $\ell(w)$: the derivative of $U(z)+(w-z)U'(z)$ in $z$ is $(w-z)U''(z)\le0$ on $[b,x_1]$. This tangent is therefore also dominated by the chord. This proves the assertion in all cases.

At the abscissa $M$ the chord is consequently at least $U(M)=\Psi_n(M,M)$. At $x_1$ the earlier child estimate gives at least $\Psi_n(M,x_1)$. On $[x_1,M]$ the chord dominates the convex function $\Psi_n(M,\cdot)$ by interpolation. Evaluating at the parent mean completes the induction. This final interpolation is needed because the inherited record may exceed the parent mean.

**Optimality and scope.** 
At the root this yields

$$
\boxed{F_{k+1}\ge U_{m,k}(F_k)\quad(1\le k\le m).}
$$

For fixed $m$ and $k$, continuity in the individual probabilities includes deterministic lengths, with $U_{m,m}$ interpreted as the constant one. For $k>m$ both tails are one. For $1\le k<m$ the chain of $m$ equal-parameter edges attains equality at every interior matching value and (3) rules out every smaller admissible trial count. For $k=m$ admissibility already requires $m$ trials. Thus the least uniform count is exactly $m$. This conclusion concerns distance on an arbitrary graph and the corresponding flow count when a distance representation is available. It does not establish such a representation on general graphs.

## Refinement for a fixed edge budget

Independent composition also gives counts that can be smaller than the number of edges on particular networks. Say that $X$ on $\{0,\ldots,n\}$ satisfies the $n$-trial comparison if its adjacent left tails satisfy the binomial inequality above with this same $n$ at every $1\le k\le n$. Increasing $n$ preserves the property by (3). Every Bernoulli variable has the one-trial property.

**Adding a single independent Bernoulli trial.** 
If $X$ has the $n$-trial property, then $X+E$ has the $(n+1)$-trial property for an independent Bernoulli variable of parameter $b$. For $k\le n$ match the left tail below $k$ of $X+E$ with that of $H+E$, $H\sim\mathrm{Bin}(n,p)$. Such a $p$ exists by continuity and the extreme choices $H=0,n$. Write

$$
\Delta_j=\Pr(X<j)-\Pr(H<j).
$$

If $\Delta_j\ge0$ then $\Delta_{j+1}\ge0$ for $1\le j\le n$ by the comparison and monotonicity of $U_{n,j}$. Matching says $(1-b)\Delta_k+b\Delta_{k-1}=0$. For $0<b<1$ this forces $\Delta_k\ge0$, since $\Delta_0=0$. Hence the difference at the next threshold is nonnegative too.

Now compare $H+E$ with $J\sim\mathrm{Bin}(n+1,p')$ matched below $k$. For interior parameters the mass ratio at $j$ is

$$
\left(\frac p{p'}\right)^j\left(\frac{1-p}{1-p'}\right)^{n+1-j}
 \left(\frac{n+1-j}{n+1}\frac{1-b}{1-p}
             +\frac{j}{n+1}\frac b p\right).
$$

It is log-concave, so its superlevel set at one is an interval. Equal total mass on each side of $k$ gives a point of that interval on each side, hence it contains $k$. Thus the left tail at $k+1$ of $H+E$ is at least that of $J$. This last comparison extends to all parameters by continuity. The preceding matching argument needs no interior assumption on $p$. Take limits in $b$ and use the support bound for $k=n+1$. In particular every sum of $n$ independent Bernoulli variables has this property.

**Minimum of independent routes.** 
The minimum of independent variables with the $n$-trial property also has it. Fix $k<n$ and put $T_j(p)=1-A_{n,j}(p)$, $g(T_k(p))=T_{k+1}(p)$. The claim reduces to $g(xy)\ge g(x)g(y)$. The derivative of $-\log g(e^{-t})$ in $t$ at $e^{-t}=T_k(p)$ is

$$
\frac{n-k}{k}\,\frac p{1-p}\,\frac{T_k(p)}{T_{k+1}(p)} .
$$

Up to a positive constant this is the reciprocal of the conditional mean of $(n-I)/(I+1)$ given $I\ge k$ for $I\sim\mathrm{Bin}(n,p)$. This follows by shifting the binomial sum by one. The conditional law increases stochastically with $p$ by its increasing mass ratio, so the derivative decreases with $t$. The function is concave and vanishes at zero. Applying concavity at $s,t$ on $[0,s+t]$ gives subadditivity, exactly the desired comparison. Endpoints follow by limits. At $k=n$ the assertion follows from support.

These two operations cover independent parallel paths with arbitrary serial single edges attached before or after them, and repeated combinations of these operations. The sufficient count is the maximum at an independent parallel step and increases by one per serial Bernoulli step. No closure under arbitrary sums of two such variables is used.

**No limit on graph size.** 
With no bound on $m$, the parallel two-edge construction of the facial example approaches the Poisson curve at every prescribed interior probability. The construction uses $n$ separate internal vertices and common opening probability $\sqrt{p_n}$ on each edge, with $A_{n,k}(p_n)$ fixed. The resulting count has law $\mathrm{Bin}(n,p_n)$.

## Two correlated columns and a nonplanar network

The following special case does not require a planar dual. Let $(X_i,Y_i)$, $1\le i\le n$, be independent pairs in $\{0,1\}^2$. Within each pair write $(a,b,c,d)$ for the masses in order $00,10,01,11$ and assume $ad\ge bc$. Set

$$
A=\sum_i X_i,\quad B=\sum_i Y_i,\quad K=\min(A,B).
$$

We claim that $\Pr(K\ge k)$ is log-concave in $k$. In addition $K$ satisfies the sharp $n$-trial comparison. The two conclusions have different proofs.

### Lattice inequalities for the survival function

Let $e=(1,0), f=(0,1),g=(-1,-1)$. Say that a positive function $F$ on $\mathbb Z^2$ satisfies the three inequalities if, for any two distinct directions $u,v$ from this list,

$$
F(z)F(z+u+v)\ge F(z+u)F(z+v)
$$

at every $z$. In coordinates in any such basis put $H_{ij}=F(z+iu+jv)$. For either forward ratio, for example $H_{i+1,j}/H_{ij}$, the ratio increases weakly along the other positive axis and decreases weakly on translation by $(1,1)$. The first assertion follows from the pair $u,v$, and the second from $u,-u-v$. The same conclusions hold for vertical ratios by exchange. Products over integral rectangles give all ordinary two-by-two minors of the array nonnegative.

We prove preservation under

$$
TF(z)=aF(z)+bF(z-e)+cF(z-f)+dF(z-e-f).
$$

Fix a basis and write $D(H)=H_{00}H_{11}-H_{10}H_{01}$. Expand $D(TH)$ as a quadratic in the four weights. The squared terms have nonnegative coefficients by translation. For two translates separated by a coordinate step the mixed coefficient, up to translation and interchange of coordinates, is $H_{-1,0}H_{11}-H_{10}H_{-1,1}\ge0$. For separation $(1,1)$ it is

$$
H_{00}^2+H_{-1,-1}H_{11}-H_{10}H_{-1,0}-H_{01}H_{0,-1}.
$$

Put $U=H_{10}H_{-1,0}/H_{00}^2$ and $V=H_{01}H_{0,-1}/H_{00}^2$. One has $U,V\le1$: the two ratio monotonicities imply a forward ratio decreases along its own axis by first moving diagonally and then moving backwards along the other axis. The two adjacent minors give $H_{-1,-1}H_{11}/H_{00}^2\ge UV$. Thus the mixed coefficient is at least $H_{00}^2(1-U)(1-V)$.

All pairs of shifts except the pair with weights $b,c$ have one of these separations in every chosen basis. Let $D_{ad},D_{bc}$ denote the coefficients of these two products. Since $ad\ge bc$, it suffices to check $D_{ad}+D_{bc}\ge0$. In basis $e,f$ the sum is

$$
H_{-1,-1}H_{11}-H_{1,-1}H_{-1,1}\ge0.
$$

In basis $e,g$ the four shifts in the expression for $TF$ have coordinates $(0,0),(-1,0),(1,1),(0,1)$ respectively. The sum becomes

$$
H_{-1,0}H_{22}+H_{11}H_{01}-H_{10}H_{02}-H_{21}H_{-1,1}.
$$

Put $P=H_{-1,0},Q=H_{21},R=H_{10},S=H_{01}$ and

$$
\alpha=H_{-1,1}/P,\quad\beta=H_{11}/R,\quad
 \gamma=H_{02}/S,\quad\delta=H_{22}/Q .
$$

The expression is $PQ(\delta-\alpha)+RS(\beta-\gamma)$. Vertical ratio monotonicity gives $\beta\ge\alpha,\ \delta\ge\gamma,\ \beta\ge\gamma$. Also $RS\ge PQ$: the two horizontal ratios making $R/P$ dominate the two making $Q/S$ by the diagonal comparison. If $\delta\ge\alpha$ the sign is immediate, and otherwise $\beta-\gamma\ge\alpha-\delta$ proves it. Basis $f,g$ interchanges the axes. This proves preservation.

Start with $F(i,j)=\exp(-M(\max(i,0)+\max(j,0)))$, which has the three inequalities by the one-dimensional slopes. Apply the operators for the successive independent rows and let $M$ increase to infinity. The result is $F(i,j)=\Pr(A\ge i,B\ge j)$, with the inequalities retained by continuity. Before the limit, the ratio $F(i+1,j+1)/F(i,j)$ is a product of two forward ratios, each decreasing on diagonal translation. Thus along every diagonal the values are log-concave, including after the limit. Taking the main diagonal proves the stated result.

### Application to a complete bipartite graph

Take the vertices $s,t,w$ in the part of size three of $K_{3,n}$ and use $s,t$ as terminals. The three independent open capacities at leaf $i$ are $x_i,y_i,z_i$ in that order. Once the side of $w$ in a cut is specified, each leaf independently chooses the cheaper side. The two possible contributions are

$$
X_i=\min(x_i,y_i+z_i),\qquad Y_i=\min(y_i,x_i+z_i).
$$

The minimum cut is therefore $K$ and equals the maximum packing by integral flow. If the three opening probabilities are $\alpha,\beta,\gamma$, then $d=\alpha\beta$, $b=\alpha(1-\beta)\gamma$, $c=(1-\alpha)\beta\gamma$ and $a\ge(1-\alpha)(1-\beta)$. This gives $ad\ge bc$, including the endpoint cases. Distinct leaves are independent. Thus the log-concavity conclusion covers nonplanar graphs for every $n\ge3$, with terminals in the specified part. Subdividing individual edges into disjoint paths still works by multiplying the opening probabilities. The proof uses the two cut choices and makes no assertion for unrestricted graphs.

### Optimizing a single row at a time

Fix a threshold $1\le k<n$ and the other $n-1$ row laws. Both $\Pr(K\ge k)$ and $\Pr(K\ge k+1)$ are linear in the four probabilities of the remaining row. Preserve the first value and do not decrease the second. If $ad=bc$, leave this row alone: the row entries are independent since $d=(b+d)(c+d)$. If $ad>bc$, then $a,d>0$. With only two positive entries the two bits coincide. With at least three positive entries there is a nonzero perturbation supported on those entries preserving their sum and the first tail, since these are just two linear constraints. Choose the sign of this perturbation so that the second tail does not decrease. Move until the first zero mass or first equality $ad=bc$. Such a point exists by continuity and boundedness of the simplex, and the entire segment up to that point is feasible. If strict inequality survives, the support has decreased. Repetition therefore terminates with either equality or coincident bits.

Process every row, always keeping different rows independent. A processed row retains its structural property when another row changes. In the final array, with $s$ coincident rows, the minimum has law

$$
W+\min(U,V),
$$

where $W,U,V$ are independent sums of $s,n-s,n-s$ Bernoulli variables respectively. Each private sum has the $(n-s)$-trial property, the independent minimum preserves it, and adding the shared Bernoulli variables one at a time gives the $n$-trial property by the two closure arguments above. When there are no private rows use just the sum $W$. The final array has the original left tail below $k$ and a left tail below $k+1$ no larger than the original. The binomial lower comparison for the final array therefore transfers to the original. The case $k=n$ is the support bound. A different optimizing array may be used for each $k$.

This gives the Poisson parameter comparison for the nonplanar networks just treated. In the paired-array model the count $n$ is optimal by taking independent rows of coincident equal-parameter bits. For these bipartite networks one can attain the binomial law by putting all edges to $w$ open, choosing the $s$-edge probabilities equal, and putting all $t$-edges open. In fact this gives the exact law even with degeneracies. It also proves sharpness with strictly interior parameters by continuity. More generally the single-row optimization applies to two correlated binary columns and requires no particular network realization.

### Three hubs and all terminal positions

First, the two-column construction allows arbitrary independent subnetworks meeting only at $s,t,w$. In each subnetwork assume that the numbers of incident edges at $s,t$ are at most one apiece. The minimum contributions to a cut with $w$ on either prescribed side are binary, since the terminal on the opposite side can be isolated. Each is increasing in every open edge, so their covariance is nonnegative. Indeed one can condition on the last edge and use induction, since the two conditional means are increasing functions of a single bit. This covariance equals $ad-bc$. The cut with fixed side of $w$ minimizes independently within each subnetwork. Independent direct edges can each be a separate coincident row. This proves the same conclusions for all such networks.

Now consider a different undirected construction. Each terminal has one potential edge to each of three hubs and no other edges. The network $H$ on the hubs and possible additional vertices is arbitrary and avoids the terminals. All edges are independent. A missing edge has opening probability zero. Write $a_i,b_i,d_i$ for the probabilities of an edge from $s$ only, an edge from $t$ only and both edges, respectively, at hub $i$. Write $h_{ij}$ for the connection probability in $H$. Let $U$ count the hubs with both edges open and $K$ be the packing number. Put

$$
T_j=\Pr(U\ge j),\qquad S_j=\Pr(K\ge j),\qquad E_j=S_j-T_j .
$$

The direct matches can all be made. Within each component of $H$, every path uses one edge of each type at its ends, so at most the smaller of the two totals is possible. After removing direct matches there are at most three residual terminal edges in the entire network. Consequently at most one extra match is possible, and one is possible exactly when some pair of opposite residual edges has connected hubs. A simple connecting path then uses no direct-match edge. Thus $S_3=T_3=d_1d_2d_3$, and with $k$ the remaining index in each summand,

$$
E_2=\sum_{i<j}h_{ij}(a_i b_j+b_i a_j)d_k,\qquad
 E_1\le\sum_{i<j}h_{ij}(a_i b_j+b_i a_j)(1-d_k).
$$

The first event has exactly one direct match and a unique residual pair. The second bound is a union bound when there are no direct matches. Since $T_2\ge d_i d_j$, we have $T_2 E_2\ge T_3 E_1$. For positive $d_i$ put $u_i=1/d_i-1$. Then $T_2/T_3=1+\sum u_i$ and $T_1/T_3=1+\sum u_i+\sum_{i<j}u_i u_j$. Squaring the former proves $T_2^2\ge T_1T_3$, with zero cases immediate. Hence

$$
S_2^2-S_1S_3=(T_2^2-T_1T_3)+2T_2E_2-T_3E_1+E_2^2\ge0 .
$$

At the first index the van den Berg--Kesten inequality for increasing events gives $S_2\le S_1^2$, since two paths give disjoint witnesses for connection. This proves log-concavity for terminals both in the large part of $K_{3,n}$.

For terminals in opposite parts, remove their direct edge. The remaining number $Z$ of disjoint paths is at most two by the degree in the large part. Its tails are log-concave by the same disjoint-witness inequality. Restoring the edge adds an independent Bernoulli variable of parameter $p$, since a simple terminal path using this edge consists of that edge alone. For tails $z_j=\Pr(Z\ge j)$ extended by one to the left, the new tails are $(1-p)z_j+pz_{j-1}$. In the adjacent minor at $j$, the pure terms are nonnegative multiples of the old minors and the mixed term is

$$
p(1-p)(z_j z_{j-1}-z_{j+1}z_{j-2})\ge0
$$

by successive tail ratios, or directly if a factor on the right vanishes. This covers every placement on $K_{3,n}$ for $n\ge3$. Disjoint edge subdivisions with the original terminals preserve the conclusions. No statement about new terminals internal to those subdivisions is needed.

**An additional comparison at the second index.** 
In the three-hub model, $U$ is a sum of three independent Bernoulli variables and hence has the three-trial comparison. Since $S_2\ge T_2$ and $S_3=T_3$, monotonicity gives

$$
1-S_3=1-T_3\ge U_{3,2}(1-T_2)\ge U_{3,2}(1-S_2).
$$

The support bound deals with later indices. The next proof handles the first index separately.

### First-index comparison on three hubs

We now prove the first comparison in the three-hub model. The key is to put the three residual-pair events on a single conditional probability space.

Assume $d_i<1$ for all hubs, since otherwise $K\ge1$ surely and the first comparison is automatic. Put $D_0=\prod_i(1-d_i)$ and $r_i=d_i/(1-d_i)$. Conditional on no direct matches, the three local terminal states remain independent and independent of $H$. On this conditional space let $E_i^*$ be the event that the two hubs other than $i$ have opposite residual edges and are connected in $H$. Set $c_i=\Pr(E_i^*)$ and $c=\Pr(\bigcup_i E_i^*)$, both under this conditional law. The number of occurring events $E_i^*$ is at most two, because opposite labels among three vertices form a bipartite graph with at most two edges. Sort the hubs so that $r_1\ge r_2\ge r_3$. Pointwise, the sum of $r_i$ over occurring events is at most $(r_1+r_2)$ times the union indicator. Thus $\sum_i r_i c_i\le(r_1+r_2)c$.

With exactly one direct match at hub $i$, the other two states have the same conditional law as before and the chance of an additional match is exactly $c_i$. With $p_j=\Pr(K=j)$ we therefore have

$$
p_0=D_0(1-c),\qquad p_1=D_0\left(c+\sum_i r_i(1-c_i)\right).
$$

By the weighted event bound and the arithmetic-geometric mean inequality,

$$
\begin{aligned}
 3p_0+p_1
 &\ge D_0\{(1-c)(1+r_1)+(1-c)(1+r_2)+(1+r_3)\}\\
 &\ge 3D_0\{(1-c)^2\textstyle\prod_i(1+r_i)\}^{1/3}
 =3p_0^{2/3}.
 \end{aligned}
$$

A three-trial binomial with probability $p_0$ at zero has mass $3p_0^{2/3}-3p_0$ at one. This proves the remaining comparison. The supporting network $H$ need not be planar.

### A degree-two terminal and the last placement

For $0\le z\le1$ define $f(z)=z+(1-z)\log(1-z)$ with $f(1)=1$. The first Poisson comparison for a packing $Z$ is

$$
\Pr(Z\ge2)\le f(\Pr(Z\ge1)).
$$

Consider a terminal with only two possible edges, to $b,c$. The other terminal is $s$. In the graph with the first terminal removed let $A,B$ denote the probabilities of connection from $s$ to $b,c$, respectively, let $W$ be the probability of both connections, and let $C$ be the probability of edge-disjoint connections to these two prescribed destinations. By the van den Berg--Kesten inequality for the two increasing connection events, $C\le AB$. If the terminal edges are open independently with probabilities $p,q$, then

$$
S=\Pr(Z\ge1)=pA+qB-pqW,\qquad \Pr(Z\ge2)=pq C .
$$

Both formulas allow paths that share vertices. Simple paths to the terminal stop on first reaching it.

We claim that validity of $C\le f(A+B-W)$ with both edges certain implies $pqC\le f(S)$ throughout the square. First fix $q$ and suppose the comparison holds at $p=1$. It holds at $p=0$. If $f(S)-pqC$ were negative somewhere, it would have a negative minimum at $0<p<1$ with $0<S<1$. The lower endpoint $S=0$ forces $pqC=0$ and the upper endpoint gives $f(S)=1$. Write $x=-\log(1-S)>0$. Differentiation at the interior minimum gives

$$
pqC=x p(A-qW)=x(S-qB)>f(S).
$$

Consequently $qB<S-f(S)/x=1-S/x$. But $pA\le S$, and therefore

$$
pqC\le (pA)(qB)< S(1-S/x)\le f(S).
$$

The last inequality is $S^2\ge(1-S)x^2$, equivalent to $2\sinh(x/2)\ge x$. This is a contradiction. Start with $p=1$ and vary $q$ by the symmetric argument, then vary $p$ with $q$ fixed. This proves the claim.

Now put $s,t$ in opposite parts of $K_{3,n}$, with $s$ in the part of size three, and remove the edge $st$. Denote the other two vertices in the small part by $b,c$. The remaining terminal $t$ has only the two edges just treated. When these are certain, each leaf other than $t$ provides a usable first edge if its edge to $s$ and at least one of its edges to $b,c$ are open. The number $N$ of such leaves is a sum of $n-1$ independent Bernoulli variables. One path exists exactly when $N\ge1$. Two paths require $N\ge2$ by their distinct first edges. Thus the first Poisson comparison for $N$ implies it for $Z$ at $p=q=1$, and the preceding argument proves it for all $p,q$. The later indices follow from $Z\le2$.

**Restoring the direct edge.** 
A variable in $\{0,1,2\}$ with the first Poisson comparison can be approximated in law by variables satisfying the finite-trial comparisons with trial counts tending to infinity. Indeed keep $S$ fixed and replace the second tail by

$$
\min\{\Pr(Z\ge2),\ 1-U_{m,1}(1-S)\},\qquad m\ge2 .
$$

This gives a valid law, since the second binomial tail is at most its first tail. All indices beyond one are automatic. Convergence follows from the binomial limit at fixed first tail, including the endpoints. Add an independent Bernoulli with the opening probability of $st$ to each approximant. The finite-trial closure proved above gives the $(m+1)$-trial comparisons. They imply the Poisson comparisons by monotonicity in trial count. Pass to the limit by continuity of the matched Poisson tail maps on the closed unit interval. The resulting law is exactly the required packing law, as the direct edge contributes independently.

Consequently both the log-concavity and the inferred Poisson parameter comparisons hold for all original terminal positions on $K_{3,n}$. They survive replacement of each edge by a chain with disjoint interiors. The two-column proof gives $n$ trials on the small side, and the three-hub proof gives three trials on the large side. No fixed optimal trial count is asserted here for opposite parts. The general unrestricted network problem remains open.

## Composition across a cut of size two

We give a further reduction for the first Poisson comparison in an undirected network with independent edges. The proof has a small rational interval certificate. Write $S$ for the probability of a path and $D$ for the probability of two edge-disjoint paths. As above, the desired inequality is $D\le f(S)$, where

$$
f(u)=u+(1-u)\log(1-u),\qquad f(1)=1.
$$

**Composition statement.** 
Partition the vertices into a source side and a target side, with just two potential edges across the partition. On each side, delete the two crossing edges and identify their two endpoints on that side to form a single exit. Retain parallel edges and ignore loops. Assume the first Poisson comparison holds from the terminal of each side to its identified exit. If the terminal is itself an exit the assumption on that side is unnecessary. Then the original graph satisfies the first comparison, and hence all the Poisson comparisons because the packing is at most two. It also has log-concave survival probabilities by the disjoint-occurrence inequality. These statements allow repeated endpoints and arbitrary individual opening probabilities.

**The two sides.** 
Within one side let $x,y$ be the probabilities of reaching the two specified endpoints, let $z$ be the probability of reaching at least one, and let $c$ be the probability of reaching both by edge-disjoint paths, one ending at each. Paths of length zero are permitted at a coincident endpoint. The two increasing connection events and the van den Berg--Kesten inequality give $c\le xy$. Identifying the endpoints preserves $z$. Indeed a path to the identified exit lifts up to its first visit there. Any two disjoint paths to the two endpoints still give disjoint paths after truncation at the first exit. Hence $c\le f(z)$ by the hypothesis, with the same bound trivial if $z=1$.

Append a private edge to each endpoint on the source side, one for each of the two crossing edges and with its actual opening probability. The new pair of exits is at the free ends of these two edges. If their probabilities are $p,q$, the three probabilities $x,y,z$ become

$$
px,\quad qy,\quad px+qy-pq(x+y-z),
$$

and $c$ becomes $pqc$. The degree-two calculation above applies with $A=x$, $B=y$, $W=x+y-z$ and $C=c$. It uses precisely $c\le xy$ and $c\le f(z)$, so both bounds survive. Use $x,y,z,c$ henceforth for the updated probabilities. The opposite side has probabilities $u,v,w,d$ in the same order, with the endpoints paired across the cut.

A simple path crosses the cut exactly once, by parity. Two disjoint paths must use different crossing edges. Conversely the two pairs of disjoint paths on the sides concatenate along the corresponding edges. Independence between sides gives

$$
S=xu+yv-(x+y-z)(u+v-w),\qquad D=cd.
$$

Suppose $z,w>0$, as otherwise both probabilities vanish. Write $X=x/z$, $Y=y/z$, $U=u/w$, $V=v/w$. Then

$$
1-\frac{S}{zw}=(1-X)(1-V)+(1-Y)(1-U)
 \le (1-XY)(1-UV).
$$

For the inequality first include both other products, then use $2-X-Y\le1-XY$ and its counterpart. Set

$$
g(v)=f(v)/v^2,\quad g(0)=1/2,\qquad
 a=\min(XY,g(z)),\quad b=\min(UV,g(w)).
$$

Thus $S\ge zw(a+b-ab)$ and $D\le z^2w^2ab$. The following scalar estimate finishes the proof.

### The scalar estimate

For $0\le a\le g(z)$, $0\le b\le g(w)$, set $T=a+b-ab$. We show

$$
T^2g(zwT)\ \ge\ ab .
$$

The expansion

$$
g(v)=\sum_{j\ge0}\frac{v^j}{(j+1)(j+2)}
$$

follows by integrating $-\log(1-v)$ and extends by continuity to one. If $a\le1/2$, then $T^2\ge 2ab$. Indeed $T^2=(a-(1-a)b)^2+4a(1-a)b$. Exchange $a,b$ for the other small case. Otherwise $g$ increases continuously from $1/2$ to one, so decreasing $z,w$ to the smallest admissible values reduces the problem to $a=g(z), b=g(w)$. We may work in the interior and pass to endpoints by continuity.

Put $t=zw$, $r(v)=1-g(v)$, $\rho=r(z)r(w)$ and $L(t)=-\log(1-t)/t$, with $L(0)=1$. Now $T=1-\rho$. Define

$$
H(z,w)=\frac{g(zw)-g(z)g(w)}{r(z)r(w)}.
$$

Since $f''(v)=1/(1-v)\ge1$, integration gives

$$
f(t)-f(t(1-\rho))\le t^2\rho\big(L(t)-\rho/2\big).
$$

It therefore suffices to prove $H(z,w)\ge L(t)-\rho/2$.

**Monotonicity for interval checks.** 
Let $J$ have the coefficients of $g$ as its probability masses. The numerator in $H$ is the covariance of $1-z^J$ and $1-w^J$. Expand $1-z^J=(1-z)\sum_{i\ge0}z^i{\bf1}_{J>i}$ and use $\Pr(J>i)=1/(i+2)$. For indices $i,j$ the normalized covariance of the two tail indicators, divided by the product of their means, equals $1+\min(i,j)$. Thus $H$ is the average of $1+\min(i,j)$ under independent weights proportional to $z^i/(i+2)$ and $w^j/(j+2)$. Define

$$
p_k(v)=\sum_{i\ge0}\frac{v^i}{i+k+2}
       =\int_0^1\frac{s^{k+1}}{1-vs}\,ds,\qquad M_k(v)=p_k(v)/p_0(v).
$$

The probability of $i\ge k$ under the first weights is $z^k M_k(z)$. Summing the tails of the minimum gives

$$
H=1+zw A(z,w),\qquad
 A(z,w)=\sum_{k\ge1}(zw)^{k-1}M_k(z)M_k(w).
$$

The moments $M_k$ are increasing. For $v_2>v_1$ the density proportional to $s/(1-v_2s)$ is obtained from that at $v_1$ by tilting by the increasing function $(1-v_1s)/(1-v_2s)$. Its covariance with $s^k$ is nonnegative by taking half the expected product of differences on two independent copies. Hence $H$ and $A$ are each increasing in either argument. So are $L(zw)-\rho/2$ and $B(v)=(L(v)-1)/v$, the latter by its positive series with $B(0)=1/2$.

**The finite certificate.** 
Take $Z=99999/100000$. The supplied file `two-edge-cut/check.py` makes the following two rational checks, with no floating-point comparisons.

1. On $[0,Z]^2$ use symmetry to restrict to $z\le w$. For a rectangle $[x,y]\times[u,v]$ omit it if $x>v$. Otherwise compare $H(x,u)$ with
$L(yv)-r(y)r(v)/2$. Accept when the lower bound on the former exceeds or equals the upper bound on the latter plus $10^{-8}$. If necessary bisect the longer coordinate, taking the first on a tie. There are 376 accepted rectangles, counting boxes that meet the diagonal.
2. On $Z\le z<1$ and $0\le w\le Z$ it suffices to have $A(Z,w)\ge B(w)$, since $zw\le w$ and $H=1+zw A$. Starting with $[0,Z]$, compare $A(Z,x)$ with $B(y)$ on $[x,y]$, accepting at a certified difference of at least $10^{-7}$ and bisecting otherwise. There are nine accepted intervals. At zero use

$$
A(Z,0)=\frac{2(p_0(Z)-1/2)}{3Zp_0(Z)},\qquad
 p_0(Z)=\frac{-\log(1-Z)-Z}{Z^2},
$$

from the moment series. Exchange the two coordinates to cover the opposite strip.

For reproducibility, write each reciprocal $1/(1-v)$ as $2^j y$ with $1\le y<2$. For $y$ and for $2$, put $h=(y-1)/(y+1)$ using that argument. The sum $2\sum_{i=0}^{39}h^{2i+1}/(2i+1)$ is a lower bound on the logarithm with error at most $2h^{81}/(81(1-h^2))<10^{-30}$. Rounding down to a multiple of $10^{-30}$ therefore costs at most two units of that grid in total. Add the corresponding bounds for $j\log 2$. In $H$ subtract the product of upper bounds on $g(z)$ and $g(w)$ from the lower bound on $g(zw)$, check the resulting numerator is positive, and divide by upper bounds on the two $r$ factors. At a zero argument $H=1$. The code stops on any unproved leaf or excessive depth.

**The remaining corner.** 
For $z,w\ge Z$ we have $z,w\ge t=zw\ge 0.9999$, so $H(z,w)\ge H(t,t)$. Write $h=1-t$ and $\ell=\log(1/h)$. Since $r(t)=h(\ell-t)/t^2$, expansion gives

$$
\begin{aligned}
 t^4\{g(t^2)-g(t)^2\}
 =h\big[ &(1+t)\log(1+t)+t^2(1-t)\\
         &-h(2t+1)\ell-h(\ell-t)^2\big].
 \end{aligned}
$$

The bracket exceeds one. Indeed $\log(1+t)>2/3$ and $h\ell^j\le10^{-4}10^j$ for $j=1,2,3$, since $9<\log(10^4)<10$ and $h\log^j(1/h)$ increases in the range in question. These endpoint bounds are checked by the same series. Dividing by $t^4r(t)^2\le h^2\ell^2$ gives

$$
H(t,t)\ge 1/(h\ell^2)\ge \ell/t=L(t)
$$

using $h\ell^3\le 1/10<t$. This completes the certificate and the composition argument.

**Consequence for an obstruction.** 
A counterexample with the fewest vertices to the first Poisson comparison in undirected multigraphs must have at least three potential edges in every terminal-separating cut. A cut of size zero or one makes $D=0$. For a cut of size two, each identified side has fewer vertices than the original, and a coincident terminal needs no hypothesis. The composition just proved excludes such a cut. This consequence concerns the first comparison. A violation at a later threshold need not be a violation at the first.

## Parallel composition and two unrestricted indices

With two disjoint networks joined only at both terminals, the path counts add. A simple terminal path cannot change networks in its interior, and optimal packings in the two pieces can be combined. With just one shared intermediate terminal in a series composition, the counts combine by taking the minimum. We treat independent nonnegative integer counts $X,Y$ of finite support. Write $F_X(k)=\Pr(X<k)$ and $x_j=\Pr(X=j)$, with corresponding notation for other variables.

**Parallel addition with one log-concave mass function.** 
Suppose $X,Y$ satisfy respectively the $n$- and $m$-trial comparisons. If either mass function is log-concave with interval support, their sum satisfies the $(n+m)$-trial comparison. The same conclusion holds for the Poisson comparisons, without specifying trial counts. The mass assumption here is stronger than log-concavity of survival probabilities.

To prove this, take the log-concave mass to be $y$. Fix an index $k$ and choose $H\sim{\rm Bin}(n,p)$ independent of $Y$ so that $F_{H+Y}(k)=F_{X+Y}(k)$. Such a choice follows by continuity since $0\le X\le n$. The differences $d_j=F_X(j)-F_H(j)$ change sign at most once, from negative to positive. Indeed the matched success probabilities for $X$ are nonincreasing in $j$ by the adjacent comparisons, and the left binomial tail decreases in its parameter. Extend the differences by zero outside the nontrivial range. Therefore

$$
\sum_j d_j y_{k-j}=0\qquad\Longrightarrow\qquad
 \sum_j d_j y_{k+1-j}\ge0 .
$$

For a proof, put $d_j^+=\max(d_j,0)$ and $d_j^-=\max(-d_j,0)$. If the weighted positive and negative sums are equal and positive, cross-multiply. Every term with $d_i^-d_j^+>0$ has $i<j$, and the relevant minor
$y_{k-i}y_{k+1-j}-y_{k-j}y_{k+1-i}$ is nonnegative by successive mass ratios. If the common weighted sum vanishes, every $d_j$ on the first support window vanishes. On moving the window one step to the right only its right endpoint can contribute. This entry is nonnegative: a zero at a positive threshold within the comparison range forces every following entry to be nonnegative by the adjacent inequality. If that threshold lies beyond the range all later entries vanish. If the entire first window lies at nonpositive indices, the original left tail at $k$ is zero and the target is automatic. These arguments also cover a one-point support window.

Thus replacement by $H$ preserves the first tail and cannot increase the next. Now replace $Y$ by a matched binomial using the log-concave mass of $H$. The resulting sum of independent Bernoulli variables satisfies the desired trial bound by successive addition, so the comparison passes back to $X+Y$. For the Poisson version use exactly the same reasoning at nontrivial first tails, matching with a Poisson variable by continuity as its mean runs from zero to infinity. The second replacement gives two independent Poisson variables whose sum is Poisson by multiplication of their generating functions. Only positive indices at most $k+1$ enter either sum.

**No mass assumption at indices one and two.** 
Even without a log-concave mass, the first two Poisson comparisons pass from independent $X,Y$ to $X+Y$. For index one, if $x_0 y_0>0$, add the two bounds $x_1/x_0\ge-\log x_0$ and $y_1/y_0\ge-\log y_0$. Independence gives the desired inequality. If the product vanishes the comparison is automatic.

For index two put $B_j(t)=\Pr({\rm Pois}(t)<j)$ and $U(B_2(t))=B_3(t)$. If either second left tail vanishes there is nothing to prove. Otherwise take $a,b\ge0$ with

$$
F_X(2)=B_2(a),\qquad F_Y(2)=B_2(b).
$$

The two assumptions on $X$ imply $x_0\le e^{-a}$ and $x_2\ge e^{-a}a^2/2$, and similarly for $Y$. The first follows by matching the zero mass and comparing the second left tail. Decrease each second mass to its lower bound, storing any excess at three. This preserves $F_{X+Y}(2)$ and can only decrease $F_{X+Y}(3)$. It suffices to work with those new laws.

Now increase $x_0$ up to $e^{-a}$ at the expense of $x_1$, and then increase $y_0$ up to $e^{-b}$ at the expense of $y_1$. Throughout, $F_{X+Y}(2)\le B_2(a+b)$, since the tail is increasing under the two moves and the endpoint has that value. During the first move differentiate $F_{X+Y}(3)-U(F_{X+Y}(2))$ in $x_0$. The derivative is

$$
y_2-\tfrac{\lambda}{2}y_1,\qquad
                 B_2(\lambda)=F_{X+Y}(2).
$$

Indeed the respective changes in the two left tails are $y_2,y_1$ and $U'=B_3'/B_2'=\lambda/2$. Here $\lambda\ge a+b$, $y_1\ge b e^{-b}$ and $y_2=b^2e^{-b}/2$. Thus this derivative is nonpositive. The second move has the identical sign with the roles exchanged. Use continuity at the endpoints. After the two moves the distributions through count two agree with those of independent Poisson variables, so the final difference is zero. This proves the claim, including by induction sums of any finite number of independent inputs. In particular any parallel composition of the graph classes above satisfies both comparisons at the first two indices even if no component has a log-concave mass.

**Survival log-concavity under independent sums.** 
For completeness here is a discrete argument for the classical increasing-failure-rate closure property, related to the work of Barlow, Marshall and Proschan. Set $S_X(i)=\Pr(X\ge i)$, extending it by one to the left, and $R_X(i)=S_X(i+1)/S_X(i)$, set to zero for a zero denominator. Define the corresponding functions for $Y$. Log-concavity of both survival sequences means the two ratios are nonincreasing. Let $X_k$ denote a variable with the conditional law of $X$ given $X+Y\ge k$. For every integer $i$,

$$
\frac{\Pr(X\ge i+1,X+Y\ge k+1)}{\Pr(X\ge i,X+Y\ge k)}
 \le \frac{\Pr(X+Y\ge k+1)}{\Pr(X+Y\ge k)}
$$

whenever the divisions are defined. To see this, put $D=k-Y$. The right side is the weighted mean of $R_X(D)$ with weights $S_X(D)$. On the left replace $D$ by $\max(i,D)$. This reduces the ratios on the region $D<i$ to $R_X(i)$, which still dominates all ratios on the complement. It also decreases the total weight of that region and does not affect weights on the complement. The mean therefore cannot increase. Zero numerators from impossible events are harmless. Rearranging gives stochastic domination $X_{k+1}\le_{\rm st} X_k+1$. Hence

$$
\frac{\Pr(X+Y\ge k+2)}{\Pr(X+Y\ge k+1)}
 =\mathbb E R_Y(k+1-X_{k+1})\le \mathbb E R_Y(k-X_k)
 =\frac{\Pr(X+Y\ge k+1)}{\Pr(X+Y\ge k)} .
$$

For a minimum, multiply the two survival sequences. This establishes survival log-concavity under both independent operations. The argument for survival probabilities alone does not give the Poisson comparisons. A separate optimization below treats every index.

## Closure at every index without a mass assumption

#### Theorem.

Suppose independent $X,Y$ satisfy the $n$- and $m$-trial comparisons, respectively. Then $X+Y$ satisfies the $(n+m)$-trial comparison. In addition, if independent nonnegative integer variables satisfy the Poisson comparisons at every index, so do their sum and their minimum. No shape condition on their mass functions is imposed.

The second conclusion will follow by approximation from the finite theorem and the preceding minimum lemma. The proof of addition uses the single independent Bernoulli lemma above, and otherwise does not require the earlier restricted results on sums.

#### Optimization over profiles.

Write $p_{d,j}(a)=\binom dj a^j(1-a)^{d-j}$ with zero outside $0\le j\le d$. Write $F_X(i)=\Pr(X<i)$. An admissible law for $X$ is specified exactly by

$$
 F_X(i)=A_{n,i}(\alpha_i),\qquad
 1\ge\alpha_1\ge\cdots\ge\alpha_n\ge0 .
$$

Indeed $A_{n,i}$ decreases in its argument and increases in $i$, so these are ordered distribution values. The trial comparisons are precisely the indicated inequalities on the inverse parameters. Use a second such vector for $Y$. Fix $1\le k<N=n+m$, put $S=X+Y$ and minimize

$$
 D=F_S(k+1)-U_{N,k}(F_S(k))
$$

over these two compact sets. The case $k=N$ is automatic. Assume the minimum is negative. Then $0<F_S(k)<1$ and $F_S(k+1)<1$. At a minimizer put $r=U_{N,k}'(F_S(k))>0$, finite because the matched parameter is interior. Let $y_j=\Pr(Y=j)$, with zero outside the support. By convolution, the coefficient of the first variation of $F_X(i)$ in $D$ is

$$
         G_i=y_{k+1-i}-r y_{k-i}\qquad(1\le i\le n).
$$

In particular, at every strict drop $\alpha_i>\alpha_{i+1}$ we have $G_i\ge0$ and $G_{i+1}\le0$. One can increase $F_X(i)$ or decrease $F_X(i+1)$ alone by a sufficiently small amount, even when the corresponding parameter is one or zero. The inequalities follow by one-sided differentiation in the probabilities. Use the analogous conditions for $Y$.

#### Reduction to a single interior level.

Among the minimizers choose one with the least total number of distinct levels strictly between zero and one, counted separately in the two profiles. For a maximal constant block $I=[s,t]$ of the first profile at such a level $a$, let $w_i=n p_{n-1,i-1}(a)=-A_{n,i}'(a)$. Varying the whole block in either direction, and increasing the parameters on any initial segment of the block, respectively give

$$
 \sum_{i=s}^t w_iG_i=0,\qquad
 \sum_{i=s}^j w_iG_i\le0\quad(s\le j<t).
$$

The block derivative of $F_S(k)$ is $-c_I=-\sum_{i\in I}w_i y_{k-i}$. If $c_I=0$, all $G_i$ in this block are nonnegative and hence zero. Changing the block up to its neighbor or an endpoint leaves both tails fixed and removes a level, a contradiction.

If two such blocks $I,J$ occur in that order, vary their parameters along a straight line with nonzero velocities $v_I=c_J$, $v_J=-c_I$. This annihilates the first derivative of $F_S(k)$. Thus the second derivative of $D$ on this line is

$$
 -\sum_{H=I,J}v_H^2
       \sum_{i\in H}\left(\frac{i-1}{a_H}-\frac{n-i}{1-a_H}\right)w_iG_i ,
$$

where the weights are evaluated at the respective block levels $a_H$. The expression in parentheses is the logarithmic derivative of $w_i$. Each inner sum is nonnegative by summation by parts. In fact it is $-1/(a_H(1-a_H))$ times the sum of the proper weighted prefix sums. At a minimum both inner sums must vanish. Every proper prefix sum vanishes and hence every $G_i$ in both blocks is zero.

This equality permits a finite move. Increase the first level towards its preceding level (or one) and decrease the second towards its following level (or zero). This separates them even if they are adjacent. The block contributions to $F_S(k)$ are continuous strictly decreasing functions of their respective parameters, since $c_H>0$ throughout the interiors. Match the smaller of the two available absolute changes by the opposite change in the other block. This keeps $F_S(k)$ fixed until at least one block merges or reaches an endpoint. Because $G_i=0$ on both blocks, the change in $F_S(k+1)$ is exactly $r$ times that in $F_S(k)$, hence zero. This contradicts minimality of the number of levels. The argument also applies to $Y$.

A profile with no interior level represents a deterministic count. Adding it is covered by the single-trial lemma, using the requisite number of sure successes and sure failures. We may consequently write the minimizing laws as

$$
 X=\min(A,\max(a,H)),\qquad Y=\min(B,\max(b,J)),
$$

where $H,J$ are independent binomials with parameters $(n,\alpha),(m,\beta)$ and $0<\alpha,\beta<1$. Here $0\le a<A\le n$ and $0\le b<B\le m$ are integers. The strict tail conditions imply $a+b\le k-1$ and $A+B\ge k+1$.

#### Excluding active upper truncations.

Suppose $A<n$ and $A+b\le k$. Put $j=k-A$, so $b\le j\le B-1$. At the drop from $\alpha$ to zero the conditions are

$$
           y_{j+1}\ge r y_j,\qquad y_j\le r y_{j-1}.
$$

The second inequality rules out $j=b$. Thus $A+b\le k-1$, and removing the floor $b$ of $Y$ changes neither tail. All affected pairs have sum strictly below $k$. This new pair is also a minimizer, so the same two conditions hold with its new masses. If $j\le B-2$ or $B=m$, these three masses are ordinary binomial probabilities. The two conditions contradict the strict decrease of their successive ratios. Therefore $B<m$ and $j=B-1$, or $A+B=k+1$.

Now $B+a\le k$. The symmetric cap condition excludes $B+a=k$ and we may remove the floor $a$ of $X$ too. In particular $A,B\ge2$. Put $s=\Pr(H\ge A)$ and $t=\Pr(J\ge B)$. Directly

$$
 1-F_S(k+1)=st,\qquad
 1-F_S(k)=st+p_{n,A-1}(\alpha)t+s p_{m,B-1}(\beta).
$$

Stationarity in $\alpha$ gives

$$
 \frac1r=\frac{A-1}{n-A+1}\frac{1-\alpha}{\alpha}+
         \frac{p_{m,B-1}(\beta)}{t}.
$$

Here $s'=n p_{n-1,A-1}(\alpha)$ and $s'+p'_{n,A-1}(\alpha)=n p_{n-1,A-2}(\alpha)$. At the cap of $Y$, however, the second one-sided condition gives $p_{n,A-1}(\alpha)\le r p_{n,A-2}(\alpha)$, so

$$
 \frac1r\le\frac{A-1}{n-A+2}\frac{1-\alpha}{\alpha}.
$$

This contradiction excludes such an active cap. Interchanging the inputs excludes the other one. Any remaining cap below its trial budget can be removed, since every affected sum is already at least $k+1$.

#### Excluding active floors.

The laws now have only floors $a,b$. Remove any floor $a>0$ with $a+m<k$, and any floor $b>0$ with $b+n<k$. These changes preserve both tails. If $a>0$ survives, put $j=k-a$. The drop at $a$ implies

$$
 y_{j+1}\ge r y_j,\qquad y_j\le r y_{j-1},\qquad b+1\le j\le m.
$$

Hence $j<m$. Except when $j=b+1$ and $b>0$, the three masses are ordinary binomial probabilities, which again contradicts decreasing ratios. In this last case $k=a+b+1$. Put $x_i=\Pr(X=i)$. Then

$$
 F_S(k)=x_a A_{m,b+1}(\beta),\qquad
 F_S(k+1)=x_a A_{m,b+2}(\beta)+x_{a+1} A_{m,b+1}(\beta).
$$

Stationarity in $\beta$ and the first drop inequality now give incompatible bounds

$$
 r=\frac{m-b-1}{b+1}\frac{\beta}{1-\beta}+\frac{x_{a+1}}{x_a},
 \qquad
 r\le\frac{y_{b+2}}{y_{b+1}}=\frac{m-b-1}{b+2}\frac{\beta}{1-\beta}.
$$

Thus $a=0$, and by symmetry $b=0$. The remaining sum of two ordinary binomials is a sum of independent Bernoulli variables, already covered by the single-trial lemma. This contradicts negativity and proves the finite theorem.

#### Passage to the Poisson law.

For a fixed $k$ take the first $k+1$ inferred means $\lambda_i$ of one input, allowing infinity when $F_X(i)=0$. For each integer $d>k+1$ prescribe the finite profile $\alpha_i=\min(1,\lambda_i/d)$ through $k+1$, and zero subsequently. This ordered profile gives a valid $d$-trial law. The corresponding first $k+1$ left tails converge to the desired values by the binomial limit, also at the endpoints. Repeat independently for $Y$. The sum satisfies the $2d$-trial comparison and the minimum the $d$-trial comparison by the preceding minimum lemma. Their left tails through $k+1$ converge by finite convolution and multiplication of survival probabilities, respectively. Both comparisons pass to the limit. Indeed if the first left tail converges to $B_k(\lambda)$ strictly between zero and one, bracket the matched parameter times its budget by $\lambda\pm\epsilon$ using the binomial limit and strict monotonicity. The same brackets at $k+1$ give the result as $\epsilon$ decreases. A first left tail of zero or one needs only the trivial bounds.

#### Network consequence and boundary.

This proves the Poisson comparisons for every two-terminal series-parallel construction, including substitutions by independent pieces already satisfying the comparisons. Finite budgets add in parallel. In series the larger budget suffices by monotonicity in the number of trials. Both conclusions are also available for arbitrary independent compositions of the eligible nonplanar pieces treated in this study. The survival log-concavity argument applies separately to pieces with that property. A general graph need not admit this decomposition. A path packing with several possible exits on each side of a separator cannot in general be represented just by the two independent scalar counts. The unrestricted conjecture of Gladkov remains outside this argument.

## Thresholds defined by increasing Boolean functions

Let $X_1,\ldots,X_l$ be independent nonnegative integer variables. Let $\phi$ be an increasing Boolean function on $l$ bits, with values zero and one at the bottom and top of the cube. Define $W$ by

$$
 \{W\ge j\}=\{\phi(\mathbf 1_{\{X_1\ge j\}},\ldots,\mathbf 1_{\{X_l\ge j\}})=1\},\qquad j\ge1 .
$$

These events decrease and $W\le\max_i X_i$. This is the usual construction of a system lifetime from a structure function (Dukhovny and Marichal, arXiv:0809.1332, Theorem 2). It allows the same component to occur in several minimal winning sets.

#### Theorem.

If the inputs satisfy their binomial comparisons, $W$ satisfies the comparison with the largest input trial count. If all satisfy their Poisson comparisons, so does $W$. At a nonfinal index where every input survival probability is interior, the output comparison is strict unless $\phi$ is a coordinate projection.

#### The scalar inequality.

For a common trial count $n$ (increase smaller budgets first) fix $1\le k<n$ and use $T_j(p)=1-A_{n,j}(p)$ and the map $g(T_k(p))=T_{k+1}(p)$. For the Poisson version use $T_j(p)=1-B_j(p)$, $0<p<\infty$, at any $k\ge1$. Write $x=T_k(p)$ and put $J(x)=g'(x)/g''(x)$. Differentiation gives

$$
\begin{array}{c|ccc}
 &g'(x)&J(x)&J'(x)\\ \hline
 \text{binomial}&\dfrac{n-k}{k}\dfrac{p}{1-p}&p(1-p)T_k'(p)&k-(n+1)p\\[4pt]
 \text{Poisson}&p/k&pT_k'(p)&k-p .
\end{array}
$$

Indeed $T_k'$ is a constant times $p^{k-1}(1-p)^{n-k}$ or $p^{k-1}e^{-p}$, respectively. Thus $J$ is strictly concave, positive in the interior and continuous with zero endpoint values. For $0\le a<b\le1$, $d=b-a$, we claim

$$
                 g(a+dx)\ge g(a)+(g(b)-g(a))g(x).
$$

When $d<1$ the point $a/(1-d)$ belongs to $[0,1]$, so $J(a+dx)\ge dJ(x)$ by concavity. Hence

$$
 \frac{d}{dx}\log\frac{d\,g'(a+dx)}{g'(x)}
    =\frac d{J(a+dx)}-\frac1{J(x)}\le0 .
$$

The ratio of the integrals of the two positive densities $d\,g'(a+dx)$ and $g'(x)$ on $[0,x]$ is at least their ratio on $[0,1]$, by averaging the decreasing density ratio against $g'$. This is the claim. Both densities have finite integrals by continuity of $g$ at the endpoints and integration on interior intervals. For $0<d<1$ the derivative is strictly negative except possibly at one point, so the claim is strict for interior $x$. For $d=0$ or $1$ equality is immediate.

#### Induction on the bits.

Let $Q_\phi(x_1,\ldots,x_l)$ be the probability of output one for independent bits of probabilities $x_i$. Then

$$
 Q_\phi(g(x_1),\ldots,g(x_l))\le g(Q_\phi(x_1,\ldots,x_l)).
$$

The assertion includes the constant rules since $g(0)=0$, $g(1)=1$. For a chosen bit with probability $x$, condition on zero or one and call the two restricted probabilities on the other bits $a\le b$. Induction bounds the left side by $(1-g(x))g(a)+g(x)g(b)$. The scalar inequality bounds this by $g(a+(b-a)x)$, as required. For interior probabilities choose a bit on which the rule depends. Then $b>a$ by full support. If $b-a=1$, the two restricted rules are identically zero and one, giving a projection. Otherwise the scalar inequality is strict.

Apply the result with $x_i=\Pr(X_i\ge k)$. The next survival probabilities are at most $g(x_i)$ and $Q_\phi$ is nondecreasing in every argument. This proves the theorem. The same weak conclusion holds if the increasing rules used at successive thresholds decrease pointwise, since using the smaller rule at the next threshold can only lower its probability.

#### Consequences and limit of the method.

Threshold voting gives every order statistic. Taking the rule for terminal connectivity gives the maximum, over paths, of the minimum edge capacity on that path. The paths can overlap. This bottleneck variable differs from the total flow through several paths. For example two parallel unit edges give bottleneck one and total flow two. One cannot apply the theorem to the list of cut capacities in a general network, since different cuts can use the same random edge.

## A finite comparison from one-step increases of the minimum

#### A mixture lemma.

Write $S_j(Y)=\Pr(Y\ge j)$ and $g_{n,k}(1-x)=1-U_{n,k}(x)$ for the binomial survival comparison. Thus $g_{n,k}$ is increasing in the weak sense and convex, and $g_{n,n}=0$. Suppose $X_0,X_1$ take values from zero to $n$ and satisfy all $n$-trial comparisons. Assume

$$
                   X_0\le 1+X_1\le 1+X_0
$$

in a coupling. With probability $r$ return $1+X_1$ and otherwise return $X_0$, the choice being independent. The result satisfies all $(n+1)$-trial comparisons. The variables on the two branches need not have the same distribution.

Fix $1\le k\le n$. Set $a=S_k(X_0)$, $b=S_{k-1}(X_1)$. We have $a\le b$, and $S_k(X_1)\le a$. For $0<a<1$ take $H\sim\mathrm{Bin}(n,p)$ with $S_k(H)=a$ and write $b_*=S_{k-1}(H)>a$. Let $L$ join $(a,g_{n,k}(a))$ and $(b_*,a)$. The adjacent-mass ratio gives its slope $\Pr(H=k)/\Pr(H=k-1)$. At abscissa $(1-p)a+pb_*$ the ordinate is the next tail of $\mathrm{Bin}(n+1,p)$. The slope is exactly $g'_{n+1,k}$ there. Thus $L$ is below the convex curve $g_{n+1,k}$ everywhere.

For $b\ge b_*$ the first next tail is at most $L(a)$ and the second is at most $a=L(b_*)\le L(b)$. Taking the average gives the claim. This covers $k=1$ since then $b=b_*=1$. The cases $r=0,1$ also follow directly from (3) and (4), with the sure first threshold treated separately.

Suppose now $k\ge2$, $0<r<1$ and $b<b_*$. It matters that (3) gives $g_{n,k}\le g_{n+1,k}$. A bound by the same tangent at every smaller $b$ would not follow from convexity. Instead fix the output tail $s=(1-r)a+rb$ and write $x(y)=(s-ry)/(1-r)$. The next output tail is at most

$$
          (1-r)g_{n,k}(x(b))+r g_{n,k-1}(b).
$$

We have $g_{n,k-1}(b)<a$, by strict increase and equality at $b_*$. Starting at $y=s$ and increasing to $\min(1,s/r)$, the decreasing function $x(y)$ meets $g_{n,k-1}(y)$ at a unique point $y_0$. Indeed at the left end the latter is at most $s$, and at the right end either $x=0$ or $g_{n,k-1}=1$. Thus $b\in[s,y_0]$. On this interval the displayed expression with $b$ replaced by $y$ is convex as a sum of convex functions of affine arguments. At $s$, (3) and (4) bound both summands before weighting by $g_{n+1,k}(s)$. At $y_0$ the two branches are exactly the neighboring thresholds of one binomial, since $x(y_0)=g_{n,k-1}(y_0)$. The tangent argument with $a=x(y_0)$ gives the same bound. This proves the claim by the two endpoints. If $a=0$ both next tails vanish. If $a=1$ then $b=1$ and the required upper bound is one. At $k=n+1$ the support suffices. For $n=0$ the mixture is Bernoulli.

#### An adaptive criterion.

Consider a nonnegative integer function of $m$ independent bits with minimum zero, nondecreasing in each bit and changing by at most one when one bit changes. At a node subtract its minimum and stop if the function is constant. Otherwise require a remaining bit whose setting to one increases the minimum by one. Query it and impose the same requirement recursively on both restrictions. The bit can be different at different nodes. Then the output satisfies the $m$-trial comparisons at all indices. Indeed the zero restriction retains minimum zero and the one restriction has minimum one. The two residual functions on the other bits meet the coupling inequalities above, by using identical other bits. Backward induction gives the result, allowing unused trials by (3). Minima here refer to all assignments, including those of probability zero.

#### Matroid ranks and terminal flow.

For an independent random subset of the ground set of a matroid, its rank meets this criterion. Any nonloop can be queried. The two residual ranks are deletion and contraction, and if every remaining element is a loop the residual rank is zero. Consequently the rank satisfies the finite comparisons for the ground-set size and the Poisson comparisons by (3).

For a directed network allow independent unit arcs out of the source and arbitrary fixed nonnegative integer capacities elsewhere, with no other usable arcs out of the source. Parallel arcs are allowed. The maximum flow as a function $f(A)$ of available random arcs is a matroid rank. Here is a direct verification sufficient for the criterion. For a vertex set $U$ containing the source but excluding the sink, let $c(U)$ be the fixed outgoing cut capacity. By max-flow min-cut

$$
            f(A)=\min_U\bigl(c(U)+|\{e\in A:\mathrm{head}(e)\notin U\}|\bigr).
$$

This gives $f(\varnothing)=0$, monotonicity and increments at most one. Given minimizing cuts $U,V$ for $A,B$, use $U\cup V$ for $A\cup B$ and $U\cap V$ for $A\cap B$. Fixed capacities satisfy the cut inequality by checking one arc at a time. For an arc in both sets its two terms have unchanged sum. For one in just one set its new indicator does not increase. Thus

$$
                f(A\cup B)+f(A\cap B)\le f(A)+f(B).
$$

In particular a positive increment anywhere implies a positive increment at the empty set for that arc, by applying this inequality to the earlier set and the singleton. The same facts hold on fixing any bits and subtracting the new minimum. This proves the adaptive criterion without a representation theorem for matroids. For an undirected network the same cut proof works with edges incident to the source and fixed capacities away from it. By integrality this includes edge-disjoint paths on unit networks. Interchanging source and sink gives the corresponding terminal case. Capacities modeled by independent parallel unit trials are permitted.

#### Limitation.

Even the two-edge series path with both edges random has no positive singleton increment, though its count is Bernoulli by a different argument. The criterion addresses the inferred-parameter question. It supplies neither a proof of survival log-concavity on every network nor a reduction of an arbitrary network to one with randomness confined to a terminal.

## Random capacities at a terminal and matchings in a forest

#### Two arbitrary capacity laws.

Allow the random arcs at the source to include two independent nonnegative integer capacities $Y,Z$, independent also of any number $l$ of unit Bernoulli arcs. The rest of the network has fixed nonnegative integer capacities. Suppose the two laws satisfy the trial comparisons with budgets $a,b$ respectively. Then the flow satisfies the comparisons with budget $l+a+b$. With a preexisting deterministic flow value $d$, add $d$ to this budget. Here $d$ means the maximum flow with all random capacities set to zero, with no particular choice of routes fixed in advance.

For a proof regard the two inputs as bundles of $a,b$ parallel unit arcs, the first $Y,Z$ positions in each being present. This specifies a coupling within a bundle and uses no independence inside it. Subtract $d$. The cut proof above gives a normalized integer rank as a function of the available unit arcs. This stays true when other arcs have been fixed and the residual minimum is subtracted. In particular, any Bernoulli arc with zero increment at the empty set has zero increment in every configuration, so it may be discarded. Query any remaining Bernoulli arc with positive increment. After conditioning the two functions have the coupling in the mixture lemma, including for the same two bundle values on the two branches. The lemma proves the claim by induction once we settle the case of no ordinary Bernoulli arcs. At the end restore $d$ by adding $d$ sure successes.

With just the two bundles, let $C,A,B$ be the residual ranks when both are full, only the first is full and only the second is full. Thus $C\le A+B$, by submodularity. For amounts $y,z$ the residual value is exactly

$$
             \min(C,y+z,A+z,B+y)
                 =\min\bigl(C,\min(A,y)+\min(B,z)\bigr).
$$

Indeed the four upper bounds follow by monotonicity and unit increments. For the reverse direction examine any cut. Its variable part is zero, $y+z$, $z$ or $y$, since a bundle crosses all at once. In the same order its fixed contribution after subtracting $d$ is at least $C,0,A,B$ by testing the relevant full or empty bundles. This proves the formula. Capping a count cannot hurt the comparisons, as the two tails are unchanged below the cap and the next tail vanishes at the cap. Now apply the addition theorem to independent capped variables. The result also holds for undirected edges at one terminal. For Poisson-comparable inputs approximate the two laws separately as in the proof for sums. For a fixed index $k$, capacities above $k+1$ may be identified for purposes of the first $k+1$ thresholds, by the cut formula for the original network. This proves convergence of the required probabilities and the Poisson claim.

#### A reduction for many inputs.

Suppose all random terminal arcs have independent integer capacities satisfying their respective finite comparisons. For a contradiction suppose the conclusion with the sum of their budgets and the deterministic value fails. It would fail with each input a binomial clipped to an integer interval, and at least three inputs would have to have strictly positive active lower cutoffs. Here an active lower cutoff means a nondeterministic law $\min(B,\max(b,H))$ with $b>0$, $B>b$ and $H$ a binomial with success probability strictly between zero and one. The number of arcs and all trial budgets can be kept fixed.

To prove the reduction minimize the same slack $D$ as in the optimization for sums, using the new output and its fixed budget. Every input profile belongs to its compact ordered cube. At a negative minimum choose as few interior levels in total as possible. For one input and fixed other laws, the two left tails of the output are affine functions of the input's left tails. Their coefficients at index $i$ are respectively

$$
  u_i=\Pr(f(i-1)<k\le f(i)),\qquad
  v_i=\Pr(f(i-1)<k+1\le f(i)),
$$

where $f(j)$ is the output after fixing this input to $j$ and using the same other inputs. Indeed the law of a count is recovered by differencing its consecutive left tails. Both coefficients are nonnegative by monotonicity. Thus in the block argument put $G_i=v_i-r u_i$, with $r$ the derivative of the target curve. The block mass $c_I=\sum_{i\in I}w_i u_i$ is positive, since otherwise stationarity forces every $v_i$ on the block to vanish, permitting a merger. For two interior blocks use velocities $c_J,-c_I$ as before. The second derivative is the negative sum of the two squared velocities times the weighted logarithmic-derivative sums. The prefix inequalities make both sums nonnegative. Consequently both must vanish and every $G_i$ on the blocks is zero. The finite move preserving the first tail then preserves the second too. This contradicts minimality exactly as in the profile proof. The argument applies to each input, yielding the clipped laws, including constants.

Move deterministic capacities into the fixed network. Its deterministic value increases by at most the sum of the removed budgets. Each variable with zero lower cutoff can be implemented by ordinary independent Bernoulli arcs to its own new vertex followed by a fixed arc of capacity $B$ to the old head. The maximum usable amount is the smaller of $B$ and the number of successes, independently for each such bundle. If at most two active floors remained, the preceding theorem and budget monotonicity would preclude failure. This proves the reduction. We rule out even this last possibility below.

#### A separated random layer.

There is a different application away from the source. In a finite bipartite forest put independent Bernoulli marks on edges. The maximum cardinality of a matching using marked edges satisfies all finite comparisons with the number of edges as budget. Equivalently take a directed unit network with fixed arcs from the source to the left vertices and from the right vertices to the sink, and random arcs along the forest directed left to right.

Choose a leaf edge $uv$ with leaf $u$. On failure delete the edge. On success an optimum can include $uv$. If the optimum omits it then $u$ is unmatched, and $v$ must be matched or the size could increase. Replacing the edge incident to $v$ by $uv$ preserves the size. The success count is thus one plus the matching number after removing $u,v$. With the same other marks these two matching numbers before adding one differ by zero or one, since $u$ is isolated on failure and removing $v$ destroys at most one matched edge. The mixture lemma applies after padding the smaller budgets. Induction from the empty forest concludes the proof.

The matching number on edge sets can fail submodularity. Already on a three-edge path, the two adjacent pairs each have matching number one, their union has two and their intersection has one. The proof uses the leaf recurrence. It makes no assertion of survival log-concavity for the entire class.

## Independent capacities with an arbitrary number of inputs

#### A sufficient condition.

Let $f$ be nonnegative and integer valued on the integer box $0\le x_i\le m_i$. Suppose its forward coordinate differences are zero or one. Make the following assumption on every integer subbox, including those with some coordinates fixed. If $f$ is nonconstant there, some coordinate step inside the subbox raises the value at its lower corner by one. Write $d=f(0)$. If the inputs are independent and input $i$ satisfies all $m_i$-trial comparisons, then

$$
            f(X_1,\ldots,X_l)-d
       \quad\hbox{satisfies all comparisons with }\ \sum_i m_i
                 \ \hbox{trials}.
$$

Adding back $d$ costs at most $d$ further trials. The assertion includes any monotone integer function with unit-bounded, nonincreasing coordinate increments in the product order. In fact, on any increasing path from the lower to the upper corner of a nonconstant subbox there must be a unit rise. Diminishing increments imply that the same step direction works at the lower corner.

#### Proof.

Subtract $d$ and use induction on $N=\sum_i m_i$. A constant output and the case $N=0$ are immediate. Remove zero budgets. If a comparison fails at index $k<N$, minimize the difference of the two left-tail expressions as above. The reduction to a single interior level in each input applies without modification of its hypotheses. In detail, for either threshold $h=k,k+1$ the left tail is

$$
 \Pr(f(m_i)<h)+
 \sum_{j=1}^{m_i} F_{X_i}(j)\Pr(f(j-1)<h\le f(j)),
$$

where only the indicated coordinate is set and the other coordinates are random. This is telescoping with nonnegative coefficients. These are exactly the coefficients used in the preceding block variation. No cut representation of $f$ enters that argument. Thus at a negative minimum of least total number of interior levels the inputs are clipped binomials or constants.

If one input is constant $c$, restrict to that slice. Its new minimum $d'$ lies between zero and $c$ by the unit increment bound. Apply induction on the remaining box after subtracting $d'$, add $d'$ sure trials and pad by $m_i-d'$ failures. This contradicts negativity. Hence every input at the chosen minimum has the form

$$
        X_i=\min(B,\max(b,H)),\quad
        0\le b<B\le m_i,\quad H\sim{\rm Bin}(m_i,p),\quad 0<p<1,
$$

with parameters depending on $i$. Choose a coordinate with $f(e_i)=1$ by the lower-corner hypothesis. This test uses the full input box, even when the law assigns zero probability to its lower corner.

Split one trial of $H$. With $J\sim{\rm Bin}(m_i-1,p)$ independent of all other inputs use

$$
 Y_0=\min(B,\max(b,J)),\qquad
 Y_1=\min(B-1,\max(\max(0,b-1),J)).
$$

The two input values on failure and success are $Y_0$ and $1+Y_1$. Each $Y_j$ satisfies the $(m_i-1)$-trial comparisons. Indeed $b\le m_i-1$, and a lower cutoff sets the affected survival probabilities to one while an upper cutoff sets those above it to zero. At the interfaces the adjacent comparisons are automatic, and elsewhere they are the original binomial comparisons. This includes $m_i=1$, $b=0$ and $B=m_i$.

Use the smaller box with coordinate $i$ shortened by one at the upper end. Its failure function is $f(x)$ and its success function is $f(x+e_i)-1$. Both have minimum zero and inherit the subbox condition. By induction their values $X_0,X_1$ at the respective inputs satisfy the $(N-1)$-trial comparisons. In the coupling with the same $J$ and other inputs the two actual input values differ by zero or one, since clipping is nondecreasing and changes by at most one per unit. Thus $X_0\le1+X_1\le1+X_0$. The mixture lemma gives all $N$-trial comparisons, the final contradiction. In particular, any number of positive lower cutoffs are allowed. The success function is normalized at the corner of its domain, independently of where its random inputs have positive mass.

#### Poisson form.

For a fixed finite number of independent, almost surely finite inputs with the Poisson comparisons, assume the hypotheses on every finite box. For each input write $S_i=\Pr({\rm Pois}(\lambda_i)\ge i)$ for its survival probabilities. The parameters are nonincreasing, with the usual endpoint values. For $1\le i\le m$ take the $m$-trial profile $\min(1,\lambda_i/m)$. By the binomial limit the resulting laws converge at each integer. The convergence is in total variation by first keeping a finite set of mass greater than $1-\epsilon$. The same holds for the finite product and therefore the output. Each approximating output satisfies the Poisson comparisons by the finite result and (3). Continuity at each threshold, including the endpoints, proves the assertion for $f$ itself.

#### An application beyond terminal arcs.

The cut argument proves the hypotheses for independent integer capacities on any number of arcs leaving the source. Indeed replace coordinate $i$ by $m_i$ parallel unit arcs and always use the first $x_i$ of them. By symmetry of parallel arcs, for $x\le y$ one can test the next increment with a common unused copy at both sets. The submodular inequality then gives diminishing increments, including for repeated increments in one coordinate. The same proof works for edges at one terminal in an undirected network.

In a directed network all random arcs may instead leave a single fixed internal vertex $v$. Keep all other capacities fixed. Cuts with $v$ outside the source side have a constant minimum $C$ independent of the random arcs. In cuts with $v$ inside, identify $v$ with the source. Their minimum $h(x)$ has the diminishing increments just proved. The flow is $\min(C,h(x))$, which also has this property. A positive increment after truncation requires a positive increment before truncation and a starting value below $C$, both preserved on decreasing the input. Reversing the graph and interchanging the terminals covers a common head. Arbitrary placements of the random arcs and the general question of log-concavity of the survival probabilities remain open here.

## Sampled matchings through matching number five

#### Statement.

Let $G$ be a finite loopless graph of matching number at most five. Some edges are fixed present and the other $m$ edges are sampled independently with arbitrary probabilities. Let $d$ be the matching number of the fixed graph and $\nu$ that of the sampled graph including the fixed edges. Then $\nu-d$ satisfies the $m$-trial comparisons. Consequently $\nu$ has the $(m+d)$-trial comparison and the fitted Poisson comparison. The graph need not be bipartite or acyclic.

In a bipartite graph give each edge the direction from the left side to the right side. Attach a source by unit arcs to the left vertices, and the right vertices by unit arcs to a sink. Each graph edge has unit capacity when present. Integral flow selects edges without common endpoints, and any matching gives a flow of its size. Thus the conclusion covers a random intermediate layer, in particular any subgraph of a complete bipartite graph with five vertices on one side. Both the fixed and sampled edges of the layer are allowed. This application is to directed networks.

#### Querying an edge.

Induct on $m$ with the case $m=0$ immediate. If some sampled edge increases the fixed matching number when inserted alone, query it. Both restricted graphs satisfy the size hypothesis. Their fixed matching numbers are $d$ and $d+1$. With all other edges coupled identically, adding the queried edge raises the matching number by zero or one, since removing that edge from a matching loses at most one. The two normalized counts therefore satisfy the hypotheses of the mixture lemma. This settles the induction step whenever such an edge exists. Fixed graphs may contain many edges beyond a single matching.

#### When no single edge suffices.

Fix a maximum matching $M$ of the fixed graph. An augmenting path starts and ends at distinct vertices uncovered by $M$, and alternates between edges outside and inside $M$, starting and ending outside. The gain $Y=\nu-d$ equals the largest number of vertex-disjoint augmenting paths for $M$. Flipping any family gives the lower bound. Conversely, delete common edges of $M$ and a final maximum matching, and decompose their symmetric difference into alternating paths and even cycles by the degree bound two. Each component with positive gain is an augmenting path and contributes one. This proves the reverse bound.

Every such path uses at least two sampled edges, since otherwise the fixed graph alone or with one edge already admits an improvement. In particular each path uses at least one edge of $M$. Thus

$$
                   Y\le\min(d,5-d,\lfloor m/2\rfloor).
$$

If $Y\le1$ on every realization, the result follows by padding a Bernoulli law. In the remaining case $d=2$ or $3$, $m\ge4$, and $Y\le2$. Only the comparison at the first index needs proof.

#### Independent events and the remaining paths.

Number the edges of $M$. Let $D_i$ be the event that some augmenting path uses just edge $i$ of $M$. Such a path has length three. The event uses only the sampled edges from the two endpoints of edge $i$ to vertices uncovered by $M$. These sets of sampled edges are disjoint for different $i$. The events are therefore independent even if their possible paths share uncovered vertices. No simultaneous choice of these paths is assumed.

If $\Pr(Y=0)=0$ the first comparison holds immediately. Otherwise write $a_i=\Pr(D_i)<1$, $r_i=a_i/(1-a_i)$, $P=\prod_i(1-a_i)$. Conditional on no $D_i$, let $c$ be the probability of an augmenting path. Then $p_0=\Pr(Y=0)=P(1-c)>0$. Under that conditioning a positive gain is exactly one, since two disjoint paths without a direct path would require at least four matched edges.

Let $E_i$ denote existence of an augmenting path avoiding both endpoints of matched edge $i$. The event $E_i$ and all $D_j$ with $j\ne i$ are jointly independent of the bit block defining $D_i$, in the sense that their entire vector is independent of that block. Indeed no sampled edge in the block can belong to a path avoiding those endpoints. Therefore, conditional on just $D_i$ occurring among the direct events, the probability of $E_i$ equals its probability given none of the direct events, at most $c$. A null conditioning event has weight zero and may be skipped. If $Y=2$ with just $D_i$ occurring, two disjoint augmenting paths must include one using just one matched edge, since $d\le3$. That edge must be $i$, so $E_i$ is necessary. It need not be sufficient.

Counting the cases of no direct event and of exactly one gives

$$
 p_1=\Pr(Y=1)\ge P c +P(1-c)\sum_i r_i,\qquad
 \frac{p_1}{p_0}\ge\frac c{1-c}+\sum_i r_i .
$$

The $d+1$ numbers $1/(1-c)$ and $1+r_i$ have product $1/p_0$. The arithmetic-geometric mean inequality gives

$$
                p_1\ge (d+1)\big(p_0^{\,d/(d+1)}-p_0\big).
$$

This is the mass at one of the binomial with $d+1$ trials and mass $p_0$ at zero. It bounds the second survival probability in the required direction. Since $d+1\le4\le m$, padding completes the proof.

#### Boundary of the argument.

With four fixed disjoint edges, two disjoint alternating paths of length five can already increase the matching size to six without any direct event. Take two disjoint paths on six vertices each, fix the second and fourth edges of each, and sample the rest. At the other boundary, three fixed edges can permit three disjoint direct augmentations and hence require a second-index comparison. Three disjoint paths of length three with their middle edges fixed give an example. These examples identify failures of the reductions above. Neither is a counterexample to the comparisons themselves. No general survival log-concavity claim is needed.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the deduction

The addition argument reduces a negative optimum to two clipped binomials by varying interior levels. The new threshold argument uses strict concavity of $g'/g''$ and applies to all increasing Boolean functions of the independent threshold indicators. A widest path may share edges with other candidates because its rule acts on the independent edge capacities. Distinct cut sums used for total flow need not be independent. That dependence remains an obstacle. The tangent through matched binomial probabilities works when the second branch tail is at least the matched tail. Below it, hold the output probability fixed and use convexity between the equal-tail and matched endpoints. In the clipped-capacity induction the success function has minimum one before normalization on its full box, irrespective of the lower cutoff. This permits any number of independent capacities on directed arcs with a common tail or head. Two edges in series with separate randomness show the limit of the lower-corner hypothesis. For a sampled matching, the gain above the maximum fixed matching is a disjoint augmentation count. With no improving singleton and maximum size at most five, a gain of two requires a path through just one matched edge. The events for different such edges use disjoint random bits, even if the paths can compete for uncovered vertices. The separate paper on functions with bounded increments proves the extension through matching number six. It uses independent blocks for disjoint direct augmentations, and a four-coordinate inequality conditional on the absence of a direct augmentation. The finite polynomial certificate is required in this step. Neither argument settles the two unrestricted network conjectures.

## Matching number seven

The [matching paper](matching.pdf) proves the binomial comparison for a loopless graph of matching number at most seven, with fixed edges and independently sampled edges. The [TeX source](matching.tex) contains all reductions and the arithmetic criteria. It uses a four-coordinate second-index test and a five-coordinate first-index test. Neither the statement nor the computation extends to unrestricted flows.

Run these commands from this directory with Python 3.11 or later and Node.js 24. Compare the outputs with [six.txt](six.txt), [seven.txt](seven.txt) and [five.txt](five.txt). Assertions must remain enabled. All inputs to these three proof computations are generated by the scripts.

~~~sh
python -B six.py
python -B seven.py
node five.js
~~~

## A projection estimate for separated events

For $2\le d\le8$ let $A,B$ be events on a product of $d$ independent finite probability spaces. Suppose every point of $A$ differs from every point of $B$ in at least two coordinates. No ordering on the states is needed. With $T_{n,i}(p)=\Pr(\operatorname{Bin}(n,p)\ge i)$, set

$$
 R_d(p)=T_{2d-2,d}(p),\qquad U_d(p)=T_{2d-2,d-1}(p)=1-R_d(1-p).
$$

We claim

$$
         \Pr(A)=R_d(p)\quad\Longrightarrow\quad
         \Pr(B)\le R_d(1-p).
$$

This is symmetric in $A,B$ since both fitted parameters have sum at most one. The three-coordinate case is also proved by a polynomial identity in the companion paper on terminal arcs. Here a single induction with a finite rational certificate treats the indicated range.

### The section bound.

For $d=2$ the projections onto each coordinate are disjoint. With projection probabilities $u,v$ for $A$, we have $\sqrt{\Pr(A)}+\sqrt{\Pr(B)}\le\sqrt{uv}+\sqrt{(1-u)(1-v)}\le1$. Suppose the assertion proved for $j$ coordinates, $2\le j\le7$. On $j+1$ coordinates project off the first. The projections are disjoint, since otherwise two points could differ only in the deleted coordinate. Interchange the events if necessary so the projection of $A$ has probability $u\le1/2$. If $u=0$ the conclusion holds. Choose $x,y$ with $R_j(x)=U_j(y)=u$, so $0<y<x<1$. Each section at a fixed first coordinate has probabilities $a_i,b_i$ with

$$
          a_i\le u,\quad b_i\le1-u,\quad
          b_i\le 1-U_j(R_j^{-1}(a_i)).
$$

The last function of $a_i$ is convex. At $a_i=R_j(v)$ its derivative is $-(1-v)/v$ by the binomial derivative formula. The secant from $R_j(y)$ to $R_j(x)$ therefore bounds it above on this interval. To the left of the interval the extended secant is at least $1-u$. Since $U_j(v)-R_j(v)=\binom{2j-2}{j-1}[v(1-v)]^{j-1}$, averaging gives

$$
 b+\lambda a\le 1-u+\lambda R_j(y),\qquad
 \lambda=\left(\frac{x(1-x)}{y(1-y)}\right)^{j-1},
 \qquad a=\Pr(A),\quad b=\Pr(B).
$$

It suffices to put the right side below the minimum of $1-U_{j+1}(p)+\lambda R_{j+1}(p)$, achieved at $p=1/(1+\lambda)$ by the same derivative formula. Indeed one can then evaluate the latter function at the parameter fitted to $a$. The scalar inequality needed at the minimum is

$$
               u-\lambda R_j(y)\ \ge\ U_{j+1}(p)-\lambda R_{j+1}(p).
$$


### Removing the endpoint singularity.

Write $k=j-1$ and use the polynomials

$$
\begin{aligned}
 F(x)&=\sum_{i=0}^{j-2}\binom{j+i-1}{i}(1-x)^i,
 &G(x)&=\sum_{i=0}^{j-1}\binom{k+i-1}{i}(1-x)^i,\\
 H(x)&=\sum_{i=0}^{j}\left(\binom{j+i-1}{i}-\binom{j+i-1}{i-1}\right)(1-x)^i .
\end{aligned}
$$

A negative lower index means zero. All coefficients in powers of $1-x$ are nonnegative, for the ratio of the subtracted coefficient to the first one in $H$ is $i/j$. Waiting for the last required success gives
$T_{n,h}(x)=x^h\sum_{i=0}^{n-h}\binom{h+i-1}{i}(1-x)^i$.
Thus $R_j(x)=x^j F(x)$ and $U_j(y)=y^k G(y)$. Subtracting the two waiting-time expansions and using $\lambda=(1-p)/p$ gives $U_{j+1}(p)-\lambda R_{j+1}(p)=p^jH(p)$.

Put $x=t^k$, $y=t^j z$. Then

$$
 z^kG(t^jz)=F(t^k),\qquad
 U=(1-t^k)^k,\quad W=(z(1-y))^k,\quad D=U+t^kW,\quad p=t^kW/D .
$$

Indeed $\lambda=U/(t^kW)$. After division by $t^{kj}$ the desired inequality is

$$
       F(t^k)-\frac{tzU F(y)}{(1-y)^k}-
                   (W/D)^j H(p)\ge0 .
$$

The expression is regular at zero. We use only $t>0$ in deriving it.

### Rational interval certificate.

Choose the first multiple $T$ of $1/1024$ in $(0,1)$ such that $T^{kj}F(T^k)\ge1/2$. This covers the required range by monotonicity. Bisect $[0,T]$ until each interval $[a_0,b_0]$ passes the following test. Choose rational $0\le l\le r\le1$ such that

$$
   l^k G(a_0^jl)\le F(b_0^k),\qquad r^kG(b_0^jr)\ge F(a_0^k).
$$

For fixed $t$, $z^kG(t^jz)$ increases with $z$ while $t^jz\le1$, by the representation through $U_j$. For fixed $z$ it decreases with $t$. Thus $l\le z\le r$. This proves the upper cutoff on $z$ from the tests themselves. Define

$$
\begin{aligned}
 y_-&=a_0^j l,& y_+&=b_0^j r,& U_+&=(1-a_0^k)^k,\\
 W_-&=(l(1-y_+))^k,& W_+&=(r(1-y_-))^k,\\
 D_-&=(1-b_0^k)^k+a_0^k W_-,&
 p_-&=a_0^kW_-/(U_++b_0^kW_+).
\end{aligned}
$$

Here $D_-$ is positive and $p_-\le p$. Since $F,G,H$ are decreasing in the weak sense on $[0,1]$, it suffices to check

$$
  F(b_0^k)-\frac{b_0rU_+ F(y_-)}{(1-y_+)^k}-(W_+/D_-)^jH(p_-)>0.
$$

The supplied `separated.py` uses binary search to suggest a bracket, and accepts only after exact rational checks of both signs, the bracket order and the last inequality. Failed tests trigger subdivision. The program verifies that the accepted lengths sum to $T$ in each case. For $d=3,4,5,6,7,8$ it accepts respectively $18,99,299,674,1284,2165$ intervals with maximum depths $6,10,12,14,15,17$. This finishes the finite induction.

### The last possible gain from a fixed matching.

Take a finite loopless graph with deterministic edges of maximum matching size $d$, and $m$ further edges sampled independently. Suppose no single additional edge increases the deterministic matching size on its own. Fix a maximum deterministic matching and let $Y$ be the increase after sampling. Comparing with a maximum sampled matching by symmetric difference yields $Y$ vertex-disjoint augmenting paths. Each contains at least one matched edge, since no edge by itself joins two uncovered vertices. Each uses at least two sampled edges by the assumption on single additions. Hence $Y\le\min(d,\lfloor m/2\rfloor)$.

For $2\le d\le8$, partition the random bits into $d$ independent blocks indexed by matched edges. Assign each edge from an uncovered vertex to the block of the matched edge at its covered end. Assign other edges arbitrarily. If $Y=d$, all $d$ augmenting paths use exactly one matched edge each. Each path consists of that edge and two edges to uncovered vertices. A change of one block therefore leaves at least $d-1$ disjoint augmentations. Apply the projection estimate with $A=\{Y=d\}$ and $B=\{Y\le d-2\}$. This proves the comparison from threshold $d-1$ to $d$ with $2d-2$ trials. If $m\ge2d$, monotonicity in the trial count gives the same comparison with $m$ trials. If $m<2d$, the upper tail at $d$ vanishes, so there is no extra comparison to prove.

For $d=4$ this deals with the third index even if the final matching can have size eight. In this case the first two comparisons also hold under the no-single-addition hypothesis. The first-index argument for matching number six in the companion paper conditions on the absence of all single-matched-edge augmentations. Under that condition each path needs at least two matched edges, so the conditional gain is at most two even here. In the other part of that argument the existence of two augmentations implies one avoids the chosen matched edge, independently of any upper bound on the gain. For the second index use the four-block lemma of the same paper with $A=\{Y\ge3\}$ and $B=\{Y\le1\}$. Assign edges between distinct matched edges to the lower indexed block. Three disjoint augmentations use disjoint nonempty sets of matched edges, with sizes $1,1,1$ or $1,1,2$. Each path uses only its own blocks. One arbitrary block change preserves two paths. So does changing the two blocks of the longer path, or, in the first case, the unused block and any one other block. This gives the required six-trial bound, which extends to $m$ trials when $m\ge6$. Otherwise gain three is impossible. Consequently the full gain comparison holds for this class. No such conclusion is drawn here for arbitrary fixed edge sets of matching number five or more when the final matching number exceeds seven.

## A sufficient path condition for uncertain capacities in the interior
The box criterion also yields a test for a directed network with uncertain arcs at several locations. Give all other arcs fixed nonnegative integral capacities. Let the uncertain arcs have independent nonnegative integer capacities satisfying the respective finite comparisons with budgets $m_i$. Form the graph in which each original arc can be traversed in either direction, keeping its identity and original orientation. Suppose every vertex-simple source-to-target path in this enlarged graph uses at most one uncertain arc in its forward direction. Traversal of an uncertain arc in reverse does not count toward the restriction.

Let $f(x)$ be maximum flow at integer capacities $x$. Feasibility is monotone, and a unit increase in one capacity increases any given cut by at most one. The minimum cut formula gives the same bound for $f$. Take any integer subbox $[l,u]$ on which $f$ is nonconstant. An integral maximum flow at $l$ is feasible but suboptimal at $u$. Its residual graph at $u$ has an augmenting path. Erase cycles to make it vertex-simple and distinguish the residual arcs by their original labels. Only forward residual capacities can have increased from $l$ to $u$, since the initial flow itself was kept fixed. At least one arc of this path had zero residual capacity at $l$, by optimality there. Every such arc is a forward uncertain arc. The path condition forces exactly one such arc. Raising this one coordinate by one at $l$ makes the entire path usable for one unit, by integrality. This proves the lower-corner increment condition on every subbox.

It follows from the independent-capacity theorem in this manuscript that $f(X)-f(0)$ satisfies the comparisons with $\sum_i m_i$ trials. Adding the deterministic flow costs at most $f(0)$ extra trials. In particular the inferred Poisson comparisons follow. For example, take parallel internally disjoint directed chains, with a single uncertain internal arc in each chain and arbitrary fixed capacities elsewhere on it. The condition permits distinct tails and distinct heads.

The argument needs only a suitable path for each pair of corners and the chosen lower-corner flow. The simple-path hypothesis is a checkable sufficient condition for this. A chain of two uncertain edges already violates it and may have no unit gain at the lower corner. Thus this extension does not give a reduction for every network or a general survival log-concavity theorem.

## Three independent capacities at arbitrary positions
Consider a finite network with source and sink, fixed nonnegative integral capacities and $r$ further edges of independent nonnegative integral capacities. An edge can be directed or undirected. In the latter case use opposite arcs of the same capacity, cancel opposite flows and charge just one copy across a cut. One variable represents that single undirected edge. Different variable edges must be independent.

### Claim.

For $r\le3$, if input $i$ has the $m_i$-trial comparisons, the flow less its value at zero has the $\sum_i m_i$-trial comparisons. Adding the fixed value costs that many sure trials. For independent inputs satisfying the inferred Poisson comparisons the flow has those comparisons as well. No restriction on the endpoints is required.

### A cut criterion for arbitrary $r$.

Take any integral subbox $[l,u]$. Use coordinates $y=x-l$, widths $w=u-l$, and retain only coordinates of positive width. For a source side $S$ let $J(S)$ be the retained edges charged to the cut. Write $c_l(S)$ for its capacity at $l$, $d=\min_S c_l(S)$ and $g(y)=F(l+y)-d$ for the normalized maximum flow. The cut formula is

$$
 g(y)=\min_S\left(c_l(S)-d+\sum_{i\in J(S)}y_i\right).
$$

It has unit-bounded nonnegative increments. Suppose on every such box with nonconstant output either a retained edge is charged to every minimizing cut at $l$, or some minimizing cut at $l$ charges just one retained edge. This suffices for the claim.

We give the induction explicitly to account for the second alternative. Induct on $N=\sum w_i$, with independent $w_i$-trial inputs for the increments. The zero budget and constant functions give zero. A common charged edge $i$ gives $g(e_i)=1$ by integrality of the slack on the other cuts. Use the negative-minimum argument for clipped binomials proved above. Its telescoping and block variation require only monotonicity and the unit bound. A fixed input $c$ reduces to the corresponding face, with a shift $g(ce_i)\le c$ absorbed by the removed budget. Otherwise separate one trial of the clipped binomial in direction $i$. On failure the shorter box has the same lower corner. On success it has lower corner $l+e_i$ and the normalized flow is $g(y+e_i)-1$. Both boxes satisfy the criterion on all their subboxes. Each shortened input is a clipped binomial with budget $w_i-1$ as in the one-step proof. For the coupled normalized outputs $Z_0,Z_1$ we have $Z_0\le1+Z_1\le1+Z_0$, since the actual two inputs differ by at most one and are ordered. The mixture lemma yields the $N$-trial property.

In the remaining case no edge is common. A minimizing cut with $J(S)=\{j\}$ gives $g(y)\le y_j$. All terms charging $j$ are at least $y_j$, and this cut attains $y_j$. All other terms are independent of $y_j$. Thus, writing $y^{*}$ for $y$ with coordinate $j$ replaced by $w_j$,

$$
                 g(y)=\min\{y_j,g(y^{*})\}.
$$

Some minimizing cut omits $j$, so $g(w_je_j)=0$. The upper face in this formula therefore needs no additional normalization. Its output has budget $N-w_j$ by induction and is independent of the input $y_j$. Pad both to $N$ by sure failures and use the independent minimum comparison. This step needs no variation of either law.

### Why three edges suffice.

At the lower corner, minimum source sides are closed under union and intersection. Indeed for directed cut indicators the sum for two sets minus the sum for their intersection and union counts arcs between the two set differences. The weighted sum is nonnegative, and both new cuts cost at least the minimum. This also proves the assertion for undirected edges. Hence there are a smallest and a largest minimum source side, $S_-$ and $S_+$. If either charges no retained edge, the flow is constant by its cut bound. An edge charged by both is charged by every intermediate minimum cut. For an undirected edge the endpoint in $S_-$ remains in $S_+$, so the orientation cannot reverse. In the absence of a common edge, $J(S_-)$ and $J(S_+)$ are disjoint and nonempty. With at most three retained edges, one must be a singleton. The same reasoning works with more edges whenever no subbox has two such disjoint extreme sets both of size at least two.

Finally apply the finite approximation by nonincreasing binomial profiles to each independent Poisson-comparison input. There are finitely many inputs, so product convergence in total variation gives convergence of every flow tail. Include the sure trials for $F(0)$ before passing to the limit. This proves the stated Poisson comparison. Two successive pairs of parallel variable edges can have disjoint extreme sets of size two at zero. The criterion alone then gives no conclusion, even though that example is covered by series and parallel composition. The unrestricted network question remains.

### Survival log-concavity for three Bernoulli edges.

For independent Bernoulli capacities the normalized gain $g$ takes values from zero through at most three. If its maximum is three it is the sum of all three bits, since each of the three steps on every maximal chain must increase it. The convolution of the Bernoulli masses is log-concave, and taking upper sums preserves log-concavity by convolution with the indicator of the nonpositive integers (truncate below the relevant range). Here is a direct justification of the convolution rule. For an interval-supported log-concave sequence $a$, the two by two minors of $(a_{j-i})$ are nonnegative by multiplying successive ratio inequalities from the outer to the inner indices, with zero boundary terms automatic. The matrix product represents convolution, so Cauchy--Binet gives the same minors for the output. Adjacent minors give log-concavity.

If the maximum is at most two, only $\Pr(g\ge2)\le\Pr(g\ge1)^2$ needs proof. At maximum two no singleton cut at zero is possible, so at least one edge raises the lower corner. Let $I$ be the set of those edges. Every zero-slack cut charges every member of $I$, and for each other edge some zero-slack cut omits it. Any successful pair of bits giving gain two must therefore consist of two members of $I$. If all three bits give gain two, either there are two such singleton witnesses, or deletion of the unique member of $I$ leaves gain at least one by the unit bound. In each case gain two supplies disjoint witnesses for two occurrences of gain at least one. The van den Berg--Kesten inequality for independent bits gives the asserted bound. Smaller maxima are immediate. Restoring the fixed flow only prepends ones to the survival sequence. This last argument concerns Bernoulli edges.

## Five Bernoulli edges in an arbitrary network
There is a stronger conclusion for binary inputs. With at most five independent unit edges in arbitrary positions and any fixed nonnegative integral capacities, the maximum flow has log-concave survival probabilities and satisfies all inferred Poisson comparisons. More precisely, the gain over the fixed flow satisfies the finite comparisons with the number of random edges as its budget. We allow a mixture of directed and undirected edges. Each undirected random edge uses only one bit. The proof below includes a finite counting step for log-concavity.

### Residual witnesses.

Write $f(A)$ for the flow with the bits in $A$ present. For disjoint $I,D$ define $g(X)=f(I\cup X)-f(I)$ for $X\subseteq D$, keeping all other bits off. This function is increasing with increments at most one by the cut formula. It has another useful property. If $g(X)\ge j$, there are $j$ pairwise disjoint subsets of $X$, each giving a gain of at least one. Indeed start with an integral maximum flow at $I$. In its residual graph, add the arcs of $X$. The difference from a maximum flow at $I\cup X$ gives a feasible augmentation of value at least $j$. Cancel opposite uses, discard cycles and decompose the integral augmentation into unit source-to-sink paths. Each path uses at least one new bit by optimality at $I$, and no bit is used twice. Every path alone is feasible. This argument works also after fixing any additional bits.

### Finite comparisons
Induct on the number $m\le5$ of bits. The case $m=0$ is immediate. If some single bit increases the fixed flow, query it and apply the mixture lemma to the two functions after subtracting their respective minima. The minima differ by one and the coupling bound follows from unit increments. Both restrictions are smaller instances. We may therefore assume that no singleton gives positive gain. Two disjoint paths now require at least four bits, and three would require six. Only the comparison between tails one and two can be nontrivial.

If gain two never occurs, use a single trial padded by failures. If it requires the entire set of bits, choose two disjoint witnesses on the full set. Together they use every bit, since the chosen paths can be sent together. The sum of the two independent witness indicators has the same second tail and a first tail no greater than the actual one. This suffices by the Bernoulli-sum comparison and monotonicity of the matched second tail.

Otherwise $m=5$ and some four-element set gives two. The smallest and largest minimizing source sides at the fixed flow charge disjoint sets of random bits, as proved above, since no bit raises the minimum alone. Both sets have size at least two by the cut bound. Fix a set of size two among them and call its bits the gates, of probabilities $p,q$. Every gain of two needs both gates. In a successful four-element set the two disjoint paths each use exactly two bits, one of them a gate. Indeed every augmenting path must use a new edge across the chosen minimum cut, since the old flow saturates it and has no reverse flow across it. Consequently the successful four-element sets correspond to edges of a graph on the three nongate bits. Each such edge has a pairing of its ends with distinct gates in which each paired two-bit set yields positive gain.

Give each nongate bit a list of the gates with which it alone produces positive gain. We can reduce these lists so that at most one bit has both gates listed, and all successful edges still admit distinct representatives. For one edge choose any pairing. For a two-edge path keep a chosen pairing on each edge and take their union at the center. For a triangle two singleton lists cannot coincide, so at least one list is double. Preserve a double list and assign the two other lists distinct representatives. Unused vertices may have empty lists. This treats every graph on three vertices with at least one edge.

Let $a,b,c$ be the probabilities of at least one active bit in the respective classes listing only the first gate, only the second, or both. These three events and the gates are independent. Set $u=pa$, $v=qb$. The first and second tails $S,T$ of the gain satisfy

$$
 S\ge u+v-uv+cD,\qquad
 T\le uv+cpq(a+b-2ab),
$$

where $D=p(1-a)+q(1-b)-pq(1-ab)$. Indeed the first bound counts a listed active pair. The additional probability for the double class requires an open gate but no active single-class pair. For the second bound both gates must be open and two different classes active, since there is at most one double-list vertex. The full five-bit success contains a successful four-element set as well.

If $u=1$ or $v=1$ then $S=1$ and the first comparison is immediate. Otherwise put $d=cD/((1-u)(1-v))$. This lies in $[0,1]$ by the first bound and its event interpretation. A sum of three independent bits with probabilities $u,v,d$ has first tail at most $S$ and second tail at least $T$, by the identity

$$
\begin{aligned}
 D(u+v-2uv)&-pq(a+b-2ab)(1-u)(1-v)\\
 &=p^2(1-q)a(1-a)(1-v)\\
 &\quad+q^2(1-p)b(1-b)(1-u)\ge0 .
\end{aligned}
$$

Thus the three-trial comparison, padded to five, proves the induction step. Restoring the fixed flow costs that many sure trials. The Poisson comparisons follow by increasing the trial budget.

### A coefficient proof for survival probabilities
In this proof the bits may have different probabilities. Put $z_i=p_i/(1-p_i)$ for $p_i<1$, and

$$
 H_k=\sum_{A:\,f(A)\ge k}\prod_{i\in A}z_i.
$$

It suffices to prove $H_k^2-H_{k-1}H_{k+1}$ coefficientwise nonnegative. Division by $\prod_i(1+z_i)^2$ and continuity then give the probability assertion. In a product monomial let $I$ be the set of doubled bits and $D$ the set of single bits, $d=|D|$. With the residual gain above and $j=k-f(I)$ we must show

$$
 \#\{X\subseteq D:g(X)\ge j,\ g(D\setminus X)\ge j\}
 \ \ge\
 \#\{X\subseteq D:g(X)\ge j-1,\ g(D\setminus X)\ge j+1\}.
$$

Call these counts $L,R$. If $j\le0$ the left side counts everything. For $j\ge3$ the right side needs at least $2j$ bits and is zero.

### The first index.

For $j=1$, use the complementary-set inequality for disjoint occurrence of increasing families. Here is its elementary induction in the increasing case. For two increasing families $A,B$, write $A\circ B$ for the sets containing disjoint members, one of each family. Denote their sections on a last bit by subscripts zero and one. The zero section of $A\circ B$ equals $A_0\circ B_0$ and the one section is $(A_0\circ B_1)\cup(A_1\circ B_0)$. The intersection in this union contains the zero section. Hence the total size is at most the sum of the two sizes in the union. By induction that sum is bounded by the number of $X$ in $A$ with complement in $B$, on splitting according to the last bit. The empty ground set gives equality. Take both families equal to the positive-gain event. Disjoint residual witnesses imply $R\le L$.

### Balancing two flows.

For $j=2$, a nonzero $R$ requires $d=4$ or $5$. It always implies $L\ge2$. Indeed take the two flows for a partition counted by $R$ with exact values $f(I)+1$ and $f(I)+3$, using path deletion if necessary. Add their arc flows, cancel opposite directions on undirected edges and call the resulting integral flow $b$. Split $b$ into two flows of value $f(I)+2$, respecting on each oriented arc the lower and upper bounds $\lfloor b_e/2\rfloor,\lceil b_e/2\rceil$. One such flow exists integrally because half the total is feasible. To see this directly, impose the integer value by a fixed return arc from sink to source. In the undirected support of the fractional arcs of any feasible circulation no vertex has degree one, by conservation. Push along a cycle, using the appropriate signs, until a further arc becomes integral, and repeat. The remainder has the same rounded bounds. Fixed capacities are respected and each bit of $D$ has flow at most one in the sum. Assign each used bit to its unique flow and distribute unused bits arbitrarily. Interchanging the two parts gives the second distinct partition.

### Four bits.

A triple giving three has all its pairs giving two, by unit increments. If $R\le2$ use balancing. If $R\ge3$, at least three triples give three. Every pair belongs to one of them, so $L=6\ge R$.

### Five bits.

Let $U$ be the singleton bits giving one, $P$ the pairs giving two, and $Q$ the four-element sets giving at least three whose omitted bit lies in $U$. Each pair of $P$ lies in $U$. Let $t$ be the number of triangles in $P$. Then $R\le t+|Q|$ by splitting into sizes two and three, or one and four. In particular for $R>0$ there are at least three elements of $U$. Indeed a triple giving three needs three, and a member of $Q$ needs at least two inside by three disjoint witnesses on four bits, in addition to the omitted one. For each $W\in Q$ every $i\in W\cap U$ belongs to an edge of $P$ inside $W$: fix $i$ first and use two disjoint witnesses on the other three bits, one necessarily a singleton.

Let $B$ consist of triples containing an edge of $P$ or contained in a member of $Q$. Each gives at least two by monotonicity or unit increments. Hence

$$
 L\ge L_0=2\,\#\{e\in P:D\setminus e\in B\}.
$$

For completeness the finite inequality used here is $t+|Q|\le\max(2,L_0)$. Its full enumeration is supplied in `flow_five.py`. For each $a=3,4,5$ take $U$ to be the first $a$ labels by symmetry. Iterate over all subsets of its $\binom a2$ possible pairs. Form the list of four-element sets omitting a member of $U$ and covering all their members of $U$ by internal chosen pairs. Iterate over every subset of this list as $Q$. For each, count the triples with three chosen pairs and the chosen pairs whose complements pass either test defining $B$. The three counts of families $(P,Q)$ are $27,378,14917$ respectively, with no violation. This enumerates a superset of the possible data and uses only integer comparisons. Combining this inequality with balancing proves $L\ge R$ and finishes the proof for five bits. Larger bit sets require additional comparisons.

## Limit of the argument

Pairs in either part and pairs in opposite parts cover the original terminal placements. Subdividing an edge replaces its opening probability by the product along its path, since internally disjoint replacements use disjoint bits and an internal degree-two vertex offers no alternative exit. The separate projection proof extends the last gain comparison to every fixed matching size at least two under the single-addition hypothesis. It does not yield the comparisons for arbitrary terminal networks.

## Separated events in every finite dimension

Let $A,B$ be events on a product of $d\ge2$ independent finite probability spaces. Suppose every point of $A$ differs from every point of $B$ in at least two coordinates. Write $R_d(p)$ and $U_d(p)$ for the upper tails at $d$ and $d-1$ of a binomial variable with $2d-2$ trials and success probability $p$. Then

$$
       \Pr(A)=R_d(p)\quad\Longrightarrow\quad
       \Pr(B)\le R_d(1-p)=1-U_d(p).
$$

We give a direct proof without a finite cutoff. The earlier rational interval calculations provide independent checks in small dimensions.

### Changing the trial budget.

Write $T_{n,i}(s)=\Pr(\operatorname{Bin}(n,s)\ge i)$. For $n\ge i\ge2$ consider the curve $(A,B)=(T_{n,i-1}(s),T_{n,i}(s))$. At fixed $B$, increasing $n$ can only decrease $A$. Indeed at the same parameter $s$ the point for $n+1$ differs from the old point by $s$ times the vector of masses at $i-2,i-1$ under $n$ trials. The slope of this displacement is $(n-i+2)s/((i-1)(1-s))$, also the derivative ratio for the new curve by differentiating the two tails. This slope increases with $s$ and the first coordinate increases, so the new curve is convex and the old point lies on its tangent. At fixed $A$ the new $B$ is therefore at least the old value, proving the assertion by monotonicity. Endpoints follow by continuity.

### Relation to vertex isoperimetry.

Replace each atom of a coordinate by an interval of the same probability in a partition of the unit interval, assigning endpoints consistently. The inverse images in the cube preserve both probabilities and differ in at least two coordinates across the two events. This is the axis-disjoint setting of Fernandez, Section 4, which discusses Harper's Hamming graph results and their grid hypotheses. In particular, a reduction to a weighted Hamming ball would give a different route to the bound. If a ball of the same mass has the form of at least $i$ successes out of $d$ at parameter $s$, its closed one-coordinate neighborhood requires at least $i-1$ successes. The corresponding upper bounds on the two masses are then the tails at $i$ for $s$ and $d-i+2$ for $1-s$. For $i=1$ the second event must be null. Otherwise append $d-i$ trials at the first threshold after exchanging the roles of success and failure, and $i-2$ trials at the complementary threshold, matching the fixed tail each time. The neighboring-tail monotonicity in the trial budget enlarges the allowed region. The two thresholds become $d,d$ with $2d-2$ trials. We make no priority claim for this consequence. The following proof uses neither an extremal classification nor a reduction to a particular grid.

### The scalar target.

Write $j=k+1$, $k\ge1$, $w(t)=t(1-t)$, $C_k=\binom{2k}{k}$ and $f_k(t)=kC_kw(t)^{k-1}$. Differentiating the binomial tails and cancelling successive terms gives

$$
 R_j'(t)=t f_k(t),\qquad U_j'(t)=(1-t) f_k(t),\qquad
 U_j(t)-R_j(t)=C_kw(t)^k.
$$

Let $0<u\le1/2$ and $R_j(x)=U_j(y)=u$. Then $y<x$ and $y\le1-x$, the latter by $U_j(1-x)=1-u$. In particular $w(y)\le w(x)$. Define

$$
        \lambda=\frac{w(x)^k}{w(y)^k},\qquad p=\frac1{1+\lambda}.
$$

The integrals of $t f_k(t)$ and $(1-t)f_k(t)$ from $y$ to $x$ are respectively $C_k w(y)^k$ and $C_k w(x)^k$. Thus $p$ is the mean on that interval with density proportional to $f_k$, so $y<p<x$ and $p\le1/2$. We shall prove

$$
       u-\lambda R_j(y)\ge U_{j+1}(p)-\lambda R_{j+1}(p).
$$


### A bound on the right endpoint.

We first show $x\le p+w(p)/k$. For $0<a\le1/2$ put $b=1-a$, $c=b-a$, $v=ab$ and

$$
     X=a+v/k,\qquad w(Y)=w(X)(a/b)^{1/k},\qquad 0<Y<1/2.
$$

This smaller root exists because the multiplier is strictly below one for $a<1/2$ and $X>1/2$ at $a=1/2$. We claim $R_j(X)\ge U_j(Y)$. Both sides tend to zero at the left endpoint. Comparing their derivatives with respect to $a$ reduces to

$$
     \frac ba\frac{Y}{1-X}\frac{dX}{da}\ge\frac{dY}{da}
$$

by $w(X)^k/w(Y)^k=b/a$. Logarithmic differentiation gives

$$
 \frac{1-2Y}{Y(1-Y)}\frac{dY}{da}
  =\frac{1-2X}{X(1-X)}\frac{dX}{da}+\frac{1}{kv}.
$$

Since $dX/da=(k+c)/k$, the required inequality is precisely

$$
 \frac{1-2Y}{1-Y}\ge A,\qquad
 A=\frac ab\left(\frac{1-X}{(k+c)v}+\frac{1-2X}{X}\right).
$$


### Comparison with the smaller root.

Set $C=k+c$, $V=k-a$, $J=k+b$, $K=kC$, $N=a(KV+b)$ and $D=bKJ$. Substituting $X=aJ/k$ and $1-X=bV/k$ gives

$$
        1-A=N/D,\qquad D+N=kC^2+v .
$$

As $N,D>0$, the derivative comparison is equivalent to $Y\le Y_0=N/(D+N)$. Convexity of $\operatorname{arctanh}$ on $[0,1)$ and its value zero at zero give

$$
     (a/b)^{1/k}=\exp(-2\operatorname{arctanh}(c)/k)
              \le\frac{k-c}{k+c}.
$$

For the remaining rational comparison use

$$
\begin{aligned}
 &\frac{k^2 C(D+N)^2}{vJ}\left(w(Y_0)-w(X)\frac{k-c}{C}\right)\\
 &\quad=(KV+b)k^3C^2-V(k-c)(kC^2+v)^2\\
 &\quad=Vk^2C^3c^2+kC^2b\bigl(k^2-2aV(k-c)\bigr)-V(k-c)v^2 .
\end{aligned}
$$

Indeed the first equality follows by clearing the two denominators and the second uses $k^2-(k-c)C=c^2$. Now

$$
 k^2-2aV(k-c)=ck^2+2a(bk-ac)\ge3ak/4
$$

since $b\ge1/2$, $ac=a(1-2a)\le1/8$ and $k\ge1$. The positive middle term is at least $3vk^2C^2/4$ while the subtracted term is at most $k^2v^2$ with $v\le1/4$. Thus $w(Y_0)\ge w(Y)$, implying $Y\le Y_0$ since $Y$ lies on the increasing half. Integration proves the claimed comparison along the curve.

At $a=1/2$ we have $Y=1-X$, so $R_j(X)\ge1/2$. Since $X$ increases continuously from zero, we may choose $a$ with $X=x$. Then $U_j(y)=R_j(x)\ge U_j(Y)$, giving $y\ge Y$. Both are at most $1/2$, so $p/(1-p)=w(y)^k/w(x)^k\ge a/b$ and $p\ge a$. Monotonicity of $a+w(a)/k$ on $[0,1/2]$ proves the endpoint estimate.

### The integral remainder.

After multiplication by $p$, the scalar target compares $\int_0^y(p-t)f_k(t)\,dt$ with $\int_0^p(p-t)f_{k+1}(t)\,dt$. Direct differentiation and $C_{k+1}/C_k=2(2k+1)/(k+1)$ give

$$
 f_k(t)-f_{k+1}(t)=\frac{C_k}{k+1}\frac{d^2}{dt^2}w(t)^{k+1}.
$$

Integration against $p-t$ from zero to $p$ gives $C_k w(p)^{k+1}/(k+1)$ because both the power and its first derivative vanish at zero. The omitted integral on $[y,p]$ equals $\int_p^x(t-p)f_k(t)\,dt$ by the mean identity. Write $t=p+w(p)z$. The endpoint estimate gives $z\le1/k$ and $w(t)\le w(p)(1+z)$. Hence the omitted part is at most

$$
    kC_k w(p)^{k+1}\int_0^{1/k}z(1+z)^{k-1}\,dz
      =\frac{C_k}{k+1}w(p)^{k+1}.
$$

An antiderivative is $(kz-1)(1+z)^k/(k(k+1))$. This proves the scalar target.

### Induction.

In two coordinates the projections onto each factor are disjoint between the two events. If the projection masses for the first event are $r,s$, the sum of square roots of the event probabilities is at most $\sqrt{rs}+\sqrt{(1-r)(1-s)}\le1$. In passing from $j$ to $j+1$ coordinates, deleting the first leaves disjoint projections. Interchange the events if necessary so the first projection has mass $u\le1/2$. This is legitimate because the conclusion is equivalent to $R_d^{-1}(\Pr(A))+R_d^{-1}(\Pr(B))\le1$. For $u=0$ it is immediate.

On each section at a fixed first coordinate write the probabilities as $\alpha,\beta$. By induction $\beta\le1-U_j(R_j^{-1}(\alpha))$. The function on the right is convex since its slope at $R_j(t)$ is $-(1-t)/t$. Also $\alpha\le u$ and $\beta\le1-u$. The secant from $R_j(y)$ to $R_j(x)$ has slope $-\lambda$ and left value $1-u$, so its extension bounds all sections including the region to the left. Averaging gives

$$
           \Pr(B)+\lambda\Pr(A)\le1-u+\lambda R_j(y).
$$

The scalar target bounds the right side by the minimum of $1-U_{j+1}(t)+\lambda R_{j+1}(t)$, attained at $t=p$ by differentiation. Evaluate at the parameter fitted to $\Pr(A)$ to finish the induction.

### Application to a fixed matching.

Take deterministic edges of maximum matching size $d\ge2$ and $m$ independently sampled edges, no one of which alone increases that size. The symmetric difference of a fixed maximum matching and a maximum sampled matching has at least as many disjoint augmenting paths as the gain. Each path uses a matched edge, since a direct edge between uncovered vertices is impossible. It uses at least two sampled edges by the single-addition hypothesis. A gain of $d$ therefore needs $d$ paths, each using exactly one matched edge. Assign every bit incident to an uncovered vertex to the block of the matched edge at its covered end. Assign the other bits arbitrarily. Changing one block leaves at least $d-1$ disjoint augmentations. Thus gain $d$ and gain at most $d-2$ meet the separation hypothesis. Setting $R_d(p)$ equal to the probability of gain $d$ gives probability at least $U_d(p)$ for gain at least $d-1$. This is the last gain comparison with $2d-2$ trials, hence also with $m$ trials if $m\ge2d$ by neighboring-tail monotonicity. For fewer bits the upper event is empty. The argument does not settle all lower thresholds or the unrestricted flow problem.

- [L. H. Harper, On an isoperimetric problem for Hamming graphs](https://www.sciencedirect.com/science/article/pii/S0166218X99000827)
- [V. Manuel Fernandez, On the l0 Isoperimetric Coefficient for Measurable Sets, Section 4](https://link.springer.com/article/10.1007/s00454-025-00742-5)


## Terminal trials and the matching condition

For independent unit edges, the first binomial and Poisson comparisons hold when no component of the simple graph left after removing both terminals contains a matching of size three. The number of interior vertices is unrestricted. In particular this covers $K_{4,n}$ with the two terminals in its part of size four. A terminal trial uses conditional association in the reversed graph. The proof includes the resampling argument and explains why the same probability accounting fails at an internal vertex.

[Mathematical argument](Terminal.md) / [PDF](Terminal.pdf) / [TeX](Terminal.tex) / [Exact tests](terminal.py) / [Output](terminal.txt)

Run **python -B terminal.py** in this directory with Python 3.11 or later. Keep assertions enabled. The tests use only the standard library and cover the conditional inequality, the transfer identity, the matching argument and an internal counterexample. Higher tail indices on unrestricted graphs remain outside the theorem.

## Mathematical supplements

[Binomial and Poisson comparisons for flows with six random edges](Flow-comparisons.md) / [PDF](Flow-comparisons.pdf) / [TeX](Flow-comparisons.tex)

[Coefficient expansion](cycle_check.py) / [Table](cycle-table.txt) / [Vertex-state calculation](cycle_states.py) / [Output](cycle_states.txt)

Run from this directory with Python 3.11 or newer. Keep assertions enabled.

```text
python -B cycle_check.py
python -B cycle_states.py --compare
```

For at most six independently retained unit edges with any fixed integral capacities, the two papers give survival log-concavity and the successive binomial and Poisson comparisons. The unrestricted network question remains separate.

## Further results

[The first binomial tail comparison for acyclic networks](First-tail.md) / [TeX](First-tail.tex) / [PDF](First-tail.pdf) / [Integer tests](check_tails.py) / [Expected totals](check_tails.txt) / [Flow comparisons with seven random edges](Seven-arcs.md) / [Seven-edge TeX](Seven-arcs.tex) / [Seven-edge PDF](Seven-arcs.pdf) / [Exact coefficient expansion](exit_allocation.py) / [Coefficient totals](exit_allocation.txt)

The acyclic-network result compares the first two tails and characterizes equality. The second theorem allows dependent choices within each vertex of a bipartite graph. Run `python -B check_tails.py` and `python -B exit_allocation.py` in this directory with Python 3.11 or later. The seven-edge result concerns successive binomial and Poisson comparisons. The proof of survival log-concavity with six random edges has a separate scope.

## The first comparison with cycles

The first two flow tails admit the original edge budget when each strongly connected component of the directed representation has a tree as its underlying simple graph. In particular this includes undirected networks that become forests on removal of the two terminals. The statement concerns the first comparison only.

[Proof](Forest-flow.md) / [PDF](Forest-flow.pdf) / [TeX](Forest-flow.tex) / [Exact test](forest_flow.py) / [Output](forest_flow.txt)

Run `python -B forest_flow.py` from this directory with Python 3.12 and assertions enabled.

## Cyclic components with several entries

The first binomial and Poisson comparisons also hold for the directed representation in which a component may have a single simple cycle in its underlying graph, subject to the entrance and multiplicity conditions in the paper. This includes an undirected interior made of disjoint simple cycles with arbitrary terminal spokes. The argument for transferring probability uses a single starting vertex for the active label when other labels can reach its tail. A four-arc example explains the limitation.

[Proof](Feedback.md) / [PDF](Feedback.pdf) / [TeX](Feedback.tex) / [Exact calculation](feedback.py) / [Output](feedback.txt)

Run **python -B feedback.py** in this directory with Python 3.11 or later. The calculator uses rational probabilities and tests every cut.

## Five interior vertices

For the first two tails, the binomial comparison holds with at most five interior vertices and any number of parallel unit edges. More generally, each interior strongly connected component may be a tree in the underlying simple graph or have at most five vertices and no incoming arc from another interior component. The proof uses the number of vertices without a start. It does not decide higher thresholds.

[Proof](Five-vertices.md) / [Paper](Five-vertices.pdf) / [TeX](Five-vertices.tex) / [Cut calculation](vertices.py) / [Results](vertices.txt)

Run **python -B vertices.py** with Python 3.11 or later and assertions enabled. The examples include unequal retention probabilities, mixed orientations, parallel edges and a downstream tree.

## The first comparison with three interior hubs

Delete the terminals. If each component of the remaining graph has a vertex cover of size at most three, the first binomial and Poisson comparisons hold with arbitrary edge multiplicities and orientations. The two labels with several exit tails must be treated as soon as they arise. A path that uses a particular exit under a different label then meets both tails of the newly grown label. Exchanging paths at a common vertex works even when parallel arcs remain.

[Proof](Hubs.md) / [Paper](Hubs.pdf) / [TeX](Hubs.tex) / [Cut and path calculations](bundles.py) / [Output](bundles.txt) / [Terminal calculation](terminal.py) / [Output](terminal.txt)

Run **python -B bundles.py** and **python -B terminal.py** with Python 3.11 or later and assertions enabled. The first seven networks have up to 48 edges, with a separate path enumeration on the three smallest. The program also checks the branch criterion on all six-vertex graphs and compares cuts with paths for two networks of triangles. The theorem concerns the comparison at threshold two. It places no restriction on the multiplicities.

## Paths between branch vertices

A component may instead have no two vertex-disjoint paths each joining two distinct vertices of interior degree at least three. For example, arbitrarily many triangles can be attached to a common centre by one edge each. Interior degree refers to distinct neighbours after deleting the terminals. The [proof and exact tests](Hubs.md) cover mixtures of the two types of components and retain the original trial budget.

## Removing trees before the first tail comparison

Form the simple interior by deleting the two terminals, forgetting orientations and suppressing loops and repeated edges. Iteratively remove vertices of degree at most one. The comparison at threshold two holds if each component of the remaining 2-core has a vertex cover of size at most three, has no two vertex-disjoint paths each joining two branch vertices, or satisfies the size and terminal-capacity test in the [2-core theorem](Hubs.md#reducing-the-simple-interior-graph-to-its-2-core). The network may have arbitrary terminal edges at the removed vertices. In particular the comparison holds on every simple undirected network with at most eight vertices. Higher thresholds are a separate question.

[Proof](Hubs.pdf) / [TeX](Hubs.tex) / [Checks](core_trials.py) / [Output](core_trials.txt)

Run **python -B core_trials.py** from this directory with Python 3.11 or later and assertions enabled. The program checks finite examples of the capacity inequalities and enumerates 186,624 residual patterns on six vertices.

## Cactus interiors

The first binomial and Poisson inequalities extend to cactus interiors and to successive cycle and tree attachments at single interior vertices. The conclusion concerns threshold two.

[Proof](Cycles.md) / [Notation and the label inequality](Hubs.md)

## Strict log-concavity of flow tails in Bernoulli networks

The weak log-concavity theorem is due to Cao and Xiao. We give the equality cases for finite and countable Bernoulli networks and a finite quantitative estimate. A supply inequality permits simultaneous thinning of terminal links. With no additional fixed network we obtain all fitted comparisons through eleven physical edges and the first comparison through sixteen edges. The general fitted Poisson comparison remains unresolved here.

[Detailed proof](Strict-flow.md) / [PDF](Strict-flow.pdf) / [TeX](Strict-flow.tex)

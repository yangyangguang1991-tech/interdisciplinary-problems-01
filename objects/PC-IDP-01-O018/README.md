# Threshold laws of binary network distances

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-O018 · First edition · v1.0.0

**Subject** · Probability theory

How sharply can consecutive distance tails be compared with binomial and Poisson laws? The sharp trial budget for distance and the additional two-column representation for flow have distinct proofs.

## Definition and normalization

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
Take $Z=99999/100000$. The supplied file \texttt{two-edge-cut/check.py} makes the following two rational checks, with no floating-point comparisons.
\begin{enumerate}
\item On $[0,Z]^2$ use symmetry to restrict to $z\le w$. For a rectangle $[x,y]\times[u,v]$ omit it if $x>v$. Otherwise compare $H(x,u)$ with
$L(yv)-r(y)r(v)/2$. Accept when the lower bound on the former exceeds or equals the upper bound on the latter plus $10^{-8}$. If necessary bisect the longer coordinate, taking the first on a tie. There are 376 accepted rectangles, counting boxes that meet the diagonal.
\item On $Z\le z<1$ and $0\le w\le Z$ it suffices to have $A(Z,w)\ge B(w)$, since $zw\le w$ and $H=1+zw A$. Starting with $[0,Z]$, compare $A(Z,x)$ with $B(y)$ on $[x,y]$, accepting at a certified difference of at least $10^{-7}$ and bisecting otherwise. There are nine accepted intervals. At zero use

$$
A(Z,0)=\frac{2(p_0(Z)-1/2)}{3Zp_0(Z)},\qquad
 p_0(Z)=\frac{-\log(1-Z)-Z}{Z^2},
$$

from the moment series. Exchange the two coordinates to cover the opposite strip.
\end{enumerate}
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

[Research article](../../articles/PC-IDP-01-A018/README.md) · [Problem family](../../families/PC-IDP-01-F018/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-441](../../entries/PC-IDP-01-441/README.md) | Poisson parameters inferred from distance tails | Partially Resolved |
| [PC-IDP-01-442](../../entries/PC-IDP-01-442/README.md) | A binomial comparison with an edge budget | Partially Resolved |
| [PC-IDP-01-443](../../entries/PC-IDP-01-443/README.md) | The Poisson conjecture for a facial pair | Partially Resolved |
| [PC-IDP-01-444](../../entries/PC-IDP-01-444/README.md) | All thresholds from the disconnection probability | Partially Resolved |
| [PC-IDP-01-445](../../entries/PC-IDP-01-445/README.md) | The first zero-length cluster | Partially Resolved |
| [PC-IDP-01-446](../../entries/PC-IDP-01-446/README.md) | A leaf dominates both answers to every ancestral query | Partially Resolved |
| [PC-IDP-01-447](../../entries/PC-IDP-01-447/README.md) | A three-edge warning about inspection order | Partially Resolved |
| [PC-IDP-01-448](../../entries/PC-IDP-01-448/README.md) | A stopped-subtree inequality | Partially Resolved |
| [PC-IDP-01-449](../../entries/PC-IDP-01-449/README.md) | Lowering the threshold on the residual network | Partially Resolved |
| [PC-IDP-01-450](../../entries/PC-IDP-01-450/README.md) | An exact identity for the Poisson slack | Partially Resolved |
| [PC-IDP-01-451](../../entries/PC-IDP-01-451/README.md) | A concave curve from two binomial tails | Partially Resolved |
| [PC-IDP-01-452](../../entries/PC-IDP-01-452/README.md) | The tangent obtained by adding one trial | Partially Resolved |
| [PC-IDP-01-453](../../entries/PC-IDP-01-453/README.md) | Strict decrease in the number of trials | Partially Resolved |
| [PC-IDP-01-454](../../entries/PC-IDP-01-454/README.md) | Lowering both binomial indices | Partially Resolved |
| [PC-IDP-01-455](../../entries/PC-IDP-01-455/README.md) | A convex function of the conditional probability | Partially Resolved |
| [PC-IDP-01-456](../../entries/PC-IDP-01-456/README.md) | The moving tangent at the lower endpoint | Partially Resolved |
| [PC-IDP-01-457](../../entries/PC-IDP-01-457/README.md) | Trial accounting in an adaptive exploration | Partially Resolved |
| [PC-IDP-01-458](../../entries/PC-IDP-01-458/README.md) | Comparing a leaf to an affine bound | Partially Resolved |
| [PC-IDP-01-459](../../entries/PC-IDP-01-459/README.md) | Backward induction with a shared record | Partially Resolved |
| [PC-IDP-01-460](../../entries/PC-IDP-01-460/README.md) | Sharpness at a fixed tail probability | Partially Resolved |
| [PC-IDP-01-461](../../entries/PC-IDP-01-461/README.md) | The sharp uniform binomial budget | Partially Resolved |
| [PC-IDP-01-462](../../entries/PC-IDP-01-462/README.md) | Log-concave tails without a Poisson comparison | Partially Resolved |
| [PC-IDP-01-463](../../entries/PC-IDP-01-463/README.md) | A Poisson comparison without log-concave tails | Partially Resolved |
| [PC-IDP-01-464](../../entries/PC-IDP-01-464/README.md) | Enumeration of binary distance laws | Partially Resolved |
| [PC-IDP-01-465](../../entries/PC-IDP-01-465/README.md) | Rational checks of the binomial lemmas | Partially Resolved |
| [PC-IDP-01-466](../../entries/PC-IDP-01-466/README.md) | All terminal positions on complete bipartite graphs with three hubs | Open |

# Random integer lengths and planar capacity networks

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-O017 · First edition · v1.0.0

**Subject** · Probability theory

When do hazard and boundary restrictions imply log-concavity for distances and flow values? Discrete passage times, flow capacities and boundary placement are treated separately.

## Definition and normalization

## Arrival times with increasing hazards

Let $G$ be finite, with directed or undirected edges of independent nonnegative integer lengths. Allow loops and parallel edges. Write $d(u,v)=\infty$ when no directed path exists. Let $s_e(j)=\Pr(L_e\ge j)$ and

$$
h_e(j)=1-s_e(j+1)/s_e(j),\qquad h_e(-1)=0.
$$

Take the hazard to be one once the survival probability vanishes. Assume every $h_e$ is nondecreasing. For source and target lists $(a_i),(b_j)$, allowing repetitions, and integer vectors $x=(r,t)$ define

$$
Z(x)=\Pr\{r_i+d(a_i,b_j)\ge t_j\ \text{for every }i,j\}.
$$

We prove both comparisons

$$
\begin{aligned}
 Z(x)Z(y)&\le Z(x\wedge y)Z(x\vee y),\\
 Z(x)Z(y)&\le Z(\lfloor(x+y)/2\rfloor)Z(\lceil(x+y)/2\rceil).
\end{aligned}
$$

All operations are coordinatewise. Putting all releases at zero and all deadlines at one common level gives log-concavity of the survival sequence of the shortest distance between two sets. The single-edge example shows the exact scope of this preservation rule.

### Two comparisons on a fixed graph

On a finite directed graph with independent arc states write $C(S)$ for the vertices reachable along open arcs from $S$, including $S$, and $H(S,T)=\Pr(C(S)\cap T=\varnothing)$. Conditional on avoidance of $T$, the indicators of membership in $C(S)$ are positively associated. This is Theorem 3.2 and Remark (i) of van den Berg, Häggström and Kahn. Add a supersource to cover several sources. Deterministic arcs follow by continuity after clearing denominators. For two further target sets $U,V$, both avoidance indicators are decreasing functions of the reached set, so

$$
H(S,T\cup U)H(S,T\cup V)\le H(S,T)H(S,T\cup U\cup V).
$$

Reversing all arcs yields the source comparison.

For an extra source set $U$ and target set $V$ the needed sign is reversed:

$$
H(S\cup U,T\cup V)H(S,T)\le H(S\cup U,T)H(S,T\cup V).
$$

Indeed, given $C(S)=B$ avoiding $T$, all arcs leaving $B$ are closed and the induced graph outside $B$ retains its product law. Thus the conditional probability of $U$ avoiding $T$ is the probability of $U\setminus B$ avoiding $T$ in $G-B$. This increases with $B$ by using the same configuration on the two induced graphs. It can be extended monotonically to all sets by replacing $B$ by $B\setminus T$. The indicator of $B$ avoiding $V$ decreases. Association bounds the conditional mean of their product from above by the product of their means. Requiring in addition that $U$ avoid $V$ can only decrease the left side. This proves the inequality if $H(S,T)>0$. If the factor vanishes the product inequality is immediate.

### Independent arcs for a static length

Choose an integer interval $[A,B]$ containing every time under consideration. Use vertices $(v,l)$ with deterministic waiting arcs to the next time. Set the sources to $(a_i,l)$ for $l\ge r_i$ and targets to $(b_j,l)$ for $l<t_j$. At every layer $l$ put mutually independent arcs for $e=uv$,

$$
(u,l-j)\longrightarrow(v,l),\qquad
 p_{e,l,j}=\frac{h_e(j)-h_e(j-1)}{1-h_e(j-1)},\quad 0\le j\le l-A.
$$

Omit terms whose denominator vanishes. If $u$ first appears at $\tau$, the arcs ending at layer $l$ available from $u$ have $0\le j\le l-\tau$. Their joint failure probability telescopes to $1-h_e(l-\tau)$.

To verify the joint law, start each layer with the previous arrivals and new releases. Try every edge from a reached tail to a still unreached head at most once at this layer. Include newly reached tails until closure, with a deterministic tie order. This handles zero-length cycles. In the static model earlier failed tests on an eligible edge amount to the single restriction $L_e\ge l-\tau$. Its chance of success now is $h_e(l-\tau)$. The complete history of a deterministic adaptive exploration imposes separate restrictions on the individual lengths, so the unread information retains the required conditional independence. In the layered model the current group of arcs has not yet been inspected. The transition laws therefore agree at every step. For an undirected edge a useful test can run in only one direction, chosen before its value is read. Two independent directed copies have the same law for this one simultaneous earliest-arrival vector. This assertion does not concern the joint matrix of distances computed in separate experiments.

### Lattice differences and midpoints

We have $Z=H$ on the layered graph. Increasing a release removes sources and increasing a deadline adds targets. Give each candidate in each list a separate private leaf attached by a single auxiliary arc in the requisite direction. Initially let each auxiliary probability be below one, so all avoidance probabilities are positive. The two comparisons imply nonnegative pairwise mixed differences of $\log H$ in all time coordinates. Add them over unit rectangles to compare the increments from $x\wedge y$ to $x$ with those from $y$ to $x\vee y$. Exponentiating and passing to deterministic auxiliary arcs proves the first claim.

Common translation of all times preserves $Z$. Apply the first claim to $x,y+\mathbf1$, then translate the second output back. Replace the pair by

$$
x'=x\wedge(y+\mathbf1),\qquad y'=(x-\mathbf1)\vee y.
$$

The product does not decrease, the sum stays fixed, and total absolute discrepancy decreases whenever some $x_i-y_i\ge2$. Exchange the inputs as needed. At discrepancies at most one, a final meet and join give the two rounded midpoints. This is the usual translation argument of discrete midpoint convexity.

### Strictness for zero-one lengths

Let $f(j)=\Pr(D\ge j)$ and suppose a configuration of positive probability has $D=k\ge1$. Start at layer one and test arrival before $k$. Extend the start back to zero or the deadline to $k+1$. The four avoidance probabilities are $f(k-1),f(k),f(k),f(k+1)$. In all layers make the zero-length arcs match that configuration, using the same states in both directions for each undirected edge. This event has positive probability. All necessary one-step transmissions are guaranteed. Neither extension alone reaches the targets but both together do. The last restriction in the opposite-side comparison is therefore strict. Conversely, if $f(k)=f(k+1)$, monotonicity and the established inequality give equality, including when $f(k)=0$.

## Boundary demands and the planar reduction

In a finite connected plane graph join a new hub in one face to distinct terminals $v_1,\ldots,v_s$ by disjoint spokes in clockwise order. Give the original edges independent integer capacities with log-concave tails. A directed edge carries between zero and capacity, an undirected one between the two signed capacities. Require net outflow $b_i=x_{i-1}-x_i$ at terminal $i$ with cyclic indices and zero elsewhere. We claim that feasibility of an integral flow has probability satisfying both comparisons above in $x$.

Orient spokes outward from the hub and make their flows $b_i$, allowing signed values. The augmented flow is a circulation. All circulations are differences of face heights, left minus right. Such differences telescope at vertices, the map has only constants in its kernel and Euler's formula gives the dimension of the circulation space. Integer flows yield integer heights by integration from one face. The sector between spokes $i$ and $i+1$ has prescribed height $x_i$ up to a common translation. These sectors are distinct faces since a simple path connecting the ends of any two spokes closes a separating cycle with those spokes.

Omit duals of the spokes. A directed primal edge with faces $L,R$ gives an arc $R\to L$ of length its capacity and the reverse arc of length zero. An undirected edge gives one undirected length. Consequently a height extension is feasible exactly when $x_j-x_i\le d(F_i,F_j)$ for the sector faces. Necessity follows along paths. Sufficiency follows by taking

$$
\phi(F)=\min_i\{x_i+d(F_i,F)\}
$$

on components with prescribed values and constants elsewhere. The underlying dual components are traversable both ways. Apply the arrival theorem with the same faces in both lists and both time vectors equal to $x$.

With two terminals the demand $k,-k$ is feasible exactly when the corresponding dual distance is at least $k$. Under binary capacities integral flow decomposes into edge-disjoint open paths and removable cycles. This proves the facial case of Gladkov's Conjecture 1.4, including its root comparison. [Xu Cao and Wenxuan Xiao](https://doi.org/10.5281/zenodo.25332540) prove maximum-flow tail log-concavity for independent nonnegative integer capacities with log-concave tails on general networks. Their [further paper](https://doi.org/10.5281/zenodo.25720964) covers edge-disjoint open paths on locally finite graphs. The planar argument here recovers the cofacial case. This log-concavity result alone does not give the fitted Poisson comparison. Under increasing finite exhaustion preserving cofaciality, every finite packing has a finite witness, so the weak inequalities pass to the limit. No identification with one ordinary dual distance has been made for terminals on different faces.

## Two correlated columns and a nonplanar network

The following special case does not require a planar dual. Let $(X_i,Y_i)$, $1\le i\le n$, be independent pairs in $\{0,1\}^2$. Within each pair write $(a,b,c,d)$ for the masses in order $00,10,01,11$ and assume $ad\ge bc$. Set

$$
A=\sum_i X_i,\quad B=\sum_i Y_i,\quad K=\min(A,B).
$$

We claim that $\Pr(K\ge k)$ is log-concave in $k$.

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

[Research article](../../articles/PC-IDP-01-A017/README.md) · [Problem family](../../families/PC-IDP-01-F017/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-417](../../entries/PC-IDP-01-417/README.md) | Counting paths that may share vertices | Construction reviewed |
| [PC-IDP-01-418](../../entries/PC-IDP-01-418/README.md) | A necessary input condition on edge lengths | Partially Resolved |
| [PC-IDP-01-419](../../entries/PC-IDP-01-419/README.md) | Joint thresholds on a network | Partially Resolved |
| [PC-IDP-01-420](../../entries/PC-IDP-01-420/README.md) | Minimum distance between two sets | Partially Resolved |
| [PC-IDP-01-421](../../entries/PC-IDP-01-421/README.md) | Random extension of boundary values | Partially Resolved |
| [PC-IDP-01-422](../../entries/PC-IDP-01-422/README.md) | Association conditional on failed reachability | Construction reviewed |
| [PC-IDP-01-423](../../entries/PC-IDP-01-423/README.md) | Enlarging two sets on the same side | Construction reviewed |
| [PC-IDP-01-424](../../entries/PC-IDP-01-424/README.md) | Enlarging opposite sides of a reachability test | Partially Resolved |
| [PC-IDP-01-425](../../entries/PC-IDP-01-425/README.md) | Implementing an increasing hazard by independent arcs | Partially Resolved |
| [PC-IDP-01-426](../../entries/PC-IDP-01-426/README.md) | Zero-length cycles in the layer construction | Partially Resolved |
| [PC-IDP-01-427](../../entries/PC-IDP-01-427/README.md) | One undirected length and two directed copies | Partially Resolved |
| [PC-IDP-01-428](../../entries/PC-IDP-01-428/README.md) | Zero probabilities in a lattice argument | Partially Resolved |
| [PC-IDP-01-429](../../entries/PC-IDP-01-429/README.md) | Discrete midpoints by common translation | Partially Resolved |
| [PC-IDP-01-430](../../entries/PC-IDP-01-430/README.md) | Strictness at atoms of Bernoulli distance | Partially Resolved |
| [PC-IDP-01-431](../../entries/PC-IDP-01-431/README.md) | A gap in the support of one edge | Partially Resolved |
| [PC-IDP-01-432](../../entries/PC-IDP-01-432/README.md) | Feasibility of a planar boundary flow | Partially Resolved |
| [PC-IDP-01-433](../../entries/PC-IDP-01-433/README.md) | The integral face-potential representation | Construction reviewed |
| [PC-IDP-01-434](../../entries/PC-IDP-01-434/README.md) | The two dual directions of a capacity bound | Partially Resolved |
| [PC-IDP-01-435](../../entries/PC-IDP-01-435/README.md) | Log-concavity for cofacial terminals | Partially Resolved |
| [PC-IDP-01-436](../../entries/PC-IDP-01-436/README.md) | Increasing exhaustion by plane subgraphs | Partially Resolved |
| [PC-IDP-01-437](../../entries/PC-IDP-01-437/README.md) | A three-factor consequence | Construction reviewed |
| [PC-IDP-01-438](../../entries/PC-IDP-01-438/README.md) | Why the boundary order matters | Partially Resolved |
| [PC-IDP-01-439](../../entries/PC-IDP-01-439/README.md) | A finite check of the time layers | Partially Resolved |
| [PC-IDP-01-440](../../entries/PC-IDP-01-440/README.md) | Cut constraints versus dual distances | Partially Resolved |

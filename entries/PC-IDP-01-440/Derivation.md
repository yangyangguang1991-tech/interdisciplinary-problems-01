# Cut constraints versus dual distances

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-440](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-440)

Three- and four-terminal fans give 272916 capacity and demand comparisons, allowing both directed and undirected edges.

## The cut and distance comparison counts

With $n$ spokes each of the $3^n$ height lists gives a cyclic demand. There are $64,324$ capacity patterns for the two three-spoke cases, and $1296,1944$ for the two four-spoke cases. Thus there are $27(64+324)+81(1296+1944)=272916$ comparisons of cut feasibility with the distance criterion. The $729$ and $6561$ counts in the last column instead count ordered pairs of height vectors, namely $3^{2n}$. They must not be multiplied into the feasibility count.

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

On a finite directed graph with independent arc states write $C(S)$ for the vertices reachable along open arcs from $S$, including $S$, and $H(S,T)=\Pr(C(S)\cap T=\varnothing)$. Conditional on avoidance of $T$, the indicators of membership in $C(S)$ are positively associated. This is Theorem 3.2 and Remark (i) of van den Berg, Haggstrom and Kahn. Add a supersource to cover several sources. Deterministic arcs follow by continuity after clearing denominators. For two further target sets $U,V$, both avoidance indicators are decreasing functions of the reached set, so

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

## Exact replication

Run [enumeration.py](enumeration.py) with Python 3.11 or newer and assertions enabled. The program contains the networks and exact weights. The [output](enumeration.txt) lists the separate counts.

[Manuscript](proof.md) / [References](references.md)

# Bundles and a weak added star

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-252](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-252)

Let $H$ be a fixed loopless graph with $n\ge1$ vertices and positive finite activities $z_e$, allowing parallel edges. For $0<q<1$ give an edge set $A$ probability proportional to $q^{k(A)}\prod_{e\in A}z_e$, including isolated vertices in the component count. Fix any integer girth requirement $g=g_d\ge4$ and let $d$ run through sufficiently large integers.

**Resource estimate.** At common activity $v=200\log(d)/d$ the open connectivity partition of $H$ can be represented to total variation error $O_{H,q}(v)$ on $n$ neighbors of a new center in a simple bipartite $d$-regular, $d$-vertex-connected graph of girth at least $g$. It suffices to use
$$
 a_e=\left\lceil\frac{\log(1+z_e)}{\log(1+v)}\right\rceil
$$
designated edges for label $e$, and
$$
 2(n+1)d^{20h} L\quad\text{vertices},\qquad
 h=\max(8,g+3),\quad
 L=\left\lceil d^2(1+v)^{\lceil d/2\rceil+1}\right\rceil.
$$
In particular $a_e=O_{z_e}(d/\log d)$, $L\le d^{102+o(1)}$ and the total order is $d^{O_H(g)}$. The count $a_e$ concerns the designated edges and excludes the regularizing structure.

## How many parallel copies are needed?

A bundle of $a$ edges at activity $v$ gives weight one to the empty choice and $(1+v)^a-1$ to all nonempty choices, before the component factor. The latter states induce the same partition of the endpoints. Thus replacing each edge by $a_e$ copies yields effective activity $z'_e$ satisfying
$$
 0\le z'_e-z_e\le v(1+z_e),\qquad
 \frac{a_e\log d}{d}\longrightarrow \frac{\log(1+z_e)}{200}.
$$
The same limiting count is necessary for **this bundle rule** to approximate positive $z_e$, by taking logarithms. It is no lower bound on unrelated constructions.

Join every vertex to one new vertex by one star edge of activity $v$, and write $P$ for this multigraph with $m=n+1$ vertices. The conditional opening probability of an edge is at most $v/(q+v)$, since its opening odds are $v$ or $v/q$. Thus closing all star edges changes probabilities by at most $nv/q$ and recovers the bundle law with an isolated center. The original empty state has positive mass $q^n$. More explicitly, relative to the target each edge state after aggregating the bundles has weight multiplier between one and $\prod_e(1+v(1+z_e)/z_e)=1+O_H(v)$. Its expectation is in the same interval, so normalized probabilities differ in total variation by $O_H(v)$. This applies also to the joint law of bundle nonemptiness and the partition. We next account for the cost of enforcing simplicity and the degree constraints.

## Geometry and the number of blocks

For context, [Tang and Zhang, Proposition 1.1 and Section 2](https://arxiv.org/html/2609.11578v2#S2) preserve an edge law by attaching graphs at cut vertices. Here the host must survive deletion of fewer than $d$ vertices. The approximation below uses separated attachment points and a cycle of blocks.

Use a cyclic list of $m$ main blocks and insert $L-1$ intermediate blocks after each main block. A main block represents a vertex of $P$. The $L$ interfaces before the next main block form a strip. Even when $m=2$, the two strips are separate. All blocks start with $N=d^{20h}$ vertices per side of a bipartite graph.

Here is a construction of a suitable starting block. Superpose $d$ independent uniform perfect matchings. For a specified set of $s\le N$ vertices with side sizes $x\le y$, a boundary smaller than $ds/20$ requires $k=\lceil19ds/40\rceil$ internal edges. In particular $x\ge19s/40$, $y\le21s/40$. Selecting $k$ slots on the smaller side and sampling their partners without replacement within each matching gives upper probability
$$
 \binom{dx}{k}(y/N)^k
 \le (20e)^{ds/40}(21s/(40N))^{19ds/40}
 \le e^{-ds/5}(s/N)^{19ds/40}.
$$
The binomial estimate uses $dx-k\le ds/40$ and the increasing function $(e\,dx/t)^t$ up to $t=dx$. Multiplying by $(2eN/s)^s$ for the vertex choices leaves a geometric upper bound with ratio $2e\,e^{-d/5}$ for large $d$.

A specified pattern with $t\le2h$ edges occurs with probability at most $(2d/N)^t$ by assigning each edge a matching and exposing its position, with at least $N-2h$ positions still available. This includes multiplicities. Listing the vertices of cycles of lengths from two through $h-1$ gives expected count at most $\sum_{2\le t<h}(4d)^t$. By Markov's inequality the count is at most $(4d)^{2h}$ with high probability. Two meeting cycles contain a pair sharing exactly one vertex or a cycle with a further path between two of its vertices internally disjoint from it. Such patterns with $t$ edges have $t-1$ vertices and $O(h^3)$ total length specifications. Their union bound is $O(h^3(4d)^{2h}/N)=o(1)$. Choose a realization satisfying all three estimates.

For each short cycle take one edge and switch its right endpoint with that of an auxiliary edge. The auxiliary edges can be chosen at distance at least $h$ from the short cycles and each other, since the union of forbidden balls through radius $h+1$ has size $O(h(4d)^{2h}d^{h+1})=o(N)$. The switches have distinct endpoints. In a new cycle, the segment of unchanged edges starting at an auxiliary endpoint must run at least $h$ steps to another switch position, or at least $h-1$ to its old partner because the auxiliary edge was on no short cycle. This excludes new short cycles, including parallel pairs. Regularity persists and each vertex loses at most one old incidence, leaving at least $ds/25$ edges across each specified cut.

## Slot counts and vertex cuts

Orient the star outwards. Within each bundle orient successive copies alternately in its two directions. For the incoming and outgoing counts $i_j,o_j$ at the $j$-th vertex put $t_j=\sum_{k\le j}(i_k-o_k)$ with $t_0=t_m=0$. Each bundle contributes at most one to the absolute imbalance of any prefix. Thus $|t_j|\le n+|E(H)|$ uniformly, even though the number of copies grows.

Set $w=\lceil d/2\rceil$. Across each interface of strip $j$ place $A_j=\lceil(w+t_j)/2\rceil$ edges from the preceding left side to the next right side and $B_j=A_j-t_j$ from the next left to the preceding right. Both counts are positive and the width is $w$ or $w+1$. Direct the edges of $P$ from left to right at their respective blocks. Main block $j$ needs
$$
 o_j+B_{j-1}+A_j=i_j+A_{j-1}+B_j
$$
slots on each side by the imbalance recurrence, indices taken cyclically. Each intermediate block needs the strip width on each side. These counts are $O_H(d)$ and at least $w$.

Remove one internal edge per pair of required slots. At a main block perform the first removals at a fixed center on its required side, one for each incident star edge. Make all other removals mutually distant and at distance at least $h$ from the first ones, using the ball count above. The freed vertices are called ports. The star uses the centers and every other slot is used once at its own port. Distinct ports are internally at distance at least $h-2$, by separation or by restoring a deleted edge or a deleted path of length two through the center. Thus a cycle crossing between blocks, which must contain an internal path because the external edges alone form a star and a disjoint matching, has length at least $g$. Slot restoration makes the graph simple, bipartite and $d$-regular. Internally each minimum degree is at least $d-m$ and each set of size $s\le N$ has boundary at least $ds/40$ for large $d$.

Delete at most $d-1$ vertices. A surviving internal component of size $s\le N$ had boundary size $t$ between $ds/40$ and $d(d-1)$, whence $s\le40d$. Its lost neighbors number at least $t^2/(t+s(s-1))$ by Cauchy-Schwarz, because their incidences into the component sum to $t$ and ordered pairs of distinct incidences at one neighbor total at most $s(s-1)$ by the girth. This lower bound is at least $ds/(40^2\cdot41)$, bounding $s$ absolutely. For $s\ge2$ at least $s(d-m-s+1)-\binom s2>d-1$ lost neighbors are then required, by subtracting repeated neighbors. Two isolated vertices anywhere would likewise need $2(d-m)-1>d-1$ deletions. Each block therefore has a component larger than $N$, with at most one isolated survivor in total. Each deletion destroys at most one strip edge. Two interfaces need at least $2w\ge d$ deletions to be empty. If an isolated survivor itself uses a strip edge, its $d-1$ deleted internal neighbors are all nonports and only that strip edge is lost between large components. Thus the large components remain linked around the cycle with at most one break. An isolated survivor has a surviving neighbor by its full degree, necessarily in a large component. This verifies the required vertex connectivity.

## Why polynomial length suffices

All ports of a specified block communicate internally except with probability at most
$$
 \epsilon_d=C_Hd\sum_{s\ge1}d^{2s-2}(1+v)^{-ds/40}.
$$
Indeed, failure puts a port in a component of size $s\le N$. There are $O_H(d)$ ports and at most $d^{2s-2}$ connected sets through one port, by walking around a spanning tree. Every boundary edge must be closed. The conditional opening probability is at least $v/(1+v)$, still true after partial exposure by averaging, and also when conditioning on a specified connection since that increasing event can only force opening with all other edges fixed. The first summand is $d^{-5+o(1)}$ since $d\log(1+v)=200\log d+o(1)$, and the ratio is $d^{-3+o(1)}$. Thus $\epsilon_d\le d^{-4+o(1)}$.

Condition on success in every main block at cost at most $m\epsilon_d$. Contract its port component. Other internal components have no exterior incidence and contribute common factors. In a strip sum $q^{k_0}v^{|A|}$ separately for separated and connected terminals, giving masses $U,V$, with $k_0$ counting components touching neither terminal. On gluing, terminal components are counted in the outside partition, so this is an extra edge of activity $V/U$ times a constant $U$.

Under the connected sum, each interface has both incident blocks successful with probability at least $1-2\epsilon_d$, taking the terminals as successful. For each such interface erase its open edges. The two groups of ports still communicate on their own sides and reach their own terminals by the initial and final segments of a connecting path. Thus only the terminal component splits and $k_0$ is unchanged. The image identifies the erased position as its unique empty interface. Restoring a nonempty subset of the width costs a total weight factor at most $(1+v)^{w+1}-1$. Counting all positions gives
$$
 L(1-2\epsilon_d)V\le ((1+v)^{w+1}-1)U.
$$
No union bound over the strip length occurs. With the stated $L$, each activity is at most $2d^{-2}$, so conditioning on all extra edges closed costs at most $2m/(qd^2)$ by the upper odds bound. This recovers $P$ exactly. Open paths project to walks in $P$ because the strips do not join their ends, and walks lift through the connected ports. Each conditioning changes event probabilities by at most its failure probability. Combining the costs with the original bundle and star errors proves the claimed joint approximation. Finally $(w+1)\log(1+v)=100\log d+o(1)$ gives the stated length and order estimates.

[Sources and related work](references.md)

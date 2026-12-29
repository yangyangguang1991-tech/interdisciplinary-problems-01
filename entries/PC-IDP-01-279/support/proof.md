# Connectivity margins for graphs of cycle rank at most six or with at most sixteen edges

For every fixed cluster weight strictly between zero and one, both signed connectivity margins for both marginals have nonnegative activity coefficients after clearing the squared partition sum if the ordinary cycle rank is at most six or there are at most sixteen ordinary edges.

The rank-six calculation reconstructs the range reported by Dash-bee. Path insertion generates the cores. The additional ranks use a separate edge cutoff. Two integer traversals check the untransformed polynomials against one another.

## The four margins

Take a finite multigraph $G=(V,E)$, with all isolated vertices counted. For $0<q<1$ let $h=1-q$. The probability of an edge set $A$ is proportional to $q^{k(A)}\prod_{e\in A} z_e$, where $k(A)$ counts components of $(V,A)$ and the activities $z_e$ are nonnegative. Write $Z$ for the partition sum. Two queries ask if $a,b$ are connected and if $c,d$ are connected. Query edges are formal markers and do not count toward $m=|E|$. Ordinary edges on the same endpoints are allowed. Write $X,U$ for the indicators, $x,u$ for their expectations and $w$ for the probability of both. Put $c_0=w-xu$.

The indicator $I$ is one if $a,b$ are in distinct components and $c,d$ occupy these two components in either order. Other components are immaterial. This definition handles repeated sites. Write $p$ for its mean. For $y=x,u$ put

$$
 L_y=c_0-yp,\qquad H_y=2p-h(c_0+yp).
$$

**Theorem.** Suppose that $m-|V|+k(E)\le6$ or that $m\le16$. Each of the four polynomials $Z^2L_y,Z^2H_y$ has nonnegative coefficients in the edge activities at every fixed $q$ in the stated interval.

This gives both inequalities $p\max(x,u)\le c_0$ and $hc_0\le p(2-h\max(x,u))$. With $D=p-hc_0$ and $M_y=p(1-hy)$ the two signed margins $M_y-D,M_y+D$ are $hL_y,H_y$. In particular the result covers connected ordinary graphs with at least ten vertices and at most fifteen edges, since $m-|V|+1\le6$. The edge bound also handles smaller graphs. The unrestricted connectivity question remains separate.

## Reduction in the ordinary graph

Induct on the sum of the numbers of vertices and edges. Both classes in the theorem are closed under deletion, contraction, suppression of a degree-two vertex and passage to a subgraph. For the rank assertion, a nonloop contraction preserves the rank of the cycle space and an edge deletion either preserves it or drops it by one. Each product of two probabilities below is read with denominator $Z^2$. A single probability may be multiplied by $Z/Z$. Thus an event probability or the probability of its complement contributes a polynomial with nonnegative coefficients after clearing one denominator.

**Coincidences and components.** A query with identical endpoints gives $p=c_0=0$. For two identical unordered queries one has $p=1-x$, $c_0=x(1-x)$, $L_x=0$ and $H_x=2p(1-hx)$. Here $1-hx=(1-x)+qx$. If an ordinary connected component contains all four sites, other components contribute squared partition sums. If the two queries are in different components then $p=c_0=0$. If a query is impossible across components, then $c_0=0$. A positive crossing probability would force both queries to be impossible, in which case $x=u=0$ and $H_x=H_u=2p$.

**A single common vertex.** Let two nonempty parts of an edge partition form connected subgraphs sharing only a vertex $s$. The partition sum is $Z_1Z_2/q$ since every pair of configurations loses exactly one component upon identification. The restrictions are independent. If all sites lie on one side the reduction follows immediately. If the queries are local to different sides, they are independent and a crossing would require two different components through $s$.

Suppose only the first query spans the two sides. The second is local to side one. Replace the remote endpoint of the first by $s$, and let $\alpha$ be the probability of its connection to $s$ on side two. Then $x=\alpha x_1$, $u=u_1$, $c_0=\alpha c_1$ and $p=\alpha p_1$. Indeed the remote endpoint must reach the first side for either connection of the spanning query or a crossing. For $y=u$ both margins scale by $\alpha$. For $y=x$ the lower margin is $\alpha L_{1x}+\alpha(1-\alpha)x_1p_1$ and the upper one is $\alpha H_{1x}+h\alpha(1-\alpha)x_1p_1$. All factors use at most two denominators per side. Exchange the queries if necessary.

Now both queries span the sides. The two local events on each side connect its two query endpoints separately to $s$. Write $c_i=w_i-x_iu_i$ for each local covariance. Use $x_i,u_i,w_i,c_i,p_i$ for the local quantities. In a crossing the two sites on each side must be connected to one another. If they lie in the component of $s$ the local event is the joint event, otherwise it is the local crossing. At least one side must avoid $s$. Consequently

$$
 x=x_1x_2,\quad u=u_1u_2,\quad w=w_1w_2,\quad
 p=p_1w_2+w_1p_2+p_1p_2.
$$

Using $L_x=w-x(u+p)$ and expanding gives

$$
\begin{aligned}
 L_x={}&L_{1x}w_2+x_1(u_1+p_1)L_{2x}\\
 &+x_1x_2\{(u_1-w_1)p_2+p_1(u_2-w_2)\}.
\end{aligned}
$$

For the other sign use $c_0=c_1w_2+w_1c_2-c_1c_2$. Subtracting the product terms yields

$$
\begin{aligned}
 H_x={}&w_2H_{1x}+w_1H_{2x}+(2-hx_1x_2)p_1p_2+h c_1c_2\\
 &+h x_1p_1w_2(1-x_2)+h x_2p_2w_1(1-x_1).
\end{aligned}
$$

The local covariances are $c_i=L_{ix}+x_ip_i$. Also $u_i-w_i$ is an event probability and $2-hx_1x_2=(1+q)+h[(1-x_1)+x_1(1-x_2)]$. Thus all terms have the required sign after multiplication by $Z_1^2Z_2^2/q^2$. Swapping $x,u$ proves the remaining margins.

**Edges and suppressions.** Discard loops and multiply the corresponding polynomials by $(1+z_e)^2$. Replace parallel edges of activities $a,b$ by one of activity $a+b+ab$ by summing the nonempty choices. At an unmarked vertex of degree two with distinct neighbors the states with at most one incident edge open give multiplier $q+a+b$. Opening both joins the neighbors with weight $ab$. The effective activity is $ab/(q+a+b)$. The cleared coefficient of degree $j$ in that activity is multiplied by $(ab)^j(q+a+b)^{2-j}$, nonnegative for $j=0,1,2$. These reductions leave only simple graphs without a cut vertex. Graphs on at most two vertices were covered by the degeneracies. Otherwise the minimum degree is at least two and every degree-two vertex is a query site.

**A single monomial.** The polynomials have individual degrees at most two. A missing activity deletes the edge, and a square contracts it in both copies, carrying all marks to their images. For a nonloop the number of components after contraction is the number before contraction with the edge present. Thus such coefficients follow by induction, including the cases where sites merge. Only the product of all activities to the first power remains. This concludes the structural reduction.

## Two-color coefficients

Split the edges into red and blue complements $A,B$. Let $\beta(F)=|F|-n+k(F)$ with $n=|V|$. The common factor in the two-copy weight is $q^{2n-m}$ and the remaining power is $q^\nu$ with $\nu=\beta(A)+\beta(B)$. Two cycle spaces supported on disjoint edge sets have zero intersection inside the cycle space of the graph, so $\nu\le r=m-n+1$ for a connected core. For one representative of each unordered split put

$$
 C=(X_A-X_B)(U_A-U_B),\quad P=I_A+I_B,\quad
 T_x=I_AX_B+I_BX_A,\quad T_u=I_AU_B+I_BU_A.
$$

The ordered products contributing to $Z^2c_0$ are $X_AU_A-X_AU_B$ and the term with colors reversed. Their sum is $C$. Likewise $P$ and $T_y$ account for $Z^2p$ and $Z^2py$. The four required coefficients after removal of the common positive factor are therefore

$$
 \sum q^\nu(C-T_y),\qquad
 \sum q^\nu(2P-C-T_y)+\sum q^{\nu+1}(C+T_y),\qquad y=x,u.
$$

For a sum $f(q)=\sum_j f_jq^j$ of degree at most $D_0$ compute the integers

$$
 b_k=\sum_{j=0}^k f_j {D_0-j\choose k-j}\quad(0\le k\le D_0).
$$

These are the coefficients of $(1+t)^{D_0}f(t/(1+t))$. Now $t=q/(1-q)>0$, so nonnegativity of all these integers suffices. The test uses $D_0=7$ through rank six. With at most sixteen edges a simple graph on at most six vertices has rank at most ten by the complete graph bound, and a connected graph on at least seven vertices has rank at most $16-7+1=10$. The additional tests use $D_0=11$.

## Enumeration without a graph database

Let $d$ count degree-two vertices. Every one must be marked, so $d\le4$. The inequality $2m\ge3n-d$ gives $n\le2r+2$ and $m\le3r+1$. A core which is a cycle is a triangle or a quadrilateral. Otherwise suppress all degree-two paths, remembering their lengths. The resulting kernel is a loopless connected multigraph with minimum degree three. A loop in it would have arisen from a cycle attached at a cut vertex. Parallel edges are allowed. There are at most $2r-2$ kernel vertices.

**Why insertion is exhaustive.** Start a simple core with a cycle. If vertices are missing, a component outside the current subgraph has at least two distinct neighbors in it, since a sole neighbor would be a cut vertex. Take a path between two such neighbors with interior in that component. Adding this path preserves connectivity after deletion of any vertex. After all vertices are present, add each remaining edge as a path of length one. Every addition increases the cycle rank by one. Suppressing all degree-two paths after the first addition gives two vertices joined by three edges. Thereafter the two ends of a new path are either old kernel vertices or new points in the interiors of kernel edges. Insert an edge between two distinct vertices, between a vertex and a subdivision point, or between two subdivision points. The points may be on the same old edge, in which case a parallel middle edge results. These are exactly the four cases generated by the code. The argument also proves that enough subdivisions of a previously suppressed path can always be restored. The final simple graphs undergo a separate test for connectivity after deletion of each vertex.

**Isomorphisms.** Begin with one cell of vertices. Split each cell by the sorted list of neighbor cell indices, counting multiplicity. Order the new subcells by these lists. Repeat until stable. Choose the first smallest nonsingleton cell and branch on each choice of a vertex to place first in it, refining again. At a discrete partition encode the sorted multiset of endpoint pairs with the resulting labels. Isomorphisms carry the entire search tree to the corresponding tree. Equality of two leaf encodings gives an isomorphism. The least encoding is therefore a complete invariant. Reapplying the search to a canonical kernel and retaining all labelings giving its own encoding lists its automorphisms, since the identity occurs and every automorphism transports that leaf to another such leaf.

Insert $0$ to $4$ subdivision sites with repetition on the edges. Within each parallel class sort the subdivision counts and allow at most one zero. These restrictions are exactly the symmetry of identical edges and simplicity of the expanded graph. Keep the lexicographically least assignment under the vertex automorphisms of the kernel. This works because an isomorphism of expanded graphs must carry maximal degree-two paths to such paths, and every length-preserving kernel isomorphism extends along the paths. No placement of queries is identified under this group. For each set of three or four sites containing all degree-two vertices take the three choices of common endpoint or the three pairings, respectively. Thus a core contributes

$$
 3\left\{ {n-d\choose 3-d}+{n-d\choose 4-d}\right\}
$$

queries, with out-of-range binomial coefficients zero. The two-site case has identical queries and was proved directly.

**The edge cutoff.** At ranks seven to ten retain kernels with at most $17-r$ vertices after minimal simple expansion. For $v$ kernel vertices, $e$ edges and $s$ distinct endpoint pairs the minimum size is $v+e-s$, since each extra parallel edge needs a subdivision. This lower bound never decreases under the insertions. Each split adds a vertex and can remove at most one excess parallel copy, while adding a new edge cannot reduce the excess. Also $17-r$ decreases with $r$. Hence the cutoff cannot remove an ancestor of a required kernel. Expand only up to $17-r$ vertices, which is equivalent to $m\le16$.

## A labeled count independent of kernel insertion

Here is a second way to check the coverage of the graph list. For each triple $(n,m,d)$ count simple labeled graphs with no cut vertex, connected, of minimum degree at least two, with exactly $d$ vertices of degree two. This calculation starts from arbitrary simple graphs. The mark restrictions are imposed only at the end. The formal variables $z,v,t$ count ordinary vertices, edges and vertices of degree two. We use exponential coefficients $z^n/n!$ for vertices and ordinary coefficients for $v,t$. A distinguished root is additional to the ordinary vertices.

**Counting graphs without connectivity restrictions.** Give a nonroot vertex of degree $a$ the weight

$$
 1-[a=0]-[a=1]+(t-1)[a=2].
$$

Expand the product over those vertices. Choose disjoint labeled sets prescribed to have degrees zero, one and two, and leave the rest unrestricted. The degree-zero set can be removed. Write $F(u,p,d)$ for the edge polynomial with $u$ unrestricted vertices, $p$ of degree one and $d$ of degree two. Its initial value is $(1+v)^{\binom u2}$ when $p=d=0$. Otherwise remove a prescribed vertex of degree $s=1$ or $2$ and write $p',d'$ for the remaining prescribed class sizes, before meeting any incidences. Its choice of $a$ degree-one neighbors, $b$ degree-two neighbors and $s-a-b$ unrestricted neighbors contributes

$$
 v^s {p'\choose a}{d'\choose b}{u\choose s-a-b}
 F(u,p'-a+b,d'-b).
$$

Indeed the selected degree-one neighbors have no residual degree, and the selected degree-two neighbors now require one. Sum all feasible choices. Counting the root as absent, unrestricted or separately prescribed degree one gives three series $A,G,G_1$. In the absent case every vertex is subject to the product of weights.

**Connected branches.** Let $C=G/A$ and $C_1=G_1/A$. Division removes the components away from the root by the labeled product formula. Put $R=C-1$. The branches at the root form a set. A branch here consists of one block incident to the root and the connected graphs attached at its other vertices. Hence the series $H$ of a single branch satisfies $C=\exp H$. In ordinary labeled counts, writing $C_n,H_n$ for the polynomials at $n$ other vertices, the branch containing a prescribed label gives

$$
 C_n=\sum_{k=1}^n {n-1\choose k-1}H_k C_{n-k}.
$$

One can see the decomposition by deleting the root. Each component there gives one branch. Within a branch, the maximal block through the root is a bridge if only one neighbor leads into that component. With at least two neighbors, paths between them avoiding the root put all the incident edges in a single block. Every component off this block can meet it at just one vertex, since a path between two distinct vertices could be added to enlarge the block.

A bridge branch has series $zv[R+(t-1)C_1]$. The child must already have positive degree, and it gets weight $t$ exactly when its degree was one. For a nontrivial block let $B_{kma}$ count labeled blocks with a fixed root, $k$ other vertices, $m$ edges and $a$ ordinary vertices of block-degree two. At each such vertex an empty attachment has weight $t$, while a nonempty one raises the degree above two. The corresponding choices at every higher-degree vertex have weights $1$ and $R$. Thus

$$
 H=zv[R+(t-1)C_1]+
 \sum_{k\ge2,m,a} B_{kma}\frac{z^k}{k!}v^m(t+R)^a(1+R)^{k-a}.
$$

After the bridge term is removed, determine the $B_{kma}$ in increasing $k$. The terms without attachments give exactly the coefficient to be recovered, and nonempty attachments have strictly higher vertex order. Truncation at thirteen nonroot vertices and nineteen edges preserves all target coefficients.

**Restoring the root.** For $n=k+1$, let $b_d$ count blocks with $d$ vertices of degree two including the root when it has degree two. Symmetry of the labels gives

$$
 n B_{n-1,m,d}=(n-d)b_d+(d+1)b_{d+1}.
$$

The first case has root degree greater than two, the second root degree two. Start with $b_n=(n-1)!/2$ for $m=n$ and zero otherwise, then descend. The final comparison keeps $d\le4$ and the rank or edge cutoff.

**Orbit sizes.** Each simple core on the stream contributes $n!$ divided by the size of its automorphism group. A cycle has $2n$ symmetries. Otherwise contract maximal paths with degree-two interiors and keep their lengths. Count kernel vertex automorphisms preserving the multiset of lengths at every unordered vertex pair. For each pair multiply by the factorial of the multiplicity of each length at that pair. This counts all extensions because each path has a unique map once its two endpoints and target path are prescribed. The sum agrees in every one of 131 nonempty cells, covering 1570495433749103 labeled graphs. The count on the series side is independent of the graph generator. Orbit weights on the stream side use the kernel labeling routine. Equality of totals supplements the proof of uniqueness and is insufficient on its own to preclude compensating omissions and duplications.

## Integer calculation and independent checks

The table gives the rank, the number of kernels retained before simple expansion, the number of simple cores, the number of placements on triples and on quadruples, and the number of underlying sets of sites. Rank one uses the two cycles directly. The second group tests only graphs within the edge cutoff. Its rows do not assert complete coverage of those ranks.

$$
\begin{array}{r|r|r|r|r|r}
 r&\text{kernels}&\text{cores}&\text{triples}&\text{quadruples}&\text{sets}\\ \hline
1&0&2&3&3&2\\
2&1&6&12&24&12\\
3&4&50&126&327&151\\
4&17&569&1428&4959&2129\\
5&118&9807&20697&96453&39050\\
6&1198&215976&385923&2272881&886268\\ \hline
7&6114&75638&1436346&4114452&1850266\\
8&6314&17782&1045599&2041362&1028987\\
9&886&1153&115782&160410&92064\\
10&20&21&1980&2010&1330
\end{array}
$$

The first group has 226410 cores and 2782836 placements. The second adds 94594 cores and 8917941 placements. The reader of the list verifies simplicity, the degrees, connectivity after vertex removal, the number and membership of the terminal sets and their distinctness within each core.

**First traversal.** Label query sites first. Eliminate the other vertices from highest to lowest label, assigning a color to every as yet unprocessed incident edge. In each color store the partition on retained vertices using the minimum live member as representative. Joining two different classes replaces the larger representative throughout by the smaller. Joining equal representatives increases $\nu$ by one, by the formula for $\beta$. Forgetting a vertex can never change the representative of any surviving vertex because the forgotten label is the largest. The two partitions and total nullity determine all future updates. Adding the multiplicities of equal states therefore preserves the four polynomials. Fix the first edge red and check that the multiplicities sum to $2^{m-1}$.

**Second traversal.** Process an independent edge order, maintaining one reversible union forest per color on the original vertices. A root holds the set of marked sites in that component. A union adds equality bits for every pair in the union of the two sets, and a redundant union increases the nullity. Backtracking restores the old root, mask and nullity. At the leaves count the two six-bit equality patterns and the sum of the two nullities. Fix one edge red, then explicitly score both color orders using $X_A(U_A-U_B)$, $I_A$ and $I_AX_B$ or $I_AU_B$. This gives 43728276380 leaves for the first list and 89000742912 for the second. The two traversals use the same generated graphs. A third check on the first four ranks recomputes ordinary components from scratch without fixing a color.

For each placement and each margin compare every coefficient in the ordinary $q$ basis before the binomial transformation. The two traversals use different aggregation and scoring rules. The four arrays include lower bounds for $x,u$ followed by upper bounds for $x,u$. All 89050752 transformed positions in the first list and 428061168 in the second are nonnegative. The output files give zero counts, sums and maxima for each margin.

**Arithmetic bounds.** Every listed core has at most nineteen edges. A state multiplicity or histogram count is at most $2^{18}$. In the direct formulas the total absolute coefficient mass per unordered coloring is at most eight, since $|C|\le1$, $P\le2$ and $T_y\le1$. Hence a transformed integer has magnitude at most $8\cdot2^{18}\binom{11}{5}$. Even multiplying this bound by the combined number of positions gives less than $2^{63}$. All coefficient and summary sums use signed 64-bit integers. The packed partitions need fourteen four-bit labels and a separate four-bit nullity. The largest possible nullity here is ten. Hashing may wrap in the unsigned word. State equality always compares both entire words.

## Attaching arbitrary networks at the tested pairs

**Extension.** The four coefficient bounds persist if one adds an arbitrary two-terminal network between the ends of either query. Only the terminals may meet the old graph. Further such attachments are allowed, with fresh interiors. In particular the ordinary edges parallel to either query can all be omitted when checking the rank or edge budget.

First add one edge between the distinct ends of the first query, with activity $z$ and $t=z/q$. Use the unnormalized masses $B,F,S,I_0,N$ of five disjoint events, respectively both tests, only the first, only the second, a crossing, and neither a success nor a crossing. In particular $B=Zw$, $I_0=Zp$, $F=Z(x-w)$ and $S=Z(u-w)$. Write $P_y=Z^2L_y$ and $Q_y=Z^2H_y$. Primes use the enlarged graph, including its own partition sum and its own marginal probabilities.

In the open contribution configurations with the first test already true receive multiplier $qt$, and all others receive $t$. The second test becomes true precisely when it was already true or there was an exact crossing. Thus the vector of masses changes by
$$
  t(qB+S+I_0,\ qF+N,\ 0,\ 0,\ 0).
$$
It follows that $Z'=Z+tA$, $Z'x'=Zx+tA$, $Z'u'=Zu+tK$ and $Z'p'=I_0$, where $A=Z-hZx$ and $K=Zu+I_0-hB$. The joint mass becomes $B+tK$. Consequently
$$
\begin{aligned}
 (Z')^2 c'_0&=Z^2c_0+t\{A(B-Zu)+Z(1-x)K\}\\
             &=(1+qt)Z^2c_0+tZ(1-x)I_0 .
\end{aligned}
$$
The quadratic terms cancel because every open configuration satisfies the first test. For the second lower margin use $Z(1-x)-K+qZu=N+qS$. Substituting gives
$$
\begin{aligned}
 P'_{x'}&=(1+qt)P_x, & Q'_{x'}&=(1+qt)Q_x,\\
 P'_{u'}&=(1+qt)P_u+tI_0(N+qS), &
 Q'_{u'}&=(1+qt)Q_u+htI_0(N+qS).
\end{aligned}
$$
For the upper identities one can also use $Q_y+hP_y=2I_0(Z-hZy)$. Every mass is an activity polynomial with nonnegative coefficients. Interchanging the queries covers the other edge. Coincident ends give a loop and simply multiply the cleared margins by $(1+z)^2$.

For a two-terminal network let $A_0$ be its sum over separated states with weight $q^{k-2}$ times the activity monomial, and $A_1$ its sum over joined states with weight $q^{k-1}$ times that monomial. In each case these powers count exactly the components disjoint from the terminals. Gluing a separated state keeps the old terminal partition. Gluing a joined state merges the two old components if distinct. Hence the new masses are $A_0$ times the single-edge masses at $z=A_1/A_0$. The empty state makes $A_0$ nonzero. Clearing the two denominators replaces $1+qt$ by $A_0^2+A_0A_1$ and the extra factor $t$ by $A_0A_1/q$. Both replacements preserve coefficient signs. This also proves the assertion under iteration. For terminals identified in the host the attachment meets it at one vertex and contributes a common partition factor.

**Replacing ordinary edges.** The same two masses give a further extension. Take any ordinary edge of the original graph and replace it by a network whose interior is disjoint from the host and contains no tested vertices. The network may contain arbitrarily many cycles. Write the old cleared margin as $\sum_{i=0}^2 f_i z^i$ in that edge activity. The new cleared margin is exactly
$$
                  A_0^2 f_0+A_0A_1 f_1+A_1^2 f_2 .
$$
Indeed the terminal partition seen by the host depends only on whether the two ends are joined. Multiplying the effective substitution by $A_0^2$ therefore gives the displayed polynomial. Nonnegative activity coefficients are preserved. This applies independently at every ordinary edge and in combination with the two attachments above. In particular the size budget can be imposed on the host before any of these replacements.

**A preserved sign.** For $J_0=p-hc_0$, subtract $h$ times the covariance formula from $Z'I_0$ and use $A-hZ(1-x)=qZ$. This gives
$$
             (Z')^2J'_0=(1+qt)Z^2J_0.
$$
With a whole network attached at the first query, the multiplier is $A_0(A_0+A_1)>0$. In particular a strict violation of the stronger upper bound $hc_0\le p$ persists under either attachment. When $p>0$, set $R=J_0/p$. For a single-edge attachment, $R'=(1+qt)ZR/Z'$ and $1-hx'=(1+qt)Z(1-hx)/Z'$. Thus $R/(1-hx)$ is invariant under attachments at the first query, with the symmetric statement for the second.

**Exact check.** The four margin identities and the identity for the preserved sign are homogeneous quadratics in five masses, of degree at most two in $t$ and at most three in $q$. The accompanying program evaluates twice each unit vector and the sum of every two different unit vectors. Diagonal evaluations determine the five square coefficients and pair evaluations then determine all ten mixed coefficients. Three distinct values of $t$ and four of $q$ give polynomial interpolation in both parameters.

## Consequences and attribution

The induction needs only the square-free tests on the listed cores. The coefficient bound therefore covers arbitrary parallel multiplicities and subdivisions whenever the indicated rank condition holds. For the edge condition the reduction also permits arbitrary graphs which simplify to at most sixteen edges by removing loops, combining parallel edges and suppressing unmarked degree-two vertices. The bound applies after these operations because each substitution above preserves the required coefficient signs. More generally, if two queries are fixed and all the subproblems produced by splitting at cut vertices reduce to one of the two finite classes, the same argument applies without a total rank cutoff.

The random-cluster question is associated with Conjecture 6.3 of Ciceksiz and Ravichandran. Dash-bee of TIQEN Open Mathematics reported the rank-six range, the two signed margins and the two census totals in Left to Solve board message 2701165. The report credits earlier two-copy and gluing arguments. The public board has a moving message window. The calculations here use no board files, stored representatives or external enumeration software. The generator uses path insertion and partition refinement. Matching the published counts and proving coverage gives an independent reconstruction of the stated calculation. It does not identify the external software run byte for byte. The additional tests at higher rank with at most sixteen edges are listed separately. No assertion of exclusive priority is made for either range.

The accompanying programs and expected output are in the computational appendix under rank-checks. Use Python 3.12 without optimization and PowerShell 7.4 or later on a 64-bit system with .NET 8 or later and permission to compile the included C# source. Run the replay script in that directory using the instructions there. Both traversals use exact integers. The program is a finite proof component, with the coverage argument given above.

[Companion calculations](Additional-results.md) / [Sources and related work](references.md) / [Typeset source](article.tex)

## Three-terminal coefficients and composition

The four signed margins extend to a graph formed by gluing two qualifying three-terminal networks at their roots. Apply the rank or edge budget to each side separately, before replacements. This extension uses a separate three-terminal calculation, including a choice of how to divide a deduction between two coordinates.

[Theorem and proof](Coefficient-cone.md) / [PDF](Coefficient-cone.pdf) / [TeX](Coefficient-cone.tex) / [Programs and output](cone/README.md)

## Repeated changes at the three sites

Attaching an arbitrary two-terminal network to any pair of the three sites or moving a site along a new two-terminal network preserves the coefficient inequalities with the stated allocation. The sites after the operation specify the next step. One consequence covers the last three vertices of the third power of a path of any length and the associated gluing at two roots. No global size bound applies to the resulting networks.

[Theorem and proof](Extensions.md) / [PDF](Extensions.pdf) / [TeX](Extensions.tex) / [Arithmetic](extensions.py) / [Output](extensions.txt)

Run **python -B extensions.py** with Python 3.11 or later. The 3600 equalities use polynomial interpolation. The coefficient signs and induction are proved separately.

## Unions along a common triple

When two networks share all three sites and no other vertices, the coefficient inequalities with a movable deduction are preserved. A linear test for the deduction reduces the sign calculation to 21 pairs of rays. This permits any number of stars on the same hubs. After making two such networks, identify just their two roots to obtain the stated four margins for the roots and marks.

[Proof](Three-site-unions.md) / [Paper](Three-site-unions.pdf) / [TeX](Three-site-unions.tex) / [Finite starting classes and four margins](Coefficient-cone.md)

Use Python 3.11 or later with assertions enabled. Run **python -B unions.py** for the [direct expansion](unions.py) and compare the [table](unions.txt). Run **python -B interpolate.py** for the [interpolation and partition calculations](interpolate.py) and compare the [output](interpolate.txt). Both programs use only the standard library.

## A three-vertex cover with arbitrary marks

The transfer covers arbitrarily high cycle rank and arbitrarily many edges, including every query placement on a complete bipartite graph with one part of size three. The argument is independent of the finite-core traversal.

Here a cover is a set of at most three vertices meeting every edge. There is no bound on the number of vertices outside it. The transfer and its separate reconstruction address the four margins and the three-site allocation.

[Proof](Cover.md) / [Paper](Cover.pdf) / [TeX](Cover.tex) / [Transfer](hubs.py) / [Counts](hubs.txt) / [Partition inversion](lattice.py) / [Output](lattice.txt)

Run **python -B hubs.py** and **python -B lattice.py** in this directory with Python 3.11 or later and assertions enabled. Both calculations use only the standard library. Compare their coefficient digests and the two output files. The general question beyond this class is separate.

## Four covering vertices containing the queries

When a vertex cover of at most four vertices contains all query sites, the four activity coefficient inequalities and the three-site allocation hold for every cluster weight strictly between zero and one. Direct edges, arbitrarily many exterior stars on any of the four triples or on the full cover, and two-terminal replacements are included. For three covering vertices the companion result allows arbitrary query positions. The general problem remains separate.

[Proof](Marked.md) / [Paper](Marked.pdf) / [TeX](Marked.tex) / [Signs](marked.py) / [Output](marked.txt) / [Refinement sums](spectra.py) / [Output](spectra.txt)

Run **python -B marked.py** and **python -B spectra.py** in this directory with Python 3.11 or later and assertions enabled. The first calculation tests 8,709,120 polynomials on 1,134 product columns. The second compares every column with a product formula for its 225 cumulative sums and checks the single-edge maps and query weights. The paper explains the two distinct roles of these programs.

## One exterior query site

A vertex cover of size at most four may miss one distinct query site. At cluster weight $0<q<1$, all four coefficient inequalities still hold. For three sites the adjusted sum is at least $(2-q)z$ and the allocation constant improves to $4-q$. The stronger sum bound also holds with arbitrary site placements on a graph with a three-vertex cover. The example on $K_{2,3}$ shows first-order sharpness for the sum bound as $q$ tends to zero. The host graph must meet the cover hypotheses before any two-terminal replacements.

Read [Theorem 3 and its proof](Marked.md#a-single-marked-vertex-outside-the-cover) or the [paper](Marked.pdf) with its [source](Marked.tex). Run **python -B linear.py**, **python -B exterior.py** and **python -B scorecheck.py** with Python 3.11 or later in this directory. Leave assertions enabled. The calculation uses the local transfer modules and tests 115,240,320 signs for the exterior site. A separate implementation compares 345,600 score vectors.

[Linear tests](linear.py) / [Output](linear.txt) / [Exterior site](exterior.py) / [Output](exterior.txt) / [Score check](scorecheck.py) / [Output](scorecheck.txt)

The finite traversal uses the [rank-checks directory](rank-checks/README.md) supplied alongside this proof.

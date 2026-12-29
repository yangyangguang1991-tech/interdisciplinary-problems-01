# Essential operations at the boundary

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-274](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-274)

## Statement

Given the finite core comparisons with at most fifteen interior edges or at most nine interior endpoints, the structural induction gives both bounds when a common cycle exists and every specified weak deletion or strong contraction destroys all common cycles of the probes.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Composition and coefficient tests

For a two-terminal replacement with isolated-network masses $S$ for separation and $T$ for connection, attachment multiplies weights by $S/q^2$ and inserts a virtual edge of activity $qT/S$. Indeed separation removes two components on identification. Connection removes one when the host is already connected at the terminals and two otherwise. Parallel bundles have effective activity $\prod(1+z_e)-1$ by summing nonempty configurations.

Glue two blocks on a pair of vertices tested in both. Denote their interface probabilities by $u,v$, their exterior probabilities by $x,y$, their crossing probabilities by $p_1,p_2$ and their covariances by $c_1,c_2$. Put $K=1-huv$, $D_i=p_i-hc_i$. Under the product law the gluing density is $(1-hUV)/K$ for interface indicators $U,V$. The new first event is $X+I_1 V$ and the second $Y+I_2 U$. Here crossing in a block means the exterior components are distinct and each touches one interface vertex. This also shows that the new exact crossing requires both old crossings. Consequently

$$
x'=x+vD_1/K,\quad y'=y+uD_2/K,\quad p'=p_1p_2/K .
$$

For the product event multiply the two indicator formulas, using $I_1U=I_2V=0$. Its expectation after gluing, times $K$, is

$$
xy-h(xu+c_1)(yv+c_2)+p_1(yv+c_2)+p_2(xu+c_1).
$$

Subtract the product of the marginals to obtain $K^2(p'-hc')=D_1D_2$. Thus $R'=R_1R_2/K$ where defined. Under both local ratio bounds $\lvert R_i\rvert\le K$, hence $\lvert R'\rvert\le\min_i\lvert R_i\rvert$. For fixed $q<1$, if $\lvert R'\rvert\to1$ then $u,v\to0$. The stronger normalized comparison additionally needs a bound on the new exterior margins.

## Scale separation and a sparse limit

For $m$ ordinary edges put $w=z/q$, $c_0=q^5/4$, $\lambda=c_0^{m+1}q^{4m}/(6\cdot8^m)$ and $\delta_0=1$, $\delta_{j+1}=\lambda\delta_j^{5m}$. Call an edge free if $\min(w,w^{-1})>\delta_{m+1}$. Among $m+1$ intervals $(\delta_{j+1},\delta_j]$ one is empty. With $a=\delta_j$ the remaining coordinates are either interior or at most $\epsilon=\lambda a^{5m}$ after inversion of large ones. The proposed leading estimate $L_0=c_0^{m+1}q^{4m}a^{3m}/2^m$ and coefficient norm bound $3\cdot4^m a^{-2m}$ satisfy the exact identity $3\cdot4^m a^{-2m}\epsilon=L_0/2$. This controls terms with an extra small factor once the leading estimates are supplied for every minimal support. The structural reduction and finite core coverage are independent requirements.

## The finite core and the mixed boundary argument

Use $u,v$ for the marginals, $C$ for covariance, $p$ for exact crossing and $R=1-hC/p$ when $p>0$. The following argument identifies two dependencies of the boundary claim. The incident case uses the cited target and adjacent-edge comparisons. The small graph case uses the finite four-terminal calculation through nine vertices. Both are needed in addition to the ten- and eleven-vertex enumeration.

**Free weights and an essential subproblem.** 
Scale ordinary weights by $w_i=z_i/q$. The equivalent law has mass $q^{|A|-r(A)}w_A$ with graphic rank $r$. Use the thresholds from the scale-separation section and a vacant interval $(\epsilon,a]$. The elements with $\min(w_i,1/w_i)>a$ are the interior parameters. For the others the designated operations are weak deletion ($w_i\le\epsilon$) and strong contraction ($1/w_i\le\epsilon$). Suppose first there is a common cycle of the two additional test edges and every designated operation destroys all such cycles. Then every crossing must include every weak element and omit every strong one, since a violation gives a crossing surviving the corresponding operation. We seek

$$
|R|\le1-h\max(u,v),\qquad
 (1-|R|)/h\ge q^m\prod_{i\ {\rm not\ weak}}\frac{z_i}{1+z_i}
$$

with the second inequality required only if a test is reachable using ordinary edges. In the presence of a common cycle one test is reachable exactly when both are. The two paths obtained by removing the tests connect the pairs of endpoints crosswise. The conditional opening probability of an actual edge is at least $z_i/(1+z_i)$, giving the indicated product as a lower bound on simultaneous opening of the nonweak edges.

If the probes are parallel $R=1-hu$. For $AB,AD$ let $T$ denote the all-connected probability. Hitting $\{A,B\}$ from $D$ has probability $v+p$ so the target comparison gives

$$
v+p\ge(v+p-hT)/(1-hu),\quad\text{hence}\quad C=T-uv\ge up .
$$

Exchange probes for $vp$. The incident-edge inequality gives $R\ge0$ by inserting the two probes. A three-edge cycle with two formal edges has neither probe reachable. A parallel triple with one actual edge cannot have that edge designated weak. These observations also handle the small base cases of the induction.

**Separation into pieces.** 
Restrict to the doubly connected block containing both tests. Other blocks contain no essential edges and removing them only increases the desired product bound. In a simple three-vertex-connected augmented block each ordinary edge may be deleted or contracted while retaining a common cycle. Indeed after removing another vertex the original graph is still doubly connected, and deleting the edge leaves it connected. On contracting the edge, removing its merged vertex amounts to removing two original vertices. Removing any other vertex preserves connectivity and no probe becomes a loop. Thus such a block has only interior parameters. If at most nine vertices meet interior edges, all vertices of the block are accounted for by minimum degree three. With at most fifteen actual edges, $3n\le2(15+2)$, giving $n\le11$. The core estimates below give the first bound, and opening all actual edges gives the second.

Otherwise split at two vertices with two or more edges per side and an interface path on each side. Parallel edges can form one side. When splitting at a separating pair, every component away from it touches both vertices by double connectivity. If the tests are on different sides, the earlier two-port calculation applies. Essentiality passes to each side since a remaining local crossing can be combined with a crossing on the other side. For the normalizer $K=1-hv_Lu_B$ the formula $R=R_LR_B/K$ and the nonnegative remainder in the two-port bound prove the first inequality. Both $|R_L|,|R_B|\le K$, so the result has modulus at most either. If the combined tests are reachable, some side has a reachable local test, since borrowing the other side requires a path through its interface. Apply the second estimate on that side. Its ordinary count is at most $m$ and missing factors are at most one.

If both probes are on one side replace the other by an edge with activity $q\alpha/(1-\alpha)$ for its original interface probability $\alpha$. Left operations commute with the replacement at the level of deletion and contraction. A remote essential weak edge forces the replacement to be essential weak by deleting the whole remote piece. An essential strong edge forces essential strong by contracting it. Both types cannot occur since they would impose incompatible conditions on a crossing. If neither occurs, the replacement is interior and uses only existing endpoint vertices. A remote essential strong edge must directly join the two interface vertices, since otherwise its contraction leaves an interface path. Thus whenever the replacement is nonweak there is a remote path using no weak edge. Its factor is

$$
\frac{q\alpha}{1-h\alpha}\ge q
                \prod_{i\ {\rm remote,\ not\ weak}}\frac{z_i}{1+z_i}.
$$

The reduction of at least one edge pays for this extra $q$. If the replacement is weak its factor is absent. This completes the module induction subject to the finite core inputs.

**The two larger core sizes.** 
Keep at most fifteen actual edges on at most eleven vertices with four distinct marked vertices and impose

$$
\sum_{j=0}^3(2-d_j)_+\le2(15-r)
$$

for actual degrees $d_j$ and actual edge count $r$. The augmented core satisfies the condition. Each removed edge costs at most two in the deficit. In a fixed monomial delete absent edges and contract doubled edges meeting an unmarked vertex. This does not identify two marks. Remove loops and combine parallel edges by the nonnegative substitutions already given. An unmarked isolated vertex or leaf contributes $q$ or $q+d$ respectively to the normalizer. Suppressing a degree-two vertex with incident activities $d,e$ gives activity $de/(q+d+e)$ and multiplier $q+d+e$ by summing over the two incident edges. For degree $j$ in the replacement edge the cleared factor is $(de)^j(q+d+e)^{2-j}$, nonnegative for $j\le2$. Each operation preserves the degree budget, and reduces the size or the number of edges.

For $s=6,7$ remaining interior vertices all interior degrees are at least three and every edge incident to them has exponent one. Write $k$ for their internal edge count and $l$ for their attachments. The degree budget after removing mark-to-mark edges gives $3s\le2k+l\le22$ and $3s-15\le k\le11$. Sort interior graphs by degree, quotient by degree-preserving permutations and filter by these budgets. This gives 138 and 245 interior types respectively. Assign marked neighbor sets and minimize lexicographically under the interior automorphism group and the eight permutations preserving the pair system. For each representative assign exponents zero through two to the six possible marked edges, retaining the budget. The following counts list representatives and surviving patterns.

$$
\begin{array}{c|rr|rr}
 k+l& s=6&\text{patterns}&s=7&\text{patterns}\\ \hline
9&2&1458&0&0\\10&23&15295&0&0\\11&381&147469&8&2280\\
12&4439&598683&198&13998\\13&31649&922663&2387&34943\\
14&105890&475620&9603&27947\\15&64966&64966&5446&5446\\ \hline
\text{total}&207350&2226154&17642&84614
\end{array}
$$

An independent labeled count groups degree frequencies and recurses on marked neighbor sets. It agrees with the stabilizer expansion, giving 1581554014 labeled configurations before marked edges and 12029744178 labeled exponent patterns afterwards.

In the symmetrized formula take $b=1/q=1+t$, $d=22-k_{\rm red}-k_{\rm blue}$, a nonnegative exponent here. For the two marginal choices the sums compute the coefficients of $2b^{22}Z^2(C-ap)$ and $2b^{23}Z^2(2p-h(C+ap))$ with $a=u,v$. One computation assigns complementary colors to all incident edges. Store the two marked partitions and the sum of numbers of unmarked components. Then add direct-edge contributions, combining color swaps. The two sizes visit 4498135040 incident subsets in total. The other computation uses reversible component unions and six equivalence bits on marks. It does not combine color swaps. For the first marginal it directly adds

$$
2b^d X(Y-Y'-I'),\qquad 2b^d\{2bI-tX(Y-Y'+I')\},
$$

and exchanges $X,Y$ for the other. Expand initially in $b$, then use the triangular binomial expansion to powers of $t$. The four arrays of length 24 agree in all 221833728 integer positions. The maximum is 1241790880 and no negative coefficient occurs. A bound of $8\cdot2^{15}\binom{23}{11}$ per position fits signed 64-bit arithmetic. Both procedures use the same representative generator. This calculation overlaps the cited cycle-rank-six report for connected cores on at least ten vertices, without checking that entire report.

**Passing from essential pieces to small perturbations.** 
For the original coefficient numerator $N=Z^2 C$ use the nullity normalization and divide $N$ and $P=Z^2p$ by the square of the product of the strong $w_i$. Expand only in the small exterior coordinates $x_i=w_i$ for weak and $x_i=1/w_i$ for strong. On restricting to an exterior subset $J$, the discarded weak edges are deleted and discarded strong edges $T$ contracted, with a factor $q^{2(|T|-r(T))}$. Call $J$ admissible if the two probes retain a common cycle and both connections are reachable. Otherwise the restriction of $N$ vanishes by block separation or a constant indicator. Every nonzero term of $N$ therefore contains a minimal admissible $J$ in its support. This does not apply to $P$. With queries $01,23$ and ordinary edges $02,13$ only, neither query can connect, but opening both edges gives a crossing.

If deleting a retained weak edge keeps the common cycle but loses reachability, both connection polynomials contain this variable. Their product has no linear term in it. In $Z Z_{XY}$ take one all-open and one all-closed sample within the minor. Their exterior monomial is exactly $x_J$ and their contribution is at least $q^{2m}a^{2m}$. All contributions of this product are nonnegative. Otherwise every designation is essential since contraction preserves reachability. The two restricted polynomials both contain $x_J$. A crossing paired with a sample taking precisely the retained strong edges gives coefficient at least $q^{2m}a^{2m}$ in the normalized $P$. The ratio after dividing by $x_J$ and sending the remaining exterior variables to zero is at least $q^m(qa/2)^m$ by the product estimate, since each nonweak $w_i\ge a$ and $qa/(1+qa)\ge qa/2$. Thus the coefficient in normalized $N$ is at least $L_0$ of the scale-separation argument in either case. There are at most $4^m$ ordered sample pairs with absolute total coefficient sum at most $3\cdot4^m a^{-2m}$. Assign each higher term to one contained minimal admissible support and charge its additional factor at most $\epsilon$. The exact identity for $L_0/2$ proves strict positivity when the full support is admissible. This argument depends on the indicated small-core certificate. It does not cover arbitrarily many free edges.

## Required input

The essential-operation induction has to apply to every minor used by the reduction and to both choices of the outer marginal.

## Inference and scope

A weak edge absent from a crossing sample could be deleted without destroying that crossing. Likewise a strong edge in the sample could be contracted first. Thus every crossing sample contains the weak edges and avoids the strong ones. This is a necessary support statement. The exterior interpolation isolates the remaining signed correction at the opposite state. The full ratio assertion needs the induction across separators given in the technical argument.

## Scope of the deduction

Fix the target marginal before inducting. A contraction that merges its endpoints can make the test constant. This case must be discharged separately, and the induction hypothesis must include any parallel edges or loops created before simplification. With all exterior states prescribed by crossing, division by their common product leaves a polynomial of degree at most one in each of those variables. The exact finite interpolation identifies the correction for every corner. Minors with at least one prescribed edge fixed do not alone prove the estimate at the corner opposite to all prescriptions.

## Why the structural induction terminates
On a block containing the two probes, any designated operation retaining a common cycle would contradict the essentiality premise. A simple three-connected block therefore has no designated ordinary edges by the deletion and contraction lemma. The small interior theorem applies there subject to the free budget. Otherwise a two-vertex split with at least two edges per side gives smaller pieces when the other side is replaced by one virtual link. If probes separate, a surviving local crossing can be joined to the other side, so essentiality passes to the two smaller tests. If they remain together the remote effective activity replaces its whole side. Each induction decreases the edge count, and the product and marginal remainder identities restore the two exterior bounds. The implication requires the local base cases and the stated budget preservation.

## Dependence on the inputs

If every prescribed external operation kills the common circuit, a reduction retaining that circuit must use an internal operation or a smaller interface decomposition. Strictness in a limit still requires both access estimates. Positive probability of a crossing witness at each finite stage alone gives no uniform lower bound on that probability.

## Derivation for the stated claim

Use the number of ordinary edges as induction index. An exterior edge outside the common block cannot be essential since operations there leave any cycle of the block intact. For a split with probes on opposite sides, any surviving local cycle containing the new formal interface link splices with an unchanged cycle on the other side. Thus every designated operation is still essential locally. For a split with probes together, replacing a remote path by the interface edge is reversible for common cycles. A remote designation dictates deletion or contraction of that link as described below. If there is no remote designation, the link spends one free edge in place of at least one former free edge and both endpoints occurred on the remote path. Thus both budget alternatives are hereditary. This explains why the strengthened induction applies to the smaller pieces. It requires the finite and incident inputs explicitly stated here.


[Sources and related work](references.md)

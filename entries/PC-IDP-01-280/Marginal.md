# A uniform margin at fixed cluster weight

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-280](README.md) / [Main argument](proof.md) / [Sources](references.md)

## Four coefficient inequalities with essential operations

Fix $0<q<1$, $h=1-q$, and add two formal probes to the ordinary graph. Their endpoints define connection events of means $x,y$ and covariance $c$. Write $p$ for the exact crossing probability and $D=p-hc$. Assume a common cycle of the probes exists. Designate ordinary edges as weak, strong or free. Deleting any one weak edge or contracting any one strong edge must destroy every common cycle of the two probes. These designations are structural and impose no size condition on the activities.

It suffices that the subgraph of free edges satisfy **one** of the following conditions. It has at most sixteen edges, has cycle rank at most six, or has a vertex cover of size at most three. Then all four polynomials
$$
 Z^2[p(1-hd)\pm D],\qquad d=x,y,
$$
have nonnegative coefficients in **all** ordinary activities. The minus sign gives $hZ^2(c-dp)$. The inputs for the first two alternatives and the last alternative are the [finite core theorem](support/proof.md) and the [three-cover theorem](support/Cover.md), respectively. This argument does not use a separate nine-vertex census. A nine-vertex hypothesis alone would need its own base theorem.

### The split with one probe on each side

Use the two-port identities above with old exterior means $x,y$, interface means $u,v$, crossing probabilities $p_i$, covariances $c_i$, $D_i=p_i-hc_i$ and $K=1-huv$. The sides meet only at the two interface vertices. For the first new mean $x'=x+vD_1/K$, direct substitution of $Kp'=p_1p_2$ and $K^2D'=D_1D_2$ gives
$$
\begin{aligned}
 K^2[p'(1-hx')\pm D']
 &= A_1 A_2\pm D_1D_2 + hvp_1p_2 L,\\
 A_1&=p_1(1-hx),\qquad A_2=p_2(1-hv),\\
 L&=(1-u)(1-hx)-D_1.
\end{aligned}
$$
Indeed for the first exterior and interface indicators $X,U$ and crossing indicator $I_1$,
$$
 L=\mathbb E[(1-U)(1-hX)-I_1].
$$
A crossing forces $X=U=0$, so the integrand is nonnegative in every configuration. Also
$$
 2(A_1A_2\pm D_1D_2)
 =(A_1+D_1)(A_2\pm D_2)+(A_1-D_1)(A_2\mp D_2).
$$
After multiplying by $Z_1^2Z_2^2$, this is a sum of products of the input margins. The remainder uses the four one-sample sums for $p_1,L,v,p_2$, two per side. The glued partition sum is $q^{-2}Z_1Z_2K$, so the desired cleared margin differs only by a positive constant. Exchanging the sides proves the other two inequalities.

### Why the free graph controls the induction

Induct on the number of augmented edges. Restrict to the block containing the two probes. Every other block contributes a common positive polynomial factor up to a fixed power of $q$ and cannot contain an essential operation. A block of at most three edges is covered by the finite core theorem. All edges counted in a base theorem are ordinary, excluding the two probes. In a simple three-vertex-connected block, deleting or contracting any ordinary edge leaves both probes in a common block. For deletion, removing any other vertex leaves a graph that was doubly connected before the edge deletion. For contraction, removing the merged vertex amounts to deleting two original vertices. Removing any other vertex preserves connectivity, and simplicity prevents loops on the probes. Hence all ordinary edges in this case are free, and the indicated base theorem applies.

Otherwise split the block at two vertices into sides with at least two edges each and an interface path on each side. A parallel pair can be one side. In a simple block at a separating pair each remaining component touches both separating vertices. With opposite probes, complete each side by a formal interface probe. Each local common cycle uses it and splices with a cycle on the other side. Thus all local designations remain essential. The ordinary free graphs are subgraphs of the former one. The preceding identities apply.

With both probes on one side, replace the other side by an ordinary interface link. If a remote weak edge is designated, deleting the link is essential since a common cycle avoiding it would survive deletion of that weak edge. A remote strong edge must itself join the interface vertices. Otherwise contracting it preserves an interface path between distinct vertices and hence a common cycle. Its contraction identifies the two vertices, so contracting the link is essential. These two designations cannot coexist, since any common cycle using the link would survive its contraction. A common cycle witnessing failure of essentiality for a retained designation lifts back by substituting a remote interface path whenever needed. When a retained contraction identifies the interface, the link becomes a loop and no common cycle uses it.

If the remote side has no designation, the new free link is obtained by deleting everything on that side except an interface path and contracting all but one path edge. In all cases the new free graph is a minor of the old one. None of the three budgets increases under these operations. In particular the image of a vertex cover still covers every surviving edge. Both kinds of split reduce the augmented edge count.

Finally, if $S,T$ are the remote sums for separated and connected interface states, insert the activity $qT/S$ and multiply the partition sum by $S/q^2$. This follows by counting the components lost on identification. For a squared cleared margin a term of link degree $j\le2$ thus receives the nonnegative polynomial factor $q^{j-4}T^jS^{2-j}$. This proves the full coefficient statement, without requiring a virtual edge to meet any numerical weak or strong threshold.

## A necessary and sufficient criterion for uniform slack

Assume positive crossing and essential operations as above, under one of the three free-graph hypotheses of the coefficient theorem. Fix $q$ and the positive free activities. Allow *all* positive weak and strong activities to vary independently. Let $F$ denote the free edges and $H$ the strong edges. Then
$$
 \inf (1-|R|)>0
$$
if and only if deleting all of $H$ leaves an ordinary path for at least one test. In the affirmative case one has the explicit bound
$$
 1-|R|\ \ge\ h q^m\prod_{e\in F}\frac{z_e}{1+z_e}.
$$

For each exterior pattern $S$ in the exact interpolation, first send the strong activities indexed by $S$ to zero. This deletes those edges. Every original crossing avoids them, the remaining designations stay essential, and the free graph is unchanged. The ratio is defined on this face since some crossing still has positive weight. In the affirmative case an ordinary path remains. Apply the quantitative induction there, whose split rules use only structural designations and the free-graph bounds above. Its product bound omits weak edges. Now send the other strong activities to infinity while taking the prescribed corner limits for the weak activities. All strong factors left in the bound tend to one. The remaining edge count is at most $m$. Consequently each corner value $d_S=(c_I+B_S)/p_I$ satisfies
$$
 |1-hd_S|\le1-h q^m\prod_{e\in F}\frac{z_e}{1+z_e}.
$$
The exact interpolation writes $R$ as a convex combination of these signed corner values $1-hd_S$. This proves the asserted bound even for activities far from the prescribed corners.

Conversely, if neither pair remains reachable, fix all weak activities at one and send every strong activity to zero. A crossing survives, but both test indicators vanish identically in the limit. Thus $R$ tends to one. The criterion concerns unrestricted exterior variation at fixed $q$. Even for two identical probes with a single ordinary parallel edge at fixed positive activity, $R=1-(1-q)x$ tends to one as $q$ increases to one while $x$ remains positive.

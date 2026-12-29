# Positive crossing and the reachability condition

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-276](README.md) / [Main argument](proof.md) / [Sources](references.md)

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

## Which exterior coefficients are strictly positive?

Use the notation of the exact interpolation. In addition to positive crossing suppose all designated operations are essential and the free graph has at most sixteen edges, cycle rank at most six, or a vertex cover of size at most three. The coefficient theorem for essential operations above supplies both signed bounds on all the smaller graphs. Write $I=W\cup H$ for the disjoint union of the weak and strong edges and $F$ for the free edges. Fix positive free activities. For $S\subseteq I$, put $H_S=S\cap H$ and
$$
 d_S=\frac{c_I+B_S}{p_I},\qquad
 \eta_S=q^{m-|H_S|}\prod_{e\in F}\frac{z_e}{1+z_e},
$$
where $m$ counts all ordinary edges and $z_e$ is an ordinary edge activity. Delete $H_S$ in the original graph. If an ordinary path now joins either tested pair, then
$$
 \eta_S\le d_S\le 2/h-\eta_S.
$$
Otherwise $d_S=0$. In particular the coefficient of $y_S$ in the reduced covariance numerator $Z^2c/y_I$ is positive exactly in the reachable case.

To prove this, force the prescribed states only on $H_S$, all of which are deletions. Every crossing survives these deletions, and every remaining designation is essential. The free graph is unchanged. The quantitative induction for essential operations applies at arbitrary positive activities, since its replacements use only the structural designations. Indeed the free graph remains a minor as shown above. In the terminal cases with no weak edges, opening all ordinary edges gives the required product bound. A block with at most three augmented edges and a reachable test has no weak edge. Indeed a weak edge would have to form a triangle with the probes, making both tests unreachable. In the split with separated probes use $|R'|\le\min_i|R_i|$ and note that a reachable global test either has an ordinary local path or uses the opposite interface path. In the other split a nonweak virtual link has opening lower bound $q\alpha/(1-h\alpha)$ for remote interface probability $\alpha$. This is at least $q$ times the product of the remote nonweak opening lower bounds, since then there are no remote weak edges. At least one edge is saved. If the link is weak its factor is absent, so discarding all remote factors only increases the lower bound. This proves
$$
 \frac{1-|1-hc/p|}{h}\ \ge\
 q^{m-|H_S|}\prod_{e\in F\cup(H\setminus H_S)}\frac{z_e}{1+z_e}
$$
on the deletion graph in the reachable case. A crossing provides the two crosswise paths, so reachability of either test implies reachability of both.

In the interpolation, first send the $y_e$ for $e\in H_S$ to infinity. The surviving terms are exactly the patterns containing $H_S$, and the physical ratio is the ratio in the deletion graph since its crossing probability is positive. Next send the remaining coordinates in $S$ to infinity and all others to zero. The normalized ratio $c/p$ tends to $d_S$ by the interpolation formula. Every remaining strong activity tends to infinity, proving the bounds. If there is no ordinary path, the covariance in the deletion graph is identically zero and the same limit gives zero. The coefficient asserted above equals $z_S z_I p_I d_S$, with all three prefactors positive. This order of limits avoids contracting weak edges in the free-graph argument, which could increase its cycle rank.

In particular the reduced covariance has a positive constant term precisely when a test is originally reachable. The crossing product alone always has a positive constant under the stated crossing hypothesis. For probes $01,23$ and just two weak ordinary edges $02,13$, both deletions are essential and a crossing occurs when both edges open, but neither test is reachable. Thus the stronger positivity conclusion would fail without reachability.

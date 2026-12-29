# Additional free-graph conditions in the boundary theorem

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-279](README.md) / [Argument](proof.md) / [Sources](references.md)

Fix the total number $m\ge1$ of ordinary edges and $0<q<1$. Use the vacant scale interval and notation of the mixed-boundary argument, deleting zero activities first. Its conclusion for the **covariance sign** continues to hold when the free graph has at most sixteen edges or a vertex cover of size at most three. A further sufficient condition is that the graph of interior edges has cycle rank at most six **after identifying the endpoints of every strong edge**, counting all resulting loops and parallel edges. Here interior and strong refer to the chosen vacant interval. The conclusion is strict when a common cycle exists in the augmentation and both ordinary queries are reachable. No upper bound on the unrestricted covariance is asserted.

The inputs are the [finite-core theorem](support/proof.md) and the [three-cover theorem](support/Cover.md). In the essential-operation induction the designations are structural. A virtual edge need not have a small or large numerical activity. Its designation records which operation destroys all common cycles. When a remote piece has no designated edge, an interface path in that piece reduces to a free link by deleting the other edges and contracting all but one path edge. Otherwise the remote link is designated and adds no free edge. For probes on opposite sides, the new probes add no ordinary edge. Consequently each smaller free graph is a minor of the preceding one. All three budgets are preserved. At a simple three-connected leaf every ordinary edge is free, so the indicated input applies. At a leaf of at most three augmented edges apply the finite-core theorem directly. The other induction steps and the nonweak product estimate are unchanged.

For a minimal admissible exterior support, the deleted weak edges and contracted strong edges may change the interior graph before this induction begins. Edge count cannot increase. The image of a vertex cover still meets every surviving edge, even if a contraction identified vertices not adjacent in the free graph. For the cycle-rank condition the qualification in the statement matters. On a fixed multiset of retained interior edges, identifying any two vertices cannot decrease cycle rank. Indeed the vertex count decreases by one and the component count decreases by at most one. Thus the largest cycle rank among the required identifications is bounded by that after **all** strong identifications. Ordinary minor operations thereafter cannot raise the cycle rank. A bound on the pre-identification rank alone would not justify this step.

The remaining leading-coefficient argument now applies to each support. For clarity one can also use the following larger separation parameter and recompute the free set and the vacant interval with this parameter.
$$
 \lambda_*=\frac{q^{4m}}{6\cdot 8^m},\qquad
 \delta_0=1,\qquad \delta_{j+1}=\lambda_*\delta_j^{5m}.
$$
In fact a weak deletion destroying reachability but preserving the common cycle gives a linear joint witness of weight at least $q^{2m}a^{2m}$ without a linear subtraction. Otherwise every designation is essential and the reduced crossing constant is at least $q^{2m}a^{2m}$. The positive ratio lower bound for $c/p$ follows from $(1-|R|)/h$ and is at least $q^m(qa/2)^m$. Hence either case gives the common leading bound $L_*=q^{4m}a^{3m}/2^m$. The coefficient norm estimate gives
$$
   3\cdot4^m a^{-2m}\lambda_* a^{5m}=L_*/2 .
$$
Charging each higher term once to a contained minimal support proves the sign as before. The argument uses vanishing of the **covariance numerator** on nonadmissible faces, with no matching assertion for the crossing polynomial.

# Individual limits at specified vertices with diffuse incident weights

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-364](README.md) / [Argument](proof.md) / [Sources](references.md)

Under the same cut assumptions, suppose $c>q$. Prescribe a fixed number $l$ of distinct vertices, allowed to depend on $n$. Suppose for each prescribed $i$ that
$$
 \max_j w_{ij}\le A/n,\qquad \sum_j w_{ij}\longrightarrow\lambda_i ,
$$
with $A$ fixed. Then the indicators of membership of these vertices in the largest component converge jointly to independent Bernoulli variables of respective probabilities
$$
 p_i=\frac{\exp(\lambda_i\theta)-1}{q+\exp(\lambda_i\theta)-1}.
$$
In particular $\lambda_i=c$ gives $p_i=\theta$. The choice $\lambda_i=0$ includes isolation. No bound of order $1/n$ is required for the rows of the other vertices.

### The mass seen by a deterministic row

For any deterministic subset $S$ the number of its vertices in the largest component equals $\theta |S|+o_{\Pr}(n)$. Indeed, for a fixed integer $K$, let $b_K$ be the limiting fraction of vertices in components of size at most $K$. This fraction is common to the classes. In the benchmark the corresponding count within $S$ concentrates exponentially about $b_K|S|$ at fixed proportional tolerances. Conditional on the class counts this follows by permutation symmetry and sampling without replacement within each class. Exposing the permutations one image at a time gives martingale differences bounded by two by coupling two choices through transposition.

This concentration transfers by the signed exponential tilts for bounded components. Joining two different components changes the count in $S$ by a function of the sizes and numbers in $S$ of components of size at most $K$, with one symbol for larger components. These boundedly many labels give the same cut estimate, uniformly in $S$. The largest fraction tends to $\theta>0$ and $b_K\uparrow1-\theta$, so taking $K$ large makes the fraction in other components above the cutoff arbitrarily small with high probability. This proves the assertion about $S$. Approximating the weights $n w_{ij}$ in $[0,A]$ by a fixed finite grid, applying this result to the sets of equal rounded weights and then decreasing the mesh gives
$$
 \sum_{j\in C_1} w_{ij}\ \longrightarrow\ \lambda_i\theta
 \quad\text{in probability}.
$$
This holds jointly for the fixed number of rows. All statements persist on conditioning all edges incident to prescribed vertices to be closed. The probability of that event is at least $\exp(-lA/q)$ by successive exposure. The resulting graph away from these vertices has precisely the deleted-vertex law.

### Restoring several vertices

Start these vertices isolated next to the deleted graph. Under the required law a choice of their incident edges has relative weight equal to its activity product times $q^{-r}$, where $r$ is the number of mergers. As a comparison replace $r$ by the number of nonempty bundles from a prescribed vertex to an old component, plus the number of edges among prescribed vertices that are open. This number bounds $r$ from above. The comparison measure therefore dominates the desired measure before normalization, using the same deleted law. Its total mass, also conditionally on the old graph, is between one and $\prod_e(1+w_e/q)\le\exp(lA/q)$ over the restored edges. Thus all convergence statements about the deleted graph persist under the normalized comparison law.

Conditionally on the old graph the comparison contacts are independent across vertex-component pairs. For component $C$ the contact probability is $v_i(C)/(q+v_i(C))$ with $v_i(C)=\prod_{j\in C}(1+w_{ij})-1$. This probability is at most $\sum_{j\in C}w_{ij}/q$ because
$$
 1+v_i(C)/q\le\prod_{j\in C}(1+w_{ij}/q).
$$
Hence the number of contacts is tight. The probability of an open edge between prescribed vertices is $O(1/n)$. By independence the conditional probability that two prescribed vertices both touch some old component other than the largest is at most
$$
 \binom{l}{2}(A/q)^2
       \sum_{C\ne C_1}(|C|/n)^2=o_{\Pr}(1),
$$
using the sublinear second component. Off these two exceptional events the contact graph, after collapsing each nonempty bundle to a single edge, is a forest. Only the old giant can touch more than one prescribed vertex. Thus the merger count is exact there. The comparison and desired unnormalized weights agree on this event, and their ratio in the other direction is at most one everywhere. Consequently their normalized laws differ by $o(1)$ in total variation.

By the row limit and the bound $\sum_j w_{ij}^2\le A^2/n$, the activity $v_i(C_1)$ tends to $\exp(\lambda_i\theta)-1$ in probability. The contact probabilities therefore have the asserted deterministic limits. Conditional independence gives joint convergence. In the absence of the exceptional events, a prescribed vertex missing the old giant belongs to a union of a tight number of sublinear components plus itself. This has sublinear size, so the old giant remains in the largest component and the contact tests agree with membership with probability tending to one. This proves the formula.

The row-sum condition alone cannot replace the diffuse-weight condition. In the complete benchmark, isolate a prescribed subset of $\lfloor\sqrt n\rfloor$ vertices from the remainder and give its internal pairs activity $c/(\lfloor\sqrt n\rfloor-1)$. The total absolute matrix change is $O(\sqrt n)$, maximum activity still vanishes and every prescribed row there sums to $c$. Yet no vertex in this subset can be in a component larger than $\lfloor\sqrt n\rfloor$. Its probability of belonging to the largest component tends to zero by the supercritical size law.

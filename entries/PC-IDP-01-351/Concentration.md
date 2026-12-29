# Exponential concentration under the cut perturbation

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-351](README.md) / [Argument](proof.md) / [Sources](references.md)

Keep $0<q<1$, $c>0$ and the hypotheses on $W$ and $B$ in the transfer argument. Write $n$ for the total number of vertices, $C_1,C_2$ for the largest and second largest components, using a fixed tie rule and allowing an empty second component, and $\theta$ for the benchmark giant fraction. The largest component fraction in each class and the total fraction in the second component satisfy an exponential deviation bound. In fact, for any fixed $A>0,\epsilon>0$ and arbitrary deterministic vertex weights $|a_i|\le A$,
$$
 \Pr_W\left(
 \left|\sum_{i\in C_1}a_i-\theta\sum_i a_i\right|>\epsilon n
 \ \text{or}\ |C_2|>\epsilon n\right)\le e^{-\gamma n}
$$
for some $\gamma>0$ and all sufficiently large $n$. The bound is uniform in each choice of weights. It does not assert simultaneous concentration over all choices. Class indicators give the class statement. The proof uses the benchmark concentration and the interpolation argument for small components above.

### A cut comparison with two component colors

Call components of size greater than an integer $K$ large. Let $\mathcal D_K(t)$ be the event that the large components admit a division into two collections each containing at least $tn$ vertices in total. We will show for every fixed $t>0$ that, for sufficiently large fixed $K$, this event has exponentially small probability under $W$.

First choose $K_0$ so large that $\Pr_B(\mathcal D_{K_0}(t/2))\le e^{-\delta n}$ for a fixed $\delta>0$ and all sufficiently large $n$. Indeed in the benchmark the mass above a sufficiently large cutoff is at most $(\theta+t/8)n$ except with exponentially small probability by the fixed-size frequencies and their total limiting mass $1-\theta$. If $\theta\ge t/4$, the benchmark largest component has at least $(\theta-t/8)n$ vertices with the same type of bound, leaving fewer than $tn/2$ large vertices outside it. If $\theta<t/4$ even the total mass above the cutoff is less than $tn/2$ on this event. These benchmark exponential estimates follow from independent exploration and sprinkling followed by the exact red-size conditioning, whose reciprocal cost is $\exp(o(n))$. The event $\mathcal D_K(t/2)$ decreases as $K$ increases, since extra components can always be assigned to either collection. Hence the same $\delta$ works for every $K\ge K_0$.

For a vertex set $S$, restrict the partition sum to configurations with no open edge between $S$ and $S^c$. For either activity matrix $U$, denote by $Z_S^*(U)$ the restricted sum with the following additional weight.
$$
 2^{-k_{\le K}}\exp\big\{-(tn-L_S)_+-(tn-L_{S^c})_+\big\}.
$$
Here $k_{\le K}$ is the total number of components of size at most $K$, $L_S$ is the total size of large components in $S$, and $x_+=\max(x,0)$. Define $L_{S^c}$ in the same way. For fixed $K$,
$$
 \sup_S|\log Z_S^*(W)-\log Z_S^*(B)|=o(n).
$$

To verify this, interpolate on the two diagonal blocks $S$ and $S^c$ only. Insertion of an allowed edge changes $k_{\le K}$ by at most two and the large mass in its block by at most $2K$. The multiplier after stripping the edge activity is therefore bounded by $4e^{2K}/q$. On an absent edge use this insertion multiplier, and on a present edge set it to one. As in the small-component interpolation, the derivative of the log partition sum differs from the expectation of this random multiplier by $O_{K,q}(U_{ij})$ at current activity $U_{ij}$. The total error after multiplication by $|W_{ij}-B_{ij}|$ is $o(n)$.

For each fixed configuration the two current deficits are fixed numbers. Between different components the multiplier depends only on the block and the two component sizes truncated at $K+1$. Thus the sum against $W-B$ uses boundedly many rectangles with bounded coefficients, uniformly in $S$. Within the same large component the correction from $1/q$ to one uses the same-block cut bound restricted to the union of large components. Within small components there are at most $Kn$ ordered pairs, each with discrepancy $o(1)$. This proves the comparison after integration. No count over all vertex cuts is needed at this stage.

Let $Z(U)$ be the ordinary partition function and put
$$
 T(U)=\sum_{S\subseteq V} Z_S^*(U)/Z(U).
$$
The uniform comparison and its untilted counterpart imply $T(W)\le e^{o(n)}T(B)$ by termwise comparison of positive terms. For each configuration, sets $S$ in this sum correspond precisely to colorings of its components with two colors. The choices on small components cancel the factor $2^{-k_{\le K}}$. On $\mathcal D_K(t)$ at least one coloring of the large components incurs zero deficit. Outside $\mathcal D_K(t/2)$ every such coloring incurs total deficit at least $tn/2$. There are at most $2^{n/K}$ colorings of the large components, so
$$
 \Pr_W(\mathcal D_K(t))\le T(W)
 \le e^{o(n)}2^{n/K}\left(e^{-\delta n}+e^{-tn/2}\right).
$$
Take $K\ge K_0$ with $(\log 2)/K<\min(\delta,t/2)/2$. This proves the assertion. Keeping the benchmark rate fixed before increasing $K$ is important here.

### Deterministic vertex weights

Write $b_K$ for the limiting benchmark fraction in components of size at most $K$, the same in either class. For fixed $K$ and any fixed tolerance $\eta>0$, the sum of $a_i$ on these vertices differs from $b_K\sum_i a_i$ by at most $\eta n$ except with exponentially small probability. To see this first take $a_i$ to be the indicator of a prescribed subset. In the benchmark, conditional on the counts of small-component vertices in each class, their sets are uniform by permutations within the classes. Intersection counts with the prescribed set concentrate exponentially at fixed proportional tolerances. For example, expose a random permutation of each class one image at a time. Two choices of the next image are coupled by a transposition of the remaining choices, changing the intersection count by at most two. The bounded-difference inequality for the resulting martingale gives the assertion together with benchmark concentration of the class counts.

Transfer this statistic by the two signed exponential tilts in the small-component proof. For fixed configurations its change on joining two components is determined by their sizes and prescribed-subset counts for sizes at most $K$, with one additional label for a large component. Insertion inside a component has no effect on this statistic. The number of labels and multiplier bounds are independent of the chosen subset, so the cut comparison and the two tail estimates are uniform. Approximate general $a_i$ by a fixed finite grid in $[-A,A]$ of mesh less than $\eta/4$. Summing the indicator bounds at sufficiently small fixed tolerances and allowing the two grid errors proves the weighted assertion.

If $\theta=0$, choose $K$ large enough that the total large mass is less than any prescribed positive fraction of $n$ with exponentially small failure probability. This proves both conclusions. Otherwise choose $0<t<\theta/5$ arbitrarily small and $K$ as above with $1-b_K-\theta<t$. Except with exponentially small probability the total large mass is at least $3tn$, by concentration with weights one. Outside $\mathcal D_K(t)$ one component contains all but less than $tn$ of the large mass. Indeed a component of size at least $tn$ would otherwise give a split. If they all have size below $tn$, accumulate components until reaching $tn$, giving a split since the accumulated size is below $2tn$. Thus $|C_2|\le tn+K$, and with exponentially small failure probability the weighted deviation for $C_1$ is at most $(2At+\eta)n$, using the small-component estimate. Taking $t,\eta$ sufficiently small proves the result.

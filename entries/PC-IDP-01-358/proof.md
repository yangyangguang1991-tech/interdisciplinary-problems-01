# Tilting finite component counts

The proposed comparison allows an exponential tilt of the number of components of any fixed finite type while changing log partition functions by $o(n)$.

Adding a chord within a small component can change its type without changing connectivity. Bound this contribution separately using the maximum edge activity.

## Setting

What cut control transfers a mean-field transition and what can fail at individual vertices? Cut estimates are uniform over partitions but permit exceptional individual vertices.

## A uniform derivative comparison

Let $W,B$ be symmetric nonnegative matrices with zero diagonal, maximum entry $o(1)$, total weight $O(n)$ and cut discrepancy $\Delta=o(n)$. Here $\Delta$ is the maximum absolute sum of $W-B$ over an ordered rectangle of vertex sets. On simple edge sets $A$ use the weight $q^{k(A)}\prod_{e\in A}w_e$, with $k(A)$ counting all components and $0<q<1$. Let $F=\sum_C f(C)$ with $|f|\le L$, supported on components of size at most $K$ and determined by the isomorphism type with a fixed finite class marking. Include a factor $e^{tF}$ in the partition sum $Z_t$ for fixed real $t$.

Interpolate linearly between $B$ and $W$. Inserting an absent edge $ij$ contributes the multiplier $R_{ij}=q^{-{\bf1}_{i\not\sim j}}\exp(t(F(A+ij)-F(A)))$ apart from the activity. Extend it by one on present edges. It is bounded by $D=q^{-1}e^{3|t|L}$. If the interpolated activity is $u$ and $a$ is the expectation of $R_{ij}$ under the deleted law, the logarithmic derivative with respect to $u$ is $a/(1+ua)$. Its difference from $a$ is at most $uD^2$. Replacing $a$ by the current expectation costs at most $uD(D+1)$ by conditioning on the edge. Multiplication by $|W_{ij}-B_{ij}|$ and summation gives $o(n)$ total error.

For different components, the multiplier depends only on the two rooted small-component types, using one label for all large components. Their finitely many rectangles each cost $O(\Delta)$. The default large-large value $1/q$ must change to one on pairs within the same large component. To bound this correction, assign an independent fair sign to each large component, zero elsewhere. The expected product of the assigned signs is exactly the required same-component indicator. Each signed bilinear sum is bounded by $4\Delta$ by splitting the signs. Within small components at most $Kn$ ordered pairs need correction, each at a discrepancy $o(1)$, including absent chords which could change type. All bounds hold on every fixed configuration. Taking expectations, dividing by two for unordered edges and integrating over the unit interpolation interval gives $|\log Z_t(W)-\log Z_t(B)|=o(n)$.

[Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

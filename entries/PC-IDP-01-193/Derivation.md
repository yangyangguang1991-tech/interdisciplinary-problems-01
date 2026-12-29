# Replacing one edge by a network

**PC-IDP-01-193** / Yang-Guang Yang

## Eliminating an unmarked two-terminal network

Let the inside graph and the outside graph have disjoint edges and only the vertices $s,t$ in common. Both vertices are included when counting components in either graph. Take $q>0$ and a weight $q^{k(A)}\prod_{e\in A}v_e$ on open sets, with finite nonnegative activities. Call the inside sums $S,T$ according as $s,t$ are separate or joined. The all-closed state gives $S>0$.

Start from the disjoint union and identify the two copies of $s$. This reduces the component count by one. Identifying the two copies of $t$ reduces it by one more unless $s,t$ are already connected on both sides. Thus for an outside set of mass $w$ whose ends are apart, the separated and joined inside states contribute $wS/q^2$ and $wT/q^2$. For outside ends already joined the contributions are $wS/q^2$ and $wT/q$. Replacing the inside by one ordinary edge of activity $v$ gives masses $w,wv/q$ in the first case and $w,wv$ in the second. Both lists agree after multiplication by $S/q^2$ and setting $v=qT/S$. The individual lists preserve the external terminal partition, so the identity holds for every event determined by it. The mass calculation also covers $T=0$.

For two copies the common multiplier is $S^2/q^4$. A monomial containing $v^j$, $0\le j\le2$, acquires the replacement $q^{j-4}S^{2-j}T^j$. Hence a coefficientwise inequality for an external polynomial of degree at most two in the virtual activity survives expansion into inside activities. This conclusion need not apply to events involving a vertex strictly inside the replacement.

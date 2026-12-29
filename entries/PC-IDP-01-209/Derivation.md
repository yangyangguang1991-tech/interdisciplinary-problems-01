# Disjoint paths and a separating vertex

**PC-IDP-01-209** / Yang-Guang Yang

## Separating the two connection tests

Let $X,Y$ be the path-existence indicators of two vertex pairs in a finite undirected graph. Give an open set $A$ weight $q^{k(A)}\prod_{e\in A}v_e$, with $q>0$ and finite nonnegative activities. A test with equal endpoints is constant and independent of the other. One may remove all zero-activity edges. Include paths of length zero in a linkage between the two endpoint sets.

Suppose there are no two vertex-disjoint paths between the sets. If they are disjoint, the set form of Menger's theorem gives a separator of size at most one, with endpoints allowed in the separator. To see the endpoint convention, split each vertex into an entrance and an exit linked by a unit arc. Connect the source to entrances of the first set and exits of the second set to the sink, and replace each graph edge by arcs between exits and entrances in both directions. Give every arc except the split arcs capacity three. Integral flow of value two is equivalent to two disjoint paths. A cut of capacity at most one uses only split arcs, giving the separator. For one common endpoint take it as the separator, since a path between the other endpoints avoiding it would combine with the zero-length path. Two common endpoints already provide a linkage.

No component after removal of the separator meets both remaining sets. Put components meeting the first set on one side and those meeting the second set on the other. Assign the other components arbitrarily and restore the separator vertex, if any, on both sides. Split loops at the separator arbitrarily. Every simple path joining the first pair lies in the first side because a detour in the other would revisit the separator. The second test is confined to the second side for the same reason. The component count is $k_1+k_2-\delta$ with $\delta$ the size of the separator, so the partition sum is $q^{-\delta}Z_1 Z_2$. The normalized law factors. This proves independence, including when the separator is a terminal. An exact crossing would supply two paths in different open components and is impossible here.

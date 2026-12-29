# Port conservation by a cyclic prefix sum

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-333](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-333)

## Balancing an ordered ring of blocks

Let $H$ be a fixed connected loopless multigraph on $m\ge2$ vertices with a designated spanning tree. Give each vertex one main block in a cyclic order. Give every block a left and right side, with one available slot per side for each internal edge removed. Orient tree edges from one tree color to the other and remaining edges arbitrarily. Edge tails use left slots and heads right slots. All tree incidences in any one block use its center, on the prescribed side. All other incidences use distinct noncentral ports.

Let $i_j,o_j$ be indegree and outdegree. Put $t_0=0$, $t_j=\sum_{\ell\le j}(i_\ell-o_\ell)$ so $t_m=0$. For strip $j$ from block $j$ to its cyclic successor use
$$
 w=\lceil d/2\rceil,\quad A_j=\lceil(w+t_j)/2\rceil,\quad B_j=A_j-t_j.
$$
Across each of its $L\ge2$ successive interfaces use $A_j$ edges from preceding left to next right and $B_j$ in reverse orientation. Their sum is $w$ or $w+1$ and both are positive for large $d$, as $|t_j|\le|E(H)|$. At main block $j$ the left demand minus right demand equals
$$
 o_j+B_{j-1}+A_j-i_j-A_{j-1}-B_j=o_j-i_j+t_j-t_{j-1}=0.
$$
Intermediate blocks use $A_j+B_j$ slots per side. Hence deleting exactly the common demand on each block frees the correct number of slots. Assign all strip slots to noncentral ports. Each such port has one slot, so strip edges collectively form a matching. For $m=2$ the two strips use disjoint intermediate blocks. Parallel edges of $H$ have distinct endpoint pairs in the host.

[Sources and related work](references.md)

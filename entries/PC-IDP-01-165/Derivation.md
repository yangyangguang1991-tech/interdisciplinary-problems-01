# A combinatorial majorant for a positive integral

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-165](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-165)

The graph-rank recursion gives the bound $7979151437161191787500<2^{73}$ for the auxiliary majorant.

The two blocks, the switch, the equality of the Hepp bounds, the period comparison by a square and the seventh-order coefficient are credited to [Christopher D. Long's project](https://hexagonmath.org/2612.01992v1). All estimates below use the ordered difference in that normalization.

## Graph, rank and convergence

The block has terminals $0,1,2,3$ and internal vertices $4,\ldots,9,A,B$, with $A=10,B=11$. Its edges, each written as a pair, are

$$
\begin{array}{l}
04,\ 05,\ 16,\ 19,\ 28,\ 2B,\ 37,\ 3A,\ 49,\ 4A,\\
4B,\ 59,\ 5A,\ 5B,\ 67,\ 68,\ 6B,\ 78,\ 79,\ 8A .
\end{array}
$$

Identify like terminals of two copies for the plus graph. For the minus graph first exchange labels 1 and 2 in the second copy. Delete vertex 0 in both cases. There are 19 vertices and 36 edges. Write $\Psi(x)=\sum_T\prod_{e\notin T}x_e$ over spanning trees and $\Psi_{\max}$ for the largest summand. Set any one edge variable to one and integrate $\Psi^{-2}$ over the other positive variables, with Lebesgue measure, to obtain $P$. Replacing $\Psi$ by $\Psi_{\max}$ gives $\mathcal H$. The density becomes invariant under common rescaling in logarithmic coordinates because both polynomials are homogeneous of degree 18. Changing the normalized edge is a linear change of logarithmic variables of absolute determinant one.

For transparency the following finite checks are specified as loops over sets. In the undeleted block enumerate $S\subseteq\{4,\ldots,B\}$ and $T\subseteq\{0,1,2,3\}$. For fixed $|T|=t, |S|=a$ minimize the number of edges having just one endpoint in $S\cup T$. In order $a=0,\ldots,8$ the minima are

$$
\begin{array}{c|rrrrrrrrr}
t&0&1&2&3&4&5&6&7&8\\\hline
0&0&4&6&6&8&8&10&10&8\\
1&2&4&6&6&6&6&8&8&6\\
2&4&6&6&6&6&6&6&6&4\\
3&6&8&8&6&6&6&6&4&2\\
4&8&10&10&8&8&6&6&4&0
\end{array}
$$

For each $2\le t+a+b\le18$ the sum of the entries at $(t,a),(t,b)$ is at least six. Hence the four-regular glued graph has this cut bound whenever both sides have size at least two. On the deleted graph any proper subset of $v\ge2$ vertices spans at most $2v-3$ edges. A proper edge set spanning all 19 vertices has at most 35 edges. Summing over nontrivial components proves $2r(F)>|F|$ for every nonempty proper edge set, with $r$ the graphic rank.

In a sector $x_1\le\cdots\le x_{36}$ in some edge order fix the largest variable to one and put $u_j=x_j/x_{j+1}$. Kruskal's tree has exactly $r_j$ edges among the first $j$ and minimizes the tree product. Thus its complementary monomial is maximal. In logarithmic measure the density for that monomial is $\prod_{j<36}u_j^{2r_j-j}$. Integrating gives $\prod_{j<36}(2r_j-j)^{-1}$ and proves convergence. The Hepp bounds are equal by the following bijection. In the second block the partitions of the three surviving terminals of the successive prefixes evolve by mergers, with one intermediate pair before all terminals join. There must be such a pair since adding an edge joins at most two components. For either prefix, identify the three pairs of terminal copies one pair at a time. The number of identifications reducing the component count depends only on the two induced terminal partitions. Rotate that block by the unique power of $(1\,2\,3)(6\,8\,7)(9\,B\,A)$ sending the intermediate pair to its required preimage under the switch. This preserves all induced partitions after identification, and hence all prefix ranks by counting components in the two blocks and their common terminals. The reverse operation recovers the order.

Here is a sharper bound than counting sectors. Define $f(0)=0,f(18)=36,f(r)=2r-1$ otherwise. At a prefix $(j,r)$ at most $f(r)-j$ further choices leave the rank unchanged, by applying the rank bound to its closure. Start $H(36,18)=1$. Retain states $0\le r\le\min(j,18)$ with $j\le f(r)$ and $r+36-j\ge18$. Put $V_j(s)=0$ for a missing successor, $H(j+1,s)/(2s-j-1)$ for a retained one when $j<35$, and $H(36,s)$ otherwise. Then set

$$
H(j,r)=\max_{d\in\{0,f(r)-j\}}
 \{dV_j(r)+(36-j-d)V_j(r+1)\}.
$$

True successors are retained. Maximizing an affine function over the larger interval bounds the sum over all actual choices, proving the recursion by backward induction. Exact rational arithmetic gives

$$
P_\pm\le\mathcal H_\pm\le H(0,0)
               =7979151437161191787500<2^{73}.
$$

## Why endpoint maximization gives a majorant
At a retained state let $d$ count unused edges in the closure of the prefix. The closure has the same rank, hence $d\le f(r)-j$. For every true successor of rank $s$ at a nonfinal step, $j+1\le2s-1$ by the proper-set rank bound, including the case $s=18$ since then $j+1\le35$. Thus no denominator vanishes. Missing states may be assigned zero because no edge of the actual prefix leads to one. The continuation sum is bounded by $dV_j(r)+(36-j-d)V_j(r+1)$. Its slope has fixed sign or is zero over this interval, so the endpoint recursion majorizes every continuation by induction from $(36,18)$. The integer at $(0,0)$ is a bound on the sum, with no claim that both maximizing endpoint choices are realizable by graphs.

Here is the exact recurrence evaluated without computing any period. The retained-state condition $r+36-j\ge18$ is necessary since each remaining edge can raise rank by at most one.

~~~python
from fractions import Fraction
def cap(r):
    return (0 if r == 0 else 36 if r == 18 else 2*r-1)
H = {(36,18): Fraction(1)}
for j in range(35,-1,-1):
    def value(s):
        if (j+1,s) not in H:
            return Fraction()
        return H[j+1,s] if j == 35 else H[j+1,s]/(2*s-j-1)
    for r in range(min(18,j)+1):
        if cap(r) < j or r+36-j < 18:
            continue
        H[j,r] = max(d*value(r)+(36-j-d)*value(r+1)
                     for d in (0,cap(r)-j))
assert H[0,0] == 7979151437161191787500
assert 2**73-H[0,0] == 1465581528578098639892
~~~

[Source notes and prior work](references.md)

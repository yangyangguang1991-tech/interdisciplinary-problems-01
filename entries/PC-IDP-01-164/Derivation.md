# Poles at negative odd integers

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-164](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-164)

Only negative odd poles occur in the continued Mellin transform in the indicated strip. The individual order bounds used in the strip product follow from the radial gaps.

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

## Position space and the angular functional

Write $d\mu(x)=d^4x/(2\pi^2)=r^4(dr/r)d\sigma$, with normalized surface measure on the unit three-sphere. In a deleted block put terminal $i\in\{1,2\}$ at $z$, terminal $3-i$ at the origin and terminal 3 at $b$ of unit norm. Integrate the product of $|x_u-x_v|^{-2}$ over the eight internal vertices with $d\mu$ to obtain $F_i(z,b)$.

To check the normalization, use $|x|^{-2}=\int_0^\infty e^{-a|x|^2}\,da$ on every edge of the glued graph. Ground the vertex at the origin and denote the reduced weighted Laplacian determinant by $T(a)$. Deleting the row and column at $b$ as well gives a determinant $D(a)$. Both are positive for positive conductances. There are $19-2=17$ free positions because the origin and $b$ are fixed. In each scalar coordinate the grounded Laplacian splits into the interior block of determinant $D$ and its scalar Schur complement of size $T/D$. Completing the square gives $\pi^{17/2}/\sqrt D$ per coordinate, before the factors $(2\pi^2)^{-17}$ from the measures. The Gaussian integral over 17 free four-dimensional positions is

$$
2^{-17}D(a)^{-2}\exp(-T(a)/D(a))
$$

by the Schur complement at the fixed unit vector and the elementary Gaussian integral. Set $a_e=t y_e$, fixing one $y_e=1$. The Jacobian is $t^{35}$, while $D$ and $T$ have degrees 17 and 18. Integrating $t e^{-tT(y)/D(y)}$ removes the factor $D^{-2}$ and leaves $T(y)^{-2}$. The matrix-tree identity $T(y)=(\prod y_e)\Psi(1/y)$ and inversion of each free variable give $2^{-17}P$. Nonnegative integrands justify the changes of order. Splitting into two blocks and averaging $b$ now yields, in $d\mu(z)d\sigma(b)$,

$$
\|F_i\|_2^2=2^{-17}P_+,\qquad
 \langle F_1,F_2\rangle=2^{-17}P_-,\qquad
 \|F_1-F_2\|_2^2=2^{-16}\Delta,\quad\Delta=P_+-P_- .
$$

Set $\delta=9/10$, $z=\rho a$ and

$$
M_i(s)=\int_0^\delta \rho^s\frac{d\rho}{\rho}
 \int 2(a\cdot b)F_i(\rho a,b)\,d\sigma(a)d\sigma(b),\qquad M=M_1-M_2 .
$$

This converges absolutely for $\Re s>2$ by Cauchy--Schwarz. Write $I_i$ for the integral at $s=3$ with multiplier one. The radial factor for Cauchy--Schwarz has squared norm $\int_0^\delta \rho^2\,d\rho/\rho<1$, so $I_i<2^{28}$. At $\sigma_0=65/32$ we similarly have

$$
|M(\sigma_0+it)|\le2^{-8}\sqrt{\Delta}
  \left(\frac{\delta^{2\sigma_0-4}}{2\sigma_0-4}\right)^{1/2}
 \le2^{-6}\sqrt\Delta ,
$$

since the mean of $(2a\cdot b)^2$ is one.

## Meromorphic continuation and pole orders

Sort the ten positive radii, including $\rho$ and one. Write the smaller radius divided by the larger as $t$ on an edge. After extracting the larger radius to the power $-2$, the angular factor for two positive radii is

$$
K(t;x)=(1-2tx+t^2)^{-1}=\sum_{n\ge0}t^n U_n(x),
 \qquad x=u\cdot v .
$$

Here $U_n(\cos\theta)=\sin((n+1)\theta)/\sin\theta$, $|U_n|\le n+1$. These are spherical harmonics of degree $n$ in either endpoint by the homogeneous expansion of the harmonic function $|v-x|^{-2}$ inside the unit ball. They are orthonormal for the angle measure $2\sin^2\theta\,d\theta/\pi$.

There are at most nine consecutive ratios between $\rho$ and one. The cut at such a ratio has below it a set $S$ of internal vertices and the moving vertex. With $e$ counting induced edges put $w(S)=2|S|-e(S\cup\{1,2\})$. The exponent in logarithmic radial measure is $s+2w(S)$: each internal vertex below contributes four, each edge wholly below contributes minus two, and the moving vertex contributes $s$. Enumerating the 256 sets gives $0\le w\le8$, with zeros only at sizes 0 and 8. For each sector let $J$ consist of the middle ratios smaller than $\delta$. If it is empty then $\rho\ge\delta^9$ and the contribution is entire. Otherwise the cutoff on $\rho$ holds automatically. Expand precisely the kernels spanning at least one cut in $J$. For $q\in J$ let $N_q$ sum their degrees across that cut. Its integral gives

$$
\frac{\delta^{s+2w(S)+N_q}}{s+2w(S)+N_q}.
$$

All unexpanded kernels are independent of those ratios. The change from the nine free logarithmic radii to successive logarithmic ratios is triangular on each side of the fixed unit radius with absolute determinant one.

Reflect all directions below a given cut. The multiplier changes sign, so $N_q$ must be odd. Potential poles are negative odd integers, with order at most two at $-1$. Index cuts by $|S|$. For a possible contribution at $-j$ one must have $N_q=j-2w(S)$. Distinct ratios have independent denominators, each with a simple zero, and each sector has at most one cut of any given size. Two cuts 0 and 1 cannot both contribute at one pole. Otherwise $N_0-N_1=2w(S_1)>0$. The first internal vertex has at most one angular edge coming from below. Its degree would exceed the sum of all outgoing degrees after canceling edges skipping the vertex. Orthogonality to lower degree polynomials makes the angular integral zero. For cuts 7 and 8 the last internal vertex has at most one outgoing angular edge, to terminal 3. If both cuts resonate then $N_8-N_7=2w(S_7)>0$ and the degree on that edge would exceed the total entering the vertex. This gives the same contradiction. Thus no pole has order above seven.

To justify the continuation, each expanded kernel on its sector was at least $(1+\delta)^{-2}$ before expansion. Replacing it by this constant in $I_i$ gives an integrable comparison. Each expanded edge spans some small ratio and yields at least one factor $\delta^n$ after integration, so absolute summation costs at most $\sum(n+1)\delta^n$ per edge. On any fixed vertical strip outside disks of radius $1/4$ about the candidate integers, the denominator reciprocals are uniformly bounded. Ratios not in $J$ between the moving and fixed radii are bounded below by $\delta$. These estimates justify termwise integration first in the initial half-plane and give normal convergence off the candidate poles. Within each disk the same argument works after clearing the corresponding denominators. Angular cancellations hold before radial integration. This proves the asserted orders and boundedness on a closed strip after pole removal.

## The pole-clearing product

On $-26\le\Re s\le65/32$ it suffices to clear the factors at $-1,-3,\ldots,-25$. Within a disk $|s+j|\le1/4$, let $a$ be the number of resonant denominators of an angular term that has survived the parity and degree tests. Multiplication by $(s+j)^{m_j}$, where $m_1=2$ and all other $m_j=7$, leaves $(s+j)^{m_j-a}$ of modulus at most one. The other denominators are bounded away from zero. The same summable majorant therefore gives a holomorphic extension of the cleared sum throughout the disk, with cancellation permitted. The map $z=\exp(i\pi(s+26)/(26+65/32))$ has nonzero derivative at each such point. Accordingly $(z(s)-z(-j))/(z(s)-\overline{z(-j)})$ removes one order, has modulus one on the boundary lines, and is bounded by one inside. This proves sufficiency of the indicated pole orders. It does not require that each candidate actually be a pole.

## Reproducing the finite calculations

Run each block separately with Python 3.11 or later and assertions enabled. The checks use only the standard library.

~~~python
"""Finite graph, path and strip arithmetic checks for the 18-loop paper.
Input graph: C. D. Long, Hexagon 2612.01992v1, equation for the block.
No third-party code. All comparisons are integral or rational.
"""
from itertools import combinations,permutations,product
from math import prod,factorial
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('Run without -O')

def edge(u,v):return tuple(sorted((u,v)))
E={edge(int(s[0],16),int(s[1],16)) for s in
   '04 05 16 19 28 2B 37 3A 49 4A 4B 59 5A 5B 67 68 6B 78 79 8A'.split()}
T=set(range(4))
I=set(range(4,12))
N={u:{v for v in T|I if edge(u,v) in E} for u in T|I}
assert len(E)==20 and all(len(N[u])==(2 if u in T else 4) for u in N)
rot=[0,2,3,1,4,5,8,6,7,11,9,10]
assert {edge(rot[u],rot[v]) for u,v in E}==E
def boundary(A):return sum((u in A)!=(v in A) for u,v in E)
def subsets(X):
    for k in range(len(X)+1):
        for r in combinations(sorted(X),k): yield set(r)
def lowercut():
    # For any gluing, the second terminal subset has the same size.
    minima={}
    weights={}
    for S in subsets(I):
        if S:assert len(set.union(*(N[u] for u in S))-S)>=4
        for T0 in subsets(T):
            key=(len(T0),len(S))
            n=boundary(S|T0)
            minima[key]=min(n,minima.get(key,n))
        w=2*len(S)-sum(u in S|{1,2} and v in S|{1,2} for u,v in E)
        assert 0<=w<=8 and ((w==0)==(len(S) in (0,8)))
        weights[frozenset(S)]=w
    for t,a,b in product(range(5),range(9),range(9)):
        if 2<=t+a+b<=18:assert minima[t,a]+minima[t,b]>=6
    return weights

lowercut()
print("Rank and radial weights verified")
~~~

[Source notes and prior work](references.md)

# A strip bound for the period difference

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-166](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-166)

For the stated pair in the specified normalization, $P_+-P_->2^{-295}$.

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

## Which terms survive at order seven?

At $s=-3$ an interior resonant cut has $w=1,N_q=1$, and an extreme resonant cut has $w=0,N_q=3$. To attain order seven, cuts 2 through 6 must all resonate, together with exactly one cut from each end pair. We give the extra argument that rules out cuts 0 and 8.

For a two-element first set with $w=1$ the vertices are adjacent and each has one neighbor in $\{1,2\}$, with these neighbors distinct. Indeed three induced edges are required and neither 1 nor 2 has adjacent internal neighbors. For a six-element first set with $w=1$, its two complementary vertices are adjacent with one incident to 0 and the other to 3. To see this, deleting the two vertices and terminal 3 from the block without 0 removes seven edges. Counting the degrees in the full block gives ten, less the number of edges from the two vertices to 0, less their mutual edge and their edges to 3. Each vertex has at most one neighbor among 0 and 3, and neither pair of neighbors of these terminals is adjacent.

Suppose cuts 0 and 2 both resonate. Across the two intervening vertices at most one positive-radius angular edge enters from the moving vertex. If the edge between the two vertices has degree $d$, orthogonality at the vertex with no incoming edge forces $d$ to be at most the sum of the outgoing degrees there. Orthogonality at the other vertex bounds its incoming degree by $d$ plus its own outgoing degrees. This argument also holds when the connecting kernel was unexpanded: expand it at fixed distinct radii, where the series is uniformly absolutely convergent. Adding the degrees of edges that skip both vertices yields $N_0\le N_2$, contradicting $3>1$. The complementary pair gives $N_8\le N_6$ by reversal. Therefore precisely cuts 1 through 7 must resonate.

Across each of these seven cuts exactly one edge carries degree one, all others degree zero. Each intervening singleton vertex is either skipped or has one incoming and one outgoing degree-one edge, since integration of a single linear harmonic is zero. The first group consists of the moving vertex and the first internal vertex. Its unique outward unit either starts at the moving vertex or continues from it through the first internal vertex. In the first case any kernel joining the pair contributes only its constant term, and in the second only degree one survives, by orthogonality at the internal vertex. The same description holds at the last group with terminal 3. These are all possibilities. Thus one obtains an increasing simple path from $i$ to 3. Integration over its internal vertices gives $2^{-p}$ for $p$ visited internal vertices, since $\int (2u\cdot x)(2x\cdot v)d\sigma(x)=(2u\cdot v)/2$, and the final squared multiplier has mean one.

For clarity, the residual finite sum can be reproduced as follows. Enumerate the $8!$ internal orders and retain the 32 with $w=1$ on all seven strict nonempty prefixes. Enumerate all simple paths from $i$ to 3 with internal vertices in the block interior (61 paths for each $i$), keeping those increasing in the chosen order. Insert the moving vertex immediately before or after the first vertex, and 3 immediately after or before the last, in that order of choices. Initialize the exponent list to four on internal vertices, $-3$ at $i$ and zero at 3. Subtract two at the larger end of every undeleted edge, with the origin always smallest. For each path edge add one at the smaller and subtract one at the larger. For a cut below the unit radius take the prefix sum, and above it the negative suffix sum. The seven middle values vanish. Denote the two remaining nonzero values by $e_1,e_9$. Add $2^{-p}/(e_1e_9)$. Indeed the seven small-ratio residues each equal one and ensure the cutoff on $\rho$. The other end ratios range over $(0,1)$ after recombining their two subintervals by continuation of the monomial integrals, even when one exponent is negative at the pole. There is no integration of a divergent monomial at that value.

The four placement sums, in lexicographic order, give

$$
\begin{array}{c|rrrr|r}
 i&00&01&10&11&\text{sum}\\\hline
1&755/128&-1481/384&-1441/384&2803/1152&13/18\\
2&1727/256&-3437/768&-3373/768&6679/2304&7/9 .
\end{array}
$$

Thus $\lim_{s\to-3}(s+3)^7 M(s)=-1/18$. This is the coefficient attributed above to Long's project.

## A uniform left boundary

We use two estimates to avoid paying a worst-case factor for every edge. First, deleting angular kernels (replacing them by one) cannot increase the positive angular integral at fixed distinct radii. For one chosen edge fix its endpoints $u,v$. Expand every other kernel as $(1+t^2)^{-1}\sum_{\ell\ge0}(2t/(1+t^2))^\ell(x\cdot y)^\ell$. In a finite truncation, integrating all other directions produces a polynomial in $u\cdot v$ with nonnegative coefficients. Indeed odd moments vanish and each even spherical moment is a positive multiple of the sum over index pairings, by separating a standard Gaussian into radius and direction. Contractions give closed loops of weight four and paths yielding $1$ or $u\cdot v$. Powers of $x$ have nonnegative $U_n$ coefficients by $2xU_n=U_{n+1}+U_{n-1}$ with $U_{-1}=0$. Orthonormality shows that inserting the chosen kernel adds nonnegative summands. Pass to the limit by absolute convergence at the fixed radii and repeat.

Second, let $j=|J|>0$ and contract consecutive groups between these cuts. Independently rotate each group by a Haar rotation. The factors internal to the groups are unchanged. For a forest of crossing edges the mean of the squared product of its $U_n$ factors is one by integrating a leaf group at each step. Thus two disjoint forests cost at most one in mean absolute product by Cauchy--Schwarz. The sixteen edges with two positive radii split into the forests

$$
\begin{array}{ll}
 \{16,19\}\text{ or }\{28,2B\},&37,\ 49,\ 4A,\ 59,\ 5B,\ 67,\\
 &3A,\ 4B,\ 5A,\ 68,\ 6B,\ 78,\ 79,\ 8A .
\end{array}
$$

The choice in the first row corresponds to $i$. The graph is connected and both rows are acyclic, as checked by merging the endpoints of each edge successively. Each of the $9-j$ vertex identifications lowers each rank by at most one. We can therefore keep at least $\max(j,2j-2)$ crossing edges in two forests, using a single spanning tree when stronger. Sum degrees for these edges using $\sum\delta^n$ and the others using $\sum(n+1)\delta^n$. The cost is at most $10^{\min(32-j,34-2j)}$.

On $\Re s=-26$ the surviving denominators have modulus at least one by odd parity. Relative to $I_i$ with the crossing kernels deleted, each middle ratio costs at most $\delta^{-29}$ and each small ratio an additional $3+2w\le19$ from its integrated denominator. The factor $\delta^{N_q}$ for small ratios has already been counted in the angular sum. The deletion estimate permits comparison with $I_i$ on the same sector. For empty $J$ compare directly. Summing disjoint sectors using the original positive measure and allowing for the multiplier and the two terms yields

$$
|M(-26+it)|\le2^{30}(10/9)^{261}
       \max_{1\le j\le9}19^j 10^{\min(32-j,34-2j)}<2^{178}.
$$

The maximum is at $j=2$.

## Clearing the poles and interpolating

Let $L=26+\sigma_0=897/32$, $u=\pi/(2L)$, $z(s)=\exp(i\pi(s+26)/L)$, $m_1=2$ and $m_j=7$ at the other positive odd $j<26$. The function

$$
G(s)=M(s)\prod_{j=1,3,\ldots,25}
 \left(\frac{z(s)-z(-j)}{z(s)-\overline{z(-j)}}\right)^{m_j}
$$

is bounded and holomorphic inside the strip and continuous on its closure. The factors have modulus one on the boundary and modulus at most one inside, since the exponential maps to the upper half-plane. The derivative of the factor at $-3$ and the other factors evaluated there give

$$
|G(-3)|=\frac1{18}\left(\frac{u}{\sin((6+2\sigma_0)u)}\right)^7
 \prod_{j\ne3}\left(\frac{\sin(|j-3|u)}
 {\sin((3+2\sigma_0+j)u)}\right)^{m_j}>2^{-94}.
$$

For the last strict inequality use $3.1415<\pi<3.1416$ from the eight-term alternating arctangent bounds in Machin's identity. At argument $xu$ use $v=3.1415x/(2L)$. Bound sine below by its degree-seven Taylor polynomial at $v$ minus $10^{-4}$ and above by its degree-nine polynomial plus $10^{-4}$. The alternating remainder has the indicated sign since the omitted terms decrease, and the extra error follows by Lipschitz continuity. All lower factors are positive. For example, form the rational lower product by inserting the lower bounds in each numerator and upper bounds in each denominator, then compare with $2^{-94}$ by multiplying through by the product of positive denominators. This comparison involves only rational numbers and integer powers.

At $-3$ the three-lines weights are $161/897$ and $736/897$. Consequently

$$
2^{-94\cdot897}<2^{178\cdot161-6\cdot736}\Delta^{368},
 \qquad 94\cdot897+178\cdot161-6\cdot736=295\cdot368 .
$$

This proves the stated numerical separation within the derivation. The quantitative estimate uses the specified graph only. No implication in the reverse direction between periods and Hepp bounds is asserted.

## A square-integrable boundary estimate
One can sharpen the bound to $\Delta>2^{-285}$ in this normalization. Keep the left vertical line at $-26$. First improve the estimate there. The maximum values of $w(S)$ in order of the nine subset sizes are

$$
                     0,\ 2,\ 4,\ 6,\ 6,\ 6,\ 4,\ 2,\ 0 .
$$

For either graph of sixteen angular edges the minimum numbers crossing a partition into $2,3,4,5$ nonempty classes are $2,4,7,9$. These finite facts use the displayed edge list. To reproduce the second count order the ten vertices, start their class word with zero and append each integer from zero to one above the previous maximum, capped at four. Every partition occurs once by order of first appearance. Count unequal endpoint labels and take minima separately for each class count. The four list lengths are $511,9330,34105,42525$.

For $1\le j\le4$ the quotient by the $j+1$ groups has two disjoint spanning trees. Whenever a parallel pair is present, contract its endpoints, find the two trees on the smaller quotient and append one edge of the pair to each. All coarser quotients obey the same partition bounds. With two, three or four groups a parallel pair is forced. A simple five-group quotient contains $K_5$ minus one edge. In cyclic order the steps one and two give disjoint five-cycles in $K_5$. Delete the missing edge from its cycle and any one edge from the other. This finishes the induction. For $j=1$ at most fifteen edges cross because the triangle $6,7,8$ cannot be cut in its entirety. Consequently the bound for $|M|$ on the left is

$$
 2^{30}(10/9)^{261}\max\bigl(\{1\}\cup
 \{15^j10^{2e_j-k_j}:1\le j\le9\}\bigr)<2^{171},
$$

where $e_1=15$, $e_j=16$ otherwise, and $k_j=2j$ through four, $2j-2$ thereafter. Here $15$ bounds $3+2w$, and the forest argument saves one geometric factor for each kept edge.

Move the right side to $\sigma>2$ and let $\sigma\downarrow2$. Write $G_\sigma$ for the cleared function, using $L=26+\sigma$ in the strip map. On that side all clearing factors have modulus one. Substituting $t=\log\rho$ in the Mellin integral and applying Plancherel gives

$$
 \int_{\mathbb R}|G_\sigma(\sigma+iy)|^2\,dy
 \le 2\pi\int_0^\delta \rho^{2\sigma}
       \int|F_1-F_2|^2\,d\sigma(a)d\sigma(b)\,\frac{d\rho}{\rho}
 \le 2\pi\,2^{-16}\Delta .
$$

The first inequality uses the unit angular norm of $2(a\cdot b)$ and the second uses $\rho^{2\sigma}\le\rho^4$. Here $d\sigma$ inside the integral denotes normalized surface measure.

At $-3$ put $r=23/L$. Under the exponential map to the upper half-plane the right boundary becomes the negative real axis. The Poisson kernel at $e^{i\pi r}$, after substituting $-e^{-\pi y/L}$, gives density

$$
 P(y)=\frac{\sin(\pi r)}{2L(\cosh(\pi y/L)+\cos(\pi r))}.
$$

Its mass is $r$ by the angle formula, and its maximum is $P(0)$. Apply the subharmonic mean inequality to $\log(|G_\sigma|^2+\varepsilon)$ and Jensen on the right boundary with probability density $P/r$. The bounded function admits this comparison by mapping to the disk and passing to the boundary by dominated convergence for each $\varepsilon>0$. The two ends of the strip have harmonic measure zero. Letting $\varepsilon$ tend to zero gives

$$
 |G_\sigma(-3)|^2\le 2^{342(1-r)}
       \bigl(2\pi P(0)2^{-16}\Delta/r\bigr)^r .
$$

In the limit $2\pi P(0)/r=(\pi/23)\cot(5\pi/56)<56/115<1/2$. The cleared value at $-3$ is continuous in the width by its finite product. Its limiting square exceeds $2^{-187}$. For an exact check use $u=\pi/56$ in the product with right endpoint two, numerator arguments $|j-3|u$ and denominator arguments $(j+7)u$. Bracket $\pi$ by $3.1415926535$ and $3.1415926536$ using twelve terms of the two alternating arctangent series in Machin's identity. Evaluate the sine series through degrees nineteen and twenty-one at the lower arguments and enlarge outwards by $10^{-10}$ using the Lipschitz bound. The positive rational lower product before squaring exceeds the required threshold after squaring, as checked by the accompanying integer and rational calculation. Thus

$$
 2^{-187\cdot28}<2^{342\cdot5}(2^{-17}\Delta)^{23},
 \qquad 187\cdot28+342\cdot5=302\cdot23 .
$$

This proves the strengthened separation. No boundary value of the Mellin integral at real part two was assumed.

## A check on both exponents

At the fixed right endpoint $65/32$ the distances from $-3$ to the left and right boundaries are $736/32$ and $161/32$. Accordingly the right-side square root has exponent $368$ after clearing the denominator 897. At the limiting width 28 the bound is on the square and the exponent on $\Delta$ becomes 23. Rearranging the last inequality gives
$$
 \Delta^{23}>2^{-187\cdot28-342\cdot5+17\cdot23}=2^{-285\cdot23}.
$$
Thus the square-integrable argument improves the first exponent by ten. No continuity of $M$ on $\Re s=2$ enters this passage, since only the finite product at $-3$ and the mass and maximum of the Poisson kernel are taken to the limit.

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

def paths(i):
    def walk(p):
        for v in N[p[-1]]:
            if v==3:yield p+[3]
            if v in I and v not in p:yield from walk(p+[v])
    return list(walk([i]))
def integral(i,order,path,lo,hi):
    # lo,hi are one for exterior placement and zero for interior.
    r=list(order)
    r.insert(lo,i)
    r.insert(9-hi,3)
    idx={v:k for k,v in enumerate(r)}
    idx[3-i]=-1
    a=[4 if v in I else (-3 if v==i else 0) for v in r]
    for u,v in E:
        if 0 not in (u,v):a[max(idx[u],idx[v])]-=2
    for u,v in zip(path,path[1:]):
        l,h=sorted([idx[u],idx[v]])
        a[l]+=1
        a[h]-=1
    e=[sum(a[:k]) if k<=idx[3] else -sum(a[k:]) for k in range(1,10)]
    assert e[1:8]==[0]*7 and e[0] and e[-1]
    return Q(1,2**(len(path)-2)*e[0]*e[-1])
W=lowercut()
orders=[r for r in permutations(sorted(I))
        if all(W[frozenset(r[:k])]==1 for k in range(1,8))]
assert len(orders)==32
for i in (1,2):
    pathset=paths(i)
    assert len(pathset)==61
    terms=[Q(0)]*4
    for order in orders:
        for path in pathset:
            if path[1:-1]!=sorted(path[1:-1],key=order.index):
                continue
            for j,(lo,hi) in enumerate(product((0,1),repeat=2)):
                terms[j]+=integral(i,order,path,lo,hi)
    print(i,terms,sum(terms))
    assert sum(terms)==(Q(13,18) if i==1 else Q(7,9))
assert 10**261*19**9*400**16 < 2**217*9**261
~~~

~~~python
"""Rational checks for the two-forest estimate. Block from Long 2612.01992v1.
The block is specified below.
"""
from itertools import combinations,product
from math import factorial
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

def check_strip():
    # 3.1415 < pi < 3.1416 by Machin and alternating series.
    def at(n):
        terms=[Q((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(8)]
        return sum(terms),sum(terms[:-1])
    a,b=at(5);c,d=at(239)
    pi=Q(31415,10000)
    assert pi<16*a-4*d<16*b-4*c<pi+Q(1,10000)
    L=Q(897,32)
    sigma=Q(65,32)
    def sinbox(x):
        # sin(pi*x/(2L)) in an outward enclosure, by the Lipschitz bound.
        u=x/(2*L)
        assert 0<u<1
        v=pi*u
        l=v-v**3/6+v**5/120-v**7/5040
        return l-Q(1,10000),l+v**9/factorial(9)+Q(1,10000)
    lower=(pi/(2*L)/sinbox(6+2*sigma)[1])**7/18
    for j in range(1,26,2):
        if j==3:continue
        m=2 if j==1 else 7
        t=sinbox(abs(j-3))[0]/sinbox(3+2*sigma+j)[1]
        assert 0<t<1
        lower*=t**m
    assert lower>Q(1,2**94)

def forest(edges):
    c={x:x for e in edges for x in e}
    for u,v in sorted(edges):
        a,b=c[u],c[v]
        assert a!=b
        c={z:(a if w==b else w) for z,w in c.items()}
    return len(set(c.values()))
def graphcheck():
    lowercut()
    def group(s):
        return {edge(int(t[0],16),int(t[1],16)) for t in s.split()}
    for i in (1,2):
        G={e for e in E if not set(e)&{0,3-i}}
        first=group(('16 19' if i==1 else '28 2B')+' 37 49 4A 59 5B 67')
        second=group('3A 4B 5A 68 6B 78 79 8A')
        assert first|second==G and len(first)==len(second)==8 and len(G)==16
        forest(first)
        forest(second)
        found={i}
        for _ in range(10):
            for e in G:
                if found.intersection(e):found.update(e)
        assert len(found)==10
        print('i',i,'connected, two forests',len(first),len(second))
def rank_bound():
    H={18:Q(1)}
    for j in range(35,-1,-1):
        A={}
        for r in range(min(18,j)+1):
            flat=36 if r==18 else max(0,2*r-1)
            if flat<j or r+36-j<18:continue
            def V(s):
                if s not in H:return Q(0)
                if j==35:return H[s]
                assert 2*s>j+1
                return H[s]/(2*s-j-1)
            A[r]=max(z*V(r)+(36-j-z)*V(r+1) for z in (0,flat-j))
        H=A
    assert H[0]==7979151437161191787500 and H[0]<2**73
    print('rank upper bound',H[0],'< 2^73')
def check_bound():
    peak,j=max((19**j*10**min(32-j,34-2*j),j) for j in range(1,10))
    assert j==2
    assert 2**30*Q(10,9)**261*peak < 2**178
    assert 94*897+178*161-6*736==295*368
    assert Q(26)+Q(65,32)==Q(897,32)
    assert Q(1,2)/(Q(65,32)-2)==16
    print('max at',j,'strip bounds: lower > 2^-94, left < 2^178, right factor <= 2^-6, exponent 295')
if __name__=='__main__':
    graphcheck()
    W=lowercut()
    for S in W:
        if W[S]!=1 or len(S)not in (2,6):continue
        low=len(S)==2
        ends=(1,2)if low else (0,3)
        X=set(S)if low else I-set(S)
        assert tuple(sorted(X))in E
        assert sorted(len(N[t]&X)for t in ends)==[1,1]
        assert all(len(N[t]&set(ends))==1 for t in X)
    print('Boundary pairs verified')
    rank_bound()
    check_strip()
    check_bound()
    print('PASS finite checks only')
~~~

~~~python
"""Rational inequalities for the Mellin estimate, using only the standard library."""
from fractions import Fraction as F
from math import factorial
assert __debug__
edges="04 05 16 19 28 2B 37 3A 49 4A 4B 59 5A 5B 67 68 6B 78 79 8A".split()
def partitions(s=(0,)):
 if len(s)==10:
  yield s
 else:
  for a in range(min(5,max(s)+2)):
   yield from partitions(s+(a,))
for removed in '12':
 E=[e for e in edges if '0' not in e and removed not in e]
 U=sorted(set(''.join(E)))
 assert len(U)==10 and len(E)==16
 ed=[(U.index(e[0]),U.index(e[1])) for e in E]
 mins=[17]*6
 counts=[0]*6
 for s in partitions():
  d=1+max(s)
  counts[d]+=1
  mins[d]=min(mins[d],sum(s[u]!=s[v] for u,v in ed))
 assert counts[1:]==[1,511,9330,34105,42525]
 assert mins[1:]==[0,2,4,7,9]
 print('Omitted terminal',removed,'minimum crossing counts',mins[1:])
mw=[0]*9
for m in range(256):
 S=set('12'+''.join(x for j,x in enumerate('456789AB') if (m>>j)&1))
 k=len(S)-2
 w=2*k-sum(set(e)<=S for e in edges)
 assert w>=0
 mw[k]=max(w,mw[k])
assert mw==[0,2,4,6,6,6,4,2,0]
print('Maximum radial weights',mw)
for j in range(10):
 if j==0:cost=1
 else:
  cross=15 if j==1 else 16
  keep=2*j if j<=4 else 2*j-2
  cost=15**j*10**(2*cross-keep)
 assert 2**30*F(10,9)**261*cost<2**171
print('Left boundary below 2^171')
def arctan_bounds(x):
 t=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(12))
 return t,t+x**25/25
a,b=arctan_bounds(F(1,5))
c,d=arctan_bounds(F(1,239))
lo,hi=F(31415926535,10**10),F(31415926536,10**10)
assert lo<16*a-4*d<16*b-4*c<hi
def sine(x,upper):
 assert 0<x<56
 t=lo*x/56
 approx=sum((-1)**k*t**(2*k+1)/factorial(2*k+1) for k in range(10))
 err=hi-lo
 lower=approx-err
 assert lower>0
 return approx+err+t**21/factorial(21) if upper else lower
g=F(1,18)*(lo/56/sine(10,True))**7
for j in range(1,26,2):
 if j==3:continue
 g*=(sine(abs(j-3),False)/sine(j+7,True))**(2 if j==1 else 7)
assert g*g>F(1,2**187)
assert F(56,115)<F(1,2)
assert 187*28+2*171*5==(285+17)*23
print('Cleared value squared above 2^-187')
print('Resulting exponent 285')
~~~

[Source notes and prior work](references.md)

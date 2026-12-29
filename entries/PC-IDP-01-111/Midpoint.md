# A strict correction to the integrated Ising bubble bound

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-111](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-111)

[Paper](Midpoint.pdf) / [TeX](Midpoint.tex) / [Common visits](Common-visits.md) / [Two sites](Two-sites.md) / [Calculation](midpoint.py) / [Output](midpoint.txt)

## Statement

Consider the nearest-neighbour ferromagnetic Ising model on $\mathbb Z^d$, $d\ge1$, at zero field and uniform finite coupling $K>0$. Take the translation-invariant free limit and assume finite susceptibility. Write $G_{uv}=\langle\sigma_u\sigma_v\rangle$ and $U_4$ for the four-spin moment minus the three products of paired two-spin moments. Define
$$
 \chi=\sum_x G_{0x},\quad D_4^+=-\sum_{a,b,c}U_4(0,a,b,c),\quad
 B_*=\sum_x\left(\frac{G_{0x}}{1+G_{0x}}\right)^2 .
$$
Put $\tau=\tanh^2 K$, $\ell=\tanh(2dK)$ and
$$
 \eta=(1-\ell^2)\left(\frac{\tau(1-\ell^2)}{1+\tau\ell}\right)^2.
$$
For a displacement $x$ of lattice distance two let $m_x$ be the number of common neighbours of $0,x$ and set $A_x=2\chi^2G_{0x}/(1+G_{0x})$.

**Theorem.** With
$$
 \Delta=\frac{1}{4\chi^4}\sum_{|x|_1=2}m_x\eta(2A_x-m_x\eta)
$$
one has $0<\Delta\le B_*-1/4$ and
$$
 D_4^+\ \ge\ \frac{3-\sqrt3}{4}\frac{\chi^4}{B_*-\Delta}.             \tag{1}
$$
In particular a positive amount can be removed even from the denominator with the factor $(1+G)^{-2}$. This uses an event on which neither observation is visited. The sharp bound for each fixed observation pair allows the functions to depend on that pair. Here the function is fixed by the box before any observations are chosen.

## The finite inputs

On a finite induced subgraph use the same symbols for its correlations. For vertices $a,b$ take a current with odd boundary the symmetric difference of their singletons and a second, sourceless current. A current of multiplicities $n_e$ has weight $\prod_e K^{n_e}/n_e!$. Divide the two weights by the square of the vacuum current sum. This gives a measure of mass $G_{ab}$. Let $C$ be the component of $a$ in their union, with $a$ still the root when $a=b$. For $f\ge0$ sum these measures with weights $f(a)f(b)$ over ordered pairs, writing $\mathcal E_f$ for integration. Put $h_z=\sum_a f(a)G_{az}$. For an observation pair $z,w$ write $g=G_{zw}$, $M_f(z,w)$ for the mass of both sites in $C$, and $g'$ for the correlation in the induced complement, set to zero if a site is deleted.

We use the finite current identities and four-colour inequality of [Huang, Sections 3 and 4](https://hexagonmath.org/pdf/2612.01421v1#page=8). Their derivation is included in [the common-visit proof](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-111/Common-visits.md). For $b_z\ge0$, $\kappa=(1+1/\sqrt3)/3$ and the fourth cumulant $U_4(f)$ of the weighted spin sum, the estimate needed here is
$$
 \left(\sum_z b_z h_z^4\right)^2
 \le \frac{3\kappa}{2}[-U_4(f)]\sum_{z,w}b_z b_w M_f(z,w)^2.          \tag{2}
$$
Indeed take square roots of the four-source estimate, sum over the four source labels with product weights and apply Cauchy-Schwarz. The total meeting mass is $-U_4(f)/2$, while each of the three pairings gives the displayed square of the two-site mass.

Switching gives $M_f=2g h_z h_w-\mathcal E_f[(g-g')^2]$, with the two single-visit masses $h_z^2,h_w^2$. The part of the square where at least one site lies in $C$ is $g^2(h_z^2+h_w^2-M_f)$. Put
$$
 L_f=\mathcal E_f[(g-g')^2\mathbf1_{\{z,w\notin C\}}].
$$
The condition here means that both sites are absent. Substitution gives
$$
 (1-g^2)M_f=2g(1-g)h_z h_w-g^2(h_z-h_w)^2-L_f.                     \tag{3}
$$
Thus at distinct sites $M_f\le 2g h_z h_w/(1+g)-L_f$, using $0\le g<1$. At coincident sites $M_f=h_z^2$.

## A local event for the missing mass

Suppose $k$ is a common neighbour of two distinct observations. Keep just $a=b=k$ and $C=\{k\}$. Both currents are vacuum. For one of them the probability of using no incident edge at $k$ is the ratio of the vacuum sums after and before removing $k$. By the exponential expansion a vacuum sum equals the spin partition function divided by $2^{|V|}$. Summing the spin at $k$ therefore expresses the reciprocal of the ratio as the mean of $\cosh(K\sum_{j\sim k}\sigma_j)$ in the deleted graph. It is at most $\cosh(2dK)$. The probability for the two currents is at least $1-\ell^2$.

On this event $g'=g_0$, the correlation without $k$. We have $0\le g_0\le\ell$ by conditioning on all spins except that at $z$. Restore $k$ with only the two edges to $z,w$. Summing its spin adds a factor proportional to $1+\tau\sigma_z\sigma_w$. Hence the new correlation is $(g_0+\tau)/(1+\tau g_0)$. Restoring the other edges cannot decrease it. To see monotonicity directly, for an edge $ij$ the derivative of $G_{zw}$ in its coupling is the four-spin moment with labels $z,w,i,j$ minus $G_{zw}G_{ij}$. At fixed total current the four-source and vacuum split is always feasible and the paired split can only have the same or zero multiplicity. This also holds with cancelled labels. Therefore
$$
 g-g_0\ge\frac{\tau(1-g_0^2)}{1+\tau g_0}
       \ge\frac{\tau(1-\ell^2)}{1+\tau\ell}.
$$
The same monotonicity gives the free volume limits used below. Combining the two estimates and adding the contributions of different ordered source labels $(k,k)$ proves
$$
 L_f\ge\eta\sum_{k\sim z,\,k\sim w}f(k)^2.                            \tag{4}
$$
Distinct $k$ give separate summands of the measure, so there is no subtraction for possible overlap.

## Passing to the lattice

Fix a finite lattice cube $V$ and use $f=b=\mathbf1_V$ in a finite induced graph containing the cube and all neighbouring sites. Then $h_z\le\chi$ by monotonicity. For $z,w\in V$ the common neighbours of an $\ell^1$-distance-two pair all belong to $V$. With $x=w-z$ and $A_x$ defined using the infinite state for all displacements, (3) and (4) imply
$$
 0\le M_f(z,w)\le A_x-\mathbf1_{\{|x|_1=2\}}m_x\eta,
$$
where $m_x=0$ otherwise. In particular $A_x\ge m_x\eta$ at distance two. There are $2d$ straight displacements with one common neighbour and $2d(d-1)$ bent ones with two. The subtracted sum defining $\Delta$ is strictly positive and bounded above by the sum of $A_x^2/(4\chi^4)$ away from zero. The origin contributes $1/4$ to $B_*$.

Insert this bound in (2) before taking the free exhaustion limit. Only finitely many spin moments occur for fixed $V$. By switching, $-U_4\ge0$. Thus in the limit $-U_4(f)\le |V|D_4^+$ by summing the other three labels over the entire lattice. The case $D_4^+=\infty$ needs no further argument. For the remaining double sum use
$$
 \sum_{z,w\in V}M_f(z,w)^2
 \le 4|V|\chi^4 B_*-
 \sum_{|x|_1=2}|V\cap(V-x)|\,m_x\eta(2A_x-m_x\eta).
$$
This estimate is uniform in the enclosing graph. After taking the exhaustion limit, let $V$ increase through centred cubes. Every displayed intersection has asymptotic density one in $V$. The average of $h_z^4$ tends to $\chi^4$, since on the interior at distance at least $r$ from the boundary $h_z$ is at least the susceptibility truncated to radius $r$, and one may then let $r$ tend to infinity. Divide (2) by $|V|^2$ to obtain
$$
 \chi^8\le6\kappa D_4^+\chi^4(B_*-\Delta).
$$
This proves (1). The improvement is strict for each fixed $K>0$ with finite susceptibility. There is no asserted uniform relative improvement as the susceptibility diverges.

## A deletion bound at every separation

For $x\ne0$ let $g_x=G_{0x}$. Write $g_x^{[k]}$ for the free correlation on the lattice with $k$ deleted, where $k\notin\{0,x\}$. This limit exists by monotonicity. Set $A_x=2\chi^2G_{0x}/(1+G_{0x})$ for every displacement. Define $T_0=0$ and
$$
 T_x=\frac{1-\ell^2}{1-g_x^2}
 \sum_{k\notin\{0,x\}}(g_x-g_x^{[k]})^2\quad(x\ne0),\qquad
 B_{\rm del}=\frac{1}{4\chi^4}\sum_x(A_x-T_x)^2.
$$

**Theorem 2.** Under the hypotheses of (1), each deletion sum converges and $0\le T_x\le A_x$. Moreover
$$
 \frac14\le B_{\rm del}<B_*-\Delta,\qquad
 D_4^+\ge\frac{3-\sqrt3}{4}\frac{\chi^4}{B_{\rm del}}.
$$
For $d\ge2$, $T_x>0$ at every nonzero displacement. For $d=1$ it is positive at distances at least two and vanishes at distance one. Any finite selection of deletion sites gives a valid, possibly weaker correction.

**Proof.** Keep $f=b=\mathbf1_V$ with $V$ a finite cube. For distinct $z,w\in V$ retain the divisor $1-g^2$ in (3). Each source pair $(k,k)$ at a site in the cube other than the observations gives two vacuum currents. With probability at least $1-\ell^2$ their component at $k$ is a singleton. On this event the complement correlation is precisely the correlation $g^{[k]}$ with $k$ deleted. The pairs label distinct summands, so in the finite enclosing graph
$$
 0\le M_f(z,w)\le\frac{2g h_z h_w}{1+g}
 -\frac{1-\ell^2}{1-g^2}
 \sum_{k\in V\setminus\{z,w\}}(g-g^{[k]})^2.
$$
Pass to the free limit in the upper bound with $V$ fixed. All correlations converge and $g\le\ell<1$ by conditioning one spin. Replace the limiting fields by $\chi$ for an upper bound. Taking cubes containing both observations and any finite set of deletion sites proves that every finite partial sum with its prefactor is at most $A_{w-z}$. Nonnegativity proves convergence.

Write $T_x(R)$ for the truncation to $|k|_1\le R$, relative to the first observation. Set $T_0(R)=0$. Apply the correction only for $|x|_1\le R$ and first sites at distance greater than $R$ from the complement of the cube. Elsewhere use $A_x$. With $R$ fixed, each selected displacement occurs on a fraction tending to one of the first sites. For the double sum of squared masses in (2), divided by $|V|$, the successive upper limits in the enclosing graph and then the cube are at most
$$
 \sum_{|x|_1\le R}(A_x-T_x(R))^2+\sum_{|x|_1>R}A_x^2.
$$
No infinite-volume current law is required. Since $\sum_x A_x^2=4\chi^4 B_*<\infty$, dominated convergence as $R$ increases and the normalization used in (1) prove the bound. The origin gives $1/4$. At distance two the common neighbours alone give $T_x\ge m_x\eta/(1-g_x^2)>m_x\eta$, since retaining a two-edge path gives $g_x\ge\tau>0$. The square of $A_x-u$ decreases strictly for $0\le u\le A_x$. This proves the strict denominator comparison.

## A path certificate for the loss

Let a simple nearest-neighbour path from $0$ to $x$ have length $n\ge2$. Choose any interior vertex $k$, with predecessor $u$ and successor $v$. Work first in a finite induced graph containing this path. In the graph with $k$ deleted write $H$ for the correlations. Reinserting $k$ with only its two path edges gives, by monotonicity and summation over the restored spin,
$$
 g-g^{[k]}\ge
 \frac{\tau}{1+\tau H_{uv}}
 \left(\langle\sigma_0\sigma_x\sigma_u\sigma_v\rangle_{[k]}
             -H_{0x}H_{uv}\right).
$$
The difference in parentheses is the mass of totals admitting the four-source and vacuum split but not the split into the pairs $(0,x)$ and $(u,v)$. This follows from the equality of the counts of labelled assignments for feasible splits, with sources taken modulo two.

Keep the two path segments left by deleting $k$. On each of their $n-2$ edges give the first current arbitrary odd multiplicity and the second arbitrary even multiplicity. The weight sum per edge is $\sinh K\cosh K$. Give every other edge incident to the remaining $n$ path vertices zero count in both currents. Outside those vertices sum freely over two vacuum currents. The first boundary is the required one even for a segment consisting of a single vertex. No total so obtained connects $0$ to $x$. Each successive deletion of one of the $n$ vertices reduces the vacuum sum by a factor at least $1/\cosh(2dK)$. The retained mass is therefore at least $(\sinh K\cosh K)^{n-2}(1-\ell^2)^n$. The estimate survives exhaustion and yields
$$
 g_x-g_x^{[k]}
 \ge\frac{\tau (\sinh K\cosh K)^{n-2}(1-\ell^2)^n}{1+\tau\ell}>0 .
$$
Every displacement of distance at least two admits a shortest path of the required form. In dimension at least two, adjacent observations admit a three-edge detour around a square. In dimension one the correlation across one edge of a free chain equals $\tanh K$, unaffected by deleting a vertex other than its endpoints. This follows by summing spins successively from the ends. This proves the assertions on positivity and vanishing in Theorem 2.

**An explicit bound.** At distance $n\ge3$ choose a shortest path and take its $n-1$ interior vertices. In the denominator comparison one may replace $T_x$ by
$$
 (n-1)(1-\ell^2)
 \left(\frac{\tau\,(\tanh K)^{n-2}(1-\ell^2)^n}{1+\tau\ell}\right)^2 .
$$
This follows by dropping the inverse divisor and using $\sinh K\cosh K\ge\tanh K$. At distance two one may keep $m_x\eta/(1-\tau^2)$, using $g_x\ge\tau$. For $d\ge2$ and distance one the displayed formula with $n=3$ uses the detour instead. Every substitution gives a smaller or equal correction, so the resulting denominator is still an upper bound for $B_{\rm del}$.

**Numerical checks.** Run **python -B deletion.py** with Python 3.11 or later and assertions enabled. Compare **deletion.txt**. The program uses integer spin weights and rational arithmetic to test the path estimate using $\sinh K\cosh K=\tanh K/(1-\tanh^2 K)$ and the sum over all deletion sites on all simple graphs of order five. The degree bound there is the maximum degree of the graph. This finite check is separate from the lattice limit.

## Reproduction and scope

Run **python -B midpoint.py** with Python 3.11 or later and assertions enabled. Compare **midpoint.txt**. The program sums spins on every nonempty edge subset on four labelled vertices at three rational values of $\tanh K$. It computes the vacuum probability with the normalization for the incident edges restored and checks the two-edge estimate for each common neighbour. It also counts displacements in dimensions one through four. These are finite examples. The proof holds in every dimension under the stated hypotheses. The argument uses the two-site loss identity and the four-colour estimate, and makes no claim of priority.

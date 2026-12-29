# A uniform discrepancy estimate

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-036](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-036)

When the total absolute error from one representation per class is bounded, $n(\max A/N-1/3)\to+\infty$.

## Discrepancy and a sampled product

Count subsets of the indexed positive integers $a_i$, including the empty set. Write $m(x)$ for the number summing to $x$ modulo $N$, $\Delta=\sum_x\lvert m(x)-1\rvert$, and $S=\sum_i a_i$. Fix $H,C\ge0$. We prove that $\Delta\le H$ eventually implies $\max a_i>N/3+CN/n$, uniformly in $N$. This addresses the largest-weight question of Cambie, Gao, Kim and Liu. It does not classify all sets.

Suppose a sequence with $n\to\infty$ violates the assertion. Then $\lvert N-2^n\rvert\le H$. Put $b_i=1-3a_i/N$ and $g(w)=\cos w+\sqrt3\sin w$. For fixed nonzero integer $r$ and sufficiently large $n$,

$$
\prod_i 2\cos(\pi r a_i/N)=\sum_x(m(x)-1)e^{2\pi i r(x-S/2)/N}.
$$

For $r=1$ the factors are $g(\pi b_i/3)>0$. The logarithm is concave and at least $b_i\log 2$ on $[0,1]$. On $[-3C/n,0]$ it is at least $3b_i$ for large $n$ by the derivative at zero. Thus the product is at least $e^{-9C}$ and $\sum\lvert b_i\rvert\le D$ for a fixed $D$. After sorting by decreasing modulus and extracting subsequences, $b_j\to\beta_j\ge0$ and $\sum b_i\to s$. The sum of the $\beta_j$ is bounded by $D$.

For each $q=2^{l-1}$ the character $3q$ gives $\prod\lvert\cos(\pi qb_i)\rvert\le H2^{-n}$. Beyond $4qD$ the logarithm of each modulus is at least $-\pi q\lvert b_i\rvert$. The corresponding tail product is at least $\exp(-\pi q D)$. The finite head must therefore tend to zero. Hence some $q\beta_j$ is half integral with odd numerator over two. The reduced denominators $2^l$ are all different. This forces infinitely many positive parameters. The estimate $\sum_{i>j}b_i^2\le D^2/(j+1)$ and the Taylor expansion of $\log g$ give the locally uniform limit

$$
F(z)=\exp\bigl(\pi(s-\textstyle\sum_j\beta_j)z/\sqrt3\bigr)
             \prod_jg(\pi\beta_j z/3).
$$

The identity $2\cos(\pi(1+6m)(1-b)/3)=g(\pi(1+6m)b/3)$ holds for integral $m$. At $z=1+6m$ its values are a finite sum of unit phases to the power $m$ with complex coefficients. Indeed the right side of the character identity has at most $\lfloor H\rfloor$ signed terms after splitting multiplicities, and we may extract a convergent subsequence of their phases. The product alone grows subexponentially on the real axis by bounding a fixed head by a constant and the tail using $\lvert g(w)\rvert\le e^{\sqrt3\lvert w\rvert}$. A nonzero real exponential prefactor would force decay on one half of the progression. The mean squared modulus of a finite sum of distinct unit phases tends to the sum of the squared coefficient moduli there. Since $F(1)>0$ this is impossible.

Restrict $m$ to multiples of the least common multiple of the orders of all root-of-unity ratios of the bases. We have $F(1+Lk)=A(k)$ with no such ratios among distinct remaining bases. By Vandermonde inversion this sequence vanishes on no full subprogression. Thus no factor vanishes at an integer sample, as a zero requires a rational parameter and then repeats periodically. Split $F(1+Lz)=B(z)T(z)$ after $K$ factors so that $T$ has exponential type $\tau\le \pi L\sum_{j>K}\beta_j/\sqrt3<1/4$.

For a rational head parameter the sampled moduli have positive minimum. For an irrational parameter the $4K$ consecutive phases $e^{2\pi i\beta_j(1+Lk)/3}$ are rotations of a fixed set of distinct points. At most one approaches the specified zero closer than one third their minimum separation. Thus at least $3K$ integers in each block have all head factors bounded below uniformly. Each irrational factor can exclude at most one integer per block since its two-term exponential representation has exactly one forbidden phase. The rational factors exclude none. Select $2K$ per block of $4K$ and divide the chosen integers by two. These form a separated sequence within bounded distance of the integers under increasing enumeration. Apply the Duffin--Schaeffer sampling theorem in Schaeffer, Theorem 3, to $T(2z)$ of type below $\pi$. It is bounded on the chosen samples by the quotient and hence on the real axis. In particular $\lvert A(k)\rvert\le c\lvert B(k)\rvert$.

Take the finitely generated group of exponential bases of $A,B$ and restrict to one residue class modulo its torsion order. The two sequences are Laurent polynomials on a torus of free generators. Every nonconstant character has vanishing average along this progression, so the bound holds on the entire torus by density. Up to a monomial and scalar, $B$ is a product of binomials $X^u-\zeta$ with $\lvert\zeta\rvert=1$, since $g$ has two exponential coefficients of equal modulus. Split nonprimitive directions. Change coordinates by an integral unimodular matrix sending one primitive direction to the first coordinate. If the numerator has smaller multiplicity at $X_1=\zeta$, choose remaining unit coordinates where its residual polynomial is nonzero and approach the root on the circle. This contradicts the bound. Unique factorization gives a Laurent polynomial quotient. Combining the residue classes by finite Fourier inversion gives $T(k)=\sum_j c_jw_j^k$ with distinct unit bases.

For the shift $E$ by one, $\prod_j(E-w_j)T$ has type below $1/4$ and all integers as zeros. If nonzero, Jensen's formula about a nonzero value gives a lower bound $(R-O(1))\log 2$ from zeros within radius $R/2$, contradicting the type bound at radius $R$. Lagrange interpolation in $E$ splits $T$ into eigenfunctions of the shift. Each becomes periodic after removal of a real frequency. Shifting its Fourier integral vertically shows that finite exponential type leaves only finitely many frequencies. Thus on $z=(-1+iy)/L$ a single extreme frequency dominates as $y\to\infty$, so the continuous argument is eventually bounded. Yet the factors have arguments $\arctan(\sqrt3\tanh(\pi\beta_jy/3))$. Their sum converges locally, increases and is unbounded since infinitely many terms tend to $\pi/3$. This contradiction proves the estimate.

For any chosen bound $B\in\mathbb R$ take $C=\max(B,0)$. If the normalized excess failed eventually to exceed $B$, the offending dimensions would admit an increasing subsequence satisfying the assumed uniform bound $H$ with maximum at most $N/3+CN/n$. This is the very sequence excluded above. Since $B$ was arbitrary, divergence follows, with no claimed effective rate.

[Source notes and prior work](references.md)

## An elementary sampling argument

Write $T$ for the tail in the manuscript. Since $|g(w)|\le\cosh |w|+\sqrt3\sinh |w|\le e^{\sqrt3 |w|}$ by comparison of power series, $|T(z)|\le D e^{\tau |z|}$ for some $0<\tau<1/4$ and $D\ge1$. Let $G$ be the good integers on which $|T|$ is bounded, with at least $3K$ in every aligned block of $4K$ consecutive integers.

Suppose $T$ were unbounded on the real axis. For $\delta>0$ put $f_\delta(z)=T(z)e^{-\delta z^2}$ and take $x_\delta$ where its maximum modulus $M_\delta$ on the real axis is attained. Then $M_\delta\to\infty$ as $\delta\downarrow0$. At height $y=\pm\tau/(2\delta)$ one has
$$
 |f_\delta(x+iy)|\le D\exp\left(\frac{\tau^2}{4\delta}+\tau |y|+\delta y^2\right)
 =D\exp(\tau^2/\delta),
$$
by maximizing $\tau |x|-\delta x^2$. On either intervening strip the function is bounded for fixed $\delta$. The three-lines theorem applied to each strip gives
$$
 \left|\frac{f_\delta(x_\delta+z)}{f_\delta(x_\delta)}\right|
 \le \exp((2\tau+o(1))|\operatorname{Im} z|)
$$
on compact sets, using $M_\delta\ge1$ eventually. A subsequence converges locally uniformly to an entire function $U$ with $U(0)=1$ and $|U(z)|\le e^{2\tau|\operatorname{Im}z|}$. Along a further diagonal subsequence the fractional parts of $x_\delta$ converge to $\theta$ and membership of $\lfloor x_\delta\rfloor+j$ in $G$ stabilizes for each integer $j$. For every retained $j$, the bound at good integers and the divergence of $M_\delta$ yield $U(j-\theta)=0$. Every interval of $m$ consecutive indices contains at least $3m/4-O(K)$ retained indices, by discarding at most two incomplete blocks. Jensen's formula at radius $R$ thus bounds the mean of $\log|U|$ below by $(3R/4-O(K))\log 2$ using just the zeros inside $R/2$. Its upper bound is $2\tau R$, impossible since $3\log 2/4>1/2>2\tau$. This proves boundedness on the real axis and the required domination of the sampled numerator by its head.

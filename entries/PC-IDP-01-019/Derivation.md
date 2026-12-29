# Comparing two periodic profiles

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-019](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-019)

The problem is to decide whether the normalized contributions of two fixed cores have a limiting ratio.

For a fixed word $w=(w_i)$ of positive odd integers eventually one, form the core $2^iw_i$, of cost $c=\sum_i2^i(w_i-1)$. Its contribution means the number of stable words with exactly this core and total excess $h$. The normalization for the unmodified word is $b(h)$, the number of partitions of $h$ into powers of two. In a ratio the two costs need not coincide.

## Stable integer templates

Let $0<a_1<\cdots<a_n$ have subset sums separated by at least one for any two distinct subsets. Write $S_i=\sum_{j\le i}a_j$, $h_i=1+S_i-2^i$ and $h=h_n$. Then $h_i\ge0$ by packing. The first step is a finite bound for stabilization of the integer counts.

**A coordinate estimate.**
Put $N=1+S_k$, $a=a_k$. If $a<2^{k-1}$, the preceding subset sums in $[0,2a-1]$ are one-separated even on the circle of circumference $a$. Their positive pairwise differences $d$ satisfy $d\ge1$, $|d-a|\ge1$ and $2a-d\ge1$. Thus at most $\lfloor a\rfloor$ fit, so some preceding sum exceeds $2a-1$ and $N>3a$. The integer pairing version is due to Cambie, Gao, Kim and Liu.

Thicken all sums to unit intervals. The uncovered portion of $[0,N]$ has length $h_k$. Integrating its first Fourier character yields

$$
h_k\ge\frac{\sin(\pi/N)}{\pi/N}\prod_{j=1}^k 2\cos(\pi a_j/N).
$$

The chord of $\log_2(2\cos(\pi x))$ on $[0,1/3]$ gives a product at least $2^{k-3+3/N}$. For $N\ge2$ the sinc factor is at least $1-\pi^2/(6N^2)>1-1/N\ge2^{-3/N}$, the last bound by convexity on $[0,1/2]$. Hence $h_k>2^{k-3}$. Contraposition and $h_{k-1}=h_k+2^{k-1}-a_k$ imply by descent

$$
h\le2^{i-3}\quad\Longrightarrow\quad 2^{i-1}\le a_i\le2^{i-1}+h.
$$

**A finite list.**
Now take integers. Let $F(n,h)$ count increasing positive integer lists of length $n$ with distinct subset sums and total $2^n-1+h$. Denote its eventual constant value, once established, by $C(h)$. Let $m=4+\lceil\log_2(\max(1,h))\rceil$ and $n\ge m+h+1$. Enumerate $m$-element blocks $B$ consisting of $2^j(1+2u_j)$ for $0\le j<m$, $u_j$ nonnegative integers, with $c=2\sum_j2^ju_j\le h$. Let $T$ be the sum of the subset-sum set of $B$ with itself, allowing repetition. Enumerate ordered compositions of $h-c$ into positive parts, including the empty one for zero. Starting with $z=c$, accept a part $d$ precisely if $z-1-d\notin T$ and update $z$ to $z+d$. Pad between the block and the positive parts by unmodified powers of two to obtain length $n$. At position $i>m$ use $2^{i-1}$ plus the corresponding displacement.

To prove completeness, high displacements are nonnegative and total at most $h$. If a zero follows a high position $i$, the prefix sums through $i$ are distinct modulo $2^i$, since their span is below $2^{i+1}$ and a difference $2^i$ would collide after the next addition. Thus the prefix covers every residue. Evaluating the product of its generating factors at a primitive $2^i$-th root forces a weight congruent to $2^{i-1}$. By the coordinate estimate and ordering, only $a_i=2^{i-1}$ is possible. Positive high displacements therefore form a terminal segment of length at most $h$. At least the first high position is unmodified. The same residue argument at each order $2^j$, $1\le j\le m$, forces the low block to have all valuations $0,\ldots,m-1$.

Conversely these valuations preclude cancellation of the least valued term in a nonzero signed sum modulo $2^m$. Adding the unmodified powers preserves the property at successive levels. For a prefix of sum $2^k-1+z$, a collision with the next weight $2^k+d$ is equivalent, by complementation, to two old subset sums adding to $z-1-d$. Only low-block weights can enter this test since the target is less than $h$. This proves sufficiency. Sorting recovers the block and the positive segment uniquely. Thus $C(h)$ is computable by a finite sum independent of $n$.

**Translation series.**
Continue each block by unmodified powers forever. Its finite subset sums form $D$, containing every integer from $c$ on. Indeed the block sums give one representative modulo $2^m$ and have maximum $2^m+c-1$. Complementation gives $y\in D$ exactly when $c-1-y\notin D$, also for integers outside the initial interval. Put $A(D)=\{s\ge0:s+D\subset D\}$, allowing equality of sets. Then $s\in A(D)$ precisely when $c-1-s\notin D+D$. For any admissible high step put $E=z-c$ and $s=d-E$. A negative $s$ would give a target between $c$ and $h$, already represented in $D$. Thus $E$ updates to $2E+s$. The first positive displacement fixes the start of the finite tail. Reversing its translation parameters and padding by zeroes at higher indices gives

$$
\sum_{h\ge0} C(h)z^h
 =\sum_{(u_j)} z^c\prod_{i\ge0}\sum_{s\in A(D)}z^{2^i s}.
$$

Here the sum ranges over finite-support words indexed by valuations. Every coefficient is finite. The unmodified block alone gives the binary partition numbers $b(h)$.

## A finite decision for ratios of fixed core contributions

### Statement.
Fix two odd-part words, each eventually one. Use the core sumsets $D_i$, costs $c_i$ and translation sets $S_i=A(D_i)$ for the two words, here indexed by $i=1,2$. Put

$$
 r_i(z)=1-(1-z)\sum_{g\in\mathbb N_0\setminus S_i}z^g,
 \qquad R(z)=r_1(z)/r_2(z).
$$

The ratio of their contributions at excess $h$ has a limit as $h\to\infty$ if and only if there is a rational function $H$ with

$$
                R(z)=H(z)/H(z^2),\qquad H(0)=1,\qquad 0<|H(1)|<\infty .
$$

The limit is $H(1)$ and is positive. This gives a finite decision over the rationals. Against the unmodified binary word the condition is exactly $A(D_1)=D_1$, and the limit in this case is the reciprocal of the product of the odd parts.

### Local coefficient estimate.
We give the analytic step since convergence of a quotient of generating functions alone need not imply convergence of coefficient ratios. Let $S\subseteq\mathbb N_0$ be cofinite and contain zero. Write

$$
 H_S(v)=\sum_{s\in S}e^{-sv}=\frac{r_S(e^{-v})}{1-e^{-v}},\qquad
 P_S(z)=\prod_{j\ge0}\sum_{s\in S}z^{2^j s}.
$$

Here $r_S$ is the gap polynomial above. For any fixed integer $c$ take $t=(\log_2 h)/h$, $L=\log_2(1/t)$ and $v_j=2^jt$. We claim

$$
        [z^{h-c}]P_S(z)=(1+o(1))\,
                  \frac{t e^{t(h-c)}}{\sqrt{2\pi L}} P_S(e^{-t}).
$$

Take independent random variables $X_j$ with mass $e^{-v_j s}/H_S(v_j)$ at $s\in S$. Since $H_S(v)=1+O(e^{-v})$ for $v\ge1$, almost surely only finitely many terms are nonzero. The coefficient after removal of the exponential and product factors is $\Pr(\sum_j2^j X_j=h-c)$. Fourier inversion with $\theta=tu$ expresses it as

$$
 \frac{t}{2\pi}\int_{-\pi/t}^{\pi/t}e^{-itu(h-c)}
                  \prod_{j\ge0}\frac{H_S(v_j(1-iu))}{H_S(v_j)}\,du .
$$

For small positive $v$, $v H_S(v)$ extends analytically across zero with value one. Differentiation of $\log H_S$ therefore gives mean $1+O(v)$ and variance $1+O(v)$ for $vX$ at this scale. Its third absolute centered moment is bounded, by summing $(vs)^3e^{-vs}$ and dividing by $H_S(v)$. For $v\ge1$ these three bounds can be replaced by $O(v^3e^{-v})$, using the geometric series. Consequently the scaled sum has mean and variance $L+O(1)$ and the sum of third centered absolute moments is $O(L)$. At $u=y/\sqrt L$ with $y$ fixed, the integrand tends to $e^{-y^2/2}$. Indeed the centered characteristic factors have logarithms $-u^2\operatorname{Var}(v_jX_j)/2$ with total error $O(L|u|^3+Lu^4)$ by Taylor expansion and the uniform moment bounds, and $t(h-c)-L=O(\log L)$.

For $|u|\le L$ use the first $\lfloor L/2\rfloor$ factors. Since $v_j\le\sqrt t$ there, their product is bounded in modulus by

$$
   \exp(O((1+L)\sqrt t))\,(1+u^2)^{-\lfloor L/2\rfloor/2},
$$

by the same analytic expansion and summation of the $v_j$. All remaining factors have modulus at most one. For $|u|\le1$ this is bounded by a constant times $e^{-Lu^2/10}$ for large $L$, and for $1\le|u|\le L$ it is exponentially small in $L$. For the rest return to $\theta$. The finite gap sum and the geometric series bound each of the first two factors, $j=0,1$, by

$$
              \frac{C_S t}{t+\operatorname{dist}(2^j\theta,2\pi\mathbb Z)}.
$$

Indeed the squared denominator of the geometric term is $(1-e^{-v_j})^2+2e^{-v_j}(1-\cos(2^j\theta))$. Integrating the product over $Lt\le|\theta|\le\pi/2$ gives $O(t/L)$, and over $\pi/2\le|\theta|\le\pi$ gives $O(t^2\log(1/t))$. Both are $o(t/\sqrt L)$. Gaussian integration proves the estimate, including eventual positivity.

### The two-sided product.
The translation formula identifies the two contributions with the coefficients just estimated. Their ratio differs by $o(1)$ from

$$
                  \Psi(t)=\prod_{j\in\mathbb Z} R(e^{-2^jt}).
$$

Indeed $R$ is positive on $[0,1]$ with value one at both endpoints. Its logarithm on this ray is $O(v)$ for $v\downarrow0$ and $O(e^{-v})$ for $v\to\infty$, with $z=e^{-v}$. The negative-index product is $1+O(t)$ as $t\to0$. The full product converges locally uniformly, is positive, and is invariant under $t\mapsto2t$, hence bounded above and away from zero. The fixed costs give the factor $e^{-t(c_1-c_2)}\to1$.

Every phase occurs in the limit. For each $x\in[1,2]$ take the first sufficiently large integer $h$ with $t_h\le2^{-n}x$ for each successive $n$, where $t_h=(\log_2 h)/h$. Since $t_h$ eventually decreases to zero with $t_{h+1}/t_h\to1$, these choices give $2^nt_h\to x$. Thus convergence is equivalent to constancy of $\Psi$.

### From constancy to rationality.
On $|z|<1$ define $H(z)=\prod_{j\ge0}R(z^{2^j})$. It is meromorphic, since on compact subdisks the tail product converges uniformly to a nonvanishing analytic factor after omitting finitely many terms. It satisfies $H(z)=R(z)H(z^2)$. If $\Psi$ is constant $K$, then near $t=0$ on the positive ray

$$
                 H(e^{-t})=K\left(\prod_{j<0}R(e^{-2^jt})\right)^{-1}.
$$

The right side extends holomorphically and without zeros across zero by the $O(2^j|t|)$ bound there. This continues $H$ across $z=1$ with $H(1)=K$.

The following is the first-order case of the rationality principle for Mahler functions associated with Randé. See [Bell, Coons and Rowland, The rational–transcendental dichotomy of Mahler functions](https://arxiv.org/abs/1210.2070). We include a direct argument. The equation propagates a meromorphic neighborhood of a point on the unit circle to its square, using a local inverse and dividing by $R$. Images of a small open arc about one eventually cover the circle. The resulting continuations agree on the original disk and hence patch on overlapping small disks centered on the circle. We now have a disk of radius $\rho>1$. On it $H(z)/R(z)$ is even by the identity theorem, so it descends under $z\mapsto z^2$ to a meromorphic function on the disk of radius $\rho^2$. Iteration continues $H$ to the plane.

Choose $M>1$ beyond all finite zeros and poles of $R$. A pole of $H$ at $w$ with $|w|>M$ would give poles at every $w^{2^j}$ and then at every $2^j$-th root of $w^{2^j}$. This would give infinitely many on the compact circle of radius $|w|$. Hence $H$ has only finitely many poles. On the exterior $|1/R(z)|\le C|z|^d$ for some $C\ge1$ and nonnegative integer $d$. Iterate $H(z^2)=H(z)/R(z)$ from the annulus $M\le|z|\le M^2$ outwards, increasing $M$ if needed. At radius $r=|z|^{2^j}$ the bound grows by at most $C^j|z|^{d(2^j-1)}$, of polynomial growth in $r$. Clearing the finite poles gives an entire function of polynomial growth, hence a polynomial by Cauchy's estimates. Thus $H$ is rational.

Conversely a rational solution with the stated endpoint conditions equals the forward product by iteration from zero, first near zero and then meromorphically in the disk. In particular on $0<z<1$ it is finite and positive. The bilateral product telescopes to $H(1)$, proving sufficiency.

### The decision algorithm.
Use degree equal to the larger of numerator and denominator degrees in lowest terms. If $R=H/H(z^2)$, then $2\deg H=\deg(H/R)\le\deg H+\deg R$. Put $d=\deg R$. Compute the forward product through degree $2d$ at zero. Terms with $2^j>2d$ contribute only one to this truncation. Find polynomials $P,Q$ of degrees at most $d$ with $Q(0)=1$ and $QH-P=O(z^{2d+1})$ by rational linear equations on the truncation. A complex solution of these rational equations implies a rational one by elimination. Any two candidates give the same quotient, since the cross difference has degree at most $2d$ and vanishes to order at least $2d+1$. If no candidate exists answer negatively. Otherwise cancel common factors and check the functional identity and both endpoint conditions exactly. This proves termination and correctness even with removable zeros at one.

### Comparison with the binary word.
Now $R=r_S$ is a polynomial. A finite zero of $H$ would force every iterated square root of it to be a zero, by $H(z)=r_S(z)H(z^2)$. This contradicts rationality since $H(0)=1$. Thus $H=1/F$ for a polynomial $F$ with $F(0)=1$. Since $F(z^2)=r_S(z)F(z)$, every root of $F$ has a finite forward orbit under squaring and is a root of unity. So too is every root of $r_S$. If $c>0$ is the core cost then $c-1$ is the largest gap of $D$ and of $S=A(D)$, since $S\subseteq D$ and all integers from $c$ on translate $D$ into itself. Thus $r_S$ is monic of degree $c$ with real coefficients and constant term one. Its roots on the unit circle occur in conjugate pairs with multiplicities, so $r_S(z)=z^c r_S(1/z)$. Differentiation at one gives

$$
                  |\mathbb N_0\setminus S|=r_S'(1)=c/2 .
$$

Complement symmetry of $D$ gives the same gap count. The inclusion $S\subseteq D$ forces equality. For $c=0$ equality holds directly.

If $S=D$, unique binary residues for the odd parts give

$$
 r_S(z)=\prod_{j\ge0}\frac{1+z^{2^jw_j}}{1+z^{2^j}}
       =F(z^2)/F(z),\qquad
 F(z)=\prod_{j\ge0}\frac{1-z^{2^jw_j}}{1-z^{2^j}} .
$$

Only finitely many factors differ from one, and $F(1)=\prod_j w_j$. This gives the asserted limit. All constants in the coefficient argument may depend on the words. Passing to a growing collection of cores requires additional uniform estimates.

## Executing the finite decision

Compute $S_i$ from $D_i\cap[0,c_i)$ by testing $a+d\in D_i$ for $a+d<c_i$. All larger $a$ are automatically legal. Write the reduced quotient $R=N/D$ with $N(0)=D(0)=1$, using $D$ here for the denominator polynomial. The truncated forward coefficients $h_j$ satisfy
$$
 h_0=1,\qquad h_j=\sum_{l=0}^{\lfloor j/2\rfloor}N_{j-2l}h_l-\sum_{l=1}^jD_lh_{j-l}\quad(j>0).
$$
Take missing polynomial coefficients as zero. Both sums use only indices below $j$. After rational elimination with degrees at most $d=\max(\deg N,\deg D)$, check the candidate $P/Q$ by
$$
 P(z)Q(z^2)D(z)=Q(z)P(z^2)N(z).
$$
Both sides have degree at most $4d$. Reduce $P/Q$ before evaluating it at one. For $d=0$ the normalized quotient is one and the phase is constant, independently of the two costs.

[Source notes and prior work](references.md)

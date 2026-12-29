# A fixed core and its oscillatory profile

For the core contribution divided by the binary partition count, the proposed convergence criterion is $A(D)=D$. Its predicted limit in that case is the product of the inverse odd parts.

A local coefficient estimate gives the full range of limiting phases. Constancy forces rationality of a first-order Mahler function. Reciprocal symmetry and the gap count then give the converse. All words here are fixed.

## Setting

How does fixing total excess constrain positive integer weights and the number of admissible sets? We distinguish a finite stopping rule from sharper counts and proposed growth exponents.

## Stable integer templates

Let $0<a_1<\cdots<a_n$ have subset sums separated by at least one for any two distinct subsets. Write $S_i=\sum_{j\le i}a_j$, $h_i=1+S_i-2^i$ and $h=h_n$. Then $h_i\ge0$ by packing. We give a self-contained stopping bound for integer counts, followed by a sharper threshold.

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

## Sharper statements to distinguish from the stopping bound

Define $U(h)=1+\max(\{n\ge1:F(n,h)\ne C(h)\}\cup\{0\})$. The pointwise formula for $h\ge33$, $R=\lceil\log_2 h\rceil$, $H=2^R$, $q=H/4$, is the following ordered test. Return $2R$ at $H$ and at $H-3$ for even $R$. Otherwise return $2R-1$ at $3q-3$ and throughout $[3q,H]$. Return $2R-2$ elsewhere. The indices from zero through 32 are

$$
\begin{array}{c|l}
0\text{--}8&1,1,3,2,4,3,5,6,6\\
9\text{--}16&7,6,7,7,8,7,8,8\\
17\text{--}24&8,8,8,8,9,8,9,9\\
25\text{--}32&9,9,9,9,9,9,9,10 .
\end{array}
$$

The finite stopping test, the maximum over an interval of defects and the index at a single defect answer distinct questions. The stopping test alone gives neither of the two sharper conclusions.

For the growth questions use natural logarithms. Read the odd parts in reverse valuation order starting at the highest modified position. Starting with $D_0=\mathbb N_0$, insert an odd $w_j$ by $D_j=2D_{j-1}\cup(w_j+2D_{j-1})$. A failure means $w_j\notin D_{j-1}$. The comparison integral used in the lower-exponent question is

$$
J(s)=\frac12\int_0^1\frac{du}{(2-u)(2+u)^s}
       +\frac12\int_1^\infty\frac{du}{u(2+u)^s}.
$$

It decreases continuously from infinity to zero for $s>0$. A proposed exponent defined by $J(\gamma_+)=1$ must be distinguished from the existence of a limiting exponent for all cores. Counting fixed words alone cannot justify a uniform asymptotic over growing words.

## Growth estimates for the stable count

We prove the following two-sided bound. With $b(h)$ counting binary partitions, and $\gamma_+$ as defined by the integral above,

$$
\tfrac12<\gamma_+\le\liminf_{h\to\infty}\frac{\log(C(h)/b(h))}{\log h}
 \le\limsup_{h\to\infty}\frac{\log(C(h)/b(h))}{\log h}
 \le \tfrac45+\log_2(28/25).
$$

We also bound the additive contribution by $O(\sqrt h\,b(h))$.

**Translation weights.** 
Write $w_i=1+2u_i$ for the odd parts, eventually one. Write $D_i$ for the sums formed with $w_i,2w_{i+1},\ldots$, $S_i=A(D_i)$, $H_i(t)=\sum_{a\in S_i}e^{-ta}$, and $m_i=\max_{j\ge i} w_j$. Put $P_w(e^{-t})=\prod_{\ell\ge0}H_0(2^\ell t)$ and $B(z)=\prod_{\ell\ge0}(1-z^{2^\ell})^{-1}$. The core cost is $c=\sum_i2^i(w_i-1)$. By the translation formula, its contribution is $[z^{h-c}]P_w(z)$.

Let $R_i(t)$ be the ratio of the odd and even sums in $H_i(t)$. From $D_i=2D_{i+1}\cup(w_i+2D_{i+1})$ the even translations are $2S_{i+1}$ and the odd ones are $w_i+2a$ with $a,a+w_i\in S_{i+1}$. In these pairs either the first or the second entry is odd. Bounding the sum on the first entries separately for these two possibilities gives

$$
R_i(t)\le\min\left(e^{-tw_i},
 2\cosh(tw_i)\frac{R_{i+1}(2t)}{1+R_{i+1}(2t)}\right).
$$

Indeed, the second possibility costs a factor $e^{2tw_i}$ when the weight of the second entry is used. Starting with the ordinary tail $R_i(t)=e^{-t}$, backward induction gives $R_i(t)\le e^{-tm_i}$. When $w_i\le m_{i+1}$ one has the additional factor $\cosh(tw_i)/\cosh(tm_i)$ on this bound.

**From products to single coefficients.** 
Given the translations in columns $\ell\ge1$, at most one translation fits column zero. Consequently

$$
[z^{h-c}]P_w(z)\le e^{t(h-c)}P_w(e^{-2t}).
$$

Decompose $H_i(v)=H_{i+1}(2v)(1+R_i(v))$. For fixed $i$, multiply the factors for the columns $\ell\ge1$, using $\prod_{\ell\ge1}(1+z^{2^\ell})=(1-z^2)^{-1}$. At $x=2^it$ the resulting factor in an upper bound for $e^{-tc}P_w(e^{-2t})/B(e^{-2t})$ is

$$
e^{-x(w_i-1)}\frac{1-e^{-2x}}{1-e^{-2m_i x}} .
$$

All products converge for $t>0$ by comparison with the ordinary product. Scan from high positions down. If the preceding maximum is $m$, summing the factors over odd $w\le m$ gives $r_m(x)=(1-e^{-(m+1)x})/(1-e^{-2mx})$. Each odd $w>m$ contributes $k_w(x)=\sinh x/\sinh(wx)$ and makes $w$ the new maximum.

For $m\ge M\ge5$ use the weight $f_s(m)=m^{-s}$. We first bound the sum of child weights divided by the parent weight with $s=1$. Monotonicity in $v$ gives

$$
\sum_{\substack{w>m\\w\ {\rm odd}}}k_w(x)m/w
 \le\frac{m\sinh x}{2}\int_m^\infty\frac{dv}{v\sinh(vx)}
 \le\frac{\sinh x/x}{1+e^{mx}} .
$$

For the last step subtract $\int_y^\infty du/(u\sinh u)$ from $2/[y(1+e^y)]$. The difference tends to zero and has derivative $2(1/\sinh y-1/y)/(y(1+e^y))\le0$. Also

$$
1-r_m(x)=\frac{e^{-x}-e^{-mx}}{2\sinh(mx)}
 \ge (1-1/m)e^{-x}/(1+e^{mx})
$$

by concavity of $1-e^{-z}$. Thus the ratio including the nonrecord term is at most $1+O(1/M)+\epsilon(x)$, with $\epsilon(x)=O(x)$ up to one and $O(e^{-2x})$ thereafter. The large-$x$ estimate follows directly by dropping the deficit. Such nonnegative errors sum to $O(1)$ over $x=2^it$, uniformly in $t$.

For $0<s<1$, use $k_w(x)\le1/w$. The additional cost relative to $s=1$ is bounded by

$$
\sum_{\substack{w>m\\w\ {\rm odd}}}\frac{(w/m)^{-s}-(w/m)^{-1}}w
 \le\frac12\int_1^\infty\frac{y^{-s}-y^{-1}}y\,dy+O_s(1/M)
 =\tfrac12(1/s-1)+O_s(1/M).
$$

The mesh is $2/m$ and the integrand has finite total variation. Set $s=4/5$. The bound so far is $9/8$ up to the stated errors. We save $1/200$ as follows.

If $mx\le1$, choose $\ell\ge1$ with $v=2^\ell mx\in[1,2]$. For $w\le m/2$, the refined ratio of hyperbolic cosines reduces the factor at this column by a relative amount of at least

$$
\frac{1-\cosh(1/2)/\cosh(1)}{1+e^2}>\frac3{100}.
$$

Here $\cosh(v/2)/\cosh(v)$ decreases. The numerical inequality follows for instance from $\cosh(1/2)<1.128$, $\cosh(1)>1.543$ and $e^2<7.39$ by the exponential series. Distinct positions use distinct factors even if they use the same column. At least a third of the nonrecord odd choices satisfy this restriction and their weights are the largest. As $r_m(x)\ge1/2$, the saving is sufficient. If $mx\ge1$, in the difference estimate retain $wk_w(x)$. For $x\le1$ this is at most $1/\sinh(1)+O(x^2)$ by monotonicity of $v/\sinh v$. For $x\ge1$ it is at most $1/\sinh(1)$ for $m\ge5$, by monotonicity in $x$ of $\sinh(x)/\sinh(wx)$. This saves at least $(1-1/\sinh(1))/8>1/200$ up to admissible errors.

There are at most $\lfloor\log_2 h\rfloor$ positions to scan since a modified position $i$ costs at least $2^{i+1}$. Begin with maximum one. Before reaching $M$ there are fewer than $M$ strict records, with at most polynomially many choices in $\log h$ for their values and locations for fixed $M$. The intermediate sums $r_m$ are at most one. At the first record reaching $M$ the sum of weighted factors is at most $\sum_{w\ge M}w^{-1-s}$. For the remaining positions the weighted bound just proved multiplies, by backward induction on the number of steps. Removing the weight at the end costs at most $(h+1)^s$ on the retained words. Hence the sum of normalized products has upper logarithmic exponent at most $s+\log_2(28/25+O(1/M))$. Take $M$ to infinity after taking the upper limit.

**Comparison with binary partitions.** 
Take $j=\lfloor\log_2(h/\log_2 h)\rfloor$ and $t=j/h$ for large $h$. Let $V_j(u)=u^j/(j!\,2^{j(j+1)/2})$. For integral $u\ge0$ we have $b(u)\ge V_j(u)$. Indeed, round down the multiplicities in the simplex for parts $2,4,\ldots,2^j$ and fill with ones. Each lattice point accounts for volume at most one. Since $2^jt$ is bounded above and away from zero, the expansion $-\log(1-e^{-v})=-\log v+O(v)$ on the first $j$ factors and the summable tail give

$$
b(h)\le e^{th}B(e^{-2t})\ll V_j(h)e^j j!/j^j\ll V_j(h)\sqrt j .
$$

This transfers the exponent without any local limit theorem. Expanding $\log V_j(h)$ by Stirling's formula with $j=(\log h-\log\log h)/\log2+O(1)$ gives, for $L=\log h$,

$$
\log C(h)=\frac{L^2}{2\log2}-\frac{L\log L}{\log2}+O(L).
$$

**A matching scale for the lower comparison.** 
For each $i$ choose a legal shift $2^i v_i\in S_0$ with $v_i$ odd and eventually one. The partitions with these parts inject into the tail words. Expand the multiplicity of each part in binary, using the indicated subset of parts in each column. All sums are legal translations by addition and have unique expansions by the least valuation argument. Write $P^*(z)=\prod_i(1-z^{2^i v_i})^{-1}$, $c_*=\sum_i2^i(v_i-1)$. Then

$$
B=P^*Q,\qquad Q=\prod_i(1+z^{2^i}+\cdots+z^{(v_i-1)2^i}).
$$

The subset sums of these parts cover every integer at least $c_*$ by the residue argument. Thus, for any monomial of degree $d$ in $Q$, appending a fixed representation of $c_*+d$ injects the partitions counted by $[z^{h-c-c_*-d}]P^*$ into those at $h-c$. Summing separately over the $\prod_i v_i$ monomials gives

$$
[z^{h-c}]P_w\ge [z^{h-c}]P^*\ge b(h-c-c_*)/\prod_i v_i .
$$

Start with a large odd root $N$, one weight, and shift $N$. If the current $k$ weights sum to $S$, the translation set contains all multiples of $2^k$ and every integer at least $S-2^k+1$. Double the weights and prepend a new odd weight $w$. Double all existing shifts and use the new odd shift $v=w+2a$ with $a=0$ for $w\ge S$ and $a=2^k\lceil(S-w)/2^k\rceil$ otherwise. Both $a,a+w$ were legal translations. The new sum is $S'=2S+w$. In the second case $v\le2S-w+2^{k+1}$ with $2^{k+1}/S\le4/N$.

For $0<\gamma<\gamma_+$, truncate the integral $J(\gamma)>1$ to $[\eta,B_0]$ with $0<\eta<1<B_0$ while preserving strictness. Replace $2-u$ by $2-u+4/N$ on the lower interval. For large fixed $N$ the sum of integrals still exceeds one. By the mesh $2/S$ Riemann sum, uniformly for $S\ge N$ after increasing $N$,

$$
\sum_{\substack{w\ {\rm odd}\\\eta\le w/S\le B_0}}
 v^{-1}(S/S')^\gamma\ge1 .
$$

Take $X=h/(\log h)^4$ and stop a branch when $S>X/(2+B_0)$. The sum of the products of $1/v$ over distinct leaves is $\gg_\gamma X^\gamma$ by multiplying the last inequality down the tree. Each leaf has $S\le X$, depth $O(\log X)$, and is uniquely readable from its last modified odd part $N$ and the intervening odd parts. Each chosen shift after subsequent doublings is $O(S)$, giving $c+c_*=O(X\log X)$. For this loss $d$ the simplex estimate gives $b(h-d)/b(h)\gg (1-d/h)^j/\sqrt j\gg1/\sqrt j$. This suffices for the lower logarithmic exponent by taking $\gamma$ up to $\gamma_+$. Finally,

$$
J(1/2)\ge\frac{\log2}{2\sqrt3}
 +\frac1{2\sqrt2}\log\frac{\sqrt3+\sqrt2}{\sqrt3-\sqrt2}>1
$$

by the substitution $v=\sqrt{2+u}$ in the second integral. The bounds $\log2>0.69$, $\sqrt3<1.74$, $\sqrt2<1.415$ and $(\sqrt3+\sqrt2)^2>9.89>e^{2.29}$ suffice.

**The additive share.** 
If $D_0$ is additive, $S_0=D_0$ and $P_w=P^*$ with $v_i=w_i$, by the same binary expansion in both directions. Write $p(n)=[z^n]P^*$ and $q_d=[z^d]Q=q_{c-d}$. For each $0\le d\le c$ exactly one of $c-d,d-1$ lies in $D_0$ by complement symmetry. Accordingly $p(h-c)$ is bounded by either $p(h-d)$ or $p(h-1-(c-d))$ by appending a representation. Multiplying by $q_d$ and summing gives $p(h-c)\prod w_i\le b(h)+b(h-1)\le2b(h)$. Additivity passes to $D_{i+1}$ by considering even pairs. Also $2w_i\in D_i$ implies $w_i\in D_{i+1}$, so $w_i\ge w_{i+1}$. Summing by multiplicity gives

$$
C_{\rm add}(h)\le 2b(h)\prod_{\substack{3\le w\le h+1\\ w\ {\rm odd}}}(1-1/w)^{-1}
 \ll \sqrt h\,b(h)
$$

by the odd harmonic sum. The share therefore tends to zero.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

If two recurring phases give different positive limits there is no overall limit. Proving the converse requires convergence uniform in phase or an equivalent compactness argument, as well as positivity of the normalization.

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

## Why reciprocity leaves no missing translations
Write $S=A(D)$ and use the gap polynomial $r_S=(1-z)\sum_{a\in S}z^a$. When the cost $c$ is positive, $r_S$ has degree $c$. Its derivative at one is the number of gaps of $S$. If the two-word test holds against the binary word, reciprocity gives $r_S(z)=z^c r_S(1/z)$. Differentiation at one gives $2r'_S(1)=c$ since $r_S(1)=1$. Complementation already gives exactly $c/2$ gaps of $D$, and $S\subseteq D$ since $0\in D$. Equal gap counts force equality. If $S=D$, factor the unique subset expansion into binary columns. The finite ratio factors $(1-z^{2^i})/(1-z^{2^i w_i})$ have values $1/w_i$ at one. At cost zero the product is empty.

## Application

Apply the two-word test with the second word ordinary. Its translation set is $\mathbb N_0$ and its normalized gap factor is one. The reciprocal-symmetry criterion in the comparison with the binary word forces all translations to exhaust $D$. Conversely $A(D)=D$ permits the column factorization into the odd parts, and evaluation at the regular endpoint gives $\prod_i w_i^{-1}$.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Related results

See [the source comparison](references.md#earlier-dyadic-classification) for Johnson's classification, counting formula and table of small defects. These overlaps are credited to Johnson.

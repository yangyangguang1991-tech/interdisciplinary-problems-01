# A sublogarithmic number of failed insertions

The proposed contribution with exactly $k(h)=o(\log h)$ failures is $b(h)h^{\lambda+o(1)}$, with the same exponent as the additive layer.

Read odd parts in reverse. An insertion fails when the new odd value is absent from the full previous sumset. Cutting at failures and encoding all segment lengths together costs $\log\binom{O(\log h)+k}{k}=o(\log h)$. Encoding each cut separately need not have that property.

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

If $N=O(\log h)$ and $k=o(\log h)$, then $\log\binom Nk\le k\log(eN/k)=o(\log h)$ for $1\le k\le N$. This pays for choosing positions. It does not pay for unbounded costs at the chosen positions. Treat $k=0$ separately.

## Growth of additive words and sparse failures

Read the modified odd digits $w_1,\ldots,w_n$ from high valuation to low, including internal ones but starting at $w_1\ge3$. In this section $D_0=\mathbb N_0$ and $D_i=2D_{i-1}\cup(w_i+2D_{i-1})$. Let $c=\sum_i2^{n-i}(w_i-1)$. An insertion fails when $w_i\notin D_{i-1}$. The even-even and odd-odd sums show that $D_i$ is additive only if $D_{i-1}$ is additive and $w_i\in D_{i-1}$. Conversely these conditions handle all three parities of pairs. Thus additive final sets are exactly words with no failures.

### A continuous partition function.

Write $W(H)=1+\sum\prod_i w_i^{-1}$ over nonempty additive words of cost at most $H$. For each $i\ge2$, membership gives exactly one expansion

$$
 w_i=w_{i-1}+\sum_{j\le i-2}2^{i-1-j}e_{ij}w_j+2^{i-1}a_i,
 \qquad e_{ij}\in\{0,1\},\quad a_i\in\mathbb N_0 .
$$

Successive parities recover the bits and then the quotient. In particular the word is nondecreasing. For real $T>0$ define $Z(T)$ as follows. For each length $n$ integrate on $1\le x_1\le\cdots\le x_n\le e^T$ with measure $\prod_i dx_i/(2x_i)$. Take the expectation over independent fair bits $e_{ij}$ of the indicator of all inequalities

$$
       x_i\ge x_{i-1}+\sum_{j\le i-2}2^{i-1-j}e_{ij}x_j .
$$

Sum over $n\ge0$, including mass one for the empty word. Cutting at $e^T$ in the integral of length $T+U$, dropping interactions across the cut and rescaling the second interval gives $Z(T+U)\le Z(T)Z(U)$. Also $1\le Z(T)\le e^{T/2}$ by the simplex volumes. Dividing a long interval into fixed-length intervals and one remainder gives
$\lambda=\lim_{T\to\infty}\log Z(T)/T=\inf_{T>0}\log Z(T)/T$.

### Two explicit comparisons.

Put $I(a,s)=\frac12\int_a^\infty du/(u(2+u)^s)$ and $I(a,b,s)=I(a,s)-I(b,s)$. Then $\lambda$ lies between the roots obtained by setting the spectral radius of the first matrix and the scalar in the second formula equal to one:

$$
 M_s=\begin{pmatrix}I(3/4,2,s)&I(2,s)\\I(1,2,s)&I(2,s)\end{pmatrix},
 \qquad Q_s=\frac{1+2sI(1,s)}{8s^2}.
$$

Both decrease strictly from infinity to zero in the indicated comparisons. For the first, use monotonicity of positive matrices and the lower right entry near zero. For the second the integral representation below gives monotonicity.

For the lower bound take $1\le x_1\le2$, and at depth $i$ put $S=\sum_{j\le i}2^{i-j}x_j$, $r=x_i/S$. Write the next point as $uS$. Its random minimum allowed $u$ lies in $[r,1]$ and has expectation $(1+r)/2$. Distinguish the states $r\le1/2$ and $r>1/2$. The next state is the first exactly for $u\le2$ since $S'=(2+u)S$. Discount by $(S/S')^s$. Convexity and decrease of $I(a,2,s)$ in $a\le1$ and Jensen's inequality give the matrix lower bound. For $s$ below the first root truncate $u$ at some $B>2$ keeping the spectral radius above one. Weight nodes by the positive right eigenvector and by $S^{-s}$. Integrated child weight dominates parent weight, including the expectations over the new bits. Stop at the first $S>e^T/(2+B)$. The stopping depth is bounded for fixed $T$ since $S$ at least doubles. Then $S\le e^T$ and the resulting leaves give $Z(T)\gg_s e^{sT}$.

For the upper bound put $g_i=\log(x_i/x_{i-1})$, $x_0=1$. In rows $i=3,5,\ldots$ retain only the bit $e_{i,i-2}$. On a one it requires $g_i\ge\log(1+2e^{-g_{i-1}})$. The disjoint pairs of gaps contribute to the Laplace integral of $Z$ at $s$ a factor per pair of

$$
 \frac{1+\int_0^1(1+2v^{1/s})^{-s}\,dv}{8s^2}.
$$

Indeed integrate the second gap first with density $e^{-sg}/2$, average over the bit, and use $v=e^{-sg_{i-1}}$. Substituting $u=v^{-1/s}$ gives $Q_s$. The at most two unpaired gaps have finite integrals. Integrating the final slack in $T$ contributes $1/s$. Thus $Q_s<1$ gives a finite Laplace integral and $\lambda\le s$.

For reproducibility substitute $z=2/(2+u)$ and expand $1/(1-z)$ to obtain

$$
          2I(a,s)=(2+a)^{-s}\sum_{j\ge0}
                  \frac{(2/(2+a))^j}{s+j}.
$$

After $n$ terms the omitted series before the prefactor is at most $z_0^n/((s+n)(1-z_0))$ with $z_0=2/(2+a)$. The script `exponents.py` encloses the prefactor by the series for twice the inverse hyperbolic tangent at $(1+a)/(3+a)$ and the exponential series, with geometric tail bounds. The diagonal entries of $M_s$ are below one at both endpoints tested. The sign of $\det(I-M_s)$ changes from negative to positive between $0.43226$ and $0.43227$. The sign of $1-Q_s$ changes the same way between $0.47733$ and $0.47734$. In particular $\lambda>0.4$.

### From integer words to the integral.

In $[Y,Ye^L)$ restart the word with no previous constraints, summing $\prod w_i^{-1}$ over additive words. For fixed $L$ this sum tends to $Z(L)$ as $Y\to\infty$. At fixed length split all odd integers by residues modulo $2^{\max(1,n-1)}$. Conditional on earlier residues, each new odd residue modulo $2^{i-1}$ chooses the $i-2$ bits bijectively by successive parities. The remaining condition is precisely nonnegativity of the quotient. Riemann sums on each residue grid therefore have the stated limit. Equalities and constraint boundaries are hyperplanes of measure zero. Doubling the weight of each letter gives an unconstrained nondecreasing sum bounded by $\prod_{Y\le w<Ye^L,\ w\ {\rm odd}}(1-2/w)^{-1}=O_L(1)$ for large $Y$, proving a uniform geometric length tail. Restarting at successive intervals of log length $L$ relaxes the constraints. Initial bounded digits have a finite product since all are at least three. As $w_i\le H+1$, this proves $\limsup\log W(H)/\log H\le \log Z(L)/L$ for every $L$.

### Mass away from the two ends.

Fix $\epsilon>0$. Restrict the continuous integral to words satisfying, for every $i$,

$$
 i\log3\le\log x_i+\epsilon T,\qquad
 (n-i)\log2\le T-\log x_i+\epsilon T .
$$

The discarded mass is $o(e^{\lambda T})$. For a failure of the first inequality cut at $u=\lceil\log x_i\rceil$ capped at $T$. There must be at least $a(u-1+\epsilon T)$ points to its left, with $a=1/\log3$. Dropping restrictions in this part and weighting each point by $2a$ bounds that mass by
$\exp(a(1-\log(2a))u-a\log(2a)\epsilon T+O(1))$.
The complementary interval contributes at most $K_\eta e^{(\lambda+\eta)(T-u)}$ for every $\eta>0$ by the limit just proved. For the second failure cut at $\lfloor\log x_i\rfloor$ and apply the same estimate to the final interval with $a=1/\log2$. The two rates $a(1-\log(2a))$ are below $0.4$, and $2a>1$. Taking $\eta$ sufficiently small compared with $\epsilon$ and summing over $O(T+1)$ cuts proves the claim. Retained words have $n=O(T)$ and mass at least $(1-o(1))e^{\lambda T}$.

### Reverse rounding with an arbitrary initial set.

This version also works after earlier failures. Let $A$ be the set of legal translations of the initial infinite sumset, and take an integer $S\ge1$ at least its finite weight sum, so $[S,\infty)\cap\mathbb Z\subseteq A$. The empty initial word permits $S=1$. When $w\in A$, the new translation set after insertion is exactly $2A\cup(w+2A)$. Indeed the extra test $a+w\in A$ for an odd translation $w+2a$ follows by closure under addition. Also $A$ lies in the sumset since zero is represented.

Set $M=Se^{2\epsilon T}$, $q_1=2$, $q_i=2^{i-1}$ for $i\ge2$. Define successively

$$
 E_i=q_i(S+1)+\sum_{j<i}2^{i-1-j}E_j,\qquad \Delta_i=E_i-q_i .
$$

Take the smallest $w_i\ge Mx_i+\Delta_i$ in the odd residue class specified by the row bits and the previous rounded letters, modulo $q_i$. Then $w_i\le Mx_i+E_i$. The reserve in $\Delta_i$ leaves quotient at least $S$ in the row expansion, and the first letter is already at least $S$. By induction every inserted letter is a legal translation, hence succeeds. The recurrence gives $E_i\le 2\cdot3^i(S+1)$ by substitution. The first end condition gives $w_i=Mx_i(1+O(e^{-\epsilon T}))$ uniformly. Given the rounded output one recovers every bit. Each inverse coordinate has width at most $q_i/M$. The probability of its mask times the density factor $1/2$ is $1/q_i$, so the inverse mass is at most $(1+o(1))\prod_i w_i^{-1}$, using $n=O(T)$. The second end condition bounds $2^n S+\sum_i2^{n-i}w_i$ by $Se^{(1+3\epsilon+o(1))T}$, including the initial term by taking $i=1$ and using $x_1\ge1$.

With the empty initial word take $T=\log H/(1+4\epsilon)$. The rounded words have cost at most $H$ eventually. Letting $\epsilon$ tend to zero proves $\log W(H)/\log H\to\lambda$. For each additive word the coefficient comparisons of this manuscript put its contribution between $b(h-2c)/\prod w_i$ and $2b(h)/\prod w_i$. If $c\le h/(\log h)^2$, the simplex estimates with $j=\lfloor\log_2(h/\log_2 h)\rfloor$ give
$b(h-2c)/b(h)\gg(1-2c/h)^j/\sqrt j=h^{-o(1)}$.
Using this smaller cutoff below and $H=h$ above proves the claimed additive exponent without a local limit assumption.

### An upper bound for sparse failures.

In the product bound after removing translation column zero, a letter $a$ with updated running maximum $m$ contributes at most

$$
 e^{-x(a-1)}\frac{1-e^{-2x}}{1-e^{-2mx}},
$$

where $x$ is the positional scale $2^it$ in increasing valuation order. The global conversion factor is $O(\sqrt{\log h})$. At $a=m$ the factor is $\sinh x/\sinh(mx)\le1/m$. With the previous record $m$ unchanged, the sum over all odd $1\le a\le m$ is $(1-e^{-(m+1)x})/(1-e^{-2mx})\le1$.

Cut immediately before each failure. Restarting a segment with $\mathbb N_0$ enlarges the incoming sumset and each insertion is inclusion preserving. The first letter of the segment now succeeds, and every later success persists. Thus each restarted segment is nondecreasing and additive, as is each contiguous subword after restarting. In each segment remove the initial letters strictly below the previous global record. Summing over these deleted letters costs at most one per position by the unchanged-record estimate, even if one forgets all success restrictions there. The retained letters form a globally nondecreasing list of odd integers at least three, with factors at most their reciprocals. The retained parts need not be mutually compatible across cuts.

For length $n\le\log_2 h$ and $p$ segments the deleted and retained lengths have at most $\binom{n+2p-1}{2p-1}$ encodings. For $p\le k+1$, $k=o(\log h)$, summing over both indices costs $\exp(o(\log h))$ by $\binom{N}{r}\le(eN/r)^r$. In the fixed logarithmic bins of width $L$, at most $k$ bins can contain more than one retained segment since their letters are ordered. Choosing these bins has the same subpower cost. Each such bin has bounded unrestricted nondecreasing weight by the odd harmonic product. Every other bin contains at most one contiguous piece and has weight tending to $Z(L)$ as its left endpoint tends to infinity. Fixing the segment lengths means the ordered list already specifies which positions came from which segment. Thus no additional choices per letter are required. Let $L$ approach the infimum for $\log Z(L)/L$. The contribution from at most $k$ failures is at most $b(h)h^{\lambda+o(1)}$.

### A matching lower bound with exactly the prescribed failures.

Begin with the single digit three. Write $S$ for the finite weight sum and $S_v$ for the analogous sum of legal auxiliary shifts, initially also three. Given $S_v\le3S$, insert an odd $w_1\in[4S,5S]$, then an odd $w_2\in[S,2S]$. The first is a legal translation and may itself be used as its auxiliary shift. The second is below the new smallest odd element and fails. If $c_1$ is the cost after the first insertion, then $c_1$ and $c_1+w_2$ are legal translations. Thus $v_2=w_2+2c_1\le16S$ is a legal odd auxiliary shift. The new sums satisfy

$$
 S'=4S+2w_1+w_2\in[13S,16S],\quad
 S'_v\le4S_v+26S\le3S'.
$$

Each interval supplies at least $S/2$ odd choices. The new inverse auxiliary weight summed over choices is at least $1/320$ times the old weight. After $k$ cycles every seed has length $1+2k$, exactly $k$ failures, $S\le3\cdot16^k$ and total inverse auxiliary weight at least $320^{-k}/3$ over the seeds.

Apply reverse rounding to every seed at the common parameter
$T=(\log h-k\log16-4\log\log h)/(1+4\epsilon)$.
All new letters are legal and use themselves as auxiliary shifts. Old shifts double at every insertion. Both costs are at most $h/(\log h)^2$ eventually by the end bounds and $S_v\le3S$. The initial seed is recovered from the first $1+2k$ letters. Using the lower coefficient bound with the two costs and the simplex comparison now gives a contribution at least
$b(h)h^{-o(1)}320^{-k}e^{\lambda T}/3$.
Let $\epsilon$ decrease to zero after the limit in $h$. Since $k=o(\log h)$, the exact layer has exponent $\lambda$, including $k=0$.

## The cost of an exact failure count
The seed starts with the legal letter three. At each stage the large letter translates the old set into itself, while the small odd letter is below the new least odd element. Thus a pair adds exactly one failure, even when the previous set had gaps. Each pair increases the size scale by at most a fixed factor, and the reciprocal weight estimate sums over all choices in the two intervals. The resulting logarithmic loss is $O(k+1)$, which is $o(\log h)$ under the stated hypothesis. The continuation uses only legal insertions. For $k=0$ this is just the additive construction. On the upper side the layer with exactly $k$ is contained in the one with at most $k$ failures.

## Application

The upper estimate in the sparse-failure argument counts every word having at most the specified number of failures. For the lower estimate the seed contains exactly that many failed insertions. All later letters are legal translations, so the same lower bound holds for the exact layer. The seed loss $k\log320$ and the shortening $k\log16$ are both $o(\log h)$.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Related results

See [the source comparison](references.md#earlier-dyadic-classification) for Johnson's classification, counting formula and table of small defects. These overlaps are credited to Johnson.

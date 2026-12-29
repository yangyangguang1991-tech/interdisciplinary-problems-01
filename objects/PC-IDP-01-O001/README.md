# Distinct subset sums with bounded excess

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-O001 · First edition · v1.0.0

**Subject** · Additive combinatorics

How does fixing total excess constrain positive integer weights and the number of admissible sets? We distinguish a finite stopping rule from sharper counts and proposed growth exponents.

## Definition and normalization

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

[Research article](../../articles/PC-IDP-01-A001/README.md) · [Problem family](../../families/PC-IDP-01-F001/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-001](../../entries/PC-IDP-01-001/README.md) | A finite classification for fixed excess | Partially Resolved |
| [PC-IDP-01-002](../../entries/PC-IDP-01-002/README.md) | Eventual constancy of the unordered count | Partially Resolved |
| [PC-IDP-01-003](../../entries/PC-IDP-01-003/README.md) | Peeling the largest integers | Partially Resolved |
| [PC-IDP-01-004](../../entries/PC-IDP-01-004/README.md) | Separated real subset sums | Partially Resolved |
| [PC-IDP-01-005](../../entries/PC-IDP-01-005/README.md) | A generating series from admissible translations | Partially Resolved |
| [PC-IDP-01-006](../../entries/PC-IDP-01-006/README.md) | The slowest stabilization in a dyadic interval | Partially Resolved |
| [PC-IDP-01-007](../../entries/PC-IDP-01-007/README.md) | Leading growth of the stable count | Partially Resolved |
| [PC-IDP-01-008](../../entries/PC-IDP-01-008/README.md) | Finding the first dimension by finite search | Partially Resolved |
| [PC-IDP-01-009](../../entries/PC-IDP-01-009/README.md) | Exceptions one dimension below the dyadic bound | Partially Resolved |
| [PC-IDP-01-010](../../entries/PC-IDP-01-010/README.md) | Nonuniqueness of the slowest excess | Partially Resolved |
| [PC-IDP-01-011](../../entries/PC-IDP-01-011/README.md) | The next logarithmic term | Partially Resolved |
| [PC-IDP-01-012](../../entries/PC-IDP-01-012/README.md) | A fixed core and its oscillatory profile | Partially Resolved |
| [PC-IDP-01-013](../../entries/PC-IDP-01-013/README.md) | A polynomial comparison with binary partitions | Partially Resolved |
| [PC-IDP-01-014](../../entries/PC-IDP-01-014/README.md) | A branching lower bound beyond the square root | Partially Resolved |
| [PC-IDP-01-015](../../entries/PC-IDP-01-015/README.md) | The proportion of additive cores | Partially Resolved |
| [PC-IDP-01-016](../../entries/PC-IDP-01-016/README.md) | A positive fraction of exceptional excesses | Partially Resolved |
| [PC-IDP-01-017](../../entries/PC-IDP-01-017/README.md) | The second exceptional layer | Partially Resolved |
| [PC-IDP-01-018](../../entries/PC-IDP-01-018/README.md) | The additive growth exponent | Partially Resolved |
| [PC-IDP-01-019](../../entries/PC-IDP-01-019/README.md) | Comparing two periodic profiles | Partially Resolved |
| [PC-IDP-01-020](../../entries/PC-IDP-01-020/README.md) | The pointwise stabilization index | Partially Resolved |
| [PC-IDP-01-021](../../entries/PC-IDP-01-021/README.md) | A sublogarithmic number of failed insertions | Partially Resolved |
| [PC-IDP-01-022](../../entries/PC-IDP-01-022/README.md) | Descents and records under contribution weighting | Partially Resolved |
| [PC-IDP-01-023](../../entries/PC-IDP-01-023/README.md) | A positive density of genuine failures | Partially Resolved |

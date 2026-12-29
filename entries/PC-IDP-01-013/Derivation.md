# A polynomial comparison with binary partitions

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-013](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-013)

The upper logarithmic exponent of $C(h)/b(h)$ is at most $4/5+\log_2(28/25)<0.964$.

The coordinate argument uses the pairing idea of [Cambie, Gao, Kim and Liu](https://arxiv.org/pdf/2308.03748). The counting convention below is increasing lists without labels. Logarithms without a base are natural.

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

Here the sum ranges over finite-support words indexed by valuations. Every coefficient is finite.

Let $b(h)$ count unordered representations of $h$ by powers of two, allowing repeated parts. This counts equivalently nonnegative sequences $(d_i)$ of finite support with $\sum_i 2^i d_i=h$. The unmodified core alone contributes $b(h)$ by the translation formula.

## Bounding the sum over all cores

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
Take $j=\lfloor\log_2(h/\log_2 h)\rfloor$ and $t=j/h$ for large $h$. Let $V_j(u)=u^j/(j!\,2^{j(j+1)/2})$. For integral $u\ge0$ we have $b(u)\ge V_j(u)$. Indeed, round down the multiplicities in the simplex for parts $2,4,\ldots,2^j$ and fill with ones. Each lattice point accounts for volume at most one. The upper estimate $b(h)\le e^{th}B(e^{-2t})$ follows by first choosing the parts at least two of total at most $h$. The multiplicity of one is then uniquely determined. Exponential weighting with the factor $e^{th}$ gives weight at least one to every such choice. Since $2^jt$ is bounded above and away from zero, the expansion $-\log(1-e^{-v})=-\log v+O(v)$ on the first $j$ factors and the summable tail give

$$
b(h)\le e^{th}B(e^{-2t})\ll V_j(h)e^j j!/j^j\ll V_j(h)\sqrt j .
$$

## Removing the auxiliary cutoff

At fixed $M$ the contribution before the first large record is at most a polynomial in $J=\lfloor\log_2 h\rfloor$ of degree depending only on $M$. There are at most $M$ strict records below $M$, with at most $J^M M^M$ choices of positions and values. The crossing to the first large record adds at most a factor $J\sum_{v\ge M}v^{-1-s}$, with $s=4/5$. The dyadic errors give a bounded factor by $\prod(1+a_i)\le\exp(\sum a_i)$ for $a_i\ge0$. Thus for some constants $D_M,K_M$ and an absolute $K$ the ratio is at most
$$
 D_M(1+J)^{K_M}\sqrt j\,(h+1)^s(28/25+K/M)^J .
$$
Divide its logarithm by $\log h$, first let $h\to\infty$ with $M$ fixed, then let $M\to\infty$. For an integer check of the decimal endpoint, $28^{250}<2^{41}25^{250}$ by repeated squaring. Taking binary logarithms gives the strict inequality.

[Source notes and prior work](references.md)

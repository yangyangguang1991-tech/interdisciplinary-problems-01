# The next logarithmic term

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-011](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-011)

For $L=\log h$ the target expansion is $\log C(h)=L^2/(2\log2)-L\log L/\log2+O(L)$.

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

## A polynomial loss over binary partitions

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

**An upper estimate sufficient at logarithmic precision.** Ignore the small improvement available from individual columns and scan the possible odd letters from highest valuation downwards. Include a dummy letter one at every unused position. Write $m$ for the incoming maximum. Weight a transition to a new maximum $w>m$ by the telescoping multiplier $m/w$, giving it modified weight at most $m/w^2$, since $\sinh(wx)\ge w\sinh x$. The nonrecord sum is at most one as $m+1\le2m$. The modified record sum is at most $m\sum_{w=m+1}^\infty w^{-2}\le1$ by integration. Thus each step costs at most two, independently of the child record. At most $J=\lfloor\log_2 h\rfloor$ positions can change since changing position $i$ costs at least $2^{i+1}$. On restoring the true weight one loses at most $h+1$, the largest possible final maximum. Extending the intermediate sums to all odd letters only increases the upper bound on the modified sum. Consequently
$$
 b(h)\le C(h)\le2^J(h+1)e^{th}B(e^{-2t}).
$$
This proof needs no exponent estimate sharper than a polynomial loss.

**Comparison with binary partitions.**
Take $j=\lfloor\log_2(h/\log_2 h)\rfloor$ and $t=j/h$ for large $h$. Let $V_j(u)=u^j/(j!\,2^{j(j+1)/2})$. For integral $u\ge0$ we have $b(u)\ge V_j(u)$. Indeed, round down the multiplicities in the simplex for parts $2,4,\ldots,2^j$ and fill with ones. Each lattice point accounts for volume at most one. The upper estimate $b(h)\le e^{th}B(e^{-2t})$ follows by first choosing the parts at least two of total at most $h$. The multiplicity of one is then uniquely determined. Exponential weighting with the factor $e^{th}$ gives weight at least one to every such choice. Since $2^jt$ is bounded above and away from zero, the expansion $-\log(1-e^{-v})=-\log v+O(v)$ on the first $j$ factors and the summable tail give

$$
b(h)\le e^{th}B(e^{-2t})\ll V_j(h)e^j j!/j^j\ll V_j(h)\sqrt j .
$$

## The asymptotic expansion

Write $L=\log h$, $\ell=\log 2$. Taking logarithms in the two bounds gives a common main term within $O(L)$,
$$
 jL-\ell j(j+1)/2-\log(j!).
$$
Put $j=L/\ell+v$, where $v=-(\log L)/\ell+O(1)$. The first two terms equal $L^2/(2\ell)-\ell v^2/2-\ell j/2$. Also $\log(j!)=j\log j+O(j)=L\log L/\ell+O(L)$. Since $v^2=O((\log L)^2)$, this proves
$$
 \log C(h)=L^2/(2\ell)-L\log L/\ell+O(L).
$$ In particular $\{\log C(h)-L^2/(2\ell)\}/(L\log L)\to-1/\ell$. Replacing the coefficient upper bound by its value on a circle introduces only $O(\log j)$ on the logarithmic scale after the factors in column zero have been eliminated.

[Source notes and prior work](references.md)

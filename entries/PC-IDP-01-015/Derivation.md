# The proportion of additive cores

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-015)

Additive cores contribute $O(\sqrt h\, b(h))$ and a vanishing proportion of $C(h)$.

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

Use $B(z)=\prod_{j\ge0}(1-z^{2^j})^{-1}$, and for a finite odd-part word $w$ put $P_w(z)=\prod_{\ell\ge0}\sum_{s\in A(D)}z^{2^\ell s}$. Write $D_0=D$ and $S_0=A(D_0)$, and let $D_i$ denote the corresponding sumset formed by the sequence $2^jw_{i+j}$ for $j\ge0$.

## The comparison integral

Use
$$
 J(s)=\frac12\int_0^1 \frac{du}{(2-u)(2+u)^s}+
 \frac12\int_1^\infty \frac{du}{u(2+u)^s}.
$$
On each compact subinterval of positive $s$ the integrands are bounded by their values at its left endpoint, which are integrable. Thus $J$ is continuous, strictly decreasing, with limit infinity at zero by monotone convergence and zero at infinity by dominated convergence. The root $\gamma_+$ is unique.

**Comparison with binary partitions.**
Take $j=\lfloor\log_2(h/\log_2 h)\rfloor$ and $t=j/h$ for large $h$. Let $V_j(u)=u^j/(j!\,2^{j(j+1)/2})$. For integral $u\ge0$ we have $b(u)\ge V_j(u)$. Indeed, round down the multiplicities in the simplex for parts $2,4,\ldots,2^j$ and fill with ones. Each lattice point accounts for volume at most one. The upper estimate $b(h)\le e^{th}B(e^{-2t})$ follows by first choosing the parts at least two of total at most $h$. The multiplicity of one is then uniquely determined. Exponential weighting with the factor $e^{th}$ gives weight at least one to every such choice. Since $2^jt$ is bounded above and away from zero, the expansion $-\log(1-e^{-v})=-\log v+O(v)$ on the first $j$ factors and the summable tail give

$$
b(h)\le e^{th}B(e^{-2t})\ll V_j(h)e^j j!/j^j\ll V_j(h)\sqrt j .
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

by the substitution $v=\sqrt{2+u}$ in the second integral. For a direct lower estimate of the second term, rationalizing gives $(\sqrt3+\sqrt2)/(\sqrt3-\sqrt2)=5+2\sqrt6$. The bounds $\log2>0.69$, $\sqrt3<1.74$, $\sqrt2<1.415$ and $(\sqrt3+\sqrt2)^2>9.89>e^{2.29}$ suffice.

To spell out the stopping argument, use root mass $N^{-1}N^{-\gamma}$, then multiply by $v^{-1}(S/S')^\gamma$ for each edge in the tree. Every branch stops after at most $1+\log_2 X$ insertions since $S'\ge2S$. Leaf mass is $S_{\rm leaf}^{-\gamma}/\prod_i v_i$, including the root shift. Since $S_{\rm leaf}>X/(2+B_0)$, summing gives
$$
 \sum_{\rm leaves}(\prod_i v_i)^{-1}\ge
 (X/(2+B_0))^\gamma N^{-1-\gamma}.
$$
Moreover $j(c+c_*)/h=O(1/(\log h)^2)$ uniformly for the leaves. The coefficient estimate therefore survives summation. After division of logarithms by $\log h$ both $4\gamma\log\log h$ and $\tfrac12\log j$ have zero contribution. Taking the supremum over $\gamma<\gamma_+$ gives the lower bound.

**The additive share.**
If $D_0$ is additive, $S_0=D_0$ and $P_w=P^*$ with $v_i=w_i$, by the same binary expansion in both directions. Write $p(n)=[z^n]P^*$ and $q_d=[z^d]Q=q_{c-d}$. For each $0\le d\le c$ exactly one of $c-d,d-1$ lies in $D_0$ by complement symmetry. Accordingly $p(h-c)$ is bounded by either $p(h-d)$ or $p(h-1-(c-d))$ by appending a representation. Multiplying by $q_d$ and summing gives $p(h-c)\prod w_i\le b(h)+b(h-1)\le2b(h)$. Additivity passes to $D_{i+1}$ by considering even pairs. Also $2w_i\in D_i$ implies $w_i\in D_{i+1}$, so $w_i\ge w_{i+1}$. Summing by multiplicity gives

$$
C_{\rm add}(h)\le 2b(h)\prod_{\substack{3\le w\le h+1\\ w\ {\rm odd}}}(1-1/w)^{-1}
 \ll \sqrt h\,b(h)
$$

by the odd harmonic sum. The share therefore tends to zero.

## Rate for the additive share

Put $\delta=(\gamma_+-1/2)/2>0$. By the liminf bound $C(h)/b(h)\ge h^{1/2+\delta}$ eventually. The logarithm of the odd harmonic product in the additive estimate is bounded above by
$$
 \sum_{\substack{3\le w\le h+1\\w\ {\rm odd}}}\left(\frac1w+\frac{2}{w^2}\right)
 \le\tfrac12\log h+O(1).
$$
The nonincreasing order of the odd parts determines the entire modified word once their multiplicities are known. Thus $C_{\rm add}(h)/C(h)=O(h^{-\delta})$. More generally any fixed $0<\delta<\gamma_+-1/2$ works.

[Source notes and prior work](references.md)

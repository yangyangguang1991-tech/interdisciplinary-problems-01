# A positive density of genuine failures

A proposed branch with about $0.07356\log h$ genuine failures has growth exponent at least $\gamma_++G_4$ with $G_4>1/20000$.

The full previous sumset determines each failure. The branch uses a saving on a three-step event. A recursion for the moments of a random subset representative gives the limiting density to a certified interval. The proof chooses an integer count in a shrinking relative window.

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

## The maximum stabilization index and the preceding dimension

#### Result and sources.

Here $F(n,h)$ counts increasing positive integer $n$-tuples with distinct subset sums and total $2^n-1+h$. Its eventual value at fixed $h$ is $C(h)$. For every $R\ge2$ and $H=2^R$ we have

$$
              U(h)\le2R\quad(0\le h\le H),\qquad U(H)=2R.
$$

For $R\ge6$ the full exceptional set one dimension earlier is

$$
 \{h\le H:F(2R-1,h)\ne C(h),\ h\ge0\}
       =\begin{cases}
          \{H\},&R\ \text{odd},\\
          \{H-3,H\},&R\ \text{even}.
        \end{cases}
$$

At these exceptions the count is strictly larger. The argument uses the preceding translation series and the classification modulo $2^R+1$ in [Cambie, Gao, Kim and Liu, Theorem 1.5](https://arxiv.org/pdf/2308.03748#page=2). Their theorem identifies a signed unit dilation. The ordinary total, the possible lifts and the admissible continuations need separate arguments. No priority claim is made. The pointwise formula also needs information at the next two shorter lengths, supplied below.

#### Realizing every stable word.

Use the stable encoding of the first section. A word has an odd-part block of cost $c_0$ and a tail of $k$ positive displacements. Within the tail let $E$ be the sum of earlier displacements. A new displacement is $E+s$ with $s\in A(D)$, and the accumulated sum becomes $2E+s$. For $k>0$ the first $s$ is positive. If $c_0>0$ then $1\notin A(D)$, since otherwise $D$ would contain every nonnegative integer, contrary to its missing value $c_0-1$. Thus $h\ge c_0+2^{k-1}$, improved to $h\ge c_0+2^k$ for $c_0>0$.

Suppose $R\ge3$ and $n\ge2R-1$. Pad the block to $b=n-k$ valuations. For $c_0=0$ we have $b\ge R-2\ge1$. For $c_0>0$ we have $k\le R-1$, hence $b\ge R$. If $b=R$ then $k=R-1$ and $c_0\le H/2$, so every modified weight has valuation at most $R-2$ and size at most $H/4+H/2$. If $b>R$, every modified weight has valuation at most $R-1$ and size at most $H/2+H$. In every case the block fits below $2^b$. Its distinct valuations give all residues. Each displacement $d_j$ in the tail satisfies

$$
                 d_j\le h/2^{k-j}<2^{b+j-1}
$$

since $h\le H<2^{n-1}$. Hence the weights are strictly ordered after sorting the block. Admissibility for the infinite sumset implies the finite test. A collision at a tail step would use two earlier subset sums adding to $c_0-1-s<c_0$. None of the previously added weights can appear because $c_0<2^b$. The resulting pair of block sums is forbidden by $s\in A(D)$.

Two different cuts cannot give the same set. At a later cut $b'>b$ its largest weight would lie strictly between $2^{b'-1}$ and $2^{b'}$, with all preceding weights below $2^{b'-1}$. This omits valuation $b'-1$. At a fixed cut the word is recovered by valuation and subtraction. This proves $F(n,h)\ge C(h)$ throughout the stated range.

#### The first missing target.

For the prefix of length $m$ set $N=2^m$, let $B$ be its subset sums and write $c=1+\max B-N$. Use $T=B+B$ and

$$
                       e=\min\{d\ge0:c-1-d\notin T\}.
$$

Thus $0\le e\le c$. When $c<N$, all sums are distinct modulo $N+e$. A difference $N+e$ is equivalent by complementation to the missing target, and no larger multiple is possible. For $e=0$ this gives all residues, hence exactly the required block valuations.

We record two coverage facts. By symmetry at most $\lfloor c/2\rfloor$ of the holes are strictly below the midpoint of $[0,N-1+c]$. For $c\le y<(N-1+c)/2$, the two copies of $[0,y]$ tested for $b$ and $y-b$ thus omit at most $c$ positions altogether. Hence $y\in T$. If $c<N/2$ then in fact $[c,N-1+c]\subseteq T$. Indeed put $L=N+c$ and suppose some positive difference $j<N$ is missing from $B-B$. If $j\le L/3$, the chains modulo $j$ give at most $(L+j)/2\le2L/3<N$ positions without consecutive members. If $L/3<j<L/2$, the chains have length two or three, allowing at most $L-j<N$ members. For $j\ge L/2$ they allow at most $j<N$. Each case contradicts $|B|=N$. Use $B-B=T-(N-1+c)$.

For $m=R+2$ and then $R+1$ suppose every later weight is at least its binary value, so $c\le h$. This is initially true by the coordinate estimate. For any later step with current excess $z$ and displacement $d\ge0$, the target $y=z-1-d$ must be missing from $T$. It is below $H$, and if $y\ge c$ the coverage facts apply because $N\ge2H$. Thus

$$
         d\ge z-c+e,\qquad h\ge c+(2^{n-m}-1)e .
$$

The second assertion follows by iteration from $z=c$. When $e=0$ the whole set is a stable word. Indeed zero displacements must come first. At every step $s=d-(z-c)$ is nonnegative and $c-1-s\notin T$. The infinite extension uses no new weight below $N$, so the same test holds in $D+D$. This proves $s\in A(D)$.

#### Peeling the next two positions.

Let $R\ge5$ and $n\ge2R$, or $R\ge6$ and $n\ge2R-1$. At each of $m=R+2,R+1$, if $e>0$ we show that $a_m\ge N/2$. Supposing otherwise, put $a=a_m$. Among the earlier sums at most $a$ lie in $[0,2a-1]$, by the circular packing argument. Since there are $N/2>a$ sums, the earlier maximum $N-1+c-a$ exceeds $2a-1$. Counting all remaining integer positions gives

$$
                 N/2\le a+(N+c-3a),\qquad
                 a\le N/4+c/2 .
$$

On the other hand there are just $e$ missing residues modulo $N+e$. The first nontrivial character therefore gives

$$
             N\prod_{j=1}^m\cos(\pi a_j/(N+e))\le e.
$$

Every factor is positive. For entries $x_j$ between zero and $b<1/2$ and total at most $A$, the product of $\cos(\pi x_j)$ is bounded below by filling as many entries as possible to $b$ and using at most one remainder, provided $A\le mb$. This follows from monotonicity and concavity of the logarithm, by shifting mass to the larger of two interior entries.

At $m=R+2$ we have $c\le N/4$, and $e\le N/32$ since $c\ge e$ and $2^{n-m}\ge H/8$ when $R\ge6$, while $n\ge2R$ gives $e\le4$ for $R=5$. At $m=R+1$ we also have $e\le N/32$ from $2^{n-m}\ge H/4$ or $H/2$ respectively. For this second position $c\le N/4+1$ if $n\ge2R$. If $n=2R-1$ and $e\ge2$, then $c\le N/4+2$. Thus except for $m=R+1,n=2R-1,e=1$ all entries are at most $0.38$ and their sum is at most $1.25$. Indeed use $(N/4+c/2)/(N+e)$ and $(N-1+c)/(N+e)$ with $N\ge64$. The product exceeds

$$
               (1/3)^3(9/10)=1/30
$$

using $\cos(0.38\pi)>1/3$ and $\cos(0.11\pi)>9/10$, a contradiction.

In the exception $c\le3N/8+1$. Integrality gives $a\le7N/16$ and the normalized total is at most $11/8$. For $N\ge256$ use the cap $7/16$ to bound the product below by $0.19^3\cdot0.98>1/256$. For $N=128$ use the cap $56/129$ and remainder $11/8-168/129<0.073$, giving a product above $0.205^3\cdot0.97>1/128$. These elementary decimals follow from $3.14159<\pi<3.14160$, $\sin t\ge t-t^3/6$ and $\cos t\ge1-t^2/2$ for the small positive arguments after reflection. This proves the peeling assertion and justifies its successive use.

#### The cut at dimension $R$.

If neither earlier test gave a complete prefix, all weights beyond $R$ now have nonnegative displacements. Use $N=H$ and $c,e,T$ for the prefix of length $R$. For the first added weight its target is at most $c_{R+1}-1$, where $c_{R+1}$ denotes the preceding prefix excess at $R+1$. For every subsequent weight its target is at most $c_{R+1}-1-e_{R+1}$ by the preceding iteration. We have $c_{R+1}\le3H/4+1$. If $c\ge H/2$, the first target is strictly below $c$ unless the first displacement is negative, and the later targets are at most $3H/4-1<(H-1+c)/2$. If $c<H/2$, use the stronger coverage fact. Thus all targets are below $c$, and

$$
                   h\ge c+(2^{n-R}-1)e.
$$

As before $e=0$ gives a stable word. For $e>0$ and $n\ge2R$ we must have $e=c=1$. For $n=2R-1$ we have $e\le2$, with $c=2$ if $e=2$. In both small cases $e=c\le2$, every later target is negative. The prefix itself is binary with a terminal displacement of one or two, or two successive displacements of one. Indeed the coordinate estimate at $R$ gives $a_R\ge H/2$ for $R\ge4$ and $c\le2$. Equality would give all residues in the preceding prefix and hence in this one. A remaining excess one in dimension $R-1$ forces its last displacement to be one by the same estimate, since a complete residue prefix has even excess. At excess zero there is only the binary set, by filling the interval from its smallest missing sum. Thus the small cases are stable words of zero block cost. For $R=3$ in the upper bound only $c=e=1$ arises and the coordinate estimate at three suffices.

#### The one-hole orbit.

Assume now $R\ge6$, $n=2R-1$, $e=1$ and $1\le c\le H/2+1$. The prefix has total at most $3H/2$. Its weights are all less than $W=H+1$. The other $R-1$ weights already sum to at least $H/2-1$, and residue zero is impossible. By the cited theorem, after sign choices its least absolute residues form the orbit of a unit under $x\mapsto\min(2x,W-2x)$ for $0<x<W/2$. This orbit has length $R$ since $2^R=-1$ modulo $W$ and no earlier positive power is $\pm1$ there.

Here is the restriction from the ordinary total. Call a step a fold if its input exceeds $W/4$. There are an odd number $t$ of folds since the signed multiplier around the orbit is $(-1)^t2^R$. Let $y_i$ be the fold outputs in cyclic order and $g_i$ the positive numbers of steps to the next fold, summing to $R$. Then $y_{i+1}=W-2^{g_i}y_i$, and the sum of all least residues is

$$
              \sum_i(2^{g_i}-1)y_i=tW-2\sum_i y_i .
$$

There is an input below $W/4$ since $R\ge6$ and the sum is below $3W/2$. The smallest input $z$ follows a fold, with predecessor $(W-z)/2$. If $t\ge5$, this predecessor, four other fold inputs and $z$ already sum to more than $3W/2$. Thus $t=1$ or three.

One fold forces output one and gives the ordinary binary orbit. With three folds, $\sum_i y_i>3W/4$. At least one gap is one since $y_i<W/2^{g_i}$. Write the gaps cyclically as $1,b,f$, put $Y_i=y_i/W$, and let $\gamma=2^{-f}$. We have

$$
 Y_1=(1-Y_2)/2,\quad Y_3=\gamma(1+Y_2)/2,\quad
 Y_2> (1/2-\gamma)/(1+\gamma).
$$

If $b,f\ge2$ and $f\ge3$, the lower bound is at least $1/3$, contradicting $Y_2<1/4$. If $f=2$ then $b\ge3$, and the lower bound $1/5$ still contradicts $Y_2<1/8$. Thus the cyclic gaps are $1,1,R-2$. The three affine recurrences have a unique solution since the product of their slopes is $-2^R$. Starting at three and doubling gives the list

$$
                  3,6,\ldots,3H/8,\quad H/4+1,\quad H/2-1 ,
$$

where the successive folds take the last three entries to the next entry, with the last returning to three. This orbit is a unit orbit only for even $R$.

#### Ordinary signs and the possible final excesses.

Replacing a least residue $x$ by $W-x$ costs $W-2x$. On the binary orbit the only affordable nonempty sign changes are to flip $H/2$ alone or $H/4$ alone. The costs are one and $H/2+1$, and the total allowance is $H/2+1$. The first case has $c=1$ and was already treated. The second has $c=H/2+1$, forcing $h=H$ by the tail bound. With no flips the prefix is complete.

On the orbit of three the sum is $3H/2-3$. The allowance is three. The only possible flip is the largest entry $H/2-1$, costing three and again forcing $h=H$. Without a flip, $c=H/2-2$, hence $h\ge H-3$. In the recurrence write $d=(z-c)+s$ at each step. Each $s$ is at least one. Values two and three are impossible because $c-3=H/2-5$ and $c-4=H/2-6$ both belong to $T$. The first is a multiple of three, and the second becomes a nonnegative multiple of three on subtracting $H/4+1$ since $R$ is even and $H\ge64$. Both multiples are covered by the binary multiples of three in the list. Raising any $s$ above one therefore increases the final excess by at least three. This excludes $H-2$ and $H-1$.

#### Strict excess.

At $h=H$ take the binary prefix of length $R-2$, then the weights $H/2,3H/4+1$. These $R$ weights give distinct subset sums modulo $H+1$ by negating the binary term $H/4$ modulo that number. Their excess is $H/2+1$. At $h=H-3$ for even $R\ge6$ take the unflipped orbit of three, with the same modular distinctness. In each construction append $R-1$ displacements $1,2,4,\ldots,2^{R-2}$. The collision target is always $c-2$, missing by modular distinctness and below all appended weights. The final excesses are as claimed.

Neither list lies in the stable injection. For the orbit of three the $R$th weight is below $H/2$, excluding any cut before it, and there are repeated odd weights in the prefix. In the first construction, a cut at $R-1$ omits valuation $R-2$ and a cut at or after $R$ repeats valuation zero. A cut earlier than $R-2$ would put an unmodified weight into the positive tail. At a cut at $R-2$ the cost is zero, and the first two displacements are $H/4,H/4+1$. The next displacement one is less than their sum, which is impossible in a stable word. This construction works also for $R=3,4,5$.

#### Small dimensions in the maximum theorem.

For $R=3,4$ the only missing upper-bound step is peeling at $m=R+2,R+1$. The following finite check replaces the cosine test. For each pair list the increasing $m$-tuples from $1$ to $2^{m-1}-1$ with $0\le c\le H$. Start a bit mask $B=1$, and for each entry $x$ reject if $B$ intersects its left shift by $x$, otherwise take their union. The numbers surviving in order $(R,m)=(3,4),(3,5),(4,5),(4,6)$ are $1,0,7,0$. For each survivor form the mask of pair sums by taking the union of shifts of $B$ by its set positions. In all four cases the count with $e>0$ and $c+(2^{2R-m}-1)e\le H$ is zero. This excludes the case $a_m<N/2$ under consideration. The accompanying integer program gives the complete loops. For $R=2$ the same subset mask test at exact total $2^n-1+h$ gives $F(n,3)=2$ and $F(n,4)=7$ at $n=4,5,6$, with $F(3,4)=5$. The result at $R=3$ supplies every $n\ge6$, including smaller excesses. Together with the stable counts for $h=0,1,2$ checked at these same dimensions this finishes the maximum theorem.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

Each designated failure must violate the actual insertion condition. A count of marked histories needs a bound on how many histories yield one object. A multiplicity $h^\delta$ reduces the asserted gain by $\delta$.

## Proof of the pointwise formula

Write $R=\lceil\log_2 h\rceil$ and $H=2^R$ for $h\ge33$. The following argument completes the proposed three-case rule. The only external classification used here is [Cambie, Gao, Kim and Liu, Theorem 1.5](https://arxiv.org/pdf/2308.03748#page=2) for a modulus one above a power of two. The characterization of stable words and the previous maximum theorem are proved above.

### Statement.

Test the lines in order. With $H/2<h\le H$ and $R\ge6$,

$$
 U(h)=\begin{cases}
 2R & h=H\text{ or }(R\text{ even and }h=H-3),\\
 2R-1 & h=3H/4-3\text{ or }3H/4\le h\le H,\text{ if the first line fails},\\
 2R-2 & \text{otherwise}.
 \end{cases}
$$

More precisely the exceptional excesses for $n=2R-2$ in this block are exactly $3H/4-3$ and $[3H/4,H]\cap\mathbb Z$. All give strict excess of the finite count over the stable count. Thus the fraction of exceptions at this dimension is $(H/4+2)/(H/2)=1/2+4/H$.

### The two shorter injections.

Let $n=2R-2$ with $h\le H$, or $n=2R-3$ with $h<3H/4$. A stable word with $k$ positive displacements has $b=n-k$ available block positions. The bounds on $k$ proved above give $b\ge R-4\ge2$ at zero block cost. At positive block cost $c_0$ we have $k\le R-1$ since $h\ge c_0+2^k$ for $k>0$. For the first dimension this gives $b\ge R-1$, and for the second $b\ge R-2$.

If $c_0<2^b$, all changes fit in the block and its weights are below $2^b$. Indeed a change at valuation $j$ costs a multiple of $2^{j+1}$. If $j\ge b$, a positive change alone costs more than $2^b$. For $j<b$ the least change making $2^j$ reach or exceed $2^b$ costs exactly $2^b$. For $n=2R-3$ and $b=R-2,R-1$ the bound $c_0\le h-2^k$ gives $c_0<H/4,H/2$, respectively. Larger $b$ are immediate. For $n=2R-2$, $b=R-1$ gives $c_0\le H/2$ and $b=R$ gives $c_0\le3H/4$. Thus only $n=2R-2$, $h=H$, $b=R-1$, $c_0=H/2$ needs extra care.

In this boundary case an oversized weight uses the entire cost. The first tail increment $s$ equals two by equality in $h\ge c_0+2^k$, so $2\in A(D)$. All nonnegative even numbers belong to $D$ by iteration from zero. A modified weight of valuation $j\ge1$ would leave $2^j$ missing because all other valuations are unmodified. The unique oversize possibility is therefore $H/2+1$ at valuation zero. It is below the first tail weight $H/2+2$. No binary continuation below $c_0$ is lost in cutting off the block. The admissibility test uses sums at most $c_0-1$, so the collision argument still works.

For the ordinary blocks use the preceding injection verbatim. In both dimensions $h<2^{n-1}$ so $d_j\le h/2^{k-j}<2^{b+j-1}$. A positive tail weight at a proposed later cut cannot supply the missing highest valuation. For the oversized block a later cut repeats valuation one already at the first tail position, while a smaller cut is impossible for any positive-cost word by the lower bound on $b$. A shorter zero-cost block would contain one, which is absent. Recovery at the same cut is unique. This proves both injections.

### A variable family outside the injections.

For either dimension take $m=n-R+2$, $N=2^m$, $k=n-m=R-2$. Start with the first $m-2$ binary weights, then

$$
                       N/2+\epsilon,\qquad 3N/4+1,\qquad \epsilon\in\{0,1\}.
$$

The first $m-2$ terms have sum $N/4-1$. Each new term exceeds the sum of its predecessors, and the block cost is $c=N/2+1+\epsilon$. In its double sumset the initial interval ends at $N/2-2$, with the next attainable value $N/2+\epsilon$. Thus $c-1-s$ is missing for each $s\in\{1,\ldots,1+\epsilon\}$.

Starting with $E=0$, append at step $j$ the weight $2^{m+j-1}+E+s_j$, then replace $E$ by $2E+s_j$. Each collision target is exactly $c-1-s_j$, too small to involve any appended weight. The appended weights increase strictly. With $\epsilon=0$ the final excess is $N/2+2^k$. With $\epsilon=1$ it is

$$
                  N/2+2^k+1+\sum_{j=1}^k 2^{k-j}(s_j-1).
$$

The bits fill the entire next interval of $2^k$ integers. A cut before $m-2$ leaves an unmodified weight in the positive tail. At $m-2$ the first two displacements sum to $N/2+1+\epsilon$ and the next displacement is at most two. This violates the stable rule. At $m-1$ the last block weight either skips valuation $m-2$ or repeats valuation zero. At every longer cut there are at least two odd weights. Hence none of these sets is in the injection. At $n=2R-2$ this proves strict excess from $3H/4$ through $H$. At $n=2R-3$ it proves strict excess throughout $H/2<h<3H/4$.

### The isolated excess.

At $n=2R-2$ choose the even member $m$ of $\{R-1,R\}$, put $N=2^m$ and use the unflipped orbit of three in dimension $m$. Here $m\ge6$. Append $n-m$ increments $s_j=1$ by the same recurrence. The preceding one-hole construction gives distinct subset sums and excludes every stable cut. The total excess is $N/2-2+2^{n-m}-1=3H/4-3$ in both parities.

### Excluding all other excesses.

It remains to prove equality at $n=2R-2$ with $h<3H/4$, except at the isolated value. Use $m,N,c,e,T$ for each successive prefix as in the maximum theorem. All weights after $R+2$ have nonnegative displacement by the coordinate estimate. For $m=R+2$ and then $R+1$, coverage gives

$$
                h\ge c+(2^{n-m}-1)e.
$$

At $e=0$ the entire list is a stable word by the earlier cut argument. In the other case $a_m\ge N/2$, by the following explicit estimates. If $a_m<N/2$, the normalized weights $a_i/(N+e)$ have cap $(N/4+c/2)/(N+e)$ and total $(N-1+c)/(N+e)$. Their cosine product is at most $e/N$. The table gives upper bounds for the cap and total, followed by a strict lower bound for the product:

$$
\begin{array}{c|c|c|c|c}
 m & e & \text{cap}&\text{total}&\text{product}\\ \hline
 R+2&1\le e\le11&11/32&19/16&0.47^3\cdot0.88\\
 R+1&e=1&13/32&21/16&0.29^3\cdot0.95\\
 R+1&2\le e\le5&3/8&5/4&0.38^3\cdot0.92\\
 R&e=2&3/8&5/4&0.38^3\cdot0.92
\end{array}
$$

Indeed $e\le c$ implies $e< (3H/4)2^{m-n}$. At $R+1$, $c\le5H/8$ for $e=1$ and $c\le H/2+1$ for $e\ge2$. The final row uses $c\le H/4+1$ as justified below. To check the product column, fill three entries to the cap and use the remainders $5/32,3/32,1/8,1/8$. The decimal bounds follow from $3.14159<\pi<3.14160$ and the alternating Taylor lower bounds through degree seven for sine and degree six for cosine, using the complementary angle for a cap. The products exceed respectively $11/256,1/128,5/128,2/64$. All contradict the character estimate.

At $m=R$ the first collision target is below $c$ since the first displacement is nonnegative. Every later target is below $5H/8$ by the iteration at $R+1$. If $c\ge H/2$ this is below the midpoint of the prefix sum interval. If $c<H/2$ the longer coverage interval applies. Thus every target is below $c$ and $h\ge c+(H/4-1)e$, with $e\le2$. Again $e=0$ gives a stable word. At $e=1$ we have $c\le H/2$. At $e=2$ we have $c\le H/4+1$ and can use the last row of the table to peel once more.

For $e=2$ at $R$, the first target at the shorter cut $m=R-1$ is at most $H/4$, since the excess through $R$ is at most $H/4+1$. Subsequent targets are at most the excess through $R$ minus three by the iteration just obtained. If the shorter cost is below $H/4$ use the longer coverage interval, and otherwise use the midpoint bound. Writing $c',e'$ for the shorter parameters gives $h\ge c'+(H/2-1)e'$, hence $e'\le1$. At zero we are done. At one we have $c'\le H/4$.

### Finishing the one-hole cases.

At either remaining cut we have $N=2^m$ with $m=R$ or $R-1$, $e=1$ and $c\le N/2$. The earlier one-hole argument gives the binary orbit with its last term shifted by one or the unflipped orbit of three in even dimension. At $m=5$ the unit orbits of least residues modulo 33 are $(1,2,4,8,16)$ and $(5,7,10,13,14)$, by direct multiplication. The second sum is 49, above the allowed 47. For the shifted binary orbit $c=1$ and all later collision targets are negative. Thus the binary prefix before that shift gives a stable cut of zero cost. For the orbit of three the lowest final excess is $3H/4-3$. Since neither two nor three is an admissible $s$ in the preceding one-hole analysis, any increase brings the excess to at least $3H/4$. This exhausts the possibilities.

The result at $2R-1$ and the maximum bound now locate the last disagreement in all three cases. For the small table $0\le h\le32$, the maximum bound gives stability from dimension ten onward. The accompanying integer program enumerates increasing lists through dimension seven by shifting a subset-sum mask. It rejects precisely shifts meeting the old mask. Given a prefix with sum $S$ and $l$ remaining terms, the least additional sum starting at $x$ is $lx+l(l-1)/2$. The program takes the largest admissible bound over the possible final lengths through seven. From dimension eight onward the coordinate bound forces nonnegative displacements, so it suffices to extend prefixes of excess at most 32. Comparing every count with the dimension-ten count gives the listed indices.

## An insertion branch with a positive density of failures

### Quantitative statement.
Write $g=\gamma_+$ for the positive root of $J(g)=1$ in the growth estimate. There is a sequence of integers $k(h)$ and a real number $\rho$ such that

$$
 \frac{k(h)}{\log h}\longrightarrow\rho,\qquad
 0.073555217<\rho<0.073555219 .
$$

If $C_k(h)$ counts the contribution of cores with exactly $k$ failed insertions, then

$$
        \liminf_{h\to\infty}\frac{\log(C_{k(h)}(h)/b(h))}{\log h}
                       \ge g+\frac1{16000}.
$$

Thus one may use $G_4=1/16000>1/20000$ in the stated existence bound. The integer sequence is selected from a shrinking relative window. No estimate for every prescribed rounding of $\rho\log h$ is needed or claimed.

### The sampling law.
Let $X$ have density on the positive half-line

$$
  f(x)=\frac{(2+x)^{-g}}{2d(x)},\qquad
  d(x)=\begin{cases}2-x&0\le x\le1,\\ x&x\ge1.\end{cases}
$$

Its integral is $J(g)=1$. Put $\mu=\mathbb E\log(2+X)$, finite with finite second moment of the logarithm since $g>0$. Start with one odd part $N$, an odd integer in $[\log h,\log h+2]$, with legal shift $N$. Make

$$
           n=\left\lfloor\frac{\log h-(\log h)^{3/4}}{\mu}\right\rfloor
$$

insertions using independent copies $X_j$. If the current weights have total $S$, take the nearest positive odd integer $w$ to $SX_j$ and prepend it after doubling the earlier weights. Ties have probability zero. The new total is $S'=2S+w$. For $k$ current weights one has $S\ge 2^{k-1}N$. In particular

$$
        \log(S'/S)=\log(2+X_j)+O(1/S).
$$

The sum of the errors is $O(1/N)$. Chebyshev's inequality gives, with probability tending to one,

$$
              \log S_{\rm final}
                  =\log h-(1+o(1))(\log h)^{3/4}.
$$

For instance use a deviation window $(\log h)^{2/3}$ around the mean of the logarithmic sum.

### A less expensive translation.
The basic construction in the growth proof gives a new odd legal shift $v$ with

$$
                   v\le S d(w/S)+2^{k+1}.
$$

It suffices to find $a$ with both $a$ and $a+w$ legal for the old word and take $v=w+2a$. We improve this on the event

$$
      E_j=\{X_{j-2}\ge2,\quad 4\le X_{j-1}\le10,\quad X_j\le1/4\},
                       \qquad j\ge3 .
$$

Write the current total as $S=u+2T$ with $T=v_0+2R$, where $u,v_0$ are the last two inserted letters in reverse time order. On $E_j$,

$$
 \frac{T}{S}\le\frac16+O(1/N),\quad
 \frac{T}{S}\ge\frac1{12}-O(1/N),\quad
 \frac{v_0}{T}\ge\frac12-O(1/N),\quad
 \frac{w}{S}\le\frac14+O(1/N).
$$

In particular $u\ge T$. Every even number at least $2T$ translates the current sumset into itself. Every integer $\xi\equiv u\bmod4$ with $\xi\ge u+4R=S-2v_0$ is also legal. In fact $b=(\xi-u)/2$ is even and at least $2R$, so it is a legal translation for the tail of total $T$, by doubling a legal translation for the tail of total $R$. Also $b+u\ge T$ is legal for the tail of total $T$. These two legal shifts give the odd translation $\xi$.

Choose the smallest $a\ge S-2v_0-w$ congruent to $u-w$ modulo four. This is even and at least $2T$ for all sufficiently large $h$, since $4T+w<S$. Thus $a,a+w$ are legal and

$$
           v=w+2a\le 2S-w-4v_0+8.
$$

Here $v_0/S\ge1/24-O(1/N)$. Relative to $2S-w$, the logarithmic saving is at least $(4v_0-8)/(2S-w)\ge1/13$ for large $h$. Use this rule on $E_j$ whenever its rounded inequalities hold, and the basic rule otherwise. To make the shift a deterministic function of the word, use the smaller of the two legal candidates whenever the displayed congruence construction applies, regardless of the values of the continuous samples.

Let $p(w\mid S)$ be the probability of the rounded value. The absolute slope of $\log f$ is bounded on both sides of one, with continuity there. Integrating over the rounding interval of length $2/S$ gives

$$
 p(w\mid S)=\frac{(2+w/S)^{-g}}{S d(w/S)}\exp(O(1/S)).
$$

Since $d\ge1$ and $2^{k+1}/S\le4/N$, the deterministic shift obeys on every sample history

$$
 \frac1v\ \ge\ p(w\mid S)(S'/S)^g
                 \exp\big({\bf1}_{E_j}/13-O(1/N)\big),
$$

taking $E_1,E_2$ empty. The probability of $E_j$ is a product $p_E$. Using $g<0.513$ gives the following separate lower bounds.

$$
 \Pr(X\ge2)\ge\frac{2^{-2g}}{2g}>0.46,\quad
 \Pr(4\le X\le10)\ge\frac{\log(5/2)}{2\cdot12^g}>0.12,\quad
 \Pr(X\le1/4)\ge\frac{2^{-g}}{16}>0.04 .
$$

Use $2+x\le2x$ on the first range. On the third range $f$ increases since $g<1$. The frequency of $E_j$ tends in probability to $p_E$ by grouping indices modulo three. In particular $p_E/(13\mu)>1/16000$, using $\mu<2.3$ verified below.

### Counting actual failures.
Let $F(z)=\int_0^z f(x)\,dx$ for $0\le z\le1$. For a word of $k$ current weights, each odd residue modulo $2^k$ has a unique subset representative $r$ using the last inserted letter. The allowed odd values in that residue are $r+2^k\mathbb N_0$. Therefore the conditional probability of failure at the next insertion is

$$
           2^{1-k}\sum_{r\ {\rm odd}} F(r/S)+O(2^k/S),
$$

where the sum runs over the odd representatives. To see the error, in each residue sum the probability integrals of width $2/S$ at the odd values below $r$, with spacing $2^k/S$. Replacing each integral by its center value times its width costs $O(1/S)$ in total over all residues by the bounded derivative on $[0,1]$. In a residue, the Riemann sum for $F(r/S)$ has error $O(2^k/S)$, including the two endpoints, before multiplication by $2^{1-k}$. This proves the uniform estimate, without replacing membership by a comparison with the preceding letter.

A uniformly chosen subset representative divided by the total updates as

$$
                Y_{\rm new}=A B+(1-A)Y_{\rm old},\qquad
                A=w/S', 
$$

where $B$ is an independent fair bit. For an odd representative force this last bit to one. Up to $O(1/S)$, $A$ is $X_j/(2+X_j)$. Define $T_*=2/(2+X)$ and the limiting random variable $Y$ by the infinite backward iteration with fresh independent inputs

$$
             Y\ \stackrel{\rm law}{=}\ (1-T_*)B+T_*Y',
$$

where $Y'$ is an independent copy. This iteration converges since the omitted part after $l$ steps is bounded by a product of $l$ independent contractions with mean $(\mathbb E T_*)^l\to0$. The nested intervals of possible values have lengths decreasing to zero almost surely. Complementing the bits gives symmetry about $1/2$. The limiting odd representative $Z$ has the law of $1-T_*Y'$.

For completeness, fix $l$ and omit the initial $l+1$ tests. Replace the older history of each representative by a starting value zero and use the last $l$ continuous inputs instead of the rounded ratios. The mean absolute error in the conditional failure probabilities is bounded by a constant times

$$
                      ( \mathbb E T_*)^l+(l+1)/N.
$$

Indeed the maps are nonexpanding, changing each ratio costs $O(1/N)$, and the omitted continuous history costs at most the product of the $l$ contractions. Use the bounded derivative of $F$ and the residue estimate. The truncated conditional probabilities are bounded functions of $l$ successive independent inputs after averaging over the auxiliary bits. Their empirical average has variance $O(l/n)$ by disjointness of separated windows. Finally, the actual indicators minus their conditional probabilities are bounded martingale differences, so their average has variance at most $1/n$. Taking $h$ large and then $l$ large proves convergence in probability of the failure frequency to $p_f=\mathbb EF(Z)$. The starting letter is legal and costs no failure.

### Transferring the probability mass.
Choose a deterministic window about $p_f$ tending to zero sufficiently slowly that its failure-frequency event has probability tending to one. This follows by using width $1/j$ beyond a threshold at which the exceptional probability is below $1/j$, with increasing thresholds. Do the same for the frequency of $E_j$ and intersect with the size event. The combined event has probability tending to one. Each word has probability the product of its successive rounding probabilities. If several histories yield the same word, use the lower bound on the saving for histories in the intersection and sum only their probability mass. The shifts depend just on the word.

After subsequent doublings each chosen shift is $O(S_{\rm final})$. Thus the loss $c+c_*$ of the translation lower bound is $O((n+1)S_{\rm final})=o(h/(\log h)^3)$ on this intersection. The simplex comparison gives $b(h-c-c_*)\gg b(h)/\sqrt{\log h}$. The initial shift costs $N$. Multiplying the reciprocal-shift inequalities, using distinct words and the lower bound for each word, now gives a total contribution at least

$$
        b(h)\,h^{g+p_E/(13\mu)-o(1)}.
$$

Here the size factors telescope to $(S_{\rm final}/N)^g$, the error $O(n/N)$ is $o(\log h)$, and the initial $N$ and the simplex factor have logarithm $o(\log h)$. Among at most $n+1$ failure counts, choose one with largest contribution in this window. It has $k(h)/\log h\to p_f/\mu$. The extra factor $n+1$ has no effect on the exponent.

### An interval certificate for the density.
Here are the exact identities and error bounds used by `density.py`. Throughout the computation of a candidate $s$, put $C=2^{-1-s}$, $a=2/3$. Under the substitution $t=2/(2+x)$ the input measure has density $Ct^{s-1}/(1-t)$ on $(0,a)$ and $Ct^{s-1}/(2t-1)$ on $(a,1)$. Denote the moments on the respective pieces by $H_j,L_j$. Then

$$
 \begin{aligned}
 H_0&=C\sum_{i\ge0}\frac{a^{s+i}}{s+i},\\
 L_0&=\frac C2\sum_{i\ge0}\frac{c_i}{2^i(i+1)},\qquad
 c_i=\sum_{r=0}^i(-1)^r\frac{s(s+1)\cdots(s+r-1)}{r!}.
 \end{aligned}
$$

The empty product is one. The second formula follows by expanding $(1-x/2)^{-1}(1+x/2)^{-s}$ on $0\le x\le1$. Alternating terms decrease for $0<s<1$, so $0\le c_i\le1$. Truncating before $i=D$ gives errors bounded by $3Ca^{s+D}/(s+D)$ and $C2^{-D}$, respectively. Bisection on $H_0+L_0=1$ gives the interval for $g$. At $s=g$ use

$$
 H_{j+1}=H_j-\frac{Ca^{g+j}}{g+j},\qquad
 L_{j+1}=\frac12\left(L_j+\frac{C(1-a^{g+j})}{g+j}\right).
$$

These identities follow by multiplication by the linear denominators. Writing $t_j=H_j+L_j$, one has $t_0=1$ and

$$
 \mu=\log2+H_0\log(3/2)+C\sum_{i\ge0}\frac{a^{g+i}}{(g+i)^2}
        +\sum_{j\ge1}\frac1j\sum_{i=0}^j(-1)^i\binom ji L_i .
$$

This integrates $-\log t$ on the two pieces, expanding in $1-t$ on the second. For the first series use the same tail bound with squared denominator. For the second, the error after degree $M$ is at most $3/(2(M+1)3^{M+1})$.

Set $b_j=\mathbb E Y^j$. Symmetry and independence give

$$
 \begin{aligned}
 b_0&=1,\qquad
 (2-(1+(-1)^j)t_j)b_j
          =\sum_{i<j}(-1)^i\binom ji t_i b_i\quad(j\ge1),\\
 \mathbb E Z^j&=(2-t_j)b_j,\qquad
 p_f=\frac C2\sum_{j\ge1}\frac{c_{j-1}(2-t_j)b_j}{j2^{j-1}} .
 \end{aligned}
$$

Indeed $Y$ is the equal mixture of $T_*Y'$ and $1-T_*Y'$. The formula for $p_f$ integrates the small-$x$ expansion up to $Z$. Its error after degree $M$ is at most $C/((M+1)2^M)$.

The program takes $D=405$, $M=28$ and uses integers scaled by $10^{92}$, rounding every interval endpoint outwards. It brackets $g$ by 190 bisections of $[0.512,0.513]$ with strict sign checks. To evaluate $\log((b+1)/(b-1))$ for $b=3,5,9$, use the first 105 terms of the odd reciprocal-power expansion with remainder bounded by $3/b^{211}$. For the exponential on $[0,1]$ the remainder after degree 96 is at most $3/97!$. The resulting enclosing intervals are

$$
 \begin{array}{rcl}
 0.51223059202&<g<&0.51223059203,\\
 2.26203750&<\mu<&2.26203751,\\
 0.16638465&<p_f<&0.16638467,\\
 0.073555217&<p_f/\mu<&0.073555219 .
 \end{array}
$$

This establishes the numerical margin and the specified density for this branch. It does not identify the exponent or typical density of the unrestricted contribution.

## Application

For length $O(\log h)$ there are at most $O(1+\log h)$ distinct failure counts in the shrinking window. Some count carries at least the total window mass divided by this number. Its logarithmic loss divided by $\log h$ tends to zero, and every choice inside the window has the same limiting density. This does not prescribe a rounding for the selected count.

## Related results

See [the source comparison](references.md#earlier-dyadic-classification) for Johnson's classification, counting formula and table of small defects. These overlaps are credited to Johnson.

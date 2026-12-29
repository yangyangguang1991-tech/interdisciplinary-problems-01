# Exceptions one dimension below the dyadic bound

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-009](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-009)

With $R=\lceil\log_2 h\rceil\ge6$ and $H=2^R$, the exceptions at $2R-1$ are $H$ and, when $R$ is even, $H-3$.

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

Here the sum ranges over finite-support words indexed by valuations. Every coefficient is finite. The unmodified block alone gives the binary partition numbers $b(h)$.

## The maximum stabilization index and the preceding dimension

### Result and sources.

Here $F(n,h)$ counts increasing positive integer $n$-tuples with distinct subset sums and total $2^n-1+h$. Its eventual value at fixed $h$ is $C(h)$. Write $U(h)=1+\max(\{0\}\cup\{n:F(n,h)\ne C(h)\})$. For every $R\ge2$ and $H=2^R$ we have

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

At these exceptions the count is strictly larger. The argument uses the preceding translation series and the classification modulo $2^R+1$ in [Cambie, Gao, Kim and Liu, Theorem 1.5](https://arxiv.org/pdf/2308.03748#page=2). Their theorem identifies a signed unit dilation. The ordinary total, the possible lifts and the admissible continuations need separate arguments. No priority claim is made. The argument here concerns this dimension and all larger ones.

### Realizing every stable word.

Use the stable encoding above. Let $U(h)$ be the first dimension from which every subsequent count, including that dimension, equals $C(h)$. A word has an odd-part block of cost $c_0$ and a tail of $k$ positive displacements. Within the tail let $E$ be the sum of earlier displacements. A new displacement is $E+s$ with $s\in A(D)$, and the accumulated sum becomes $2E+s$. For $k>0$ the first $s$ is positive. If $c_0>0$ then $1\notin A(D)$, since otherwise $D$ would contain every nonnegative integer, contrary to its missing value $c_0-1$. Thus $h\ge c_0+2^{k-1}$, improved to $h\ge c_0+2^k$ for $c_0>0$.

Suppose $R\ge3$ and $n\ge2R-1$. Pad the block to $b=n-k$ valuations. For $c_0=0$ we have $b\ge R-2\ge1$. For $c_0>0$ we have $k\le R-1$, hence $b\ge R$. If $b=R$ then $k=R-1$ and $c_0\le H/2$, so every modified weight has valuation at most $R-2$ and size at most $H/4+H/2$. If $b>R$, every modified weight has valuation at most $R-1$ and size at most $H/2+H$. In every case the block fits below $2^b$. Its distinct valuations give all residues. Each displacement $d_j$ in the tail satisfies

$$
                 d_j\le h/2^{k-j}<2^{b+j-1}
$$

since $h\le H<2^{n-1}$. Hence the weights are strictly ordered after sorting the block. Admissibility for the infinite sumset implies the finite test. A collision at a tail step would use two earlier subset sums adding to $c_0-1-s<c_0$. None of the previously added weights can appear because $c_0<2^b$. The resulting pair of block sums is forbidden by $s\in A(D)$.

Two different cuts cannot give the same set. At a later cut $b'>b$ its largest weight would lie strictly between $2^{b'-1}$ and $2^{b'}$, with all preceding weights below $2^{b'-1}$. This omits valuation $b'-1$. At a fixed cut the word is recovered by valuation and subtraction. This proves $F(n,h)\ge C(h)$ throughout the stated range.

### The first missing target.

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

### Peeling the next two positions.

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

### The cut at dimension $R$.

If neither earlier test gave a complete prefix, all weights beyond $R$ now have nonnegative displacements. Use $N=H$ and $c,e,T$ for the prefix of length $R$. For the first added weight its target is at most $c_{R+1}-1$, where $c_{R+1}$ denotes the preceding prefix excess at $R+1$. For every subsequent weight its target is at most $c_{R+1}-1-e_{R+1}$ by the preceding iteration. We have $c_{R+1}\le3H/4+1$. If $c\ge H/2$, the first target is strictly below $c$ unless the first displacement is negative, and the later targets are at most $3H/4-1<(H-1+c)/2$. If $c<H/2$, use the stronger coverage fact. Thus all targets are below $c$, and

$$
                   h\ge c+(2^{n-R}-1)e.
$$

As before $e=0$ gives a stable word. For $e>0$ and $n\ge2R$ we must have $e=c=1$. For $n=2R-1$ we have $e\le2$, with $c=2$ if $e=2$. In both small cases $e=c\le2$, every later target is negative. The prefix itself is binary with a terminal displacement of one or two, or two successive displacements of one. Indeed the coordinate estimate at $R$ gives $a_R\ge H/2$ for $R\ge4$ and $c\le2$. Equality would give all residues in the preceding prefix and hence in this one. A remaining excess one in dimension $R-1$ forces its last displacement to be one by the same estimate, since a complete residue prefix has even excess. At excess zero there is only the binary set, by filling the interval from its smallest missing sum. Thus the small cases are stable words of zero block cost. For $R=3$ in the upper bound only $c=e=1$ arises and the coordinate estimate at three suffices.

### The one-hole orbit.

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

### Ordinary signs and the possible final excesses.

Replacing a least residue $x$ by $W-x$ costs $W-2x$. On the binary orbit the only affordable nonempty sign changes are to flip $H/2$ alone or $H/4$ alone. The costs are one and $H/2+1$, and the total allowance is $H/2+1$. The first case has $c=1$ and was already treated. The second has $c=H/2+1$, forcing $h=H$ by the tail bound. With no flips the prefix is complete.

On the orbit of three the sum is $3H/2-3$. The allowance is three. The only possible flip is the largest entry $H/2-1$, costing three and again forcing $h=H$. Without a flip, $c=H/2-2$, hence $h\ge H-3$. In the recurrence write $d=(z-c)+s$ at each step. Each $s$ is at least one. Values two and three are impossible because $c-3=H/2-5$ and $c-4=H/2-6$ both belong to $T$. The first is a multiple of three, and the second becomes a nonnegative multiple of three on subtracting $H/4+1$ since $R$ is even and $H\ge64$. Both multiples are covered by the binary multiples of three in the list. Raising any $s$ above one therefore increases the final excess by at least three. This excludes $H-2$ and $H-1$.

### Strict excess.

At $h=H$ take the binary prefix of length $R-2$, then the weights $H/2,3H/4+1$. These $R$ weights give distinct subset sums modulo $H+1$ by negating the binary term $H/4$ modulo that number. Their excess is $H/2+1$. At $h=H-3$ for even $R\ge6$ take the unflipped orbit of three, with the same modular distinctness. In each construction append $R-1$ displacements $1,2,4,\ldots,2^{R-2}$. The collision target is always $c-2$, missing by modular distinctness and below all appended weights. The final excesses are as claimed.

Neither list lies in the stable injection. For the orbit of three the $R$th weight is below $H/2$, excluding any cut before it, and there are repeated odd weights in the prefix. In the first construction, a cut at $R-1$ omits valuation $R-2$ and a cut at or after $R$ repeats valuation zero. A cut earlier than $R-2$ would put an unmodified weight into the positive tail. At a cut at $R-2$ the cost is zero, and the first two displacements are $H/4,H/4+1$. The next displacement one is less than their sum, which is impossible in a stable word. This construction works also for $R=3,4,5$.

### Small dimensions in the maximum theorem.

For $R=3,4$ the only missing upper-bound step is peeling at $m=R+2,R+1$. The following finite check replaces the cosine test. For each pair list the increasing $m$-tuples from $1$ to $2^{m-1}-1$ with $0\le c\le H$. Start a bit mask $B=1$, and for each entry $x$ reject if $B$ intersects its left shift by $x$, otherwise take their union. The numbers surviving in order $(R,m)=(3,4),(3,5),(4,5),(4,6)$ are $1,0,7,0$. For each survivor form the mask of pair sums by taking the union of shifts of $B$ by its set positions. In all four cases the count with $e>0$ and $c+(2^{2R-m}-1)e\le H$ is zero. This excludes the case $a_m<N/2$ under consideration. A precise finite recurrence uses a partial mask $B$, last element $x$, and number $d$ of positions still required. At $d>0$ sum over integers $x<y\le2^{m-1}-d$ for which $B$ and $2^yB$ have disjoint one bits. Recurse on $B+2^yB,y,d-1$ starting with $1,0,m$. At a leaf the largest set-bit index is the ordinary total. Discard it unless $0\le c\le H$, then apply the pair-sum test above. For an exact prescribed total $T$, replace the bound on $y$ by $\lfloor (T-\deg B-d(d-1)/2)/d\rfloor$, where $\deg B$ is the largest set-bit index, and accept at a leaf precisely when $\deg B=T$. For $R=2$ the same subset mask test at exact total $2^n-1+h$ gives $F(n,3)=2$ and $F(n,4)=7$ at $n=4,5,6$, with $F(3,4)=5$. The result at $R=3$ supplies every $n\ge6$, including smaller excesses. Together with the stable counts for $h=0,1,2$ checked at these same dimensions this finishes the maximum theorem.

**Quantifiers in the last disagreement.** For $n\ge2R-1$ and $h\le H$ the positive-cost case with $e=0$ always has $c<N$ at the cut being used. At $m=R+1,R+2$ this follows from $c\le h\le H<N$. At $m=R$ one has the stronger $c\le3H/4+1$ on reaching this cut. Thus passing from the finite prefix to the infinite continuation never introduces a new weight into the forbidden target. For $R=3,4$ in the maximum bound the inequality at $R+1$ already gives $c_{R+1}\le H/2+1$ if one has to continue. These checks also treat stable prefixes of length exactly the cut size.

## Specialization

On the three-fold list $3,6,\ldots,3H/8,H/4+1,H/2-1$, the target $H/2-6$ is realized by $H/4+1$ and a subset of the multiples of three summing to $H/4-7$. For $R$ even, $H/4\equiv1\bmod3$ and $0\le H/4-7\le3H/4-3$. The latter upper endpoint is the exact sum of the binary multiples of three. Likewise $H/2-5$ is a multiple of three in that range. Hence the smallest legal excess over the unit choice of any tail parameter is at least three. With positive dyadic multipliers this excludes precisely the two intermediate costs, even when the exceptional increments occur at more than one position.

[Source notes and prior work](references.md)

## Short initial values

For dimensions $n=4,5,6$ use the integer $B$ with bit $j$ set exactly when $j$ is an attainable subset sum. Start at $B=1$, previous entry zero, remaining total $2^n-1+h$ and $n$ choices left. With remaining total $s$, previous entry $u$ and $m>0$ choices, try every integer $u<v\le\lfloor s/m\rfloor$. Reject a nonempty intersection of the bits of $B$ and its shift by $v$. Otherwise take the union, subtract $v$ and decrease $m$ by one. At $m=0$ count one exactly if $s=0$. Disjointness is equivalent to preserving distinct sums, and the ordering visits each set exactly once. For $h=0,1,2,3,4$ the vector at each of these three dimensions is $(1,1,3,2,7)$.

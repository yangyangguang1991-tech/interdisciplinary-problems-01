# Eventual constancy of the unordered count

The number $F(n,h)$ of unordered sets stabilizes to $C(h)$. For $0\le h\le8$ the values are $1,1,3,2,7,5,11,7,21$.

Recover the ordered low block and the first positive displacement from a sorted realization. Only the length of the intervening power run depends on dimension. For $h=2$ the final displacement is two, the last two displacements are both one, or the low pair is $\{2,3\}$.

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

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

Once extension and removal are inverse on sorted sets, they give equality of counts without a factor for permutations. The nine initial counts require the threshold for each excess. An early coincidence of two counts alone would not establish stabilization.

## A coefficient table through excess eight
Only changes at valuations $0,1,2$ are possible, since the first nontrivial change at valuation three costs sixteen. Write the change parameters as $u,v,w$, of total cost $2u+4v+8w$. For each triple compute legal shifts from the subset sums of $1+2u,2+4v,4+8w,8$. These suffice because no target exceeds seven. In the product for the residual cost keep just dilations $1,2,4,8$. Grouping the coefficients by initial cost gives

$$
\begin{array}{c|c|rrrrrrrrr}
c&\text{triples}&0&1&2&3&4&5&6&7&8\\ \hline
0&1&1&1&2&2&4&4&6&6&10\\
2&1&0&0&1&0&1&1&2&1&3\\
4&2&0&0&0&0&2&0&1&0&3\\
6&2&0&0&0&0&0&0&2&0&1\\
8&4&0&0&0&0&0&0&0&0&4
\end{array}
$$

Each column counts the possible starting costs disjointly by the recoverability of the block. In particular the last column is $10+3+3+1+4=21$.

## Application

For a low word of cost $c$ form its short sumset $S$. For $0\le s\le h-c$ accept $s$ when $c-1-s\notin S+S$. Larger ordinary powers do not affect this test once $2^m>h$. Starting at $v(0)=1$ with the other coefficients zero, replace $v(r)$ by $\sum_s v(r-2^j s)$ in column $j$, using zero for negative arguments. Sum $v(h-c)$ over the words. Columns with $2^j>h$ are inert. The script `exponents.py` implements this recurrence and obtains the nine values.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

[Two exact enumerations](stable_check.py)

Run `python -B stable_check.py` with Python 3.11 or newer and assertions enabled.

## Further calculations

[Expected output of stable check](stable_check.txt)

## Related results

See [the source comparison](references.md#earlier-dyadic-classification) for Johnson's classification, counting formula and table of small defects. These overlaps are credited to Johnson.

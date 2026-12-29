# Eventual constancy of the unordered count

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-002](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-002)

The number $F(n,h)$ of unordered sets stabilizes to $C(h)$. For $0\le h\le8$ the values are $1,1,3,2,7,5,11,7,21$.

## Removing large coordinates

Let $0<a_1<\cdots<a_n$ be real with the sums of distinct subsets separated by at least one. Write $S_k=\sum_{i\le k}a_i$, $h_k=1+S_k-2^k$ and $h=h_n$. All $h_k$ are nonnegative by packing the $2^k$ unit intervals. We give the real form of the argument. The circular packing step follows the integer pairing argument of Cambie, Gao, Kim and Liu cited in the manuscript.

Suppose $a=a_k<2^{k-1}$ and put $N=1+S_k$. Among the earlier subset sums in $[0,2a-1]$, every nonzero absolute difference $d$ satisfies $d\ge1$ and $2a-d\ge1$. Also $|d-a|\ge1$ since adding the new weight to the smaller of the two sums gives a distinct subset. Therefore these sums remain one-separated after reduction modulo $a$. The $2^{k-1}$ earlier sums cannot all lie in this interval, since a circle of circumference $a$ holds at most $\lfloor a\rfloor$ such points. Thus $S_{k-1}>2a-1$ and $N>3a$.

Thicken the sums through $k$ to half-open intervals of length one and integrate $\exp(2\pi i x/N)$ over their union. The integral over $[0,N]$ vanishes. The complementary integral has absolute value at most $h_k$, while translation of each interval and expansion of the product give

$$
 h_k\ge\frac{\sin(\pi/N)}{\pi/N}\prod_{i=1}^k 2\cos(\pi a_i/N).
$$

All factors are positive. The concave function $\log_2(2\cos(\pi x))$ has chord $1-3x$ on $[0,1/3]$. The product is at least $2^{k-3+3/N}$. For $N\ge2$, $\sin(\pi/N)/(\pi/N)\ge1-\pi^2/(6N^2)>1-1/N\ge2^{-3/N}$. For the last inequality the convex graph $2^{-3x}$ lies below the chord through zero and $1/2$, which lies below $1-x$. This gives $h_k>2^{k-3}$.

If $h\le2^{i-3}$, descend from $k=n$ to $i$. At each step the contrapositive gives $a_k\ge2^{k-1}$. Then $0\le h_{k-1}=h_k+2^{k-1}-a_k\le h_k$, so $a_k\le2^{k-1}+h$. This proves the coordinate conclusion including its endpoint.

## A bijective stopping rule

For integer weights distinct subset sums imply the needed separation. Fix $h\ge0$, set $m=4+\lceil\log_2\max(1,h)\rceil$, and let $n\ge m+h+1$. For $i>m$ write $a_i=2^{i-1}+d_i$. The estimate gives $d_i\ge0$ and $\sum_{i>m}d_i=h-h_m\le h$. If $d_{i+1}=0$, then no difference of subset sums of the first $i$ weights is $2^i$ and the span is $2^i-1+h_i<2^{i+1}$. So the $2^i$ sums represent every residue modulo $2^i$ exactly once. Evaluating $\prod_{j\le i}(1+X^{a_j})$ at a primitive root of order $2^i$ forces one $a_j$ congruent to $2^{i-1}$ modulo $2^i$. For $i>m$ earlier weights are at most $2^{i-2}+h<2^{i-1}$ and the largest is below $2^i$. Thus $d_i=0$. Consequently the positive displacements form a terminal segment of length at most $h$ and $d_{m+1}=0$.

The same residue argument at index $m$ shows that evaluating at every nontrivial power-of-two order through $2^m$ forces one weight of each valuation $0,\ldots,m-1$. Indexing by valuation, these are $2^j(1+2u_j)$ with $u_j\ge0$ and $c=2\sum_j2^j u_j=h_m$. Conversely these valuations give distinct subset sums modulo $2^m$ by the least valuation at which two selections differ. The largest block weight is at most $2^{m-1}+h<2^m$.

Write $S$ for the block subset sums. An old prefix of total $2^k-1+z$ can be extended by $2^k+d$ exactly when $z-1-d$ is absent from the double sumset of that prefix. Indeed a collision $A=B+2^k+d$ is equivalent to $B+(2^k-1+z-A)=z-1-d$. Complementation of the subset with sum $A$ gives the second summand, and reverses the implication. The two subsets here need not be disjoint. Only block weights can enter this small target, so the test is $z-1-d\notin S+S$.

Start at $z=c$ and enumerate all ordered compositions of $h-c$ into positive displacements. Update $z$ by adding each accepted part. For zero cost use the empty composition. Insert the unused ordinary powers ahead of this segment. They preserve distinct residues successively, and the test proves each later insertion valid. Sorting identifies the original block because of the gap at $2^m$ and the strict separation of successive high positions. Thus the reverse construction has no permutation multiplicity. The finite list is independent of $n$ in this range.

## Replacing positive displacements by shifts

Continue the low block by ordinary powers forever and let $D$ be its set of finite subset sums. It consists of the unique representatives in $S$ modulo $2^m$ plus arbitrary nonnegative multiples of $2^m$. In particular every integer at least $c$ occurs since $\max S=2^m-1+c$. If $y=s+k2^m$ with $s\in S$ and integral $k$, then

$$
 c-1-y=(2^m+c-1-s)+(-k-1)2^m.
$$

The bracket is again a block sum. Thus precisely one of $y,c-1-y$ lies in $D$. For $s\ge0$ this proves $s+D\subseteq D$ exactly when $c-1-s\notin D+D$. Denote these shifts by $A$. At prefix excess $z=c+E$, write $s=d-E$. The target for insertion is $c-1-s$. Negative $s$ would make it at least $c$, hence represented. Otherwise the test is exactly $s\in A$. The residual updates to $2E+s$. After $r$ insertions it equals $\sum_{i=1}^r2^{r-i}s_i$. The leading nonzero shift marks the start of the terminal segment. Zero shifts before that point correspond to unused ordinary powers and are counted just once. Consequently this block contributes

$$
 z^c\prod_{j\ge0}\sum_{s\in A}z^{2^js}
$$

as a formal series in a new variable $z$. For each coefficient there are finitely many nonzero $u_j$ and contributing dilations. Trailing unchanged low weights do not change the infinite set $D$. Thus one sums over finite-support words, with no repeated copies from zero padding.

## Conclusion

For $h\le8$ changes of positive cost can occur only at valuations zero, one and two. The costs are $2u_0+4u_1+8u_2$. For each word the coefficient recurrence starts at $v(0)=1$ and updates $v(t)$ by summing the old $v(t-2^j s)$ over allowed shifts, using zero for negative arguments. Dilation by more than eight cannot matter. Summing over words gives $1,1,3,2,7,5,11,7,21$ in order. The companion program checks every word both by direct positive compositions and by the series recurrence.

## Small cases

The independent methods in [stable_check.py](stable_check.py) compare the two finite enumerations through excess 32. Direct enumeration of the original definition for small lengths is also included. Run the script with Python 3.11 or newer and assertions enabled.

[Manuscript](proof.md) / [References](references.md)

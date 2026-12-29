# Finding the first dimension by finite search

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-008](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-008)

The stabilization index of each fixed $h$ can be computed exactly without an oracle for any infinite sequence.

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

## Conclusion

To find the first stable dimension for a specified $h$, compute the common value at $N=m+h+1$. For each $1\le n<N$ enumerate strictly increasing positive integers summing to $2^n-1+h$. At each insertion with current subset set $S$ reject if $S\cap(S+w)$ is nonempty, then replace $S$ by the union of these sets otherwise. Every choice is bounded by the remaining total. The largest dimension of disagreement plus one gives the first stable index, taking it to be one if the list of disagreements is empty. The stopping theorem ensures that no later disagreement was missed.

## Small cases

The independent methods in [stable_check.py](stable_check.py) compare the two finite enumerations through excess 32. Direct enumeration of the original definition for small lengths is also included. Run the script with Python 3.11 or newer and assertions enabled.

[Manuscript](proof.md) / [References](references.md)

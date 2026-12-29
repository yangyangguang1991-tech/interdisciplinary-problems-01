# Separated real subset sums

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-004](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-004)

The same coordinate estimate holds for positive reals when sums of any two distinct subsets differ by at least one.

## Removing large coordinates

Let $0<a_1<\cdots<a_n$ be real with the sums of distinct subsets separated by at least one. Write $S_k=\sum_{i\le k}a_i$, $h_k=1+S_k-2^k$ and $h=h_n$. All $h_k$ are nonnegative by packing the $2^k$ unit intervals. We give the real form of the argument. The circular packing step follows the integer pairing argument of Cambie, Gao, Kim and Liu cited in the manuscript.

Suppose $a=a_k<2^{k-1}$ and put $N=1+S_k$. Among the earlier subset sums in $[0,2a-1]$, every nonzero absolute difference $d$ satisfies $d\ge1$ and $2a-d\ge1$. Also $|d-a|\ge1$ since adding the new weight to the smaller of the two sums gives a distinct subset. Therefore these sums remain one-separated after reduction modulo $a$. The $2^{k-1}$ earlier sums cannot all lie in this interval, since a circle of circumference $a$ holds at most $\lfloor a\rfloor$ such points. Thus $S_{k-1}>2a-1$ and $N>3a$.

Thicken the sums through $k$ to half-open intervals of length one and integrate $\exp(2\pi i x/N)$ over their union. The integral over $[0,N]$ vanishes. The complementary integral has absolute value at most $h_k$, while translation of each interval and expansion of the product give

$$
 h_k\ge\frac{\sin(\pi/N)}{\pi/N}\prod_{i=1}^k 2\cos(\pi a_i/N).
$$

All factors are positive. The concave function $\log_2(2\cos(\pi x))$ has chord $1-3x$ on $[0,1/3]$. The product is at least $2^{k-3+3/N}$. For $N\ge2$, $\sin(\pi/N)/(\pi/N)\ge1-\pi^2/(6N^2)>1-1/N\ge2^{-3/N}$. For the last inequality the convex graph $2^{-3x}$ lies below the chord through zero and $1/2$, which lies below $1-x$. This gives $h_k>2^{k-3}$.

If $h\le2^{i-3}$, descend from $k=n$ to $i$. At each step the contrapositive gives $a_k\ge2^{k-1}$. Then $0\le h_{k-1}=h_k+2^{k-1}-a_k\le h_k$, so $a_k\le2^{k-1}+h$. This proves the coordinate conclusion including its endpoint.

## Conclusion

No divisibility was used. The auxiliary circular count uses actual gaps of at least one for all distinct selections, which is stronger than mere distinctness for real numbers. Endpoints at distance exactly one give disjoint half-open intervals and do not alter the integrals.

[Manuscript](proof.md) / [References](references.md)

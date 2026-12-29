# A limitation of two boxes

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-044](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-044)

For cyclic modular two-box relations with $D>Q$, the maximum normalized distance $\alpha$ is strictly greater than $1/4$. For $m$ binary positions and $Q/D\le m^{-c_0}$ with fixed $c_0>0$, the excess is at least of order $(\log m)^2/m$.

## A lower bound for boxes with unequal block lengths

Consider any number $r\ge1$ of blocks, $B_i=2^{k_i}$ with positive integers $k_i$, positive odd $q_i$, $D=\prod B_i>Q=\prod q_i$, $M=D+Q$. Suppose nonzero residues $b_i$ satisfy $B_i b_i=\pm q_{i+1}b_{i+1}$ modulo $M$, cyclically. This includes arbitrary common unit dilations and changes of sign in the two-box identity. Put $m=\sum_i k_i$, and let $\alpha$ be the maximum of the distances to the nearest integer of $2^j b_i/M$ over all $i$ and $0\le j<k_i$. Then $\alpha>1/4$. In fact, if $\alpha<1/3$, put $\eta=(1-2\alpha)/(2\alpha)$. We have

$$
 \log(D/Q)\le r\log(1/\eta),\qquad
 \log(D/Q)\log_2\left(\frac1{1-\eta}\right)\le m\log(1/\eta).
$$

The second estimate uses the integral factors, beyond the real-variable argument for the first.

### Tracking a block.

For $\alpha<1/3$ every step within a block exactly doubles the distance. Otherwise its new distance is at least $1-2\alpha>\alpha$. Put $x_i=B_i\operatorname{dist}(b_i/M,\mathbb Z)$, so $0<x_i\le2\alpha$. The modular relation implies

$$
         \min(x_i,1-x_i)\le(q_{i+1}/B_{i+1})x_{i+1}.
$$

If all $x_i\le1/2$, multiplication gives $1\le Q/D$, a contradiction. This proves the strict quarter bound. For $1/4<\alpha<1/3$ the left side is at least $\eta x_i$, which proves the first estimate.

### Between successive wraps.

Mark precisely the indices with $x_i>1/2$. From a mark $a$ to the next mark $b$ in cyclic order, multiply the inequalities for $i=a,\ldots,b-1$. When there is only one mark the segment is the full cycle. Cancellation gives

$$
        \prod_{a<i\le b}\frac{q_i}{B_i}
                 \ge \frac{1-x_a}{x_b}\ge\eta .
$$

If this product is below one it is an integer multiple of $2^{-K}$ with $K=\sum_{a<i\le b} k_i$. Thus $2^{-K}\le1-\eta$. There are at most $m/\log_2(1/(1-\eta))$ such segments. Their individual contributions to $\log(D/Q)$ are at most $\log(1/\eta)$, and all other segments contribute nonpositively. This gives the second estimate.

In particular, for fixed $c_0>0$ and $Q/D\le m^{-c_0}$, one has $\alpha-1/4\ge c_1(\log m)^2/m$ for some $c_1>0$ and all sufficiently large $m$. Indeed if $\delta=\alpha-1/4<m^{-1/2}$, then $1-\eta=8\delta/(1+4\delta)\le8\delta$, $\log(1/\eta)\le16\delta$ and $\log_2(1/(1-\eta))\ge(\log_2 m)/3$ eventually. Apply the second inequality. For larger $\delta$ the assertion is immediate. The lower bound here applies to the modular box relations before rounding. It does not impose a quarter threshold on arbitrary nearly injective lists.

More explicitly in the small-$\delta$ case,
$$
 c_0(\log m)^2/(3\log 2)\le16m\delta .
$$
Thus $c_1=c_0/(48\log 2)$ works for all sufficiently large $m$. The same constant works in the complementary case since $\sqrt m/(\log m)^2\to\infty$. A wrap is necessary even for one block, when the product over the unique segment is exactly $Q/D$.

[Source notes and prior work](references.md)

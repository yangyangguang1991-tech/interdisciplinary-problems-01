# Four omitted residues and the largest weight

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-024](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-024)

For $n\ge3$, positive weights with distinct subset sums modulo $N=2^n+4$ satisfy $\max_i a_i\ge N/3$.

For a list $A=(a_1,\ldots,a_n)$ in the cyclic group of order $N$, write $m(x)$ for its subset-sum multiplicities, including the empty sum, and $\Delta=\sum_x|m(x)-1|$. Admissible means that each multiplicity is at most one. Thus an admissible list with $N=2^n+t$ has $\Delta=t$. Bounds for the largest weight use positive integer representatives.

For $\zeta=\exp(2\pi i/N)$ and $N\nmid r$ the geometric sum $\sum_x\zeta^{rx}$ vanishes. Expand each binomial using one bit and group equal residues to get
$$
 \prod_i(1+\zeta^{ra_i})=\sum_x(m(x)-1)\zeta^{rx},
 \qquad P_r=\prod_i2|\cos(\pi ra_i/N)|\le\Delta .
$$
Here the equality of moduli uses $1+e^{2iu}=2e^{iu}\cos u$, followed by the triangle inequality.

Project from $N=RM$, with $R$ a power of two and $M=2^k+p$ odd, using the two coordinates modulo $M$ and modulo $R$. For a list of $k+\log_2 R$ items write $c(x)$ for the number of subsets with first coordinate $x$. Let $Y(x)$ be the multiset of their second coordinates. By the Chinese remainder theorem injectivity is equivalent to having no repeat in any $Y(x)$. For an injective list the projected holes have multiplicity
$$
 h(x)=R-c(x)\ge0,\qquad \sum_xh(x)=RM-R2^k=Rp.
$$
If $S$ is the sum of all weights, complementation gives $h(x)=h(S-x)$ and takes $Y(x)$ to $S-Y(x)$ in the complementary row. At $2x=S$ in the odd group the subsets pair without fixed points, so $c(x)$ is even.

Write $M=2^k+1$, and let $R=2^s$. Suppose the $R$ projected holes are a translate of the multiset of subset sums of $s$ letters $T$. The binary list $B=(2^i)_{0\le i<k}$ has all residues except $-1$ as subset sums. The subset sums of the concatenation $(B,T)$ therefore miss a translate of exactly the prescribed multiset from $R$ copies of the group. Consequently they agree up to translation with the projected subset sums of $A$.

Use [Glaudo and Kravitz, Theorem 1.5](https://arxiv.org/abs/2305.11062) on this odd cyclic group. For the multiplicity difference between the two lists, its sum on $x,-x$ is invariant under doubling and its sum on every subgroup is zero. Subtracting the sums for proper divisor orders in increasing order gives zero on every exact order as well. Fold by identifying $x$ with $-x$. On the units every orbit has length $k$ since $2^k=-1$ and no smaller positive exponent gives $\pm1$. The difference of folded multiplicities between $A$ and $T$ is constant on each such orbit, because $B$ contributes one full orbit. It cannot be negative if $s<k$, since then $T$ would have at least $k$ letters. Its total on units is $k$, so a whole orbit occurs in $A$. On every nonunit order the difference has total zero.

Use $R=4$, $p=1$. Strict concavity of $\log_2(2\cos(\pi x))$ on $[0,1/3]$ follows by twice differentiating and gives a value strictly above $1-3x$ at interior points. All numeric comparisons with $2|\cos(\pi x)|$ may use $y=\min(\{x\},1-\{x\})$. Enclose $\pi$ by Machin's identity $16\arctan(1/5)-4\arctan(1/239)$ using respectively 16 and 17 terms of each alternating series for lower and upper arctangent bounds. Insert the upper bound for $\pi$ into the first ten terms of the cosine series at $\pi y$ for a lower estimate and the lower bound into eleven terms for the upper estimate. These signs follow from monotonicity on $[0,2]$ and decreasing terms in the omitted tail. This gives rational comparisons throughout.

## Four holes

For $N=2^n+4$ and $n\ge3$ the one-third bound holds without a threshold. We give a direct argument using the same reconstruction theorem. The shift-four classification and count are due to Johnson, whose work is cited separately. No classification is needed for the following application.

Write $k=n-2$ and $M=2^k+1$. Suppose all weights are below $N/3$. On projecting the four holes modulo $M$ and subtracting $S/2$ in this odd group, we obtain $\{x,-x,y,-y\}$ with multiplicities. Indeed complementation pairs all nonfixed holes, and if there are fixed holes both project to zero after centering. The list $T=(x+y,x-y)$ has these four subset sums after translation by $-x$. The argument with the binary list $B$ and Glaudo and Kravitz now applies with four copies of the group in place of eight. For $k>2$, some entire unit orbit of length $k$ occurs among the projected weights. In addition, the multiplicity difference from $T$ is constant along every folded doubling orbit and has total zero at each nonunit order. These constraints hold with multiplicities even when a projected weight occurs more than once.

Write $z_i$ for the folded unit representatives along the orbit divided by $M$, so $z_{i+1}=\min(2z_i,1-2z_i)$ with cyclic indices. Each $z_i$ is strictly between zero and $1/2$ and differs from $1/3$ since $M>3$ and the representatives are units. The largest possible original integer divided by $M$, subject to being below $4/3$, is $1+z_i$ for $z_i<1/3$ and $1-z_i$ for $z_i>1/3$. The sum of these maxima is at most $k$. To see this, summing $2z_i-z_{i+1}$ gives

$$
          \sum_i z_i=\sum_{z_i>1/4}(4z_i-1)\le 2\sum_{z_i>1/3}z_i .
$$

For the inequality, each $z_i\in(1/4,1/3)$ has a different successor $z_{i+1}>1/3$ and $4z_i-1=1-2z_{i+1}$. Adding this to the successor's own contribution gives $2z_{i+1}$. An unpaired term above $1/3$ contributes at most $2z_i$.

Hence the sum of $1-3a_i/N$ over the chosen weights is at least $k/4$. Strict concavity at the interior points gives $P_1>2^{k/4}$, a contradiction for $k\ge8$. For $k=5,6,7$ run over all integers $1\le v\le M/2$ with $\gcd(v,M)=1$, start at $z_0=v/M$ and use the same recurrence for $k$ terms. Substituting the above maxima into the decreasing cosine factors gives a product greater than four in every case. The comparisons in `boxes.py` use the rational series bounds above. For $n=3,4,5,6$ the same script performs a direct check. Start with residue set $\{0\}$ and adjoin strictly increasing positive weights $a\le\lfloor(N-1)/3\rfloor$, rejecting a branch exactly when the old residues overlap their translate by $a$. A collision persists under further extensions, so this search loses no admissible set. No branch reaches length $n$.

[Source notes and prior work](references.md)

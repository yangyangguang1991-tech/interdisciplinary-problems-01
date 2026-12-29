# Odd counts and a reduction at shift eight

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-034](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-034)

The odd modulus admits reconstruction through doubling. At shift eight the projection must retain the labels of the lifts.

Project from $N=RM$, with $R$ a power of two and $M=2^k+p$ odd, using the two coordinates modulo $M$ and modulo $R$. For a list of $k+\log_2 R$ items write $c(x)$ for the number of subsets with first coordinate $x$. Let $Y(x)$ be the multiset of their second coordinates. By the Chinese remainder theorem injectivity is equivalent to having no repeat in any $Y(x)$. For an injective list the projected holes have multiplicity
$$
 h(x)=R-c(x)\ge0,\qquad \sum_xh(x)=RM-R2^k=Rp.
$$
If $S$ is the sum of all weights, complementation gives $h(x)=h(S-x)$ and takes $Y(x)$ to $S-Y(x)$ in the complementary row. At $2x=S$ in the odd group the subsets pair without fixed points, so $c(x)$ is even.

For odd $M$, multiplication by $(M+1)/2$ inverts doubling. A folded difference equation $c(x)-c(x/2)=d(x)$ requires $\sum d=0$ on every doubling orbit. This condition suffices by assigning one initial value and summing successively, leaving one additive constant per orbit. At modulus $8M$ the two solutions of $2z=2a$ are $a,a+4M$, with the same projection but different labels. For example $(1,1)$ and $(1,3)$ in the two coordinates are distinct although their first coordinates coincide.

Write $M=2^k+1$, and let $R=2^s$. Suppose the $R$ projected holes are a translate of the multiset of subset sums of $s$ letters $T$. The binary list $B=(2^i)_{0\le i<k}$ has all residues except $-1$ as subset sums. The subset sums of the concatenation $(B,T)$ therefore miss a translate of exactly the prescribed multiset from $R$ copies of the group. Consequently they agree up to translation with the projected subset sums of $A$.

Use [Glaudo and Kravitz, Theorem 1.5](https://arxiv.org/abs/2305.11062) on this odd cyclic group. For the multiplicity difference between the two lists, its sum on $x,-x$ is invariant under doubling and its sum on every subgroup is zero. Subtracting the sums for proper divisor orders in increasing order gives zero on every exact order as well. Fold by identifying $x$ with $-x$. On the units every orbit has length $k$ since $2^k=-1$ and no smaller positive exponent gives $\pm1$. The difference of folded multiplicities between $A$ and $T$ is constant on each such orbit, because $B$ contributes one full orbit. It cannot be negative if $s<k$, since then $T$ would have at least $k$ letters. Its total on units is $k$, so a whole orbit occurs in $A$. On every nonunit order the difference has total zero.

For $R=8,p=1,k>3$ assume $S$ odd and at least three odd weights. There are four holes per parity by toggling any odd bit. Center the projected holes by $S/2$ in the odd group. Complementation gives the even and odd lists $x_i$ and $-x_i$ for $1\le i\le4$. Toggling an odd bit other than a given weight shows that the weight occurs equally many times in both parities. Subtracting occupied sums from the full equal rows gives $\sum_i x_i=-\sum_i x_i$, hence $\sum_i x_i=0$. The subset sums of $T=(x_1+x_2,x_1+x_3,x_1+x_4)$ translated by $-x_1$ give the eight holes. Thus the reconstruction argument applies.

### Parity restrictions at shift eight.

For $N=8M$ with $M=2^{n-3}+1$ and $k=n-3>3$, the argument for odd $S$ with at least three odd weights did not use the size bound until the last step. In this case a whole folded unit orbit and a residual list of length three are forced in the following precise sense. Subtract the orbit from the projected multiset. On each exact order the remaining list has the same total multiplicity as $T$. Its folded difference from $T$ is constant on every doubling orbit. Thus only orbits of length at most three can carry a nonzero difference. Each nonzero element on such an orbit has order dividing one of $2^j-1,2^j+1$ for $1\le j\le3$. The only possible nontrivial orders are $3,5,7,9$. This conclusion concerns projected lists. A lift modulo eight has to keep the labels on equal projected sums distinct.

For even $S$ and at least four odd weights, the two fixed holes must lie in the same parity. The centered lists are then $0,0,x,-x$ and $y,-y,z,-z$. In the ring $\mathbb Z/M\mathbb Z$ one has

$$
 x^2=y^2+z^2,\qquad
 y^2z^2=0\quad\text{if there are at least six odd weights}.
$$

Indeed for every integer $j$ smaller than the number of odd weights, the signed difference of the two sums of $j$-th powers of occupied centered coordinates is zero. Expand into monomials of the subset bits. Each monomial misses an odd weight whose bit can be toggled to reverse the sign. The full lists agree, so this also holds for holes. Take $j=2$, then $j=4$, and use invertibility of two. If $M$ is prime and there are at least six odd weights, either $y$ or $z$ vanishes and the remaining nonzero pair, if present, is $\{x,-x\}$. The eight centered holes are therefore a translate of the subset sums of $(0,x,x)$. The same unit-orbit and residual restrictions follow. The field implication need not follow from the displayed equations over an arbitrary composite modulus.

[Source notes and prior work](references.md)

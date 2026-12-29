# Eight omitted classes

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-032](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-032)

For $N=2^n+8$ and $n\ge3290$, distinct subset sums modulo $N$ of positive weights imply $\max_i a_i\ge N/3$.

For a list $A=(a_1,\ldots,a_n)$ in the cyclic group of order $N$, write $m(x)$ for its subset-sum multiplicities, including the empty sum, and $\Delta=\sum_x|m(x)-1|$. Admissible means that each multiplicity is at most one. Thus an admissible list with $N=2^n+t$ has $\Delta=t$. Bounds for the largest weight use positive integer representatives.

We use the argument for $t=8$ at $n\ge3290$ and need the case $t=4$ at $n-1\ge3289$ when a single odd weight occurs.

## Holes and the first two moments.

Suppose all weights are less than $N/3$. Let $H$ be the $t$ missing residues, $S=\sum_i a_i$, $\theta_h=2\pi(h-S/2)/N$ and $b_i=1-3a_i/N$. Write $f(x)=2\cos(\pi(1-x)/3)$. For $1\le r<N$, expansion over subsets gives

$$
        P_r=\prod_i 2\cos(\pi r a_i/N)=-\sum_{h\in H}\cos(r\theta_h).
$$

Thus $|P_r|\le t$, $P_1=\prod_i f(b_i)>0$ and $P_1^2\le t(t-P_2)/2$ by Cauchy--Schwarz. When $N,S$ are even, both fixed points of complementation $h\mapsto S-h$ are holes since complementary subsets are distinct. Their cosines cancel at frequency one and have squares one. Removing them gives

$$
                 P_1\le t-2,\qquad P_1^2\le(t-2)(t-P_2-4)/2 .
$$

Concavity of $\log_2 f$ on $[0,1]$ gives $\sum_i b_i\le\log_2 t\le3$.

## Eight forced coordinates.

Put $\epsilon=1/4096$. For $j=1,\ldots,8$ take $u=2^{j-1}$ and use $r=3u$. Some $b_i$ is within $\epsilon$ of $y_j$, an odd multiple of $2^{-j}$ in $(0,1)$. Otherwise every $ub_i$ is at distance at least $u\epsilon$ from the half-integers. Set $d=u\epsilon$. Up to $x=1/2-d$, concavity gives

$$
            \log_2|\cos(\pi x)|\ge -x\log_2(1/(2d))/(1/2-d)
$$

by the chord from zero and $\sin(\pi d)\ge2d$. The same estimate holds for larger nonnegative $x$ at distance at least $d$ from the half-integers, by the uniform lower bound $2d$ on the modulus. For $x=ub_i$ the right side is at least $-1095 b_i$. Indeed $u\log_2(2048/u)\le512$ on $[1,128]$ by differentiation and $1/2-d\ge15/32$. This would give $|P_{3u}|\ge 2^{n-3285}>8$. Distinct reduced grids are separated by at least $1/256$, so the eight selected indices are different.

## Product comparisons.

Call the other coordinates extra. In the product at frequency one replace the eight selected values by $y_j$ and leave the extras unchanged. The actual product is at least $1-8(21/10)\epsilon$ times this ideal product, since $|f'|\le 21/10$ and each ideal factor is at least one. Put $C_j=\prod_{l=1}^j f(2^{-l})$. We use

$$
 \begin{aligned}
 C_8>3.675,\quad C_6>3.598,\quad f(3/4)/f(1/4)>1.366,\\
 f(1/2)/f(1/8)>1.42,\quad f(3/8)/f(1/8)>1.12,\quad
 f(3/16)/f(1/16)>1.12,\quad f(3/20)/f(1/32)>1.12 .
 \end{aligned}
$$

Consequently $P_1>3.659$ and, if $y_2=3/4$, $P_1>4.998$. Either lower bound can be increased by the factor $f(y_j)/f(2^{-j})$ for each $j\ge3$ and by $f(b_i)$ for each extra. This uses monotonicity on $[0,1]$.

First take $t\le7$, or $t=8$ with even $S$. At frequency two a factor has modulus $|f(b)^2-2|\le f(b)$, since $1\le f(b)\le2$. It is at most one on $[0,1/2]$ and has Lipschitz constant at most $4.2$ by the double-angle formula.

If $y_2=1/4$, this factor vanishes at the ideal value. Hence $|P_2|\le8(4.2)\epsilon<0.009$. For $t=8$ and even $S$ the improved moment bound contradicts $P_1>3.659$. For $t\le7$ we get $P_1<4.96$. Thus all $y_j$ for $j\ge3$ and all extras are below $1/2$, since any exception costs a factor greater than $1.42$. At frequency four the absolute factor is $|f(4b)|$. On $0\le b\le1/2$ it is at least one and symmetric about $1/4$, increasing up to that point. An odd grid point $y_j$ with $j\ge3$ is at least $2^{-j}$ from both endpoints. The first two ideal factors are $1,2$. Using the Lipschitz bound at all eight selected coordinates gives

$$
             |P_4|\ge2 C_6(1-8\cdot 8.4\epsilon)>7 ,
$$

a contradiction.

If $y_2=3/4$, use $P_1\le7$ to exclude any $y_j\ge1/2$ for $j\ge3$ or extra $b_i\ge1/2$, since $4.998\cdot1.42>7$. The selected coordinates with $j\ge3$ remain below $1/2$ even after perturbation. Then $|P_2|\le(1+4.2\epsilon)(\sqrt3+4.2\epsilon)<1.74$. This contradicts the improved moment bound at $t=8$. Otherwise $P_1<5.54$, so the remaining budget factor is less than $1.12$. This forces $y_3=1/8$, $y_4=1/16$ and all $y_j$ for $j\ge5$ and all extras below $3/20$. Their actual values are below $2/13$. At frequency thirteen all these latter factors have modulus $|f(13b)|\ge1$. The first four ideal factors have product of moduli greater than ten and are each greater than one in modulus. Therefore

$$
             |P_{13}|\ge10(1-4\cdot27.3\epsilon)>7 ,
$$

again impossible. For the rational comparisons one can reduce cosine arguments by periods and reflection to $[0,\pi/2]$, bound $\pi$ by Machin's formula with sixteen alternating terms and the next term, and use ten and eleven terms of the cosine series for lower and upper bounds. The script `boxes.py` checks these inequalities with rational arithmetic.

## Eight holes and odd total.

There are an odd number of odd weights. With just one odd weight the others divide by two to give a solution modulo $2^{n-1}+4$, excluded at $n-1\ge3289$. Otherwise write $k=n-3$, $M=2^k+1$, $N=8M$ and work in $G=\mathbb Z/M\mathbb Z$. There are four holes of each parity. Project the holes to $G$ and subtract $S/2$ using the inverse of two there. By complementation the even and odd lists are $x_1,\ldots,x_4$ and $-x_1,\ldots,-x_4$. For any given weight, the subsets containing it split equally by parity, by toggling a different odd weight. The sums of occupied projected positions in the two parities therefore agree. Each parity projects the full set of possible positions to four copies of $G$. It follows that $\sum_i x_i=0$ in $G$.

For a multiset $V$ let $\mathrm{FS}(V)$ count all subset sums with multiplicity. Put $T=(x_1+x_2,x_1+x_3,x_1+x_4)$. Listing the eight subsets shows that $\mathrm{FS}(T)-x_1$ is precisely the two centered lists, with multiplicities. For $B=(1,2,\ldots,2^{k-1})$ in geometric progression, $\mathrm{FS}(B)$ is one copy of $G$ less the point $-1$. Consequently the projected weight list $A'$ and the concatenation of $B,T$ have subset-sum multisets equal up to translation. Indeed both are eight copies of $G$ less a translate of $\mathrm{FS}(T)$.

We use Glaudo and Kravitz, Definition 1.4 and Theorem 1.5, for this odd group. For the difference of multiplicity functions the sum at $x,-x$ is invariant under doubling and the sum on every subgroup vanishes. Divisor inversion gives zero total difference at each exact order. The folded classes $\{x,-x\}$ of units have doubling orbits of length $k$, because $2^k=-1$ modulo $M$ and $2^i$ for $0<i<k$ is neither $1$ nor $-1$ modulo $M$. The list $B$ is one such orbit. Thus the folded multiplicity difference of $A'$ and $T$ on units is constant on each orbit with total $k$. No orbit can be negative because $T$ has just three positions. Some whole orbit must occur in $A'$.

All weights in $(N/3-M/6,N/3)$ project to folded representatives in $(M/3,M/2)$. This interval is disjoint from its folded doubling image. Thus at least $k/2$ members of the orbit require weights at most $N/3-M/6=5N/16$. The other factors of $P_1$ are at least one. Hence $P_1\ge (2\cos(5\pi/16))^{k/2}>8$, since $2\cos(5\pi/16)>1.1$ and $1.1^{22}>8$. This completes the proof.

## Endpoint checks

In the single-odd branch a collision between halved sums modulo $N/2$ would double to a collision upstairs. Their maximum remains below $(N/2)/3$, contradicting the four-hole case. In the orbit branch a representative from $(M/3,M/2)$ doubles after folding to $(0,M/3)$. Its successor is distinct from the successors of all other selected positions. This justifies the half-orbit count even for odd $k$.

[Source notes and prior work](references.md)

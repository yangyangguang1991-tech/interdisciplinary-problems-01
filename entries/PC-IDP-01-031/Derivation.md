# Five to seven omitted classes

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-031](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-031)

For $5\le t\le7$, $n\ge3289$ and $N=2^n+t$, distinct subset sums modulo $N$ of positive weights imply $\max_i a_i\ge N/3$.

For a list $A=(a_1,\ldots,a_n)$ in the cyclic group of order $N$, write $m(x)$ for its subset-sum multiplicities, including the empty sum, and $\Delta=\sum_x|m(x)-1|$. Admissible means that each multiplicity is at most one. Thus an admissible list with $N=2^n+t$ has $\Delta=t$. Bounds for the largest weight use positive integer representatives.

The proof works for $1\le t\le7$ with $n\ge3289$. In the two frequency-one cases below $t\le7$ throughout.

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

## Endpoint checks

At the smallest permitted $n$ the contradiction for a missing grid point is $2^{3289-3285}=16>8$. In the fourth-frequency branch the contributions from $j=3,\ldots,8$ are bounded below by the factors of $C_6$, because $4y_j$ has distance at least $2^{2-j}$ from either endpoint zero or two. In the thirteenth-frequency branch $0\le13b\le2$ places every remaining factor on the arc where $f$ is at least one.

[Source notes and prior work](references.md)

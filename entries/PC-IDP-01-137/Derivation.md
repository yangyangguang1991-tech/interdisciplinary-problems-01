# A parity test for four powers

**PC-IDP-01-137** / Yang-Guang Yang

## Translational tiling by the four exponents

Let $a,b$ be distinct coprime positive integers. We prove the exact tiling criterion for $D=\{0,a,b,a+b\}$. A tiling means every integer has exactly one representation $d+e$ with $d\in D$ and $e$ in a common complement $E\subset\mathbb Z$. The step from an approximation question for $B^a,B^b$ to this criterion uses the common-base theorem attributed to Johnson in the accompanying references. The tiling proof below isolates that input.

When $a$ is odd and $b$ is even, let $d=v_2(b)\ge1$ and take modulus $2^{d+1}$. Choose a sum of any subset of $a,2,4,\ldots,2^{d-1},b$, omitting the middle list for $d=1$. Each valuation $0$ through $d$ occurs exactly once. In the difference of two distinct subset sums the lowest valuation among the differing terms occurs only once, hence is the valuation of that difference. All sums are distinct modulo the modulus. Their number is the modulus. Taking the middle subset sums with all their translates by $2^{d+1}\mathbb Z$ gives the complement, since the binary choices on $a,b$ give precisely $D$. The argument is symmetric in the two exponents.

Suppose both are odd. Any complement has periodic indicator $f$. Indeed the tiling equation
$$
 f(n)+f(n-a)+f(n-b)+f(n-a-b)=1
$$
determines both the next and the preceding value from a block of $a+b$ consecutive bits. A repeated block exists by finiteness and propagates in both directions. For any period $N$, summing the equation gives $4\sum_{r=0}^{N-1} f(r)=N$. Put $m=v_2(N)\ge2$ and $F(X)=\sum_{r=0}^{N-1} f(r)X^r$. At each nontrivial $N$th root $\zeta$ one has $(1+\zeta^a)(1+\zeta^b)F(\zeta)=0$. For a primitive root of order $2^j$ with $2\le j\le m$, both odd powers retain that order and neither is $-1$. Thus $F$ vanishes on every root of $X^{2^{j-1}}+1$. These monic polynomials have disjoint simple root sets, so their product divides $F$ in the integers by monic division. At one this implies $2^{m-1}\mid F(1)$, whereas $F(1)=N/4$ has valuation $m-2$. This contradiction excludes a tiling. Two even exponents are impossible by coprimality, completing the classification.

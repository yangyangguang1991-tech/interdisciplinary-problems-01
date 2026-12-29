# Cyclotomic tests for five terms

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-043](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-043)

The symmetric five-term sum on the two-dimensional torus has exactly twenty ordered torsion zeros. Its primitive one-variable restrictions have all roots on the unit circle precisely for the slope pairs $(1,2)$, $(1,3)$ and $(3,4)$.

## The order constraint in a minimal relation

Let $\sum_{i=1}^k c_i u_i=0$ with nonzero rational $c_i$ and roots of unity $u_i$. Suppose no nonempty proper selection of the labeled terms has zero sum. The order of each ratio $u_i/u_j$ divides the product of the distinct primes at most $k$.

Divide by $u_1$. Let $m$ be the least common multiple of the orders of all resulting roots. Their ratios have order dividing $m$, so it suffices to bound $m$. If $m=1$ there is nothing to show. For a prime $p$ dividing $m$, choose a primitive $m$th root $\xi$ and write $K=\mathbb Q(\xi^p)$.

If $p^2$ divides $m$, then $[\mathbb Q(\xi):K]=\varphi(m)/\varphi(m/p)=p$. Group the terms $c_i\xi^{e_i}$ by the residue of $e_i$ modulo $p$. This writes the sum as $\sum_{j=0}^{p-1} b_j\xi^j$ with $b_j\in K$. The first $p$ powers are linearly independent, hence every group vanishes. Minimality forces exactly one nonempty group. It contains the normalized first term, so that group has index zero. But then every term has order dividing $m/p$, a contradiction.

Thus $p$ divides $m$ exactly once. Express each root as a product of a power of a primitive $p$th root $\omega$ and an $(m/p)$th root, using coprimality. We have $K(\omega)=\mathbb Q(\xi)$ and the extension has degree $p-1$. The polynomial $1+X+\cdots+X^{p-1}$ annihilates $\omega$ and is monic of precisely that degree. Grouping again, any polynomial of degree at most $p-1$ obtained from the relation is a scalar multiple of this polynomial over $K$. The scalar cannot vanish, for otherwise minimality would again leave just the zero residue class. Consequently each of the $p$ groups contains a labeled term. Hence $p\le k$. Taking all prime divisors proves the assertion.

With at most seven labeled terms the common order bound is $2\cdot3\cdot5\cdot7=210$. When the full relation is reducible, take any nonempty vanishing subset of least cardinality, remove it and repeat. The bound then holds within each resulting block. Relative phases of different blocks do not follow from this argument. This is why a global bound on all ratios would need another step.

The order bound is due to [H. B. Mann](https://doi.org/10.1112/S0025579300005210). A precise statement with rational coefficients and a proof are in [Theorem 3.1 of the paper on rational distances and angles](https://arxiv.org/pdf/1008.3671#page=4). The argument above states exactly the input used here. It makes no claim of priority for that bound.

## From ratios to points on the two-dimensional torus

For a minimal five-term zero containing one, the order divides $30$. If the order is divisible by five then the grouped coefficients for the fifth roots have one term each. The rational relation forces all five coefficients equal over the complementary cyclotomic field. The term at one forces the entire set to be the fifth roots. If the order divides six, collect signed multiplicities on the axes $1,\omega,\omega^2$ with $\omega^3=1$ primitive. Minimality excludes opposite terms. The three signed multiplicities must coincide, so the weight is a multiple of three, impossible here.

Otherwise a cancelling pair leaves a triple. The three equal-length vectors in the triple form an equilateral triangle by squaring the norm of the sum of any two. Cancellation between different conjugate pairs would also cancel the opposite two, leaving the constant one. Pairing one with a minus one leaves phases of real part $1/2$ in the other conjugate pair. Cancellation inside one conjugate pair gives $\pm i$ and leaves the two nonreal cube roots. Thus signed permutations of $(1,2)/5,(1,3)/6,(3,4)/12$ give respectively $8,4,8$ points. These are counts of ordered torus points. A primitive circle is injective by Bezout, but need not meet all of them. The primitive slope and degree test is given below.

### Primitive restriction.

For $0<a<b$ with $\gcd(a,b)=1$, set $F(X)=X^b(1+X^a+X^{-a}+X^b+X^{-b})$. If all its roots have modulus one they are roots of unity. Indeed, the monic polynomials whose roots are the $j$th powers of the roots of $F$ have integer coefficients by symmetry, bounded in terms of the degree. Their union of root sets is finite, so each root has two equal positive powers. This proves the needed form of Kronecker's theorem.

The map $t\mapsto(at,bt)$ preserves order by Bezout's identity. Any root has order $5,6$ or $12$ and is simple. For order five the derivative cannot vanish because the sole rational relation on the five fifth roots is a multiple of their sum, whereas the differentiated coefficients are $0,\pm a,\pm b$. For order six one sine in the derivative vanishes and the other does not. For order twelve the two absolute sines are $1,\sqrt3/2$ and their ratio is irrational. Hence $2b\le4+2+4=10$. The factor $\Phi_5$ is required since $F(1)=5$ and $\Phi_6(1)=\Phi_{12}(1)=1$. Thus $b=5$ is impossible, as the residue of $b$ would repeat zero modulo five. For $b=2$ or $3$, distinctness of $0,\pm a,\pm b$ modulo five forces $a=1$. For $b=4$ it leaves $a=2$ or $3$, and coprimality excludes $2$. Direct multiplication now gives

$$
 F_{1,2}=\Phi_5,\qquad F_{1,3}=\Phi_5\Phi_6,\qquad F_{3,4}=\Phi_5\Phi_{12}.
$$

These masks are a local polynomial classification. The five-hole subset-sum classification is treated separately by Johnson. The short-relation argument is included so the reader can check the order bound without the full text of the historical source.

[Manuscript](proof.md) / [References](references.md)

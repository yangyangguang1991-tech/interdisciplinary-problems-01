# Seven-term candidate polynomials

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-046](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-046)

Exactly nine primitive symmetric seven-term masks have every root on the unit circle. Of these, seven occur as centered sets of missing residues of distinct subset sums modulo $2^n+7$ for every sufficiently large $n$.

## The order constraint in a minimal relation

Let $\sum_{i=1}^k c_i u_i=0$ with nonzero rational $c_i$ and roots of unity $u_i$. Suppose no nonempty proper selection of the labeled terms has zero sum. The order of each ratio $u_i/u_j$ divides the product of the distinct primes at most $k$.

Divide by $u_1$. Let $m$ be the least common multiple of the orders of all resulting roots. Their ratios have order dividing $m$, so it suffices to bound $m$. If $m=1$ there is nothing to show. For a prime $p$ dividing $m$, choose a primitive $m$th root $\xi$ and write $K=\mathbb Q(\xi^p)$.

If $p^2$ divides $m$, then $[\mathbb Q(\xi):K]=\varphi(m)/\varphi(m/p)=p$. Group the terms $c_i\xi^{e_i}$ by the residue of $e_i$ modulo $p$. This writes the sum as $\sum_{j=0}^{p-1} b_j\xi^j$ with $b_j\in K$. The first $p$ powers are linearly independent, hence every group vanishes. Minimality forces exactly one nonempty group. It contains the normalized first term, so that group has index zero. But then every term has order dividing $m/p$, a contradiction.

Thus $p$ divides $m$ exactly once. Express each root as a product of a power of a primitive $p$th root $\omega$ and an $(m/p)$th root, using coprimality. We have $K(\omega)=\mathbb Q(\xi)$ and the extension has degree $p-1$. The polynomial $1+X+\cdots+X^{p-1}$ annihilates $\omega$ and is monic of precisely that degree. Grouping again, any polynomial of degree at most $p-1$ obtained from the relation is a scalar multiple of this polynomial over $K$. The scalar cannot vanish, for otherwise minimality would again leave just the zero residue class. Consequently each of the $p$ groups contains a labeled term. Hence $p\le k$. Taking all prime divisors proves the assertion.

With at most seven labeled terms the common order bound is $2\cdot3\cdot5\cdot7=210$. When the full relation is reducible, take any nonempty vanishing subset of least cardinality, remove it and repeat. The bound then holds within each resulting block. Relative phases of different blocks do not follow from this argument. This is why a global bound on all ratios would need another step.

The order bound is due to [H. B. Mann](https://doi.org/10.1112/S0025579300005210). A precise statement with rational coefficients and a proof are in [Theorem 3.1 of the paper on rational distances and angles](https://arxiv.org/pdf/1008.3671#page=4). The argument above states exactly the input used here. It makes no claim of priority for that bound.

## Passing to the seven-term mask

Split the seven labelled occurrences into minimal zero sums by removing one minimal block at a time. Every block has at most seven terms, so every ratio within it has order dividing $2\cdot3\cdot5\cdot7=210$. Add the conjugate of each block edge and take connected components of the resulting undirected graph. The exponent bound propagates along paths by multiplication. If a component is fixed by conjugation, each root in it has its conjugate in the same component. Their ratio is its square. Thus in fixed components the order divides $420$. A nonfixed component requires a separate case, since there is no path to its conjugate. This distinction is necessary when passing from a bound on ratios to an absolute order bound.

## Nine primitive masks and seven realizable configurations

Let $0<a<b<c$ be integers with $\gcd(a,b,c)=1$ and put

$$
 F_{a,b,c}(X)=X^c\left(1+\sum_{s\in\{a,b,c\}}(X^s+X^{-s})\right).
$$

Exactly nine triples give polynomials with all roots on the unit circle. In the table the middle column lists the indices of the cyclotomic factors, each taken once. The last column gives a perturbation of the highest binary weights realizing the centered holes modulo $N=2^n+7$ for all large $n$, up to multiplication by a unit. A dash denotes impossibility for all sufficiently large $n$.

$$
\begin{array}{c|l|c}
(a,b,c)&\text{Factors}&\text{Perturbation}\\ \hline
(1,2,3)&7&()\\
(1,2,4)&6,7&(2)\\
(1,3,5)&7,10&(1)\\
(1,4,5)&7,12&(2,2)\\
(2,3,6)&6,7,12&(1,2)\\
(4,5,6)&7,18&-\\
(4,5,8)&6,7,20&(1,1)\\
(3,8,9)&7,12,24&(1,1,2)\\
(6,9,10)&6,7,12,30&-
\end{array}
$$

This statement classifies the primitive masks under the stated unit-circle hypothesis. The seven constructions are due to Cambie, Gao, Kim and Liu, Proposition A.1. Johnson treats the eventual shift-seven classification. We do not infer from the finite polynomial test alone that every discrete hole set must lift to such a mask.

### Rational zeros.

Write $e(t)=\exp(2\pi i t)$. Consider

$$
        1+\sum_{i=1}^3(e(x_i)+e(-x_i))=0,\qquad x_i\in\mathbb Q/\mathbb Z.
$$

Split the seven labeled terms into minimal vanishing subsums. In each block every ratio has order dividing $210$. To recall Mann's order argument, divide by one term and take $m$ least so that the resulting terms are $m$th roots. If a prime square $\ell^2$ divides $m$, the cyclotomic extension from order $m/\ell$ to $m$ has degree $\ell$. Grouping the exponents modulo $\ell$ then gives separately vanishing groups. Minimality forces a single group, necessarily containing $1$, contrary to the minimal $m$. For squarefree $m$ group by powers of a primitive $\ell$th root for each $\ell\mid m$. Over the cyclotomic field of order $m/\ell$ the only coefficient relation is equality of all $\ell$ coefficients by the degree $\ell-1$. No group can be empty by the same minimality argument. Thus $\ell\le7$.

Join all pairs in each block and add their conjugate edges. Ratios within a connected component still have order dividing $210$. If each component is invariant under conjugation then the square of each term is such a ratio, so all orders divide $420$. Otherwise two components exchanged by conjugation have at least two terms each, and the component of the central $1$ is fixed, of odd size at least three. Equality is forced. The two pairs are opposite and the remaining triangle consists of $1$ and the two nontrivial cube roots. This gives precisely the following possible exceptional lines, which indeed vanish,

$$
 x_i=\pm1/3,\qquad x_j\pm x_k=1/2\pmod 1.
$$


For the order-$420$ grid, folding signs and sorting gives indices $0\le i\le j\le k\le210$. Reduce $X^i+X^{-i}$ modulo $\Phi_{420}$ using exponents modulo $420$, and likewise for $j,k$. For each pair $i,j$ look up the negative of one plus the first two vectors among the third vectors, requiring $k\ge j$. The vectors are distinct since the corresponding cosines are strictly decreasing on the half-circle. Delete the lines and divide each remaining triple and its denominator by their common divisor. The exact results are

$$
\begin{array}{c|c|r}
m&(mx_1,mx_2,mx_3)&\det G\\ \hline
7&(1,2,3)&36\\
10&(1,3,5)&14\\
12&(2,3,6)&20\\
20&(4,5,8)&56\\
30&(1,11,12)&57\\
30&(6,7,13)&91
\end{array}
$$

Here $G$ is the Gram matrix of the nonzero coefficient vectors of $X^v-X^{-v}$ modulo $\Phi_m$ for the three displayed numerators $v$, with the ordinary dot product in the power basis. The nonzero determinants exclude a zero directional derivative along any positive integer triple. To reproduce the reductions, obtain $\Phi_m$ by dividing $X^m-1$ by the factors for proper divisors, compute successive powers by multiplying by $X$ and subtracting the leading multiple of $\Phi_m$, and form the Gram determinants by the permutation formula. The program `masks.py` includes every step.

### No multiple roots.

On the line with slopes $s_i,s_j,s_k$ in the three respective positions put $w=|s_j\pm s_k|$ with the sign in the line equation. A zero derivative forces

$$
 s_i\sqrt3/2=w|\sin(2\pi x_j)|.
$$

A rational multiple of $\sqrt3/2$ has rational square. Thus $2\cos(4\pi x_j)$ would be a rational algebraic integer of absolute value at most two. Of the nonzero sine magnitudes $1/2,1/\sqrt2,\sqrt3/2,1$, only $\sqrt3/2$ has the required rational ratio. Then $s_i=w$, which cannot send one parameter to both $\pm1/3$ and $1/2$. Thus all torsion roots are simple.

A monic integer polynomial all of whose roots have modulus one has only torsion roots. The polynomials formed by taking the same positive power of every root have bounded integer coefficients by symmetry. Their combined root set is finite, so two powers of each root coincide. Primitivity of the slopes makes the order of the image triple equal to that of the parameter by Bezout's identity. The isolated rows therefore account for at most

$$
 \varphi(7)+\varphi(10)+\varphi(12)+\varphi(20)+\varphi(30)=30
$$

parameters, counting the order $30$ only once.

### A bound before enumeration.

For a line put $e=s_i$, $d=\gcd(e,w)$. The two congruences $e t=\pm1/3$ and $w t=1/2$ on the circle require $(w/d)(\pm1/3)=(e/d)/2$ modulo one. This holds precisely when $2\mid e/d$ and $3\mid w/d$. Conversely if $r(e/d)+s(w/d)=1$, the parameter given by $dt=r(\pm1/3)+s/2$ solves both congruences. Each sign gives $d$ choices. For each even $e$ write $d_+,d_-$ for the two values from the other slopes, replacing an incompatible value by zero. If both are positive, their greatest common divisor divides $2$ by primitivity and their least common multiple divides $e$. Hence $d_+d_-\le2e$. Each is at most $e/2$ and any smaller one is at most $e/4$ since the quotient must be even. Set $T_e=e/2$ if equality with $e/2$ occurs, and $T_e=e/4$ otherwise. Expanding $(T_e-d_+)(T_e-d_-)\ge0$ yields

$$
                    d_++d_-\le T_e+2e/T_e\le T_e+8 .
$$

At most two slopes are even. If only one is even, or one of two is at most $2c/3$, their $T_e$ sum is at most $5c/6$. If both $e_1,e_2$ exceed $2c/3$, write $o$ for the odd slope. For $d=e_1/2$ the compatible quotient $|e_2\pm o|/(e_1/2)$ must be a positive odd multiple of three less than six, hence three. A difference has magnitude below $c$, so $e_2+o=3e_1/2$. Attainment of both halves would also give $e_1+o=3e_2/2$, impossible. Here the sum is at most $3c/4$. In every case

$$
                 2c\le30+2(5c/6+16),\qquad c\le186.
$$


### Exact finite sieve.

A cyclotomic product with value seven at $1$ must contain $\Phi_{7^r}$ for some $r\ge1$. Indeed evaluating $(X^m-1)/(X-1)$ at $1$ and inducting on $m>1$ gives $\Phi_m(1)=p$ at a prime power $p^r$ and $1$ otherwise. Group the seven monomials at a primitive $7^r$th root by their exponent modulo $7^{r-1}$. Its field has degree $7^{r-1}$ over the seventh cyclotomic field. Each group vanishes, so each nonempty group has at least seven terms by the sole rational relation on seventh roots. All exponents lie in one class, which contains zero. Primitivity excludes $r>1$. Thus the seven exponents must be distinct modulo seven.

There are $1055240$ increasing triples in range, $882025$ primitive, and $126399$ left by the residue test. Every possible factor $\Phi_m$ has degree at most $372$, so $379$ cannot divide $m$ since $\varphi(379)=378$ and $379$ is prime. Raising roots to power $379$ permutes each primitive set. Thus $F(X)$ divides $F(X^{379})$ and in particular $F(2)$ divides $F(2^{379})$. For each surviving triple compute

$$
  J=\{0,c-b,c-a,c,c+a,c+b,2c\},\qquad
  \sum_{j\in J}2^{379j}\pmod{\sum_{j\in J}2^j}.
$$

Exactly the nine rows give zero. To verify sufficiency divide each polynomial successively by the displayed monic factors over the integers. Every remainder vanishes and the last quotient is one. No assertion about a converse to the modular test is needed.

### Two obstructions to reconstruction.

Suppose the subset sums of $n$ weights $A$ are distinct modulo $N$ and their holes are a translate of $\{0,\pm a,\pm b,\pm c\}$ after unit scaling. Absorb the unit in $A$. Set $B=\{2^i:0\le i<n\}$, and $V_s=1+X^s$. At any nontrivial $N$th root $z$, the subset-sum polynomial of $B$ equals

$$
 (1-z^{2^n})/(1-z)=-z^{-7}\Phi_7(z).
$$

The corresponding polynomial of $A$ is minus a monomial times $F(z)$ by summing over the missing residues. If $F/\Phi_7=\prod_{e\in E}V_e/\prod_{d\in D}V_d$ with equal list lengths, cross multiplication gives equal transforms for $A\sqcup D$ and a translation of the subset sums of $B\sqcup E$. The translation is fixed by the center of the holes. At $1$ the sizes agree. Fourier inversion now gives equality of multisets of sums up to translation.

By Glaudo and Kravitz, Definition 1.4 and Theorem 1.5, on the odd cyclic group the difference of the weight multiplicities summed at $x,-x$ is constant on each folded doubling orbit. For any original weight $u$, the occupied points in each coset of the subgroup generated by $u$ occur in pairs, by toggling $u$. Each coset has odd size and misses at least one residue, so $\gcd(u,N)\le7$. The auxiliary weights are fixed integers and the binary weights are units. Thus every order $m$ in the support is at least a fixed positive multiple of $N$. For any fixed $C$, an orbit length $\ell\le n+C$ would give $m\mid2^\ell\pm1$, hence $\ell=n+O(1)$. Using $m\mid2^n+7$ gives $m\mid 7\pm2^{n-\ell}$ when $\ell\le n$, or $m\mid 7\cdot2^{\ell-n}\pm1$ otherwise. Each is a nonzero bounded integer, impossible for large $n$. A nonzero constant multiplicity difference would exhaust more than $n+|D|$ terms on one side. Folded multiplicities therefore coincide.

Direct factorization gives

$$
 F_{4,5,6}/\Phi_7=V_9/V_3,\qquad
 F_{6,9,10}/\Phi_7=V_6V_{15}/(V_2V_5).
$$

The first would require class $[3]$ in $B\sqcup\{9\}$, the second class $[5]$ in $B\sqcup\{6,15\}$. For large $n$ all displayed representatives lie below $N/2$, and neither class occurs.

### Seven witnesses.

For a perturbation word $(p_0,\ldots,p_{k-1})$ in the table put $L=2^{n-k}$ and replace the top $k$ binary weights by $2^i L+p_i$ for $0\le i<k$. Let $D=\sum_i p_i$ and let $q_j$ be the sum of the $p_i$ on the set bits of $j$, with $q_{2^k}=7$. Each word gives a nondecreasing list, checked by the program. The lower weights fill $[0,L-1]$, so the disjoint intervals start at $jL+q_j$. Their gaps are $(j+1)L+r$ for $q_j\le r<q_{j+1}$. Their center is half the total weight, namely $(D-8)/2$ in the odd group. Subtract this center and multiply by $2^k$. The gaps become

$$
             -7(j+1)+2^k r-2^k(D-8)/2 .
$$

Substitution gives zero and the signed triples in the seven indicated rows. For two fixed triples, unit equivalence along infinitely many moduli would fix a signed permutation on a subsequence. Cross multiplication then gives bounded integer differences divisible by arbitrarily large moduli, so the triples are proportional. Primitivity and ordering make them identical. This proves eventual distinctness of the seven witnesses.

[Manuscript](proof.md) / [References](references.md)

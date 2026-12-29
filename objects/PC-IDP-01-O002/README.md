# Subset-sum multiplicities on a cycle

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-O002 · First edition · v1.0.0

**Subject** · Additive number theory

How many subsets can a list of residues distinguish and how large must its largest representative be? The character argument and the inverse counting problem require different hypotheses.

## Definition and normalization

## Discrepancy and a sampled product

Count subsets of the indexed positive integers $a_i$, including the empty set. Write $m(x)$ for the number summing to $x$ modulo $N$, $\Delta=\sum_x\lvert m(x)-1\rvert$, and $S=\sum_i a_i$. Fix $H,C\ge0$. We prove that $\Delta\le H$ eventually implies $\max a_i>N/3+CN/n$, uniformly in $N$. This addresses the largest-weight question of Cambie, Gao, Kim and Liu. It does not classify all sets.

Suppose a sequence with $n\to\infty$ violates the assertion. Then $\lvert N-2^n\rvert\le H$. Put $b_i=1-3a_i/N$ and $g(w)=\cos w+\sqrt3\sin w$. For fixed nonzero integer $r$ and sufficiently large $n$,

$$
\prod_i 2\cos(\pi r a_i/N)=\sum_x(m(x)-1)e^{2\pi i r(x-S/2)/N}.
$$

For $r=1$ the factors are $g(\pi b_i/3)>0$. The logarithm is concave and at least $b_i\log 2$ on $[0,1]$. On $[-3C/n,0]$ it is at least $3b_i$ for large $n$ by the derivative at zero. Thus the product is at least $e^{-9C}$ and $\sum\lvert b_i\rvert\le D$ for a fixed $D$. After sorting by decreasing modulus and extracting subsequences, $b_j\to\beta_j\ge0$ and $\sum b_i\to s$. The sum of the $\beta_j$ is bounded by $D$.

For each $q=2^{l-1}$ the character $3q$ gives $\prod\lvert\cos(\pi qb_i)\rvert\le H2^{-n}$. Beyond $4qD$ the logarithm of each modulus is at least $-\pi q\lvert b_i\rvert$. Hence some $q\beta_j$ is half integral with odd numerator over two. This forces infinitely many positive parameters. The estimate $\sum_{i>j}b_i^2\le D^2/(j+1)$ and the Taylor expansion of $\log g$ give the locally uniform limit

$$
F(z)=\exp\bigl(\pi(s-\textstyle\sum_j\beta_j)z/\sqrt3\bigr)
             \prod_jg(\pi\beta_j z/3).
$$

At $z=1+6m$ its values are a finite sum of unit phases to the power $m$ with complex coefficients. Indeed the right side of the character identity has at most $\lfloor H\rfloor$ signed terms after splitting multiplicities, and we may extract a convergent subsequence of their phases. The product alone grows subexponentially on the real axis by bounding a fixed head by a constant and the tail using $\lvert g(w)\rvert\le e^{\sqrt3\lvert w\rvert}$. A nonzero real exponential prefactor would force decay on one half of the progression. The mean squared modulus of a finite sum of distinct unit phases tends to the sum of the squared coefficient moduli there. Since $F(1)>0$ this is impossible.

Restrict $m$ to multiples of the least common multiple of the orders of all root-of-unity ratios of the bases. We have $F(1+Lk)=A(k)$ with no such ratios among distinct remaining bases. By Vandermonde inversion this sequence vanishes on no full subprogression. Thus no factor vanishes at an integer sample, as a zero requires a rational parameter and then repeats periodically. Split $F(1+Lz)=B(z)T(z)$ after $K$ factors so that $T$ has exponential type $\tau\le \pi L\sum_{j>K}\beta_j/\sqrt3<1/4$.

For a rational head parameter the sampled moduli have positive minimum. For an irrational parameter the $4K$ consecutive phases $e^{2\pi i\beta_j(1+Lk)/3}$ are rotations of a fixed set of distinct points. At most one approaches the specified zero closer than one third their minimum separation. Thus at least $3K$ integers in each block have all head factors bounded below uniformly. Select $2K$ per block of $4K$ and divide the chosen integers by two. These form a separated sequence within bounded distance of the integers under increasing enumeration. Apply the Duffin--Schaeffer sampling theorem in Schaeffer, Theorem 3, to $T(2z)$ of type below $\pi$. It is bounded on the chosen samples by the quotient and hence on the real axis. In particular $\lvert A(k)\rvert\le c\lvert B(k)\rvert$.

Take the finitely generated group of exponential bases of $A,B$ and restrict to one residue class modulo its torsion order. The two sequences are Laurent polynomials on a torus of free generators. Every nonconstant character has vanishing average along this progression, so the bound holds on the entire torus by density. Up to a monomial and scalar, $B$ is a product of binomials $X^u-\zeta$ with $\lvert\zeta\rvert=1$, since $g$ has two exponential coefficients of equal modulus. Split nonprimitive directions. Change coordinates by an integral unimodular matrix sending one primitive direction to the first coordinate. If the numerator has smaller multiplicity at $X_1=\zeta$, choose remaining unit coordinates where its residual polynomial is nonzero and approach the root on the circle. This contradicts the bound. Unique factorization gives a Laurent polynomial quotient. Combining the residue classes by finite Fourier inversion gives $T(k)=\sum_j c_jw_j^k$ with distinct unit bases.

For the shift $E$ by one, $\prod_j(E-w_j)T$ has type below $1/4$ and all integers as zeros. If nonzero, Jensen's formula about a nonzero value gives a lower bound $(R-O(1))\log 2$ from zeros within radius $R/2$, contradicting the type bound at radius $R$. Lagrange interpolation in $E$ splits $T$ into eigenfunctions of the shift. Each becomes periodic after removal of a real frequency. Shifting its Fourier integral vertically shows that finite exponential type leaves only finitely many frequencies. Thus on $z=(-1+iy)/L$ a single extreme frequency dominates as $y\to\infty$, so the continuous argument is eventually bounded. Yet the factors have arguments $\arctan(\sqrt3\tanh(\pi\beta_jy/3))$. Their sum converges locally, increases and is unbounded since infinitely many terms tend to $\pi/3$. This contradiction proves the estimate.

## Counting and reconstruction

Write $C_t(n)$ for the number of unordered injective residue sets before signs or units are identified. At $t=2^sp$, $p$ odd, set $k=n-s$, $M=2^k+p$, $F_s=C_{2^sp}(k+s)$, $B_s=2^{k+s-1}$ and $U_s=2^{s-1}M$. Choosing a half-modulus weight gives $B_sF_{s-1}$ since all remaining residues lift freely in pairs. Choosing one odd weight gives $U_sF_{s-1}$. For $s\ge2$ the half-modulus is even, so the overlap is $U_sB_{s-1}F_{s-2}$. For $s=1$ the overlap is $F_0$. The residual consists precisely of sets in neither class. Its polynomial description requires additional structure.

For prime shift $p$ put $h\le1+\lceil\log_2 p^2\rceil$, $m=2^h$ and use weights $2^i d_i$ for $0\le i<h$ followed by ordinary powers to $2^{n-1}$, with odd $1\le d_i\le p$. Let $b_r$ be the unique low sum in class $r\bmod m$ by the least differing bit. A sufficient test is $b_{r+p}\le b_r+p$ with indices reduced modulo $m$. Indeed any collision of full sums has positive difference $j(2^n+p)$ for some $j\ge1$ or zero difference. In the positive case the low difference is at most $jp$ by iteration and the high difference is at most $2^n-m$. Zero difference forces equal low and high choices. Drop trailing unit digits and exclude leading $p$ in nonempty normal forms. The test proves sufficiency. Exhaustion and uniqueness modulo units require the external reconstruction results.

For the two-box identity take $B_j=2^{k_j}$, $q_j$ odd positive, $D=\prod B_j$, $Q=\prod q_j$, $M=D+Q$ and $b_j=\prod_{i<j}B_i\prod_{i>j}q_i$. Let $U_a(X)=1+\cdots+X^{a-1}$. Modulo $X^M-1$,

$$
\prod_j U_{B_j}(X^{b_j})+X^{-q_1b_1}\prod_j U_{q_j}(X^{b_j})=U_M(X).
$$

At a nontrivial root the denominators are nonzero, $B_jb_j=q_{j+1}b_{j+1}$ and $B_rb_r\equiv-q_1b_1$. At one both sides equal $M$. Nonnegative coefficients give unique coverage. This proves the construction on its own modulus. Passing to another modulus or counting inequivalent images is an additional problem.

**The conditional asymptotic.** 
Write $E_s$ for the residual count in neither class. For fixed odd $p$ and fixed $s$, assume $E_j=o(M^jF_0)$ as $k$ tends to infinity for every $1\le j\le s$. The two overlap counts above give

$$
F_1=(2^k+M-1)F_0+E_1,\qquad
 F_j=(B_j+U_j)F_{j-1}-U_j B_{j-1}F_{j-2}+E_j\quad(j\ge2).
$$

Divide by $2^{\binom j2}M^jF_0$. The coefficient of the preceding normalized count is $1+2^k/M$ and that of the term two steps back is $-2^k/M$. The limiting values therefore exist by induction, start at $1,2$, and satisfy $L_j=2L_{j-1}-L_{j-2}$, giving $L_j=j+1$. The residual hypothesis does not follow from this calculation.

**A second implementation of the finite search.** 
If $S$ is the current set of subset sums, a new summand $x$ is admissible precisely when $x\notin D=S-S$, since the new half is $S+x$. The new forbidden set is $D\cup(D+x)\cup(D-x)$ modulo $N$. This permits two cyclic shifts of a bit mask at each extension. The excess budget is tested by the integer bit length of $t^N$. For the bound $x\le c=\lfloor(N-1)/3\rfloor$, any $r$ distinct remaining choices cost at least $r(N-3c)+3r(r-1)/2$ in the sum of $N-3x$. This explains the lower cutoff on the next choice. In projection mode there is no budget pruning. The complement of the final sum mask is projected by parity in each residue class modulo $N/8$. These checks concern just the listed moduli.

[Research article](../../articles/PC-IDP-01-A002/README.md) · [Problem family](../../families/PC-IDP-01-F002/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-024](../../entries/PC-IDP-01-024/README.md) | Four omitted residues and the largest weight | Partially Resolved |
| [PC-IDP-01-025](../../entries/PC-IDP-01-025/README.md) | Folding onto an odd quotient | Partially Resolved |
| [PC-IDP-01-026](../../entries/PC-IDP-01-026/README.md) | Inverse classification with four holes | Partially Resolved |
| [PC-IDP-01-027](../../entries/PC-IDP-01-027/README.md) | Counting solutions at shift four | Partially Resolved |
| [PC-IDP-01-028](../../entries/PC-IDP-01-028/README.md) | A lower bound from free lifts | Partially Resolved |
| [PC-IDP-01-029](../../entries/PC-IDP-01-029/README.md) | Eight holes with prescribed parity | Partially Resolved |
| [PC-IDP-01-030](../../entries/PC-IDP-01-030/README.md) | Necessary Fourier conditions for a small maximum | Partially Resolved |
| [PC-IDP-01-031](../../entries/PC-IDP-01-031/README.md) | Five to seven omitted classes | Partially Resolved |
| [PC-IDP-01-032](../../entries/PC-IDP-01-032/README.md) | Eight omitted classes | Partially Resolved |
| [PC-IDP-01-033](../../entries/PC-IDP-01-033/README.md) | An explicit dimension for four shifts | Partially Resolved |
| [PC-IDP-01-034](../../entries/PC-IDP-01-034/README.md) | Odd counts and a reduction at shift eight | Partially Resolved |
| [PC-IDP-01-035](../../entries/PC-IDP-01-035/README.md) | A largest-weight bound for fixed shift | Partially Resolved |
| [PC-IDP-01-036](../../entries/PC-IDP-01-036/README.md) | A uniform discrepancy estimate | Partially Resolved |
| [PC-IDP-01-037](../../entries/PC-IDP-01-037/README.md) | The role of signs in a product argument | Partially Resolved |
| [PC-IDP-01-038](../../entries/PC-IDP-01-038/README.md) | Near injectivity at one quarter | Partially Resolved |
| [PC-IDP-01-039](../../entries/PC-IDP-01-039/README.md) | A composite odd factor defeats a counting bound | Partially Resolved |
| [PC-IDP-01-040](../../entries/PC-IDP-01-040/README.md) | Order of growth at shift five | Partially Resolved |
| [PC-IDP-01-041](../../entries/PC-IDP-01-041/README.md) | Loss versus the maximum | Partially Resolved |
| [PC-IDP-01-042](../../entries/PC-IDP-01-042/README.md) | Three classes at shift five | Partially Resolved |
| [PC-IDP-01-043](../../entries/PC-IDP-01-043/README.md) | Cyclotomic tests for five terms | Partially Resolved |
| [PC-IDP-01-044](../../entries/PC-IDP-01-044/README.md) | A limitation of two boxes | Partially Resolved |
| [PC-IDP-01-045](../../entries/PC-IDP-01-045/README.md) | Seven classes at shift seven | Partially Resolved |
| [PC-IDP-01-046](../../entries/PC-IDP-01-046/README.md) | Seven-term candidate polynomials | Partially Resolved |
| [PC-IDP-01-047](../../entries/PC-IDP-01-047/README.md) | An exception modulo 39 | Partially Resolved |
| [PC-IDP-01-048](../../entries/PC-IDP-01-048/README.md) | Normal forms at prime shift | Partially Resolved |
| [PC-IDP-01-049](../../entries/PC-IDP-01-049/README.md) | A recurrence for prime templates | Partially Resolved |
| [PC-IDP-01-050](../../entries/PC-IDP-01-050/README.md) | The quadratic criterion for odd shifts | Partially Resolved |
| [PC-IDP-01-051](../../entries/PC-IDP-01-051/README.md) | Three odd weights at even shift | Partially Resolved |
| [PC-IDP-01-052](../../entries/PC-IDP-01-052/README.md) | Two odd weights above a prime shift | Partially Resolved |
| [PC-IDP-01-053](../../entries/PC-IDP-01-053/README.md) | Effectivity of the prime threshold | Partially Resolved |
| [PC-IDP-01-054](../../entries/PC-IDP-01-054/README.md) | A counting criterion for all positive shifts | Partially Resolved |
| [PC-IDP-01-055](../../entries/PC-IDP-01-055/README.md) | The leading count at twice a prime | Partially Resolved |
| [PC-IDP-01-056](../../entries/PC-IDP-01-056/README.md) | The extra term at shift six | Partially Resolved |
| [PC-IDP-01-057](../../entries/PC-IDP-01-057/README.md) | Typical structure for even shifts | Partially Resolved |
| [PC-IDP-01-058](../../entries/PC-IDP-01-058/README.md) | From odd counts to a leading coefficient | Partially Resolved |
| [PC-IDP-01-059](../../entries/PC-IDP-01-059/README.md) | Priority in modular subset sums | Literature review |
| [PC-IDP-01-060](../../entries/PC-IDP-01-060/README.md) | Two layers at twice an odd shift | Partially Resolved |
| [PC-IDP-01-061](../../entries/PC-IDP-01-061/README.md) | Degree of the two-layer correction | Partially Resolved |
| [PC-IDP-01-062](../../entries/PC-IDP-01-062/README.md) | A labeling reduction at shift eight | Partially Resolved |
| [PC-IDP-01-063](../../entries/PC-IDP-01-063/README.md) | Finite tables at power-of-two shifts | Partially Resolved |
| [PC-IDP-01-064](../../entries/PC-IDP-01-064/README.md) | Nine exceptional orbits at shift eight | Partially Resolved |
| [PC-IDP-01-065](../../entries/PC-IDP-01-065/README.md) | Small dimensions at shift eight | Partially Resolved |
| [PC-IDP-01-066](../../entries/PC-IDP-01-066/README.md) | Polynomial corrections for higher lifts | Partially Resolved |
| [PC-IDP-01-067](../../entries/PC-IDP-01-067/README.md) | Degree and leading term for higher lifts | Partially Resolved |
| [PC-IDP-01-068](../../entries/PC-IDP-01-068/README.md) | A lower bound at shift twelve | Partially Resolved |
| [PC-IDP-01-069](../../entries/PC-IDP-01-069/README.md) | A recurrence with marked translations | Partially Resolved |
| [PC-IDP-01-070](../../entries/PC-IDP-01-070/README.md) | Unit stabilizers after folding | Partially Resolved |
| [PC-IDP-01-071](../../entries/PC-IDP-01-071/README.md) | The shift-twelve formula | Partially Resolved |

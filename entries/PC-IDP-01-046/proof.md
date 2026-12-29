# Seven-term candidate polynomials

Exactly nine primitive symmetric seven-term masks have every root on the unit circle. Of these, seven occur as centered sets of missing residues of distinct subset sums modulo $2^n+7$ for every sufficiently large $n$.

The isolated torsion points and the rational lines give a degree bound of 372. Exact division identifies the nine masks. Reconstruction excludes $(4,5,6)$ and $(6,9,10)$, and binary perturbations realize the other seven.

## Setting

How many subsets can a list of residues distinguish and how large must its largest representative be? The character argument and the inverse counting problem require different hypotheses.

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

## Exact propagation of the missing counts

Fix $s$ and odd $p$ as in the recurrence and put $\rho=2^k/M$, $G_j=\sum_{i=0}^j\rho^i$, $G_{-1}=0$. Normalize the counts by

$$
 D_j=\frac{F_j}{2^{\binom j2}M^j F_0},\qquad
 e_j=\frac{E_j}{2^{\binom j2}M^j F_0}.
$$

The base count is positive since the binary powers are admissible. The preceding argument gives the exact formula

$$
 D_s=G_s-M^{-1}G_{s-1}+\sum_{j=1}^s G_{s-j}e_j .
$$

Indeed $D_1-D_0=\rho-1/M+e_1$ and each later first difference equals $\rho$ times its predecessor plus $e_j$. Summing the geometric series proves the formula, including the overlap correction at the first step. Since $1\le G_{s-j}\le s$ for $1\le j\le s$,

$$
 \sum_{j=1}^s e_j\le D_s-G_s+M^{-1}G_{s-1}
       \le s\sum_{j=1}^s e_j .
$$

In particular $D_s\to s+1$ is equivalent to simultaneous negligibility of every normalized residual up to $s$. The residuals cannot cancel. The same two-sided estimate transfers arbitrary quantitative bounds on their sum to the error about the elementary contribution.

#### Consequences of published and deposited counts.

The following applications use the ordinary unordered counts in the cited sources before taking any quotient by sign changes or unit dilations. We give the substitutions explicitly to separate the dependence on earlier classifications from the recurrence.

For $p=1$, the shift-one and shift-two classifications of Cambie, Gao, Kim and Liu give $F_0=2^{k-1}\varphi(M)/k$ and $E_1=0$ in the stable range. Indeed the signed binary list has a cyclic stabilizer of order $k$ in the units modulo signs. A stabilizer must take the class of one into that list, and all $k$ possibilities work since $2^k=-1$ modulo $M$. Restoring the signs gives the stated count. For $k\ge4$, the shift-four formula of Johnson (Zenodo 24756450, Theorem 1) reads

$$
 F_2=(6\cdot 2^{2k}+2\cdot2^k)F_0+2^{k+2}\varphi(M).
$$

Putting $F_1=2^{k+1}F_0$ into the two-branch recurrence gives exactly the first summand, hence $e_2=4k/M^2$. The extra rank-five orbit in that source is outside this range.

For $p=3$ put $s=1$. The shift-three count is $F_0=2^{k-1}\varphi(M)$ for sufficiently large $k$. Johnson's shift-six theorem (Zenodo 24756183, Theorem 1) gives $F_1=2^k M\varphi(M)$ for $k+1\ge7$. Subtracting $(2^k+M-1)F_0$ gives $E_1=4F_0$ and $D_1=2$ where both counts apply. For $p=5$, Johnson's shift-five and shift-ten papers (Zenodo 24753738 and 25127093) give $F_0=3\cdot2^{k-1}\varphi(M)$ and $F_1=3\cdot2^k(M+1)\varphi(M)$ for sufficiently large $k$. Thus $E_1=8F_0$ and $D_1=2+2/M$. These cases settle the residual premise in those ranges using the cited inputs. The general even-shift estimate is still needed.

The odd-shift classification, polynomial count and effective run bounds are addressed separately by Johnson in Zenodo 24755355, 24755584 and 24757927. The even-shift doubling result in Zenodo 24760785 starts with a signed run of a specified length. In particular it cannot on its own be used to deduce that all remaining shift-eight systems have such a run. The construction in Zenodo 24755784 also precludes assuming that just two perturbation models cover all even shifts from twelve onwards.

## Counting simultaneous lifts by integer matrices

#### An exact residual formula.

Let $s\ge1$, $k\ge1$, $p$ be positive and odd, $L=2^s$, $M=2^k+p$, $N=LM$ and $n=k+s$. The following finite expression counts the exceptional term $E_s$ directly, including all interactions between the fibers. It uses ordinary unordered sets of residues with distinct subset sums. No orbit quotient by units or signs is taken.

Run through nondecreasing lists $b=(b_1,\dots,b_n)$ in $\{0,\ldots,M-1\}$. Write $m_x$ for their multiplicities. For each residue $z$ let $f_z$ count subsets having sum $z$ modulo $M$. If any $f_z>L$ the list contributes zero. Otherwise $\sum_z(L-f_z)=Lp$. Form a finite list $D$ of all nonzero vectors $d\in\{-1,0,1\}^n$ satisfying $d\cdot b=0$ modulo $M$, keeping only vectors whose first nonzero entry is positive. Let $Z_0=\{i:b_i=0\}$.

For a subset $O$ of the indices write $o_i=\mathbf1_{\{i\in O\}}$. Given $J\subseteq D$ and $H\subseteq Z_0$, form the integer matrix $A$ with rows the vectors of $J$ and the coordinate rows for $H$. The corresponding right side $c$ has zeros and then entries $L/2$. Put $T(J,H,O)$ equal to the number of solutions to

$$
                       2Ay=c-Ao\pmod L,\qquad y\in(\mathbb Z/(L/2))^n .
$$

Then the contribution of the list to $E_s$ is

$$
  \frac1{\prod_x m_x!}
  \sum_{\substack{O\subseteq\{1,\ldots,n\}\\ |O|\ne1}}
       \ \sum_{J\subseteq D,\ H\subseteq Z_0}(-1)^{|J|+|H|}T(J,H,O).
$$

Summing over the lists gives $E_s$. Each inner sum is a finite inclusion and exclusion, potentially very large.

Indeed a lift has one label $\ell_i=o_i+2y_i$ modulo $L$ for each position. It determines a unique residue by coprimality. Distinct subsets collide precisely if the difference of their two indicator vectors, after a possible sign change, belongs to $D$ and annihilates the labels. Conversely every vector of $D$ is a difference of disjoint subsets. The excluded half-modulus residue has projection zero and label $L/2$, since $M$ is odd. The forbidden label patterns for these events are exactly the equations introduced by $J,H$. The choice of $O$ excludes exactly the one-odd branch, including when $s=1$. A zero weight or two equal weights would give a collision, so each accepted unordered lift occurs with precisely $\prod_x m_x!$ labelings inside the fixed projection. This proves the formula, including repeated projections and overlaps of the two excluded branches.

#### Evaluating the summand.

An odd coordinate in $c-Ao$ gives zero. Otherwise divide by two and use modulus $l=L/2$. Take a Smith decomposition $UAV$ with nonzero diagonal $d_1,\ldots,d_a$ and let $w=U(c-Ao)/2$. Require $\gcd(d_i,l)\mid w_i$ on the nonzero rows and $l\mid w_i$ on all remaining rows. If either test fails return zero. Otherwise

$$
                    T=l^{n-a}\prod_{i=1}^a\gcd(d_i,l) .
$$

Unimodular transformations are invertible modulo $l$. Each nonzero diagonal equation has its indicated number of solutions, and every free variable contributes $l$. This includes modulus one and an empty matrix. For shift eight one takes $p=1$ and $L=8$, so the residual equations after fixing parity use modulus four. For shift twelve one takes $p=3$ and $L=4$, leaving only linear algebra modulo two. The expression does not by itself bound the number of surviving projection lists as $k$ grows.

#### Uniform dependence on the number of lifts.

The earlier exact identity for $D_s$ is algebraic and still applies if $s$ varies with $k$. The elementary estimate $1-\rho^i\le ip/M$ yields

$$
 0\le (s+1)-G_s+M^{-1}G_{s-1}
           \le \frac{ps(s+1)}{2M}+\frac{s}{M}.
$$

If $ps/M\to0$, then $G_{s-j}$ lies between $(s-j+1)(1-sp/M)$ and $s-j+1$. Hence in that regime

$$
 \frac{D_s}{s+1}\longrightarrow1
   \quad\Longleftrightarrow\quad
 \sum_{j=1}^s \frac{s-j+1}{s+1}\, e_j\longrightarrow0 .
$$

This follows by squeezing the nonnegative residual sum between the corresponding weighted sum and its multiple by $1-sp/M$. At every level the preceding matrix formula supplies that level's $E_j$ with $L=2^j$ and $n=k+j$. The criterion provides the precise weights a uniform counting estimate must control. It leaves the general negligibility assertion open.

[Sources and related work](references.md) / [Typeset source](article.tex)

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

## Application

For the two exclusions it suffices to compare the required folded classes $[3]$ and $[5]$ with the binary powers and the listed auxiliary weights. The seven other rows have explicit disjoint interval realizations. Thus exactly seven of the nine primitive masks in this test occur for every sufficiently large dimension.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Independent polynomial sieve

[Derivation](Independent.md) / [Program](masks.py) / [Expected output](masks.txt)

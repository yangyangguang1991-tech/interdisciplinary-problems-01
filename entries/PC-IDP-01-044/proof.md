# A limitation of two boxes

For cyclic modular two-box relations with $D>Q$, the maximum normalized distance $\alpha$ is strictly greater than $1/4$. For $m$ binary positions and $Q/D\le m^{-c_0}$ with fixed $c_0>0$, the excess is at least of order $(\log m)^2/m$.

Track the distance along each doubling block. A product deficit between consecutive wraps costs a minimum number of binary positions, even for unequal block lengths. This applies to the auxiliary boxes before rounding.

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

## Scope of the argument

Lengths tending to infinity at different rates must be permitted. A proof for a limiting ratio inside the open unit interval also needs the cases in which one block is negligible, including a bounded block.

## Almost full coverage at one quarter

For every fixed integer $t$ and all sufficiently large $n$, let $N=2^n+t$. There is a set of $n$ distinct positive integers below $N$ with

$$
 \frac{\max A}{N}\le\frac14+O\left(\frac{(\log n)^2}{n}\right),
 \qquad \#\{\text{subset sums modulo }N\}\ge 2^n(1-O(n^{-4})).
$$

This concerns the fraction of occupied residues. It does not give bounded absolute discrepancy. In particular the hypothesis on $\Delta$ in the sampled-product estimate is substantive.

### An auxiliary box.

Take $B=2^k\ge16$, $q=B-1$, $r\ge3$ odd, and put

$$
 D=B^r,\quad Q=(q-2)q^{r-1},\quad M=D+Q .
$$

Use $q_1=q-2$, $q_i=q$ for $2\le i\le r$, reading indices cyclically. Solve

$$
                B d_i+q_{i+1}d_{i+1}=M\qquad(1\le i\le r).
$$

The cyclic matrix has determinant $B^r+Q=M$ since only the diagonal and the full cycle contribute, the latter with positive sign. Cramer's rule gives integral $d_i$. Elimination, or substitution starting at the last row, gives

$$
         d_1=\sum_{j=0}^{r-1}(-q)^j B^{r-1-j}=\frac{B^r+q^r}{B+q}.
$$

It is odd, coprime to $q$ and coprime to $M$, since $M=(B+q)d_1-2q^{r-1}$. The $q_i$ and $B$ are units modulo $M$. Thus the $d_i$ are units too.

For clarity, the sums $\sum_i u_i d_i$, $0\le u_i<B$, give $D$ different residues modulo $M$. Negating alternate $d_i$ only translates the box, by reversing the corresponding digits. With $b_i=(-1)^{i-1}d_i$ we have $B b_i=q_{i+1}b_{i+1}$ modulo $M$ except for $B b_r=-q_1 b_1$. Write $U_a(X)=\sum_{j=0}^{a-1}X^j$. At a nonidentity $M$-th root $X$, the geometric series give

$$
 \prod_i U_B(X^{b_i})=-X^{-q_1 b_1}\prod_i U_{q_i}(X^{b_i}).
$$

Indeed the factors $1-X^{b_i}$ are nonzero and the last numerator reverses sign and contributes the displayed monomial. At $X=1$ the two boxes have total size $M$. Fourier inversion gives multiplicity one at every residue for their translated union. Nonnegativity proves the assertion for the first box.

### Sizes of the representatives.

Put $z_i=Bd_i/M$ and $c=B/(B+q)$. Then

$$
 0<z_1-c=\frac{2Bq^{r-1}}{M(B+q)}\le\frac2B,\qquad
 z_r-c=-\frac qB(z_1-c)+\frac{2z_1}B .
$$

Since $0<z_1<1$, both terms in the difference defining $z_r-c$ have magnitude at most $2/B$. For $i<r$ use $z_i-c=-(q/B)(z_{i+1}-c)$. Hence $|z_i-c|\le2/B$ for all $i$, and $0<z_i<1$. All binary weights in block $i$ are at most $B d_i/2$. Dividing by $M$ gives at most $1/4+2/B$.

### Changing to the prescribed modulus.

Set $L=\lceil\log_2 n\rceil$ and $k=\lfloor\log_2(n/(16L^2))\rfloor$. Take the largest odd $r\le(n-6L)/k$, and let $\ell=n-rk$, $F=2^\ell$. For large $n$ we have $B\ge16$, $B>n/(32L^2)$, $r\ge n/(2L)$ and $F\ge n^6$. In particular

$$
             Q/D\le (1-1/B)^r\le e^{-r/B}\le e^{-8L}\le n^{-8}.
$$

Here $DF=2^n$. Round $Nd_i/M$ to a nearest integer $a_i$. Use the $k$ weights $2^j a_i$ for $0\le j<k$ in each block and also the $\ell$ ordinary weights $2^j$ for $0\le j<\ell$. They are positive for large $n$ because $z_i\ge c-2/B$ and $N/M$ grows at least as fast as $F/2$. Their maximum divided by $N$ is at most

$$
                  \max\{1/4+2/B+B/(4N),\,F/(2N)\}.
$$

For the first $rk$ weights, the $D$ ideal sums scaled by $N/M$ are separated on the circle of circumference $N$ by at least $N/M$. Rounding moves each by at most $r(B-1)/2$. Thus distinct rounded starting residues have circular separation at least $N/M-r(B-1)$. Each is followed by an interval of $F$ consecutive residues, using the ordinary weights. The first

$$
             m=\min\{F,\lfloor N/M-r(B-1)\rfloor\}
$$

residues of every such interval form disjoint sets. Indeed the forward gap to each next start, including across zero, is at least $m$. Furthermore

$$
             1-m/F\le Q/D+\frac{r(B-1)+1}{F}+\frac{|t|}{MF}=O(n^{-4}).
$$

This proves the count $Dm$. If two weights coincided, interchanging their two bits would identify at least $2^{n-2}$ disjoint pairs of subsets. This contradicts $Dm>3\cdot 2^{n-2}$ for large $n$ and proves that the list is a set.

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

In particular, for fixed $c_0>0$ and $Q/D\le m^{-c_0}$, one has $\alpha-1/4\ge c_1(\log m)^2/m$ for some $c_1>0$ and all sufficiently large $m$. Indeed if $\delta=\alpha-1/4<m^{-1/2}$, then $1-\eta=8\delta/(1+4\delta)\le8\delta$, $\log(1/\eta)\le16\delta$ and $\log_2(1/(1-\eta))\ge(\log_2 m)/3$ eventually. Apply the second inequality. For larger $\delta$ the assertion is immediate. The auxiliary boxes in the preceding construction have $m=rk=n-O(\log n)$ and attain this order. The lower bound here applies to the modular box relations before rounding. It does not impose a quarter threshold on arbitrary nearly injective lists.

## Translating the loss per wrap to the number of bits
Use natural logarithms except for $\log_2$. In the small-excess case the wrap ratio $\eta$ satisfies $\log(1/\eta)\le16\delta$ while separating two losses requires at least $(\log_2 m)/3$ positions in the segment estimate. Substitution gives $m\cdot16\delta\ge\log(D/Q)(\log_2 m)/3$. Thus any constant strictly below $c_0/(48\log 2)$ works eventually in this case. The same constant works for $\delta\ge m^{-1/2}$ by comparison with $\sqrt m$. The bit count is the sum of the block lengths, so no replacement by the number of blocks is justified.

## Application

Suppose $\alpha\le1/4$. Then each $x_i\le2\alpha\le1/2$ and the product of the wrap inequalities would imply $1\le Q/D$. Thus $\delta=\alpha-1/4$ is positive. In the range $\delta<m^{-1/2}$ the segment estimate gives $16m\delta\ge c_0\log m\,(\log_2 m)/3$ eventually. In the other range $\sqrt m/(\log m)^2\to\infty$ gives the required order directly.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

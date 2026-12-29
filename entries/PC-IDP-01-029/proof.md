# Eight holes with prescribed parity

Separate solutions containing a half-modulus weight and solutions with a single odd weight at shift eight.

Removing the former gives disjoint antipodal pairs. In the latter branch divide the even weights by two and separate the sums by parity. The branches may overlap. With an odd total and three or more odd weights, the equal first moments of the two parity classes produce a list of three projected weights and a full unit orbit for $n>6$.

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

## Scope of the deduction

A half-modulus weight makes the set of represented sums invariant under translation by $N/2$. Projection modulo $N/2$ then keeps exactly one choice of that weight per pair. The complementary cases with several odd weights still require a separate classification. The parity gate excludes exactly one odd residue. The independent half-modulus gate excludes the label $L/2$ over zero. Keeping the gates separate includes their intersection exactly once in the partition of all weights.

## An effective one-third bound for at most eight holes

Let $1\le t\le8$, $N=2^n+t$ and suppose positive integer weights $a_1,\ldots,a_n$ have distinct subset sums modulo $N$. For $n\ge3290$ we have $\max_i a_i\ge N/3$. The proof for $t\le7$ works already for $n\ge3289$. This is a sufficient bound with no claim of minimality. The bounded-discrepancy asymptotic alone gives no such numerical threshold.

### Holes and the first two moments.

Suppose all weights are less than $N/3$. Let $H$ be the $t$ missing residues, $S=\sum_i a_i$, $\theta_h=2\pi(h-S/2)/N$ and $b_i=1-3a_i/N$. Write $f(x)=2\cos(\pi(1-x)/3)$. For $1\le r<N$, expansion over subsets gives

$$
        P_r=\prod_i 2\cos(\pi r a_i/N)=-\sum_{h\in H}\cos(r\theta_h).
$$

Thus $|P_r|\le t$, $P_1=\prod_i f(b_i)>0$ and $P_1^2\le t(t-P_2)/2$ by Cauchy--Schwarz. When $N,S$ are even, both fixed points of complementation $h\mapsto S-h$ are holes since complementary subsets are distinct. Their cosines cancel at frequency one and have squares one. Removing them gives

$$
                 P_1\le t-2,\qquad P_1^2\le(t-2)(t-P_2-4)/2 .
$$

Concavity of $\log_2 f$ on $[0,1]$ gives $\sum_i b_i\le\log_2 t\le3$.

### Eight forced coordinates.

Put $\epsilon=1/4096$. For $j=1,\ldots,8$ take $u=2^{j-1}$ and use $r=3u$. Some $b_i$ is within $\epsilon$ of $y_j$, an odd multiple of $2^{-j}$ in $(0,1)$. Otherwise every $ub_i$ is at distance at least $u\epsilon$ from the half-integers. Set $d=u\epsilon$. Up to $x=1/2-d$, concavity gives

$$
            \log_2|\cos(\pi x)|\ge -x\log_2(1/(2d))/(1/2-d)
$$

by the chord from zero and $\sin(\pi d)\ge2d$. The same estimate holds for larger nonnegative $x$ at distance at least $d$ from the half-integers, by the uniform lower bound $2d$ on the modulus. For $x=ub_i$ the right side is at least $-1095 b_i$. Indeed $u\log_2(2048/u)\le512$ on $[1,128]$ by differentiation and $1/2-d\ge15/32$. This would give $|P_{3u}|\ge 2^{n-3285}>8$. Distinct reduced grids are separated by at least $1/256$, so the eight selected indices are different.

### Product comparisons.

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

### Eight holes and odd total.

There are an odd number of odd weights. With just one odd weight the others divide by two to give a solution modulo $2^{n-1}+4$, excluded at $n-1\ge3289$. Otherwise write $k=n-3$, $M=2^k+1$, $N=8M$ and work in $G=\mathbb Z/M\mathbb Z$. There are four holes of each parity. Project the holes to $G$ and subtract $S/2$ using the inverse of two there. By complementation the even and odd lists are $x_1,\ldots,x_4$ and $-x_1,\ldots,-x_4$. For any given weight, the subsets containing it split equally by parity, by toggling a different odd weight. The sums of occupied projected positions in the two parities therefore agree. Each parity projects the full set of possible positions to four copies of $G$. It follows that $\sum_i x_i=0$ in $G$.

For a multiset $V$ let $\mathrm{FS}(V)$ count all subset sums with multiplicity. Put $T=(x_1+x_2,x_1+x_3,x_1+x_4)$. Listing the eight subsets shows that $\mathrm{FS}(T)-x_1$ is precisely the two centered lists, with multiplicities. For $B=(1,2,\ldots,2^{k-1})$ in geometric progression, $\mathrm{FS}(B)$ is one copy of $G$ less the point $-1$. Consequently the projected weight list $A'$ and the concatenation of $B,T$ have subset-sum multisets equal up to translation. Indeed both are eight copies of $G$ less a translate of $\mathrm{FS}(T)$.

We use Glaudo and Kravitz, Definition 1.4 and Theorem 1.5, for this odd group. For the difference of multiplicity functions the sum at $x,-x$ is invariant under doubling and the sum on every subgroup vanishes. Divisor inversion gives zero total difference at each exact order. The folded classes $\{x,-x\}$ of units have doubling orbits of length $k$, because $2^k=-1$ modulo $M$ and $2^i$ for $0<i<k$ is neither $1$ nor $-1$ modulo $M$. The list $B$ is one such orbit. Thus the folded multiplicity difference of $A'$ and $T$ on units is constant on each orbit with total $k$. No orbit can be negative because $T$ has just three positions. Some whole orbit must occur in $A'$.

All weights in $(N/3-M/6,N/3)$ project to folded representatives in $(M/3,M/2)$. This interval is disjoint from its folded doubling image. Thus at least $k/2$ members of the orbit require weights at most $N/3-M/6=5N/16$. The other factors of $P_1$ are at least one. Hence $P_1\ge (2\cos(5\pi/16))^{k/2}>8$, since $2\cos(5\pi/16)>1.1$ and $1.1^{22}>8$. This completes the proof.

## Four holes in every dimension and further restrictions for eight

### Four holes.

For $N=2^n+4$ and $n\ge3$ the one-third bound holds without a threshold. We give a direct argument using the same reconstruction theorem. The shift-four classification and count are due to Johnson, whose work is cited separately. No classification is needed for the following application.

Write $k=n-2$ and $M=2^k+1$. Suppose all weights are below $N/3$. On projecting the four holes modulo $M$ and subtracting $S/2$ in this odd group, we obtain $\{x,-x,y,-y\}$ with multiplicities. Indeed complementation pairs all nonfixed holes, and if there are fixed holes both project to zero after centering. The list $T=(x+y,x-y)$ has these four subset sums after translation by $-x$. The argument with the binary list $B$ and Glaudo and Kravitz now applies with four copies of the group in place of eight. For $k>2$, some entire unit orbit of length $k$ occurs among the projected weights. In addition, the multiplicity difference from $T$ is constant along every folded doubling orbit and has total zero at each nonunit order. These constraints hold with multiplicities even when a projected weight occurs more than once.

Write $z_i$ for the folded unit representatives along the orbit divided by $M$, so $z_{i+1}=\min(2z_i,1-2z_i)$ with cyclic indices. Each $z_i$ is strictly between zero and $1/2$ and differs from $1/3$ since $M>3$ and the representatives are units. The largest possible original integer divided by $M$, subject to being below $4/3$, is $1+z_i$ for $z_i<1/3$ and $1-z_i$ for $z_i>1/3$. The sum of these maxima is at most $k$. To see this, summing $2z_i-z_{i+1}$ gives

$$
          \sum_i z_i=\sum_{z_i>1/4}(4z_i-1)\le 2\sum_{z_i>1/3}z_i .
$$

For the inequality, each $z_i\in(1/4,1/3)$ has a different successor $z_{i+1}>1/3$ and $4z_i-1=1-2z_{i+1}$. Adding this to the successor's own contribution gives $2z_{i+1}$. An unpaired term above $1/3$ contributes at most $2z_i$.

Hence the sum of $1-3a_i/N$ over the chosen weights is at least $k/4$. Strict concavity at the interior points gives $P_1>2^{k/4}$, a contradiction for $k\ge8$. For $k=5,6,7$ run over all integers $1\le v\le M/2$ with $\gcd(v,M)=1$, start at $z_0=v/M$ and use the same recurrence for $k$ terms. Substituting the above maxima into the decreasing cosine factors gives a product greater than four in every case. The comparisons in `boxes.py` use the rational series bounds of the preceding section. For $n=3,4,5,6$ the same script performs a direct check. Start with residue set $\{0\}$ and adjoin strictly increasing positive weights $a\le\lfloor(N-1)/3\rfloor$, rejecting a branch exactly when the old residues overlap their translate by $a$. A collision persists under further extensions, so this search loses no admissible set. No branch reaches length $n$.

### Parity restrictions at shift eight.

For $N=8M$ with $M=2^{n-3}+1$ and $k=n-3>3$, the argument for odd $S$ with at least three odd weights did not use the size bound until the last step. In this case a whole folded unit orbit and a residual list of length three are forced in the following precise sense. Subtract the orbit from the projected multiset. On each exact order the remaining list has the same total multiplicity as $T$. Its folded difference from $T$ is constant on every doubling orbit. Thus only orbits of length at most three can carry a nonzero difference. Each nonzero element on such an orbit has order dividing one of $2^j-1,2^j+1$ for $1\le j\le3$. The only possible nontrivial orders are $3,5,7,9$. This conclusion concerns projected lists. A lift modulo eight has to keep the labels on equal projected sums distinct.

For even $S$ and at least four odd weights, the two fixed holes must lie in the same parity. The centered lists are then $0,0,x,-x$ and $y,-y,z,-z$. In the ring $\mathbb Z/M\mathbb Z$ one has

$$
 x^2=y^2+z^2,\qquad
 y^2z^2=0\quad\text{if there are at least six odd weights}.
$$

Indeed for every integer $j$ smaller than the number of odd weights, the signed difference of the two sums of $j$-th powers of occupied centered coordinates is zero. Expand into monomials of the subset bits. Each monomial misses an odd weight whose bit can be toggled to reverse the sign. The full lists agree, so this also holds for holes. Take $j=2$, then $j=4$, and use invertibility of two. If $M$ is prime and there are at least six odd weights, either $y$ or $z$ vanishes and the remaining nonzero pair, if present, is $\{x,-x\}$. The eight centered holes are therefore a translate of the subset sums of $(0,x,x)$. The same unit-orbit and residual restrictions follow. The field implication need not follow from the displayed equations over an arbitrary composite modulus.

## Two descents at shift eight
With the half present, two equal sums modulo the half among the other positions would agree upstairs after a suitable choice of the half bit on one side. This proves necessity of injection after projection. Conversely projection determines the other positions and the half bit is unique. With just one odd weight, parity first determines its bit and division by two recovers every even bit. The odd member can be chosen independently of the descended even set. In the intersection the half is even and divides to the half of the next modulus. The other order of descent gives the same factor since $2^{k+2}\cdot2M=4M\cdot2^{k+1}$. These are counts of sets, without any permutations.

## Application

At level three let the two classes be presence of the half-modulus and exactly one odd weight. Removing the half-modulus preserves the odd count since it is even. Thus their intersection has $B_3U_2 F_1=U_3B_2 F_1$ sets. Subtract this product once from $(B_3+U_3)F_2$ to obtain the union. No other parity type is included by subtraction.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

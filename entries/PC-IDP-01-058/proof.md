# From odd counts to a leading coefficient

For odd $p\ge1$, $M=2^k+p$ and $(2^sp)^{12}(\log_2 k)^{16}\le k$, the count after $s\ge1$ lifts is asymptotic to $(s+1)2^{\binom{s}{2}}M^s C_p(k)$.

The relative error is $2^{-k+O(p\log k)}$ uniformly as $k$ grows. Interpolation forces a run with zero binary labels. A subgroup count controls the residuals in the exact recurrence. No unrestricted growth in the shift is asserted.

## Proofs and computations for this entry

The following papers give the direct argument. Other approaches in the entry use the hypotheses stated with them.

[Distinct modular subset sums for growing even shifts](Uniform.md) / [PDF](Uniform.pdf) / [TeX](Uniform.tex)

[uniform_odd.py](uniform_odd.py) / [Output](uniform_odd.txt)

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

For $p=3$ put $s=1$. The shift-three count is $F_0=2^{k-1}\varphi(M)$ for sufficiently large $k$. Johnson's shift-six theorem (Zenodo 24756183, Theorem 1) gives $F_1=2^k M\varphi(M)$ for $k+1\ge7$. Subtracting $(2^k+M-1)F_0$ gives $E_1=4F_0$ and $D_1=2$ where both counts apply. For $p=5$, Johnson's shift-five and shift-ten papers (Zenodo 24753738 and 25127093) give $F_0=3\cdot2^{k-1}\varphi(M)$ and $F_1=3\cdot2^k(M+1)\varphi(M)$ for sufficiently large $k$. Thus $E_1=8F_0$ and $D_1=2+2/M$. These cases settle the residual premise in those ranges using the cited inputs. The separate argument for fixed shifts addresses the other fixed parameters.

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

This follows by squeezing the nonnegative residual sum between the corresponding weighted sum and its multiple by $1-sp/M$. At every level the preceding matrix formula supplies that level's $E_j$ with $L=2^j$ and $n=k+j$. The criterion provides the precise weights a uniform counting estimate must control. The estimate for varying levels requires uniformity beyond a fixed-shift bound.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Required input

The exceptional counts must be negligible simultaneously for the fixed indices from one through the target shift.

## Inference and scope

Write $D_j=F_j/(2^{\binom j2}M^jF_0)$. Then $D_j-D_{j-1}=(2^k/M)(D_{j-1}-D_{j-2})+o(1)$ for $j\ge2$. The first difference tends to one. A finite sum of the successive differences gives the leading factor. A bound only for the last residual leaves earlier errors in this sum.

## Scope of the deduction

The normalized first differences satisfy an inhomogeneous recurrence with nonnegative forcing. An error introduced at a fixed stage persists with a positive coefficient at the final stage. Thus vanishing of the last residual alone cannot imply the claimed leading term. The supplementary recurrence gives both directions. When the lift depth varies, the weight of the last residual is only $1/(s+1)$. Replacing the weighted sum by the unweighted sum may strengthen a necessary condition without justification.

## A fixed-shift bound on exceptional sets

Here we give an argument for the fixed-shift estimate. The counting question comes from Cambie, Gao, Kim and Liu. The odd classification, odd counting formulas, composite obstruction and several fixed shifts have prior treatments by Jamar Johnson. We give the bounds used here without presupposing an exact formula for the odd count or an exhaustive table of even lifts. The proof uses the multivariable Kronecker theorem of Boyd and the odd-group reconstruction theorem of Glaudo and Kravitz. No effective threshold or priority for the result is claimed.

Keep $s\ge0$ and odd $p\ge1$ fixed. Put $R=2^s$, $t=Rp$, $L=2^k$, $M=L+p$, $n=k+s$, $N=RM$. Count unordered sets with injective subset sums modulo $N$, retaining the signs and the residue labels. Remove the half-modulus, when present, and reduce the other weights modulo the new half-size modulus. Repeat until the odd modulus is reached or no half-modulus remains. A terminal set at level $j>0$ is called standard if in the coordinates modulo $M$ and $2^j$ it has $k$ weights with second coordinate zero and injective first-coordinate subset sums, and $j$ other weights whose second coordinates have valuations $0,\ldots,j-1$ once each. The last of these must have nonzero first coordinate since the half-modulus is absent. All sets reaching level zero are standard.

Write $H_s$ for the number with a nonstandard terminal set. We will show for some fixed $A$ that

$$
\begin{aligned}
 C_t(n)&=2^{\binom{s}{2}}\left(L^s+(M-1)\sum_{i=0}^{s-1}L^i M^{s-1-i}\right)C_p(k)+H_s,\\
 H_0&=0,\qquad 0\le H_s\ll_t 2^k\varphi(M)M^{s-1}k^A\quad(s\ge1).
\end{aligned}
$$

Indeed halving preserves injectivity. Two equal projected subset sums would have original difference zero or the half-modulus, either of which produces a collision. Each inverse step from level $j-1$ gives $2^{k+j-1}$ choices. At level $j>0$ the standard terminal sets are counted by $2^{\binom j2}(M-1)M^{j-1}C_p(k)$ by choosing the labels in valuation order. The least differing bit distinguishes their extra subset sums. These factors give the displayed main term exactly. It remains to bound the nonstandard sets having no half-modulus, since the same inverse steps preserve the claimed order of error.

### Reducing the odd projection.

Write the weights as $(a_i,b_i)$ modulo $M,R$ respectively. Center the $t$ missing positions on the odd factor by subtracting $c=\sum_i a_i/2$ there, giving a list $u$ counted with multiplicities. For every nontrivial $M$-th root $z$ we have

$$
                   \prod_i(1+z^{a_i})=-z^c\sum_j z^{u_j}.
$$

For any prime $\ell\mid M$ at most $\lfloor\log_2 t\rfloor$ of the $a_i$ are divisible by $\ell$. Multiply absolute values over all nontrivial $\ell$-th roots. Each divisible term contributes $2^{\ell-1}$, each other term contributes one by permutation and the product of $1+z$.

Put $\alpha=4^{1-t}$ and choose integers $B>3/\alpha$ and $D_*>Bt+5$. Starting with $m=M$, delete any remaining weight whose additive order $d'$ modulo $m$ is below $n^{D_*}$, replacing $m$ by $m/d'$. All previously deleted projections stay zero. If $b$ deletions have occurred then $q=M/m\le n^{D_* b}$ and the projected subset counts are divisible by $2^b$. Through a hypothetical $(s+1)$-st step we would have $m>t$ for large $n$, so some full fiber of size $Rq$ occurs. As $q$ is odd, $b\le s$. We stop with every remaining order at least $n^{D_*}$. The hole multiplicities modulo $m$ are also divisible by $2^b$. Divide them by this factor, obtaining a centered list $v$ of size $T=t/2^b$.

### A logarithmic average.

Write $e(x)=\exp(2\pi i x)$ and $P(x)=\sum_{j=1}^T e(x_j)$ on the $T$-torus. For $d\mid m$ use the uniform law $\mu_d$ of $jv/d$ for $0\le j<d$, including any kernel. On its support $|P|\ge(2/M)^n$, since roots of odd order dividing $M$ have distance at least $2/M$ from $-1$. For the retained indices,

$$
 \int\log|P|\,d\mu_d=
 \frac{\log T+\sum_i(\gcd(a_i,d)-1)\log2}{d}.
$$

Indeed the product of $|1+z^{a_i}|$ on the full grid is $2^{\gcd(a_i,d)}$. At one replace each factor two by the separate total $T$ for the whole sum. The integral tends uniformly to zero if $m/d\le n^{Bt}$, since every retained order on this quotient is at least $n^{D_*-Bt}$.

We need the same average in a limit without losing a growing index. For a sum $f$ of at most $t$ distinct characters of a finite abelian group, with largest coefficient modulus at least one and all pairwise ratios of order at least $U$, uniform sampling gives

$$
        \Pr(|f|<\epsilon)\ll_t\epsilon^\alpha+U^{-\alpha}
             \qquad(0<\epsilon<1).
$$

To prove it, normalize the largest modulus to one. For two distinct terms, one maximal and the other with character $\chi$, take the difference $f(x+y)-\chi(y)f(x)$. Except on a fraction $O(\sqrt\epsilon+1/U)$ of translations, the maximal term retains coefficient of modulus at least $\sqrt\epsilon$ by spacing on the circle. The other chosen term disappears. If both samples are small the normalized difference has modulus at most $2\sqrt\epsilon$. Average over $x,y$ to bound the square of the desired probability by the exceptional fraction plus the inductive bound for one fewer term. Starting from one term, taking square roots loses at most a factor four in the exponent at each stage. Use the trivial bound for large thresholds.

### Passing to a closed subgroup.

Consider any sequence with $k$ tending to infinity and pass to a subsequence with fixed $b$. Merge equal characters on the $m$-grid. While a ratio of distinct remaining characters has order less than $U=n^B$, restrict to its kernel and merge again. There are at most $T-1$ restrictions, giving an auxiliary subgroup of order $d_0$ with $m/d_0\le n^{Bt}$. Its coefficients are positive integers. Replacing $\log|P|$ by its maximum with $-A_0$ changes its mean by at most

$$
                  O_t(e^{-\alpha A_0}+n\log M\, U^{-\alpha})
$$

by integrating the small-value estimate up to $n\log M$.

For $\mu_{d_0}$ pass to a diagonal subsequence on which every integer Fourier coefficient is eventually constant, zero or one. The frequencies taking value one in this limit form a subgroup of $\mathbb Z^T$. Its annihilator $K'$ carries the limiting Haar probability, by approximation by trigonometric polynomials. The supports eventually lie in $K'$ because that frequency subgroup has finitely many generators. Continuous truncation and the preceding tail estimate show that the logarithmic integral on $K'$ is zero.

We detail a useful consequence. By integer changes of basis in Smith normal form the group is a product of a torus and finite cyclic groups. On each component $P$ becomes a Laurent polynomial with coefficients in a cyclotomic integer ring. None is identically zero since the integral is finite. Multiply the polynomials for all components in a Galois orbit, using the same torus coordinates. This gives a nonzero integer Laurent polynomial. Its logarithmic integral is nonnegative by Jensen's formula. Indeed choose a primitive integer direction separating the finitely many exponents, complete it to a unimodular basis and apply the one-variable formula in that direction. The leading coefficient is a single integer times a monomial. Thus every orbit sum is zero, including that of the identity component. On that component the coefficients are positive integers. The same leading-coefficient bound shows that some exponent occurs with coefficient one. For a point component the conclusion follows from $T=1$.

Consequently one of the original labels is a singleton on the auxiliary subgroup eventually. Otherwise some fixed equality involving this label would hold along a subsequence and hence on the entire limit. On every coset the singleton still has coefficient modulus one, even if other merged coefficients cancel. The small-value and truncation estimates hold uniformly over these cosets. Repeating the diagonal argument for the original $\mu_m$ gives a closed subgroup $K$ containing the supports eventually, with logarithmic integral zero both on $K$ and on its identity component $K^0$.

A further consequence will be used when $b=0$. On any grid of order $d\mid m$ with bounded $m/d$, attach arbitrary phases of modulus one to the original labels. For the resulting sum $S$, assume $\log|S|\ge-Cn^2$ at nonzero values. Set $\log^*|S|=0$ at zeros and use the ordinary logarithm elsewhere. For any fixed tolerance it can be approximated in mean absolute error to that tolerance by trigonometric polynomials with bounded numbers of frequencies. Indeed the intersection with the auxiliary subgroup has bounded index in that subgroup, so ratio orders there are still at least $U/(m/d)$ and the singleton persists. Apply the same estimate on each coset. The zeros have proportion $O(U^{-\alpha})$ and truncation at fixed $-A_0$ costs at most $O(e^{-\alpha A_0}+ (Cn^2+A_0)U^{-\alpha})$. Approximate the continuous function $\max(-A_0,\frac12\log x)$, defined as $-A_0$ at zero, by a polynomial on $[0,t^2]$ and substitute $|S|^2$. Its degree need not depend on the grid.

### From directions to chains.

The finite component group $K/K^0$ is eventually generated by the image of $v/m$. Otherwise some fixed proper subgroup would carry a subsequence, contradicting the limiting measure. Its order $g$ divides $m$. Set $d=m/g$ and $Q=M/d=qg$. Multiplication by $g$ maps $K$ onto $K^0$, so $v/d$ lies in $K^0$ and the associated uniform laws tend to Haar measure there. For a character $w$ of this torus write its value at $v/d$ as $e(\theta(w)/d)$. Any fixed nonzero $w$ has order of evaluation tending to infinity. A bounded order along a subsequence would force a fixed nonzero multiple to average to one. Thus distinct fixed character exponents eventually have distinct evaluations.

By Boyd's multivariable Kronecker theorem, the integral Laurent polynomial $F=P|_{K^0}$ of logarithmic Mahler measure zero factors as a signed monomial times cyclotomic polynomials evaluated on monomials. Group factors by primitive directions $w_D$ with one orientation per line. Reversing powers and expanding the cyclotomic factors gives

$$
 F=X^\beta\prod_D F_D(X^{w_D}),\qquad
 F_D(Z)=\prod_{j\ge1}(1-Z^j)^{e_{Dj}},\qquad \sum_j e_{Dj}=0.
$$

Here $e_{Dj}$ are integers with finite support. There is no factor vanishing at one since $F(1)=T$. Each directional polynomial has constant and leading coefficient one. The overall sign is positive by any vertex coefficient. The other coefficients in each $F_D$ are nonnegative too. Expose the face perpendicular to that direction by a linear functional nonzero on every other direction. Only endpoint coefficients of the other factors contribute there, so the face records precisely the coefficients in question. With a single direction this follows directly. In particular each nonconstant factor has $F_D(1)\ge2$ and their product is $2^{s-b}p$.

Write $\theta_D=\theta(w_D)$, use folded classes $[x]=\{x,-x\}$, and let $\mu$ count the retained weights on folded classes modulo $d$. Let $U_2$ be push-forward by doubling. We claim

$$
            U_2\mu-\mu=\sum_{D,j}e_{Dj}\,\delta_{[j\theta_D]}
$$

eventually along this subsequence. Divide the character identity at $z^2$ by that at $z$, after deleting the zero projections. On the torus first use
$F(X^2)/F(X)=X^\beta\prod_{D,j}(1+X^{jw_D})^{e_{Dj}}$
as a rational identity. Cross-multiply before evaluation. The grid values of $P$ do not vanish and all binomial factors are nonzero on the odd group. At one the sums of exponents are zero. Clearing negative powers yields two binomial products equal up to a monomial on the entire grid. Fourier inversion gives subset-sum multisets equal up to translation. By Glaudo and Kravitz, Definition 1.4 and Theorem 1.5, the difference of the two sides of the claimed measure identity is constant on every folded doubling orbit. Every orbit in its support has length tending to infinity, by the retained order bound and the evaluation property above. Yet the sum of this integer difference along one orbit has magnitude at most $\sum|e_{Dj}|$, since the doubling difference telescopes. Its constant must be zero. The indicated endpoint classes are eventually distinct since distinct positive multiples of the oriented primitive directions are never negatives of one another in the lattice.

Expand each orbit multiplicity in positive integer layers. Split each layer into runs of occupied positions. Apart from complete circuits these are segments

$$
                  [x],[2x],\ldots,[2^{l-1}x].
$$

The starts correspond to negative $e_{Dj}$ and successors of the ends to positive $e_{Dj}$ with repetitions prescribed by the absolute values. Complete circuits of nonunits are impossible since a fixed prime divisor of $d$ shared by the entire circuit would divide too many weights. A unit circuit has length $l\ge\log_2(d-1)=k-O(\log n)$. If $l\le k+s$ then $d\mid 2^l\pm1$ and $d\mid 2^k+p$. For $l\le k$ this forces $d\mid p\pm2^{k-l}$, and for $l>k$ it forces $d\mid 2^{l-k}p\pm1$. These expressions are polynomially bounded, while $d$ grows exponentially. Equality to zero requires $l=k$, $p=1$.

Fix the endpoint pairings and signs along a further subsequence. Each segment length can be taken constant or tending to infinity. For a segment from $[u\theta_D]$ with end successor $[v'\theta_E]$ we have

$$
                 2^l u\theta_D=\pm v'\theta_E\pmod d .
$$

A constant length forces $D=E$ and $v'=2^l u$ by eventual separation of the fixed lattice exponents. Regard the growing segments as directed edges from $D$ to $E$. Each vertex has equal in-degree and out-degree. Both endpoints of a growing segment are units, since otherwise every term shares a prime divisor of $d$. Split this balanced graph into simple directed cycles. Around a cycle of total length $l_*$ cancellation yields

$$
                   d\mid 2^{l_*}\prod u\ \pm\prod v' .
$$

The right side is eventually nonzero. Each cycle requires at least $\log_2 d-O(1)$ positions. Thus there is exactly one simple cycle or one complete circuit, as the bounded segments alone cannot account for all positions. The two possibilities cannot coexist.

A direction unused by growing segments will be called free. Its endpoints pair within that direction, giving

$$
 F_D(Z)=\prod_{(u,l)}\frac{1-Z^{2^l u}}{1-Z^u}
       =\prod_{(u,l)}\prod_{i=0}^{l-1}(1+Z^{2^iu}).
$$

Its value at one is $2^{h_D}$ with $h_D\ge1$ the sum of these lengths. Hence the number $f$ of free directions is at most $s-b$. For fixed direction data and lengths, the cycle is determined by one initial unit and the signed endpoint equations, since all involved endpoint multipliers on the cycle are units. For a complete circuit choose one unit on it instead. The free directions cost at most $d^f$ choices. There are polynomially many choices for $q$ and the growing lengths. All these estimates for now allow constants depending on the extracted data.

### Lifting a fixed folded projection.

We show the number of lifts without a half-modulus is at most $2^n n^{O(1)}$ for these fixed data and a given folded projection modulo $d$, including the $b$ deleted zeros. The centered hole list modulo $d$ is known by subtracting projected subset multiplicities from the fiber size $RQ$ and centering. Changing signs translates the subset sums and their center by the same amount. Hence the full centered list modulo $M$ has at most $t!Q^t$ choices, and the deleted projections at most $Q^b$. For any two preimages with these data the subset-sum multisets modulo $M$ agree up to translation. After removing the common deleted terms the same holds by division by nonvanishing binomial factors. Reconstruction again makes the folded difference constant on doubling orbits. A nonzero difference requires one multiset to contain a complete circuit. The preceding order and prime-divisor arguments apply modulo $M$ too, so only a unit circuit of length $k$ when $p=1$ is possible. At most one circuit fits per multiset. Relative to one preimage, any other either has the same folded data or exchanges its circuit for another. An incoming circuit must project into the prescribed list, giving at most $2nQ$ choices for a starting unit. This avoids paying $Q$ independently for every weight.

For $R=1$ restoration of signs suffices. Otherwise, cut a complete circuit at one point if necessary. Choose an assignment of the folded lifts to positions once and for all, ordering identical projections arbitrarily. Orient the weights by independent sign changes so the segments modulo $d$ read $2^ic_j$ for segment $j$. There is no permutation factor since the unknown second coordinates will be counted in these positions. Choose the second coordinates of the $t$ holes in at most $R^t$ ways. The first coordinates are fixed by the centered list and the new center. With $\omega$ a primitive $R$-th root, the function

$$
                  \prod_i(1+\omega^{b_i}z^{a_i}),\qquad z^M=1
$$

is known, being the negative of the hole sum at a nontrivial character.

Let $h$ be the bounded number of segments, $L_j=2^{l_j}$ and $P_0=\prod_j L_j=2^{n-b}$. The box $0\le x_j<L_j$ maps by $\sum c_jx_j$ modulo $d$ with multiplicities at most $RQ$ by injectivity in the full group. Thus $P_0\le RQd/\gamma$ for $\gamma=\gcd(c_1,\ldots,c_h,d)$. There are integers $\lambda_\nu$ and a nonsingular integer matrix $W$ with

$$
           W_{\nu j}\equiv\lambda_\nu c_j\pmod d,\qquad
           |W_{\nu j}|\le B_0d/L_j,\qquad B_0=O(Q^2).
$$

Indeed the lattice $\operatorname{diag}(L_j)(\mathbb Z^h+\mathbb Z(c_1,\ldots,c_h)/d)$ has covolume $P_0\gamma/d\le RQ$. Nonzero vectors have maximum norm bounded below by a fixed $\epsilon>0$. Otherwise a multiplier $\lambda$ puts all normalized box sums in an arc of length at most $2h\epsilon$. For $d'=d/\gcd(d,\lambda)$ the arc contains at most $2h\epsilon d'+1$ grid points, each with multiplicity at most $RQd/d'$. Since $P_0/(RQd)\ge 2^{-s-1}$ eventually, this is impossible for small enough $\epsilon$ and $d'\ge2^{s+2}$. For smaller $d'$ any nonzero coordinate has modulus at least $1/d'$.

Some translate of a cube of side $B_0$ contains at least $B_0^h/(RQ)$ lattice points by averaging over a fundamental region. Subtract one point. If the resulting vectors lie in a proper subspace, disjoint Euclidean balls there of radius $\epsilon/2$ give at most $O((1+B_0)^{h-1})$ points by volume. Taking $B_0$ a sufficiently large constant times $Q^2$ therefore gives $h$ independent vectors. Scale coordinate $j$ by $d/L_j$ to obtain the rows of $W$.

Fix the second coordinates of the deleted positions and the last $\min(l_j,J)$ positions of each segment, where $J=\lceil\log_2(32h^2B_0)\rceil$. This costs $R^{b+hJ}$ choices at most, polynomial in $n$. In the known product put $z=e(1/M)\prod_\nu Y_\nu^{\lambda_\nu}$ with $Y_\nu=e(y_\nu/d)$. Deleted factors are constant and nonzero since an identically zero one would give the excluded half-modulus. Any other fixed factor of odd projection order $a$ modulo $M$ can vanish only when

$$
              1+Q\sum_\nu \lambda_\nu y_\nu\equiv0\pmod a .
$$

Indeed its odd and power-of-two phases must separately be one and minus one. If solvable the linear map surjects onto the group modulo $a$, as its image contains $-1$ and it is well defined since $a\mid Qd$. Thus at most $1/a\le n^{-D_*}$ of grid points are lost for each factor.

After cancellation on all but $o(1)$ of the grid, compare two remaining products. At bit $i$ of segment $j$ the factor is
$1+\omega^{b_i}e(a_i/M)Y^{2^iW_{\cdot j}}$
with indices local to that segment. In each variable the sum of absolute exponents is at most $hB_0d\,2^{-J}$. Clearing negative powers in the difference gives total degree below $d/4$. A nonzero polynomial of total degree $a'$ vanishes on at most $a'd^{h-1}$ grid points by induction using the univariate root bound. Thus the Laurent products coincide identically. The columns of $W$ are independent, so all binary choices within the segments give distinct exponent vectors. Comparing the coefficients for individual bits determines each remaining $b_i$. Finally restore at most $2^n$ choices of signs. This proves the lifting bound.

### Eliminating the extra free parameter.

If $f<s$, the direction count and lifting bound already give $O(2^n\varphi(M)M^{s-1}n^{O(1)})$, since $\varphi(d)\le\varphi(M)$. Suppose $f=s\ge1$. Then $b=0$, $q=1$, $Q=g$ is fixed, and each free direction gives exactly one bit, since $p$ is odd. Write its projected weight and second coordinate as $y_j,b'_j$. Call the other $k$ positions the core. For fixed cycle or circuit data, lengths and initial unit, its oriented projections $a_i$ modulo $d$ are known.

Let $\chi$ be a character modulo $R$ taking only signs on the core coordinates $b_i$. Write $I=\{i:\chi(b_i)=-1\}$. We show that $|I|$ is bounded along the subsequence. For the original holes, with first coordinates reduced modulo $d$, let

$$
 S_\chi(z)=\sum_{(a,b')\ {\rm missing}}\chi(b')z^a,\qquad
 S_0(z)=\sum_{(a,b')\ {\rm missing}}z^a .
$$

Apart from the trivial character the hole sums are the negative subset products. At any nonzero factor the distance from zero is at least $2/N$ by root spacing. Thus the phase approximation proved above applies to both hole sums, allowing the harmless translation by the center. On the $d$-grid exclude $z=1$ and zeros of any of the individual factors. Their total proportion is $O(ng/n^{D_*})+1/d$ since every weight has order at least $n^{D_*}/g$ modulo $d$. Elsewhere

$$
 \sum_{i\in I}\log\left|\frac{1-z^{a_i}}{1+z^{a_i}}\right|
 =\log|S_\chi(z)|-\log|S_0(z)|
 -\sum_{j=1}^s\log\left|\frac{1+\chi(b'_j)z^{y_j}}{1+z^{y_j}}\right|.
$$

Use $\log^*$ separately for each term, including on the excluded points. The resulting mean absolute error is $o(1)$ since the pointwise cost is $O_t(n^2)$. The last fixed number of binomials have the same approximation property by the two-character small-value estimate and their growing orders. Consequently the right side is approximable to mean absolute error $1/4$ by a bounded number of frequencies.

For $m_i=\operatorname{ord}_d(a_i)$ put $\rho_i=1-m_i^{-4}$. Replace the left summands by

$$
 \log\left|\frac{1-\rho_i z^{a_i}}{1+\rho_i z^{a_i}}\right|
 =-\sum_{\substack{h\ge1\\h\ {\rm odd}}}
             \frac{\rho_i^h}{h}(z^{ha_i}+z^{-ha_i}).
$$

Off the numerator zeros each replacement costs $O(m_i^{-3})$ since nonzero factors have modulus at least $2/m_i$. On a fraction $1/m_i$ it costs $O(\log m_i)$. The total mean error is $o(1)$. All Fourier coefficients of these absolutely convergent series are nonpositive, even after folding frequencies modulo $d$. Each frequency $a_i$ with $i\in I$ has coefficient at most $-\rho_i$. The approximating polynomial must include it, since a coefficient error cannot exceed the mean absolute error. There are boundedly many such frequencies, each representing at most $Rg$ positions by distinctness in the full group. This proves the assertion.

If some core second coordinate is nonzero, let $v_0$ be the minimum of their finite two-adic valuations and take $\chi(b')=e(b'/2^{v_0+1})$. Then $1\le|I|=O(1)$. With $\eta_j=\chi(b'_j)$, in the complex group ring modulo $d$ one has

$$
\begin{aligned}
 S_\chi(X)\prod_{i\in I}(1+X^{a_i})\prod_j(1+X^{y_j})
 &=S_0(X)\prod_{i\in I}(1-X^{a_i})\prod_j(1+\eta_j X^{y_j}).
\end{aligned}
$$

This follows by evaluation at each nontrivial character without division. At one, the right side vanishes and $S_\chi(1)=0$ because of the negative sign in the core.

Up to common translation, the exponent multiset of $S_0$ has the form $h_a+\sum_j\epsilon_j y_j$ for $1\le a\le p$ and $\epsilon\in\{0,1\}^s$. Indeed this is the directional factorization of $F$ on the grid with the $s$ free binomials separated. The remaining factors have nonnegative integer coefficients of total mass $p$, determined by the cycle directions. For a complete circuit $p=1$ and take $h_1=0$. Attach an $R$-th root of unity to each occurrence for $S_\chi$, allowing arbitrary allocation among equal exponents.

Represent terms on both sides as $X^{h_a+\sum_{i\in J}a_i}Y^u$, with $J\subseteq I$, $u\in\{0,1,2\}^s$ and $Y_j=X^{y_j}$. If no terms with different $u$ coincide after substitution, total coefficients agree separately for each $u$. At $u=0$ the right total is zero by the nonempty $I$. The left total is $2^{|I|}$ times a sum of $p$ roots of order dividing $R$. It is nonzero because a vanishing sum would make its integer polynomial divisible by $\Phi_R$, whose value at one is two, whereas $p$ is odd. There must therefore be a relation

$$
 w\cdot y=h_{a'}-h_a+\sum_{i\in J'}a_i-\sum_{i\in J}a_i\pmod d,\qquad
 0\ne w\in\{-2,-1,0,1,2\}^s .
$$

Each nonzero coefficient is a unit modulo $d$. There are polynomially many right sides since the two subsets have bounded sizes. This reduces the free choices to $d^{s-1}n^{O(1)}$.

If instead every second coordinate of the core vanishes, its subset sums modulo $M$ are distinct. Two free subsets with equal second coordinates would translate this set of $2^k$ sums into overlapping sets since $2^{k+1}>M$ eventually. Thus the free subset sums tile the second factor. At a primitive character of order $2^j$ their product vanishes, requiring one bit of valuation $j-1$ for each $1\le j\le s$. With the half-modulus excluded this is precisely a standard terminal set.

### Uniformity and the leading term.

The subsequence estimates imply a uniform counting bound as follows. Use countably many families indexed by the discrete data above. Record $b,g$, the finite directional exponent lists, signed endpoint pairings, constant lengths, the cycle order or the circuit mark, and a bound for the number of core positions in the last relation if needed. Fix the split between constant and growing lengths. In a family allow $q\le n^{D_*s}$ with $qg\mid M$ and the remaining lengths up to $n$. Require the retained order bounds, the segment and unit conditions and the stated projection description, including the relation for $f=s$ in the nonstandard case. The $h_a$ used there are calculated from the nonfree directional factors, so there is no extra choice of hole labels at that step. The lifting proof is finite for these data. Each family thus satisfies the claimed count, with its own constants and power of $n$. If no finite collection covered the large nonstandard examples, choose increasing dimensions escaping the first one, two, and successively more families. The extraction just proved puts a subsequence eventually into one fixed family, a contradiction. Taking the maximum of finitely many powers and summing the bounds proves the estimate without a half-modulus. Induction over the preliminary halving steps proves the bound for $H_s$.

The binary list of powers $1,2,\ldots,2^{k-1}$ modulo $M$ has distinct sums. Its unit multiples have at least $\varphi(M)/(2k)$ distinct folded lists, since the image of one has at most $2k$ choices for a prescribed list. Each has $2^k$ different sign choices by injectivity and odd order. Hence $C_p(k)\ge 2^{k-1}\varphi(M)/k$. The error fraction is $O_t(k^{A+1}/M)$ after enlargement of $A$. For fixed $s$ it follows that

$$
 \frac{C_t(k+s)}{2^{\binom{s}{2}}M^s C_p(k)}
       =s+1+O_t(k^{A+1}/M).
$$

The residual at any positive fixed level, containing neither the half-modulus nor exactly one odd weight, is a subset of the nonstandard sets. This supplies the small residuals in the propagation formula for fixed parameters. Uniform estimates with unbounded $s$ are a separate question.

### The growth criterion without exact odd counts.

At the odd level $s=0$ the extraction also bounds $C_p(k)$ by $O_p(2^k\varphi(M))$ when $p=1$ or $p$ is prime. Indeed $b=0$, $Q=g$ is fixed on the subsequence and there are no free directions. If $p=1$ there is just a full circuit. For a prime there is exactly one direction, since the factors at one are integers at least two with product $p$. There is exactly one growing segment and its length is determined by $k$ and the constant lengths. The folded count modulo $d$ costs at most $\varphi(d)$. Lifting to $M$ for a prime costs a bounded number of choices of centered holes and no circuit exchange, since $p>1$. For $p=1$ one can count directly modulo $M$ by comparing with the binary list. The single centered hole is zero, reconstruction makes the folded difference constant on each orbit, and the binary list occupies one unit circuit of length $k$. Changing it requires removing that whole circuit, and the subgroup sums in the reconstruction theorem require replacing it by a unit circuit. There are at most $\varphi(M)$ choices. The same finite-family argument makes these bounds uniform. Restoring signs and applying the even estimate gives $C_t(n)=O_t(N^{s+2})$.

For composite $p=uv$ with odd $u,v>1$, use two blocks of lengths $i,k-i$ with starting weights $v,2^i$ modulo $M$. The two-box identity with $q_1=u,q_2=v$ gives injectivity. Take both lengths at least a fixed constant large enough that $2^i>p$ and $2^iv<M/2$, with $p<M/2$. The folded multiplicity minus its doubling has positive atoms at $[v],[2^i]$ and negative atoms at $[2^iv],[p]$, four distinct classes. After unit dilation the positive atoms determine the dilating unit up to at most four choices by assigning the image of $[v]$, since $v$ is a unit. Then the second positive atom determines $i$. Thus the linearly many lengths and all units give $\gg_p k\varphi(M)$ folded lists. Restoring signs gives $\gg_p 2^kk\varphi(M)$ sets. If $M$ has $a$ distinct prime factors, the $j$-th is at least $2j+1$ as $M$ is odd. Therefore

$$
      M/\varphi(M)\le\prod_{j=1}^a(1+1/(2j))=O(\sqrt{a+1})=O(\sqrt{k}).
$$

Already the elementary inverse halvings give $C_t(n)/N^{s+2}\gg_t\sqrt{k}$ for all large $k$. This recovers the composite obstruction. It uses no assertion about the degree of an exact residual polynomial.

## An exact sum for the normalized error
Write $r=L/M$, $a_j=F_j/(2^{\binom j2}M^j F_0)$, and let $e_j$ be the exceptional term at level $j$ in the same normalization. Then $a_0=1$, $a_1=1+r-1/M+e_1$ and $a_j-a_{j-1}=r(a_{j-1}-a_{j-2})+e_j$ for $j\ge2$. Successive substitution gives the error above the elementary expression as

$$
                  \sum_{i=1}^s e_i\sum_{v=0}^{s-i}r^v .
$$

Each coefficient lies between one and $s$. Since all $e_i$ are nonnegative, the error tends to zero exactly when every one of these finitely many normalized residuals tends to zero. This identifies the precise hypothesis in the asymptotic implication.

## Dependence on the inputs

Divide the exact count by $2^{\binom{s}{2}}M^s C_p(k)$. The elementary part becomes $(L/M)^s+(1-1/M)\sum_{i=0}^{s-1}(L/M)^i$. For fixed $s,p$ this differs from $s+1$ by $O_t(M^{-1})$. The exceptional estimate adds only $O_t(k^A/M)$ after enlarging $A$. This use of fixed $s$ cannot justify an unrestricted growing number of levels.

## Local derivation

[Entry-specific derivation](Derivation.md)

## Uniform weights when the number of levels varies

Keep the odd part $p$ fixed and let $k$ tend to infinity. The number $s=s(k)$ of levels can now be any positive integer. Set $M=2^k+p$. Write $F_j$ for the number of admissible sets of $k+j$ weights modulo $2^j M$. Admissibility means that all subset sums are distinct modulo the indicated modulus. For $j\ge1$ let $E_j$ count those that do not contain the half-modulus and do not have exactly one odd weight. Use $N_j=2^{\binom j2}M^jF_0$, $r=2^k/M$, $e_j=E_j/N_j$ and $a_s=F_s/N_s$. Put $\delta=1-r=p/M$ and define
$$
 S_m=\sum_{v=0}^{m-1}r^v,\qquad
 B_s=1+(r-1/M)S_s,\qquad
 W_s=\sum_{j=1}^s e_j\min\{s-j+1,M/p\}.
$$
The following bounds have absolute constants, independent of the number of levels.
$$
 (1-\exp(-1))W_s\ \le\ a_s-B_s\ \le\ W_s.
$$
Indeed $S_m=(1-r^m)/\delta\le\min\{m,1/\delta\}$. Since $r^m\le\exp(-m\delta)$, concavity on $[0,1]$ and monotonicity on $[1,\infty)$ give
$$
 1-r^m\ge(1-\exp(-1))\min\{m\delta,1\}.
$$
Multiplying the two estimates by $e_j\ge0$ with $m=s-j+1$ and summing proves the bounds, since the exact recurrence for the differences gives $a_s-B_s=\sum_{j=1}^s e_j S_{s-j+1}$. In particular $a_s-B_s=o(s+1)$ if and only if $W_s=o(s+1)$.

This also identifies the contribution of nonstandard terminal sets in the separate fixed-shift derivation. At a positive terminal level $j$, choosing one weight of each binary valuation gives $2^{j(j-1)/2}(M-1)M^{j-1}F_0$ choices after excluding the half-modulus. Each further inverse halving has normalized weight $r$. A terminal at level zero contributes $r^s$, so the total standard contribution is
$$
 r^s+(1-1/M)S_s=1+(r-1/M)S_s=B_s.
$$
Thus $a_s-B_s$ is the number with a nonstandard terminal divided by $N_s$.

If $s\delta\to0$, then $B_s/(s+1)\to1$. Indeed $0\le s-S_s\le\delta s(s-1)/2$ by the geometric sum. In this range $F_s\sim(s+1)N_s$ is equivalent to
$$
 \sum_{j=1}^s(s-j+1)e_j=o(s+1).
$$
If $s\delta\to c$ with $0<c<\infty$, then $s\to\infty$ and $s\log r\to-c$, since $\log(1-\delta)=-\delta+O(\delta^2)$. The ratio $B_s/(s+1)$ tends to $(1-\exp(-c))/c$. When $s\delta\to\infty$, the bound $S_s\le1/\delta$ makes this ratio tend to zero. These limits concern the standard contribution only. The same limits for $a_s/(s+1)$ require exactly the weighted negligibility just proved.

Pointwise convergence of the individual errors is too weak a condition on an abstract recurrence. For instance, take $s=k$, set $e_s=s+1$ and set all earlier errors to zero. Each fixed error eventually vanishes, yet $(a_s-B_s)/(s+1)=1$. This example is a recurrence with nonnegative real inputs. It asserts nothing about the realization of these inputs by sets with distinct subset sums.

## Ordered blocks and the number of prime factors

For fixed odd $p$, write $w=\Omega(p)$ with multiplicities. The directional factorization bounds the odd count by a constant times $2^k\varphi(2^k+p)k^{w-1}$. Ordered blocks attain the same order. The uniform estimate on a growing range of levels is existential and supplies no prescribed growth rate. The upper bound uses the extraction argument and its stated inputs.

[Derivation](Growth.md) / [Combined manuscript](article.tex)

Johnson's odd-shift results already include effective runs and the leading product over prime factors. The even-shift doubling hypothesis concerns a unit in the original modulus. In an even lift a run with zero binary labels starts with a unit only in the odd quotient. See [the attribution and precise references](references.md#odd-and-even-shifts).

## Companion argument

[Two reduction depths for distinct subset sums](Depths.md) / [PDF](Depths.pdf) / [TeX](Depths.tex) / [Program](depths.py) / [Output](depths.txt)

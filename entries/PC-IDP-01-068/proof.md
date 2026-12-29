# A lower bound at shift twelve

The shift-twelve lift templates give a pointwise lower bound by counting a fixed family of orbits.

Each accepted template must extend to arbitrarily long binary strings and remain inequivalent to the others. Sample counts alone do not control the constant term.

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

For $p=3$ put $s=1$. The shift-three count is $F_0=2^{k-1}\varphi(M)$ for sufficiently large $k$. Johnson's shift-six theorem (Zenodo 24756183, Theorem 1) gives $F_1=2^k M\varphi(M)$ for $k+1\ge7$. Subtracting $(2^k+M-1)F_0$ gives $E_1=4F_0$ and $D_1=2$ where both counts apply. For $p=5$, Johnson's shift-five and shift-ten papers (Zenodo 24753738 and 25127093) give $F_0=3\cdot2^{k-1}\varphi(M)$ and $F_1=3\cdot2^k(M+1)\varphi(M)$ for sufficiently large $k$. Thus $E_1=8F_0$ and $D_1=2+2/M$. These cases settle the residual premise in those ranges using the cited inputs. For other even shifts the recurrence requires a separate residual estimate.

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

This follows by squeezing the nonnegative residual sum between the corresponding weighted sum and its multiple by $1-sp/M$. At every level the preceding matrix formula supplies that level's $E_j$ with $L=2^j$ and $n=k+j$. The criterion provides the precise weights a uniform counting estimate must control. This equivalence alone gives no uniform negligibility estimate when $s$ grows.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the deduction

For a lower bound on a constant correction, remove all families already contributing to preceding terms and check pairwise inequivalence of the remaining templates. Unexamined templates can increase the bound only when the remainder counts actual objects. At shift twelve the binary label modulus is four. Fixing parity leaves a common linear system modulo two. The count at one dimension does not establish persistence under an extension.

## Persistent exceptional orbits at shifts eight and twelve

Here exceptional means neither a half-modulus nor exactly one odd weight. Write $L=2^k$. We count actual labelled sets, forgetting their internal order. After folding signs any set in these families has $2^n$ distinct sign choices, since its elements are nonzero, pairwise distinct up to sign and never the half-modulus. The group of units modulo simultaneous negation has size $\varphi(N)/2$.

### Shift eight.

Let $N=8L+8$, $k\ge3$. Start with the powers of two from one through $L/2$. Adjoin $L+a,2L+b,4L+c$ using the following triples of digits:

$$
              001,\ 003,\ 011,\ 012,\ 013,\ 023,\ 112,\ 113,\ 123 .
$$

Each new weight exceeds the sum of all smaller ones, by $b\ge a$ and $c\ge a+b$. The total is $8L-1+a+b+c<N$. Thus there is no modular collision. Every triple supplies at least one further odd element and $c<4$ excludes the half-modulus.

If a unit maps one folded list to another, orient it so its value on one is a positive representative in the target list. Apart from one, $L+1$ cannot be a unit. The remaining possibilities are $2L+1$, $4L+1$ and $4L+3$. The double of $4L+1$ folds to six, which is absent. The double of $2L+1$ is $4L+2$, forcing $b=1,c=2$ in the target. This unit is an involution since $(2L+1)^2-1=4L(L+1)$ is divisible by $N$. It fixes each of the two resulting lists, $012$ and $112$, after folding. It swaps one with $2L+1$ and two with $4L+2$. Multiples of four are unchanged up to sign, and $L+1$ is fixed.

The remaining unit $4L+3=N/2-1$ fixes every even value up to sign and maps each odd folded $x$ to $N/2-x$. If $a=1$ in the target, the inverse image includes $3L+3$, outside every list. If $b=1$ the inverse image includes $2L+3$, likewise excluded. This leaves $003$ and $023$, both fixed. Hence no two listed orbits coincide. Four stabilizers have order two, and five have order one. Their signed contribution is exactly

$$
             2^{k+3}\,2\varphi(L+1)(5+4/2)=112 L\varphi(L+1).
$$

This proves a lower bound for the full residual and does not assume that every exceptional set occurs here.

### Shift twelve.

For $N=4L+12$, $k\ge4$, use the same low powers and adjoin $L+a,2L+b$, where $0\le a\le b\le5$ and at least one is odd. Again strict dominance, total less than $N$, parity and the upper cutoff give exceptional injective lists. There are fifteen pairs since $21-6=15$.

An oriented unit carrying one folded list to another again belongs to the target. If it equals $L+a$ with odd $a$, the value $a=3$ is impossible by a common factor with $N$. For $a=1,5$ its quadruple folds to eight. Repeated doubling gives $L$ as the folded image of $L/2$, absent because the target has odd $a$. If it equals $2L+b$ with odd $b$, its double folds to $12-2b$. Neither ten nor six occurs. Thus $b=5$ and the only nonidentity possibility is $N/2-1$. This swaps one and $2L+5$. It preserves $L+a$ up to sign for even $a$, and replaces odd $a$ by $6-a$. The pairs $(1,5)$ and $(5,5)$ coincide in the quotient. Four of the remaining lists have stabilizer two, namely $b=5$ with $a=0,2,3,4$. All other stabilizers are trivial. There are therefore fourteen orbits and their signed contribution is

$$
             2^{k+2}\varphi(L+3)(10+4/2)=48L\varphi(L+3).
$$

This is a constant contribution in the normalization by $L\varphi(L+3)$. Adding a putative linear family requires proving disjointness from these orbits. No intercept for an unknown polynomial is inferred from a pointwise bound alone.

## A unit run with zero binary labels

Fix $R=2^s$ with $s\ge1$, $p$ positive and odd, $t=Rp$, $n=k+s$, $M=2^k+p$ and $N=RM$. We count unordered lists of $n$ residues with all subset sums distinct, including the empty sum. An exceptional list omits $N/2$ and has at least two odd weights. Write weights in $\mathbb Z/M\times\mathbb Z/R$ using the two residue maps. The second coordinate is the label. For every fixed $m$ and all sufficiently large $k$, every exceptional list contains, after independent sign changes and scaling the first coordinate by a unit,

$$
                         (2^i,0),\qquad 0\le i<m.
$$

Changing a sign translates the subset sums. The conclusion concerns the original group, including the labels. We give the details because a run after projection alone is insufficient.

### Two bounds on logarithms.

Use uniform probability on a finite cyclic group and counting measure for its Fourier coefficients. In this proof write $e(x)=\exp(2\pi i x)$. For a sum $f$ of at most $t$ distinct characters whose largest coefficient has modulus one, suppose each quotient of two distinct characters has order at least $P$. Then for $0<\epsilon<1$,

$$
   \Pr(|f|<\epsilon)\ll_t\epsilon^\alpha+P^{-\alpha},
               \qquad \alpha=4^{1-t}.
$$

A single term is immediate. Otherwise choose a character with largest coefficient and a different character $\chi$. In $f(x+y)-\chi(y)f(x)$ the latter cancels, and the former has coefficient at least $\sqrt\epsilon$ in modulus except for $O(\sqrt\epsilon+1/P)$ of the shifts $y$, by counting equally spaced points on an arc. If both original values are small the difference has modulus below $2\epsilon$. Normalize by its largest coefficient and use induction at $2\sqrt\epsilon$, using the trivial bound if necessary. Averaging over $x,y$ bounds the square of the desired probability. Taking the square root gives the claimed exponent. Write $\log_*$ for the logarithm with value zero at a zero argument. If nonzero values have negative logarithm at most $A$, integration against $2u\,du$ at $\epsilon=\exp(-u)$ gives

$$
       \|\log_*|f|\|_2^2\ll_t1+A^2 P^{-\alpha}.
$$


For $Y$ uniform among $d$th roots, $d\mid N$, $\xi^N=1$ and $H<d/2$ one has

$$
 \left\|\log_*|1-\xi Y|+\Re\sum_{j=1}^{H}(\xi Y)^j/j\right\|_2
       \ll H^{-1/2}+\log(2N)/\sqrt d .
$$

Replace $\xi$ by $\rho\xi$ with $\rho=1-N^{-4}$. The change is $O(N^{-3})$ off the possible zero and $4\log N$ there. Expand the regularized logarithm. Removing the radial weight in the first $H$ terms costs at most $H/N^4$. Orthogonality up to $d$ bounds the next part by $H^{-1/2}$. The block from $jd+1$ to $(j+1)d$ has norm at most $\rho^{jd}/(j\sqrt d)$ for $j\ge1$. Summing proves the estimate.

### Boundedly many projected intervals.

Let $x_i$ denote weights modulo $M$. On $M$th roots put $F(z)=\log|\prod_i(1+z^{x_i})|$. Away from $1$ this is the logarithm of the modulus of the sum over the $t$ missing points, which never vanishes since $M$ is odd. At $1$ the change from the hole sum costs $O_t(n/\sqrt M)$ in norm. Fix an integer $B>8/\alpha$. Restrict the characters of the holes successively to the kernel of any nontrivial quotient of order below $n^B$ until none remains. Each restriction merges two characters, so the final subgroup has order $d\ge M/n^{Bt}$. On each coset merge equal restrictions and divide by the largest coefficient modulus, at most $t$. The normalized negative logarithm is at most $O_t(n^2)$ since all nonzero factors have modulus at least $2/M$ away from $1$. The first bound gives a bounded norm after removal of coset means. Those means contribute only frequencies divisible by $d$. Consequently the Fourier energy of $F$ on unit frequencies is $O_t(1)$.

On the group of units modulo $M$ folded by simultaneous identification of $x$ and $-x$, let $\lambda$ count projected unit weights and $V=2_*\lambda-\lambda$, where $2_*$ denotes pushforward by doubling. Put $b=1+\|V\|_1$ and $H=b^4$. For the following convolutions omit integers not coprime to $M$ and fold their residues. Set

$$
             A=\sum_{j\le H}'\delta_j/j,\qquad
             C=\sum_{j\le H}'\mu(j)\delta_j/j .
$$

Nonunit factors have no unit frequencies. For unit factors use the difference of the logarithms at $1-z^{2x}$ and $1-z^x$, restoring $\log 2$ at $1$. The second bound applied to the combined signed multiplicities gives

$$
          \|V*A\|_2\ll_t 1+b(H^{-1/2}+n/\sqrt M)+n/\sqrt M=O_t(1).
$$

Indeed the coefficient at a unit frequency is $-1/2$ times the folded convolution up to the truncation error. Since $b\le 2n+1$, we have $2H^2<M$ eventually. Products up to $H^2$ do not alias and Mobius inversion is exact up to $H$. Thus

$$
 \|A*C-\delta_1\|_2^2\le\sum_{j>H}\tau(j)^2/j^2\ll(1+\log H)^3/H .
$$

Here $\tau$ counts divisors. On prime powers $\tau^2$ is bounded by the ordered four-factor count, whose sum up to $x$ is at most $x(1+\log x)^3$ by three harmonic sums. Sum over dyadic intervals. Convolving and using integrality now gives

$$
 \sqrt{b-1}\le\|V\|_2\ll_t 1+\log H+b(1+\log H)^{3/2}/\sqrt H.
$$

Hence $b$ is bounded in terms of $t$.

On each doubling orbit split the integer multiplicities into intervals at their upward jumps, first removing complete layers. There are boundedly many jumps counted with multiplicity. A full orbit has length at least $\log_2(M-1)$, so there are boundedly many complete layers as well. Each odd prime $\ell\mid M$ divides at most $\log_2 t$ weights. In fact take the norm of the subset-sum product at a primitive $\ell$th root, where the absolute value at each conjugate is at most $t$. Each divisible weight contributes $2^{\ell-1}$ and the other factors have nonzero integer norm. The number of distinct primes dividing $M$ is $O(n/\log n)$ by the factorial lower bound for their product. Thus $n-O_t(n/\log n)$ weights are covered by at most $r_0=O_t(1)$ projected intervals $[2^i x_P]$, $0\le i<l_P$. Give each occurrence its own position.

### A smaller grid for the phases.

Starting again at $d=M$, if a weight or a difference of holes has additive order $a$ with $1<a<n^B$ modulo $d$, replace $d$ by $d/a$. This merges holes or makes a new weight zero. For $d>t$ there is a full residue fiber, so if $z$ weights vanish then $2^z$ divides $N/d$ by counting the subsets in that fiber. Thus $z\le s$. At most $t+s$ steps are possible, since even that many leave $d>t$ eventually. Put $C_0=B(t+s)$ and $Q=N/d$. Then $d\ge M n^{-C_0}$ and $Q\le R n^{C_0}$. At most $O_t(\log n)$ extra weights are units modulo $d$ but nonunits modulo $M$, by the prime bound applied to the prime divisors of $M/d$.

For each unit $a$ modulo $Q$ choose one representative. On $Y^d=1$ put $Z=e(a/N)Y$ and

$$
                 F_a(Y)=\sum_w\log_*|1+Z^w|.
$$

The product equals minus the sum over holes, since $Z\ne1$. Some $Z$ in this coset is primitive by choosing the exponent coprime also to the remaining primes of $N$. At that point no weight gives a vanishing factor because the half-modulus is absent. On merging terms of the hole sum the largest coefficient modulus is between $(2/N)^n/t$ and $t$. Away from zeros the normalized negative logarithm is $O_t(n^2)$, so the first bound applies. Constant factors never vanish. Nonconstant factors vanish on a combined fraction at most $n^{1-B}$, where the total of individual logarithms and the normalizing logarithm are each $O_t(n^2)$. It follows that $\|F_a-\mathbb E F_a\|_2\ll_t1$ uniformly.

### Source positions suffice.

Take $H=n^6$, $T=\lfloor\log_2 H\rfloor$ and

$$
             W=\lceil(C_0+6r_0+s+10)\log_2 n\rceil.
$$

Trim $W$ positions from both ends of every projected interval, exhausting short intervals. Among positions equal after folding modulo $d$, retain one. Indeed, orient equal positions identically. If their multiplicities are $m_x$, selecting $\lfloor m_x/2\rfloor$ weights at each position yields subsets in one fiber. Hence $\prod_x\binom{m_x}{\lfloor m_x/2\rfloor}\le Q$, costing only $O_t(\log n)$ deletions since each factor is at least $2^{\lfloor m_x/2\rfloor}$. In every interval the retained set $I_P$ is a union of $O_t(\log n)$ intervals. Keep all weights in the Fourier sum.

Consider relations

$$
 h x_P=\sigma 2^\delta x_{P'}\pmod d,\quad
 h\le H\ \text{positive odd},\quad \sigma=\pm1,\quad |\delta|\le n+T .
$$

There are boundedly many per ordered pair. Partition the shifts into boundedly many ranges of diameter $k/2$ or less. Two relations in one range imply $h=\pm 2^{|\delta-\delta'|}h'$ or its reverse as integers since $H(1+2^{k/2})<d$. Oddness forces identical relations. For $h>1$ draw edges from retained $(P,i)$ to retained $(P',i+\delta)$. A directed path cannot revisit an interval. Between the first repetition the product of at most $r_0$ odd factors greater than one would be congruent to $\pm2^{i'-i}$ for positions in that interval. Clearing negative powers gives an integer equality since $H^{r_0}2^{n-2W}+1<d$. This is impossible. Depth and outdegree are bounded, so a positive fraction of retained positions have no incoming edge, by covering all vertices by the descendants of such sources. On each interval the sources form $O_t(\log n)$ intervals, by subtracting the boundedly many translates of retained sets.

Orient the weights on retained positions by $w_{P,i}\equiv 2^i x_P\bmod d$. Write $\xi_{P,i}=e(aw_{P,i}/N)$ there and zero elsewhere. Expand the unit factors of $F_a$ to $H$ by the second bound with phase $-\xi$. The aggregate norm error is $O(nH^{-1/2}+n^2/\sqrt d)=o(1)$. Nonunit factors give no unit frequency. Twice the coefficient at a retained source frequency $2^j x_{P'}$ has main term

$$
       D_{P',j}=\xi_{P',j}-\sum_{v=1}^T 2^{-v}\xi_{P',j-v}^{2^v}.
$$

Indeed the harmonics with absolute index $2^v h$ in a relation come from positions $j-\delta-v$, with sign positive for $v=0$ and negative otherwise, conjugated for $\sigma=-1$. If $j-\delta$ is retained, $h>1$ is excluded by the source condition and $h=1$ identifies the target itself by folded distinctness. Otherwise a contributing position $j-\delta$ lies in $[0,l_P+T)$ outside $I_P$. There are only $O_t(\log n)$ such positions, each costing at most $2/h$ per relation. The $O_t(\log n)$ unused unit weights can each be treated as a singleton interval. The same shift bound and geometric sum give bounded total cost per singleton. Thus on sources the other truncated contributions $E$ have $\|E\|_1\ll_t\log n$. Parseval gives $\|D+E\|_2\ll_t1$. Taking the inner product with $D$ and using $|D|\le2$ gives $\|D\|_2^2\ll_t\log n$.

When a predecessor is missing, $|D|\ge1/2$. If it is present but doubling fails modulo $N$, then

$$
 \Re(\overline{\xi_{P,j}}D_{P,j})\ge
 \tfrac12(1-\cos(2\pi a(w_{P,j}-2w_{P,j-1})/N)).
$$

The difference has order $u>1$ dividing $Q$. Averaging over units modulo $Q$ gives mean cosine $\mu(u)/\varphi(u)\le1/2$, by inclusion and exclusion on the primitive $u$th roots. Thus the mean square cost at each failure is at least $1/16$. There are only $O_t(\log n)$ failures. Splitting the source intervals there leaves a genuine run of length at least a constant times $n/\log n$. Its first coordinates are units modulo $M$ by construction. Discarding the first $s$ positions kills all labels. This proves the assertion.

## From marked runs to a finite recurrence

Continue with $R=2^s$, $t=Rp$, $M=2^k+p$, $N=RM$, $n=k+s$. Fix $m$ with $W=2^m>100R^2p$ and put $h=k-m$, $D=2^h$. Designate a run of $m$ terms as in the preceding proof, called the mark. We count folded lists, identifying a weight with its negative, while retaining its full pair of coordinates.

### Integer rows.

For large $k$ every label valuation $0,\ldots,s-1$ occurs. If valuation $a-1$ were absent, the product of subset-sum factors at a primitive $2^a$th root would be nonzero. Each factor has norm at least two since $\Phi_{2^b}(-1)=2$ for $b\ge2$, and a trivial phase gives the factor two itself. The product norm would be at least $2^n$ but at most $t^{\varphi(2^a)}$ by the holes. Thus each nontrivial label character annihilates the product. Every row of fixed label has $2^k$ sums and $p$ holes. Deleting any one odd label still permits every label, by taking one item of each valuation and comparing the least differing valuation.

Remove the mark. In each row the $D$ remaining subset sums are starts of disjoint cyclic intervals of length $W$ in $\mathbb Z/M$. Two starts at distance $j$ steps along this cyclic order differ by $jW+q$ for $0\le q\le p$. Multiplication by $D$ gives $-pj+Dq$ modulo $M$, of absolute value at most $pD$. Fix an odd-labeled remaining weight with scaled first coordinate $x$ and label $b$. For each label $\beta$ choose a scaled start $t_\beta$ avoiding that weight, with $t_0=0$. Then

$$
 t_{\beta+b}-t_\beta=x+e_\beta\bmod M,\qquad |e_\beta|\le pD.
$$

Adding around all $R$ labels gives $|Rx|_M\le RpD$, where $|\,\cdot\,|_M$ denotes distance from $M\mathbb Z$. Summing up to any label and using the within-row bound shows that each unscaled start $y$ satisfies $|RDy|_M\le3R^2pD$. Since three times this bound is below $M$, centered representatives add as integers when adding disjoint subsets. Orient the remaining weights so the centered representatives $v_i$ of $RD$ times their first coordinates are nonnegative. For $v_i=0$ take $0<\beta_i<R/2$, possible since zero and the half-modulus are absent. The same bound after orientation yields $\sum v_i\le3R^2pD$.

Let $S_\beta$ be the integer subset sums in row $\beta$. Consecutive starts now satisfy $v'=v-Rp+RDq$ as integers since the difference between the two sides is smaller in modulus than $M$. The step $-Rp$ has order $D$ modulo $RD$. Thus every row represents one residue class modulo $R$ exactly once modulo $RD$, and $S_\beta+RD\mathbb N_0$ is closed under addition of $Rp$. The class is $c\beta\bmod R$ for a unique $c$ by comparing representatives with and without the chosen odd weight and starting at zero.

Conversely suppose these two row conditions hold for oriented weights satisfying the valuation, parity and total length bounds. Put $P_\beta(T)=\sum_{v\in S_\beta}T^v$. The series $P_\beta/(1-T^{RD})$ has coefficients zero or one and is eventually the indicator of one residue class modulo $R$. Closure implies

$$
 (1-T^{Rp})P_\beta=(1-T^{RD})H_\beta
$$

with $H_\beta$ a polynomial of zeros and ones, and $H_\beta(1)=p$ by taking the limit. Read back the first coordinates as $v_i/(RD)$ modulo $M$. At nontrivial $M$th roots, multiplying $P_\beta$ by the mark sum $\sum_{j=0}^{W-1}T^{jRD}$ gives $-T^{-Rp}H_\beta$, since $RDW\equiv-Rp\bmod M$ and $Rp$ is coprime to $M$. At one the two nonnegative lists together have $DW+p=M$ terms. Fourier inversion gives exactly one occurrence of each residue in their union. Thus the restored lists are collision free. The bound on total length makes orientation reversible.

### Successive quotients.

Let

$$
 H(r,c)=\{(u,b)\in\mathbb Z\times\mathbb Z/r:u\equiv cb\bmod r\},
 \quad K_0=H(R,c),\qquad K_*=\mathbb Z(RD,0).
$$

The first row condition gives a unique subset decomposition of $K_0/K_*$. The following rank-two case of the Hajos factorization principle suffices. In any nontrivial finite abelian two-group of rank at most two with a unique subset decomposition there is a weight of order two. For a cyclic group a faithful character forces this. In rank two suppose instead the orders are $2^{e_i}\ge4$. Three quarters of all characters are nontrivial on $G[2]$, the subgroup killed by two. Each must send some weight to $-1$ by the product identity. The fraction of all characters doing this for weight $i$ while nontrivial on $G[2]$ is $2^{-e_i}-2^{1-e_i}/4$, since passing to $G/G[2]$ halves its order. Thus $\sum_i2^{-e_i}\ge3/2$. But the number $N_j$ with $e_i\le j$ is at most $\log_2|G[2^j]|\le2j$ by subset injectivity, with strict inequality for large $j$. Hence

$$
             \sum_i2^{-e_i}=\sum_{j\ge2}N_j2^{-j-1}<3/2,
$$

a contradiction. Quotient out an order-two weight and repeat. Reading the resulting chain in reverse gives successive index-two subgroups, at each step removing the unique remaining weight outside the next subgroup. Any such first choice works because the other weights fill that subgroup uniquely.

At depth $i$ with label image of size $r$, the subgroup consists of $(2^iu,(R/r)b)$ for $(u,b)\in H(r,c_i)$. Indeed the kernel of the label map is generated by $(2^ir,0)$ by the index. Multiplying by $r$ proves that the length is divisible by $2^i$, and after this division its residue modulo $r$ is additive in the current label. Write $c_i$ in $[0,r)$. The only two step types preserve or halve $r$.

An $A$ step preserves $r$ and chooses $2c'\equiv c_i\bmod r$. For $r>1$ this requires even $c_i$ and gives $c'=c_i/2+\epsilon r/2$ for $\epsilon=0,1$, denoted $A_\epsilon$. For $r=1$ use only $A_0$ with $c'=0$. The quotient bit and coordinate change on its kernel are

$$
        \rho(u,b)=(u-2c'b)/r\bmod 2,\qquad \pi(u,b)=(u/2,b).
$$

A $B$ step requires $r>1$ and takes $r'=r/2$, $c'=c_i\bmod r'$, $\rho(u,b)=b\bmod2$ and $\pi(u,b)=(u/2,b/2)$ on the kernel. There are $h$ steps of type $A$ and $s$ of type $B$. Each chosen weight $w=(u,b)$ in current coordinates satisfies $\rho(w)=1$, $u\ge0$ and, when $u=0$, $0<2b<r$.

### Tracking closure.

Start with the single required translation $(Rp,0)$. A translation $\tau$ must preserve the remaining sums enlarged by nonnegative multiples of the period. For each possible source bit the target bit is forced. Consequently replace each requirement by the following two, retaining multiplicities,

$$
 \begin{array}{c|cc}
 \rho(\tau)=0&\pi(\tau)&\pi(\tau)\\
 \rho(\tau)=1&\pi(\tau-w)&\pi(\tau+w).
 \end{array}
$$

Delete $(0,0)$. Reject negative lengths and zero length with nonzero label. Indeed the zero-length subset support would be invariant under a nonzero label translation and hence have zero sum at the primitive label character. Its product is nonzero since no zero-length weight has label $r/2$, and those subset labels are distinct. At termination the enlarged set in final coordinates is $\mathbb N_0$, so all remaining translations work.

At every step some requirement has bit one. Retaining trivial requirements temporarily, the table consists of the original translation plus each possible old prefix minus its uniquely determined new prefix, in current coordinates. This follows inductively from the update. If no bit flipped, selection of that position would be unchanged by translation by $(Rp,0)$, which generates the whole zero-label subgroup modulo $K_*$. Its selection would depend only on the original label. The label support $U$ after deleting the position and its translate by that label would partition the label group. Thus $|U|=R/2$. If all valuations remain, this is impossible. Otherwise the removed position was unique at some positive valuation, since there are at least two odd labels. One item of each remaining valuation already gives $R/2$ labels, hence all of $U$. A spare odd label sends that support into itself, forcing the full group. This proves the assertion.

The positive lengths of the requirements always sum to $t$ by the update. Thus $u$ is bounded by the least length with bit one, at most $t$. The original lengths sum to less than $t\,2^{h+s}=R^2pD$, supplying the needed bound. This also gives finite states.

### A unique path.

Use the first available subgroup in the order $B,A_0,A_1$. The first step cannot be $B$ for an exceptional list and thus $c$ is even. A subgroup is available exactly when one remaining weight lies outside it, subject to the step budgets. The reverse local test is as follows. After $A$ allow an immediate $B$ only after $A_0$ with odd chosen label. After $B$ impose no extra restriction. To verify it, let $o$ be the number of odd labels left after $A$ with $r>1$. Then $o\ge1$ since the subgroup still projects onto the labels. The other $A$ bit differs by the parity of the label. If the removed label is even, the other $A$ has at least two outside and $B$ was available exactly for $o=1$. If it is odd, $B$ was unavailable and the other $A$ was available exactly for $o=1$. A canonical suffix starts with $B$ exactly when $o=1$. This proves the local test by backward induction. While an $A$ step remains, both potential $A$ kernels contain the final period, so no period restriction was lost. When none remains only $B$ is possible. In reverse the initial priority restriction excludes a unique odd label and the $B$ steps supply every valuation. The original choice of $c$ is determined by an odd weight. Therefore each marked, normalized, folded list occurs exactly once. Distinct weight choices leading to the same state must retain their multiplicity.

## Polynomial counts, stabilizers and exact degrees

Let $E$ denote the exceptional count divided by $2^{n-1}\varphi(M)$, and $C$ its number of orbits under independent signs and unit multiplication. For a label unit $\alpha$ of square one let $E^\alpha$ have the same normalization as $E$ but require the folded list to be fixed by $(1,\alpha)$. Thus $E=E^1$.

### The label span.

Write $G_i=K_i/K_*$ and let $T_i$ be the subgroup generated by the current requirements in original coordinates. Let $P$ be the zero-label subgroup of $G_0$. For the emitted weights $w_i$ in original coordinates,

$$
 T_{i+1}=(T_i+\langle w_i\rangle)\cap G_{i+1},\qquad
 T_i=(P+\langle w_0,\ldots,w_{i-1}\rangle)\cap G_i .
$$

An active requirement gives both $\tau-w_i$ and $\tau+w_i$, hence $2w_i$. Reducing other generators to quotient bit zero proves the first equality. Since $T_0=P$ and $w_i\in G_i$, induction gives the second. If the first and last nonzero labels occur at $j,l$, then $T_i$ has nonzero label image for $j<i\le l$. Indeed both groups being intersected have nonzero image, their images contain the same unique element of order two, and the first group contains the kernel.

The number of positive requirements never decreases. Equality occurs only if every requirement is active and equals the weight, because a surviving zero-length child must be trivial. In original coordinates all surviving labels then double. Step $j$ must strictly increase the number, as the incoming labels are zero. Any $s$ successive equalities annihilate the labels, which is impossible before the last labeled weight has been processed. There are at most $t-1$ increases. In particular $l-j+1\le st$ and the lengths of labeled weights are $2^j\lambda_i$ with $0\le\lambda_i\le t2^{st}$. Some such length is positive because a label $R/2$ occurs and cannot have length zero.

### The first coordinate of a stabilizer.

Suppose $(u,\alpha)$ stabilizes a folded list. On the positive labeled lengths, $u\lambda_i\equiv\pm\lambda_{\sigma(i)}\pmod M$ for a permutation $\sigma$. Cross products are bounded independently of $k$, so all signed ratios are equal over the rationals for large $k$. Permutation forces this common ratio to be $\pm1$. Thus $u=\pm1$ modulo $Q=M/\gcd(M,\{\lambda_i\})\ge M/t$, since each positive $\lambda_i$ is a power of two times an integer at most $t$.

For this argument alone enlarge $m$ so $2^m>4t^2$ and $m>2\lceil\log_2(2t)\rceil+2$. Multiply zero-label representatives in the first coordinate by $D$. An ordinary position emitted by step $A$ after $a$ previous $A$ steps has label zero, $u_i=r d$ with $d$ odd in the step coordinates, and gives representative $2^a d$ since $2^i r=R2^a$. These values are below $tD<Q/2$. The mark gives $D,2D,\ldots,2^{m-1}D$, of which at most $\lceil\log_2(2t)\rceil$ are at least $Q/2$. Some mark below $Q/2$ must map to a representative below $Q/2$. The two coincide as positive integers since they agree up to sign modulo $Q$. That mark is a unit, so $u=\pm1$ modulo $M$ itself. This conclusion concerns the list and is independent of the mark used for counting.

### The label stabilizer.

Quotient by simultaneous negation to set $u=1$. The remaining group $H$ is a subgroup of the units modulo $R$. Its order is at most two when $s\le2$. Otherwise the roots of $x^2=1$ are $1,-1,\tau,-\tau$ with $\tau=1+R/2$, by the valuations of the consecutive even numbers $x-1,x+1$. An element $\alpha$ of order four would square to $\tau$ since odd squares are one modulo four. An odd label $b$ would give four distinct folded weights of equal length with labels $\alpha^i b$, $0\le i<4$, reorienting zero lengths if needed. The relation $b+\alpha^3b=\alpha b+\alpha^2b$ modulo $R$ contradicts injectivity. Thus all elements have square one.

If $|H|>2$, it contains both $-1$ and $\tau$. A positive length with odd label $b$ yields the four labels $b,-b,\tau b,-\tau b$ at that length and two equal pair sums. Hence every odd label is of length zero. Take two distinct such items with labels $b,\tau b$, reorienting as needed. Their difference gives $R/2$. For $a=s-2,\ldots,1$ in descending order, any positive length with label $z$ of valuation $a$ also has a partner with label $-z$. Their difference gives $2z$. The initial difference and the zero-length items already selected at higher valuations represent every multiple of $2^{a+1}$ by successive bit choices. This would give a collision, so select a zero-length item of valuation $a$. This produces $s$ zero-length items, whose distinct subset labels must fill the label group. Their product at the primitive label character cannot vanish because zero-length items of label $R/2$ are forbidden. This contradiction proves $|H|\le2$.

### Removing the mark.

For each of the $h$ steps of type $A$ record the odd multiplier $d=u_i/r$ if the label is zero, and a blank otherwise. Ignore $B$ steps. Append $m$ ones for the designated mark. The $k$ positions now describe all zero-label weights after multiplication by $D$. An ordinary representative and its double are below $M/2$. By their distinct valuations a doubling can go only to the next position with the same multiplier. The last marked double folds to $p$. Each run of $m$ terms starts at a unit, since a prime divisor of $M$ cannot divide all $m$ terms by the norm bound above. Thus the number of marks is exactly $k-b$ where $b$ counts positions at which the current run length is below $m$. Start with $m-1$ virtual copies of $p$ to account for crossing the last position. Reset to length zero on a blank and cap the length at $m$. A mark cannot be counted twice at one endpoint since doubling is bijective on the folded odd quotient.

There are $\varphi(M)/2$ choices of a folded unit start in the unnormalized group. Multiplying by a representative inverse is bijective for a fixed choice of representative. There are $2^n$ independent sign choices, since there are neither opposite pairs nor weights fixed by negation. Dividing by the number of marks, each normalized marked input contributes $1/(k-b)$ to $E$. The same holds for $E^\alpha$ since scaling commutes with the label action. An orbit contributes $\varphi(R)/|H|$ to $E^\alpha$ if $\alpha\in H$ and zero otherwise. Therefore

$$
 E=E^1,\qquad C=\frac{1}{\varphi(R)}\sum_{\alpha^2=1\bmod R}E^\alpha .
$$


To test fixedness keep a set of unmatched partners in the present length scale but with original labels. Remove a requested weight when read. Otherwise request its image under $\alpha$ unless it fixes itself, folding the image label if the length is zero. Before continuing, pending lengths must be even and pending labels must lie in the next label image. Halve those lengths. This test is exact since the action is an involution, the items are distinct and marked items are fixed. At termination require an empty set. All stored lengths are at most $t$.

### Contraction of loops.

Keep the current quotient, translations, permission for a $B$ step, run memory and pending partners as a state. Both $r$ and the number of requirements are constant on every directed cycle, so only $A$ steps occur and all requirements equal the emitted weight. Repeated doubling forces their labels to be zero on a cycle. The relation $c_i=2c_{i+1}\bmod r$ forces $c_i=0$ there. Thus one repeatedly emits $(rd,0)$ by $A_0$, with $d$ odd and $d\mid p$ since the number of requirements is $t/(rd)$. Permission is then fixed. Positive pending lengths cannot return under halving, new partners are never requested on these steps and the run memory is saturated. Consequently the only cycles are single self-loops, at most one per state, with no loss of a mark.

Contract the self-loops. For each accepting path in the remaining finite acyclic graph let $K=m+\#A$ and $g$ be the number of states with a loop visited, including a possible final state. Add the losses from the $m$ appended ones when computing $b$. A path with $g=0$ affects only $k=K$. Otherwise its contribution for $k\ge K$ is

$$
               \frac{1}{k-b}\binom{k-K+g-1}{g-1},
$$

by distributing the $k-K$ loop steps among the $g$ states. At fixed $b,\alpha$ the sum is an integer for all large $k$, since $b$ is determined by the number of marks and each actual orbit contributes an integer. Divide the total numerator polynomial by $k-b$. The quotient takes values with bounded denominators on integers and the remainder term tends to zero. Hence the remainder vanishes identically. This proves eventual polynomiality with rational coefficients, including when no path survives. It explains why retaining the mark denominator is essential.

### Upper bounds on the degree.

At a loop the translation labels vanish. Hence it occurs before all nonzero labels or after them, with $r=R$ or $1$ respectively, by the label span argument and the fact that every $B$ step emits a nonzero original label. Translation updates are additive on multisets. Thus the multiplicity $t/(rd)$ of one loop divides the multiplicity at any subsequent loop. In particular successive odd multipliers form a divisibility chain. With $r$ unchanged, staying at the same multiplier would preclude any increase in requirement count. All intervening steps would emit the same zero-label item in local coordinates. Since $c_i=0$ follows by backward iteration from the second loop, all these steps would be the same loop with unchanged memory. Thus the multiplier strictly decreases between distinct loops on each side. The possible change from $R$ to $1$ adds at most one step to the chain, giving $g\le\Omega(p)+2$, where $\Omega$ counts prime factors with repetitions. The degree is at most $\Omega(p)$ after division.

For $R=2$ the multiplier must also drop across the change of $r$. Otherwise each group of identical copies of a requirement $(2d,0)$ must end as exactly two copies of $(d,0)$. Before the first nonzero label the count per initial copy cannot grow and then grow again at that label. With no previous increase all requirements are still $(2d,0)$. A $B$ step would have no active requirement. An $A$ step with nonzero label and length $u$ must have $0<u<2d$, since a zero-length label one is forbidden and $u=2d$ produces an inadmissible zero translation. It creates two different positive lengths $(2d\pm u)/2$. The next step cannot preserve their count as equality requires all entries to be identical, yet at least the $B$ step remains. This contradiction gives $g\le\Omega(p)+1$. For $p=1$ the resulting negative degree forces the zero polynomial.

### Sharpness.

We exhibit paths for $E^1$. At $r=1$ a loop with odd multiplier $qd$, where $q$ is an odd prime, can reach the loop with multiplier $d$ by always choosing length $d$. In units of $d$ an even length splits into equal halves and an odd length splits into its two nearest halves, discarding zeros. Starting with one copy of $q$, the total remains odd so an active requirement always exists. The largest length above one strictly decreases until only ones remain. Extra repetitions saturate the run memory.

For $R=2$ and $p=qd$, start at $c=0$ and repeat $(2p,0)$ until the loop is reached. Then choose $A_0$ with $(2d,1)$, giving requirements $((q-1)d,1)$ and $((q+1)d,1)$. The allowed $B$ step with $((q-1)d,1)$ leaves positive lengths $(q-1)d,qd,d$ at $r=1$. Choosing $d$ repeatedly keeps a copy of $d$ and reaches its loop. Descend through all remaining prime factors as above. This realizes $g=\Omega(p)+1$.

For $R\ge4$ first take $p=1$. The weights $2^i$ for $0\le i\le n-2$ together with $2^{n-1}+1$ are exceptional. Each exceeds the sum of the earlier weights in increasing order, the total is $2^n<N$ and the largest is below $N/2$. Hence $E$ is eventually positive. Since $g\le2$ and the sum is polynomial, some path must have two loops, one at each value of $r$. For general odd $p$ use the same mark length $m$ in this argument and multiply all local lengths of that path by $p$, replacing each $c_i$ by $pc_i\bmod r$. In fact $c_i$ may change representative, so the priority choice between $A_0$ and $A_1$ needs care. The following argument avoids assuming that their order is invariant.

In the $p=1$ construction take arbitrarily many ordinary repetitions at both loop states. Scale all original lengths and requirements by $p$ and leave labels unchanged. This preserves unique decomposition modulo $RD$ because $p$ is odd, and preserves closure on integer rows by scaling the nonnegative period multiples in each containment. The two long blocks have multiplier $p$. To see that canonical ordering still supplies both loops, the initial zero-label block with multiplier one in the unscaled list has $c=0$ and all later lengths divisible by the corresponding powers of two. Scaling preserves the indicated chain, though it can interchange the names of the two $A$ kernels. On that initial block $B$ cannot be taken since at least two odd labels remain. At a zero-label removal the other $A$ kernel has at least one further outside weight of odd label. Thus the initial steps are forced. The final block consists of zero-label items of lengths $pR2^a$ at consecutive ordinary positions $a$ after the labeled part. There the label image is trivial. To see that changes of order in the middle cannot consume this block early, take its first $A$ index to be $a_0$. For any step after $a<a_0$ previous $A$ steps, its first item and all later ones lie in both $A$ kernels because their lengths are divisible by $2R2^a$, and also in the $B$ kernel. At $a=a_0$ there are only as many $A$ steps left as items in the final block. No such item can be removed by $B$. Thus the rest of the steps of type $A$ must emit these items in order. The first and last labeled positions are at bounded distance by the span estimate, so after at most a bounded loss the final block consists of consecutive $A$ steps with $r=1$. Long repetitions in a finite graph force its loop with multiplier $p$. Appending the preceding prime descents gives $g=\Omega(p)+2$. The length and mark bounds above are valid since $m$ was chosen for the larger shift.

Each maximal path has positive leading coefficient, so cancellation at that degree is impossible. The degree of $E$ is $\Omega(p)-1$ for $s=1,p>1$ and $\Omega(p)$ for $s\ge2$. The inequalities $E/\varphi(R)\le C\le2E/\varphi(R)$ give the same degrees for the orbit count. For $p=1$ a concrete finite table description follows as well. Choose the mark to end at the end of a long zero-label run. There is no complete cycle of such weights, since the folded order of two modulo $2^k+1$ is $k$, and $k$ zero-label items would leave just $s$ labels, one of each valuation, contrary to the two odd labels. Thus the first $A$ position cannot carry multiplier one as it would extend the mark. That is the only possible initial ordinary multiplier because $u\le R$. The first position therefore has a nonzero label, eliminating all loops before the labeled part. At most one loop remains and its length is forced by $k$. The finite contracted paths thus provide templates independent of $k$.

## Exact evaluation for small shifts

The program `flags.py` implements the recurrence by iterating the permitted steps, every label $0\le b<r$, and every compatible length $u$ up to the smallest active length. A vertex can terminate exactly when $r=1$ and the partner table is empty. A transition of type $A$ increases the base length by one, a transition of type $B$ leaves it fixed, and the terminal contribution starts with base length $m$. The program `coefficients.py` reports the fixed polynomials and groups the shift-twelve calculation by the number of lost marks. All coefficients are rational and reported in ascending order.

For $R=4,p=3,m=13$ the graph before adding memory has 152 reachable vertices. For $\alpha=1,3$ respectively the enlarged graphs have 228 and 171 reachable states. Count parallel transitions separately. After loop removal the path totals, including transient terms with no available loop, are 3262 and 2030. To reproduce the calculation put $b$ equal to the loss and sum the following triples with their path multiplicities at fixed $b$. They are the coefficients in ascending powers of $k$ of twice the number of distributions among loops.

$$
 \begin{array}{c|ccc}
 g&1&k&k^2\\ \hline
 1&2&0&0\\
 2&2(1-K)&2&0\\
 3&(1-K)(2-K)&3-2K&1
 \end{array}
$$

For a total $(x,y,z)$ the remainder $x+by+b^2z$ must vanish. Dividing by $2(k-b)$ gives $(y+bz+zk)/2$. The resulting contributions are

$$
 \begin{array}{c|rr}
 b & E^1&E^3\\\hline
 13&12&4\\
 14&22&6\\
 15&20&6\\
 16&9&5\\
 17,\ldots,24\ \text{each}&4&4\\
 25&k-22&k-22\\
 26&k-25&k-25
 \end{array}
$$

Thus $E^1=2k+48$ and $E^3=2k+6$. Changing $m$ to 14 gives the same two polynomials. The fixed count gives $2k+6$ orbits of stabilizer order two. The other $(E^1-E^3)/2=21$ orbits have trivial stabilizer. Thus $C=2k+27$. The finite graph determines eventual formulas, without identifying the least dimension at which every list has a mark.

To recover the raw count write $L=2^k$, $M=L+3$ and $F_i$ for the total at modulus $2^iM$ with $k+i$ weights. The shift-three classification of Cambie, Gao, Kim and Liu gives $F_0=L\varphi(M)/2$ and the shift-six count of Johnson gives $F_1=LM\varphi(M)$ eventually. Lists containing the half-modulus contribute $2^{k+1}F_1$ by projecting the remaining weights and independently choosing their lifts. Lists with exactly one odd weight contribute $2MF_1$ by halving the others. Lists with no odd weight cannot fit for large $k$. For the intersection the odd weight has $2M$ choices and the halved list contains its half-modulus, giving $2^kF_0$ choices. Therefore

$$
\begin{aligned}
 F_2&=(4L+6)F_1-2MLF_0+2L\varphi(M)(2k+48)\\
    &=L\varphi(M)(3L^2+15L+114+4k).
\end{aligned}
$$


For $R=2$ the only label unit is one. The recurrence gives $E=C=0,2,12,42,2k+98$ at $p=1,3,5,7,9$ respectively. For $R=8,p=1$ it gives $(E^1,E^3,E^5,E^7)=(28,0,4,4)$ and $C=9$. Thus the raw exceptional contribution for shift eight is $28\cdot2^{k+2}\varphi(M)=112\cdot2^k\varphi(M)$. These evaluations concern sufficiently large dimensions. The separate finite orbit examples can have other stabilizers. The earlier constructions and deposited results on particular shifts are attributed separately in the bibliography.

## A lower bound from the explicit shift-twelve families
In a folded orbit with residual stabilizer of order $h$ the contribution at $R=4$ is $4L\varphi(M)/h$. Indeed there are $\varphi(4M)/(2h)$ folded dilates and $2^{k+2}$ orientations, since the exceptional lists avoid the half. The four order-two and ten free orbits therefore supply $8+40=48$ units of $L\varphi(M)$. This uses only existence and pairwise separation of the fourteen families. For subtraction from an eventual total, the finite threshold for that total must also hold. A constant lower bound for values by itself gives no coefficientwise order on arbitrary polynomials.

## Application

The fourteen explicitly constructed orbits have four stabilizers of order two and ten trivial stabilizers. Dividing by $L\varphi(L+3)$, their contribution is $4\cdot2+10\cdot4=48$ for $k\ge4$. The eventual exceptional contribution in this normalization is $2E^1=4k+96$. The other orbits therefore contribute $4k+48$ for every sufficiently large $k$.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

# From progression approximation to valuation factors

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-137](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-137)

This section gives the local analytic inputs for the finite arguments. The lattice identity, rank bound, equality case and common-base classification are due to Jamar Johnson, [When nearly maximal weighted sumsets fill arithmetic progressions](https://doi.org/10.5281/zenodo.25138893). See the [fixed manuscript](https://github.com/alchemist2014/left-to-solve-research/blob/8ea41c00bb03b8aa4f5294c101cba96852e8e362/additive/weighted-blocks/paper.tex) for his proof for blocks of a common step. We give a derivation allowing unequal initial steps, using the compression and exponential division arguments in the rectangular obstruction. For the lattice identity we use a finite inverse ordered by the numerical sizes of the dilates.

Fix nonzero integers $c_i$, $1\le i\le h$, $h\ge2$, and write $k_a$ for the multiplicity of the signed value $a$. Suppose there are $n$-element integer sets $A$ and unions $U$ of boundedly many finite progressions such that, along a sequence $n\to\infty$,

$$
 S=\sum_i c_i A,\qquad V=\prod_a\binom{n+k_a-1}{k_a},
 \qquad V-|S|+|S\triangle U|=o(n^h).
$$

Products over $a$ use distinct signed values. The compression proof in the rectangular obstruction uses no restriction on the list up to the point where the extra multipliers are grouped. In particular, the two slots used to compare steps are available when $h=2$. Stop before grouping. The compressed input law has a compactly supported probability limit $\nu$ and the sum of the $h$ independent scaled copies has a finite step density of integer heights. For $F(u)=\int e^{ux}\,d\nu(x)$ it follows by integration that

$$
 H(u)=u\prod_i F(c_i u)=e^{\tau u} L(e^{\beta u}),
 \qquad H(0)=0,\quad H'(0)=1,
$$

where $L$ is an integral Laurent polynomial and the components of $\beta$ are a basis over $\mathbb Z$ of the group of differences of exponents. In particular they are rationally independent.

**Distinctness.** There are $T_n\to+\infty$ with $H(u+\mathrm i qT_n)\to H(u)$ locally uniformly for every signed ratio $q=c_i/c_j$. Indeed, take the finitely many frequencies obtained by multiplying the exponents of $H$ by these ratios. The sequence of their simultaneous phases at positive integer times has a convergent subsequence on a compact torus. Differences of sufficiently separated times in that subsequence give the claim.

Use a fixed small disc around zero on which $H$ has just its simple zero, with no zeros on the boundary. By Rouche's theorem each disc translated by $\mathrm i q T_n$ contains exactly one zero counted with multiplicity for large $n$. The zero $u_n$ for $q=1$ satisfies $u_n-\mathrm i T_n\to0$ by shrinking the test disc. Some $F(c_i u_n)=0$. If $|c_j|=|c_l|$ for $j\ne l$, set $z=(c_i/c_j)u_n$. In the corresponding disc $F(c_j z)=0$. For equal signs $F(c_l z)=0$ as well. For opposite signs $F(c_l(-\overline z))=0$ by conjugation, and $-\overline z$ belongs to the same disc. In either case two zeros are counted, which is impossible. Thus the $w_i=|c_i|$ are distinct.

**The pure cyclotomic factors.** Put $G(u)=F(u)F(-u)$ and

$$
 J(u)=H(u)H(-u)=-u^2\prod_i G(w_i u).
$$

For each $i$ choose $j(i)\ne i$ and set $\lambda_i=w_i/w_{j(i)}$. The quotient $\prod_i J(\lambda_i u)/J(u)$ is entire because its numerator supplies every $G(w_i u)$ and has sufficient order at zero. The exponential division argument in the rectangular obstruction applies to this quotient. After clearing the rational scales by a common denominator $T$, it is Laurent in $e^{\beta u/T}$, since the factors involving $\tau$ cancel in $J$. Independence of exponentials gives the divisibility identity in formal Laurent variables.

For precision, substitute $e^{x/T}$ for those variables. On the smooth germ $L(e^x)=0$ at zero the product of the $L(e^{\pm\lambda_i x})$ vanishes. The germ is a graph by $H'(0)=1$. Its ring of analytic function germs is a domain, so one factor vanishes identically there. For the corresponding scalar $a=\pm\lambda_i$, the graph function over the tangent space obeys $\psi(ay)=a\psi(y)$. Any first nonlinear homogeneous term of degree $j$ would force $a^j=a$, impossible since $|a|\ne1$. Thus the germ is a hyperplane. Its normal is proportional to a primitive integral vector by differentiation. A unimodular monomial change makes the first variable $Y_1$ the monomial in that direction. In these coordinates write $m_d$ for the multiplicity of $\Phi_d(Y_1)$ in $L$. We have $m_1=1$ by transversality and only finitely many nonzero $m_d$. At any primitive $d$-th root $\zeta$, the factor $Y_1-\zeta$ has exactly multiplicity $m_d$ by applying cyclotomic irreducibility to the coefficients in the other variables.

**A bounded nonnegative lattice solution.** Let $p_1,\ldots,p_s$ be the primes in the magnitudes, so $s>0$. Write $v(q)$ for the vector of valuations of a positive rational supported on these primes. Set $v_i=v(w_i)$ and, for $x\in\mathbb Z^s$,

$$
 q_x=\prod_j p_j^{x_j},\qquad M(x)=m_{\operatorname{den}(q_x)},
$$

where the denominator is reduced. This is a bounded function supported in a translate of the nonnegative orthant. It is constant along each coordinate from zero onwards with the others fixed and is one on the nonnegative orthant.

Let $[q]$ act by $W(x)\mapsto W(x+v(q))$. Multiply these symbols by multiplying their scales, and let $1=[1]$. For $w_*=\max_i w_i$ use the finite operators

$$
 A_0=\sum_i[w_i],\quad B=[1/w_*]A_0-1,\quad
 E_N=[1/w_*]\sum_{j=0}^{2N}(-B)^j.
$$

Then $E_N A_0=1+B^{2N+1}$. Every summand of $B$ lowers $\log q_x$ by at least a fixed positive amount. On the support of $M$ this logarithm is bounded below. Thus $f(x)=\lim_N E_N M(x)$ stabilizes at each $x$, and $A_0 f=M$. This argument permits shifts with both positive and negative coordinates.

We verify the sign of the solution. For a finite operator $R=\sum_q b_q[q]$ with integer coefficients write $(R*J)(u)=\prod_q J(qu)^{b_q}$ as a meromorphic function. The identity for $E_N A_0$ gives

$$
 (E_N*J)(u)=C_N u^{2a_N}G(u)(B^{2N+1}*G)(u),
 \qquad a_N=\frac{1+(h-1)^{2N+1}}h,
$$

where $C_N\ne0$ and $a_N$ is the sum of the coefficients of $E_N$, a positive integer. This expression is entire because $B$ has nonnegative coefficients. Exponential division again gives a Laurent polynomial in the cleared variables, now with $T$ a common denominator of the scales in $E_N$. In the unimodular coordinates each copy $J(qu)$ contributes $L(Y^{qT})L(Y^{-qT})$. At the divisor $Y_1=\exp(2\pi\mathrm i q_x/T)$ its multiplicity is exactly $2m_{\operatorname{den}(q q_x)}$. Indeed both power substitutions have nonzero derivative there and are injective on Laurent polynomials in the remaining variables. The multiplicity of the quotient is therefore $2E_N M(x)\ge0$. This proves $f\ge0$. The equation $A_0 f=M$ now gives $f(y)\le M(y-v_i)$ for every $i$, hence boundedness and a coordinatewise lower bound on its support.

With $D(X)=\sum_i X^{-v_i}$ the identity becomes

$$
 P_0(X)=\prod_{j=1}^s(1-X_j)\,D(X)\sum_x f(x)X^x,
 \qquad P_0(\mathbf1)=1.
$$

Indeed $D\sum_x f(x)X^x$ has coefficients $M(x)$. Taking one backward difference per coordinate gives finite support and summing telescopes to one. All series converge absolutely when $0<|X_j|<1$ for every $j$.

**Factors carrying the value at one.** Let $Q$ be an irreducible integral Laurent factor of $D$ with $|Q(\mathbf1)|>1$. The coefficients of $D$ are all one on its support, so $Q$ is primitive. It cannot have a zero in the open punctured polydisc above. Otherwise every such zero is a zero of $P_0$. Clear monomials without leaving any coordinate factors. If $Q$ does not divide $P_0$, take a rational invertible linear change making the leading coefficient of $Q$ in the first variable a nonzero constant, by choosing a direction where its top homogeneous part is nonzero. The univariate Bezout identity over the field of rational functions in the other variables, with denominators cleared, gives a nonzero polynomial in those variables as a polynomial combination of $Q,P_0$. For all nearby values of the other variables there is still a zero in the domain, by Rouche's theorem on a small circle in the first variable. Hence the nonzero polynomial vanishes on an open set, a contradiction. Divisibility over the integers follows by Gauss's lemma and contradicts $P_0(\mathbf1)=1$.

Here are the specialization details of Johnson's rank argument. Choose positive integer vectors $u,v$ separating the supports of $Q,D$ under dot products, and with

$$
 (u\cdot b)(v\cdot c)-(u\cdot c)(v\cdot b)\ne0
$$

for any independent pair of differences $b,c$ in the support of $Q$. Choose $v$ first, then $u$, avoiding finitely many proper hyperplanes each time. For $w=u+Nv$ and all sufficiently large integers $N$, the two supports still project injectively. Normalize $Q(t^w)$ and $D(t^w)$ by their least exponents. The first divides the second over the integers, so its leading and constant coefficients have modulus one. There are no roots of modulus below one by the preceding paragraph, hence all roots have modulus one by their product. They are roots of unity because monic polynomials on the lists of their positive integral powers have bounded integer coefficients, giving only finitely many possibilities.

The degree grows without bound. With $k$ support terms, each nonzero root has multiplicity at most $k-1$ by the Vandermonde determinant on applying the first $k$ powers, starting with zero, of $t\,d/dt$. Thus roots $\zeta$ of arbitrarily large order occur. Split the relation $Q(\zeta^w)=0$ into minimal vanishing subsums. By the rational roots-of-unity lemma of [H. B. Mann](https://doi.org/10.1112/S0025579300005210), each difference $b$ within a subsum satisfies

$$
 \operatorname{ord}(\zeta)\mid L_k(w\cdot b),
 \qquad L_k=\prod_{\ell\le k,\ \ell\ {\rm prime}}\ell .
$$

For completeness, normalize a minimal relation by its first root and let $m$ be the least common multiple of the resulting orders. For $\ell^a\Vert m$ group terms by their exponents of a primitive $\ell^a$-th root modulo $\ell$, over the field of $(m/\ell)$-th roots. At least two groups are occupied by the definition of $m$ and normalization, and each occupied group has nonzero sum by minimality. The extension degree is $\ell$ for $a>1$ by the cyclotomic degree formula, which would force every group to vanish. For $a=1$ the minimal polynomial is $1+t+\cdots+t^{\ell-1}$, forcing all $\ell$ groups to be occupied. This proves the bound.

Two independent differences from the same or different subsums would make the order divide $L_k$ times one of the fixed nonzero determinants above, by eliminating $N$. Choose a larger order. All within-subsum differences now lie on one primitive direction $d$. Group terms by cosets of $\mathbb Z d$. Each coset sum vanishes at $\zeta^w$, so its univariate Laurent polynomial in $X^d$ is divisible by $\Phi_b$ for $b=\operatorname{ord}(\zeta^{w\cdot d})$. Thus $Q$ is associated to $\Phi_b(X^d)$ by irreducibility. We have $b>1$ and $b=\ell^a$ for a prime $\ell$ since $\Phi_b(1)$ is $\ell$ for such powers and one otherwise, by induction in $\prod_{j\mid b,\ j>1}\Phi_j(1)=b$. If $d$ had both signs, choose positive real numbers $z_j$ with $\sum d_j z_j=0$. Moduli $e^{-z_j}$ and suitable phases realize any unit value of $X^d$ in the punctured polydisc, impossible. Orient $d$ to be nonnegative, using reciprocity.

No such factor $B_0=\Phi_{\ell^a}(X^d)$ occurs twice. Otherwise $P_0=B_0^2 R$ where the series $R$ has bounded coefficients supported in a translate of the nonnegative orthant, by the formula with $D/B_0^2$. On each coset $b'+\mathbb Z d$ take the series indexed by $n$ at $b'+nd$. It has only finitely many negative powers since $d\ge0$ is nonzero. At $t=\rho\eta$ for $\eta$ primitive of order $\ell^a$ it is $O((1-\rho)^{-1})$ as $\rho\uparrow1$. Multiplication by $\Phi_{\ell^a}(t)^2$ forces the corresponding polynomial of $P_0$ to vanish at $\eta$. Summing its coset values at one would give $\ell\mid P_0(\mathbf1)$.

**Rank and equality.** Write these factors as $\Phi_{\ell_j^{a_j}}(X^{d_j})$. Their values $\ell_j$ multiply to $h$. For any subset of indices reduce exponents modulo the subgroup generated by the corresponding $d_j$. Each selected factor becomes the integer $\ell_j$ in the quotient group ring. Hence each coset count of the $v_i$ is divisible by the product of the selected primes, reversing signs of exponents if needed. With all indices the support lies in one coset. With a single index, every occupied line in its direction has at least $\ell_j$ points. Thus the directions span exactly the rational difference space of the $v_i$. Its dimension $r$ satisfies $1\le r\le\Omega(h)$, counting prime factors with multiplicity.

If $r=\Omega(h)$ the directions are independent and give integer coordinates in the occupied coset. Projection deleting any one axis preserves each lower bound on the remaining occupied axis lines by lifting one point. Iterating projection and the fiber bounds shows that the number of values in coordinate $j$ is at most $h/\prod_{i\ne j}\ell_i=\ell_j$. It is also at least $\ell_j$. Cardinality forces the full Cartesian product. Subtracting the minima of the axis coordinates removes the coordinatewise minimum valuation vector since all directions are nonnegative. If $r\ge2$, two axes give multiplicatively independent integer bases, contradicting the rectangular obstruction, with all other axes absorbed in the list of extra multipliers.

**One axis.** In rank one the primitive nonnegative direction gives an integer base $B>1$. More generally, take any representation $w_i=gB^{e_i}$ with integer $B>1$, $g$ a positive integer, minimum exponent zero and all exponents nonnegative integers. In the primitive representation this follows by translating to the least valuation vector, and $g$ is the gcd. For $a=v(g),d=v(B)$ and $n\ge0$, the lattice equation at $x=nd$ gives

$$
 \sum_i f(a+(n+e_i)d)=1.
$$

Take a subsequence of positive integers $N$ tending to infinity such that $f(a+(N+j)d)$ converges for every integer $j$, by diagonal extraction from bounded integer values. The limits $b_j$ satisfy $\sum_i b_{j+e_i}=1$ for every $j\in\mathbb Z$. Hence they are binary and $T=\{-j:b_j=1\}$ gives $\{e_i\}\oplus T=\mathbb Z$. No primitivity of the chosen base was used in this implication.

Conversely, for such a tiling take all integers with arbitrary base-$B$ digits at $T\cap[0,M]$ and zero elsewhere. The shifted digit positions are disjoint and fill $[L,M]$ for $L=\max e_i$, $M\ge L$. Thus $h|T\cap[0,M]|\ge M-L+1$ and the input size tends to infinity. For negative coefficients reflect the digits by $d'\mapsto B-1-d'$, which leaves only a fixed translation of the positive sum. Every output has a unique input tuple. Fixing at most $2L$ outer digits leaves one progression of step $gB^L$. This gives zero error with at most $B^{2L}$ progressions.

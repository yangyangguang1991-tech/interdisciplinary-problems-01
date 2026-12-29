# The four corners with shared prime divisors

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-135](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-135)

## Normalization

Fix nonzero integer coefficients $c=(c_i)_{i=1}^h$ with $h\ge2$. For $A\subset\mathbb Z$ of size $n$, let $S=\sum_i c_iA$, $k_v=\#\{i:c_i=v\}$, $C=\prod_v k_v!$ and $V=\prod_v\binom{n+k_v-1}{k_v}$. Permuting positions with identical signed coefficients gives $V$ input orbits and each orbit gives one output. Thus $V-|S|\ge0$. The approximation error for a union $U$ of at most $K$ finite progressions is $V-|S|+|S\triangle U|$. The budget $K$ stays fixed as $n\to\infty$. See [Johnson, weighted blocks](https://doi.org/10.5281/zenodo.25138893) and [rectangle blocks](https://doi.org/10.5281/zenodo.25168371) for related formulations.

## Specialization of the rectangular estimate

For positive integers $P,Q>1$ denote the vectors of prime valuations by $A_0,B_0$ on the union of their prime supports. If these vectors were proportional, clearing denominators would give $P^u=Q^v$ for positive integers $u,v$. Thus for multiplicatively independent bases the slopes $(B_0)_p/(A_0)_p$, allowing infinity, have at least two distinct values. Split at a strict gap into lower and upper sets $U_0,V_0$. Put $D=\prod_{p\in U_0}p^{(A_0)_p}$ and $E=\prod_{p\in V_0}p^{(B_0)_p}$. The lower set has positive denominators, the upper set positive numerators. Thus $D,E>1$ are coprime, even for $P=6,Q=12$ where the construction gives $D=3,E=4$. The maxima $\ell$ of the lower slopes and $b$ of the reciprocals of the upper slopes satisfy $\ell b<1$. Taking $\gamma=1$ and $\ell<\alpha<1/b$ (no upper bound when $b=0$) gives the required strict interior margins.

Apply the rectangular estimate in the local manuscript with both exponent sets $\{0,1\}$ and multiplier list $(1)$. Its two projections use $D,E$ as above, while the actual weights remain $1,P,Q,PQ$. Their distinct valuations give $V=n^4$. In the final concentration argument each of the four independent site laws assigns $O(\delta^{1/4+\epsilon})$ to intervals of length $\delta$. If their weighted sum is within $\delta$ of its lower support endpoint, each site is within $\delta$ of its own lower endpoint, as all weights are at least one. The lower endpoints add with the weights by independence and positive mass in every one-sided endpoint neighborhood. The resulting upper bound $O(\delta^{1+4\epsilon})$ contradicts the positive first step of a finite probability density. This specialization uses the joint concentration estimate from the rectangle argument.

## Notation for the general estimate

In the following proof $S_c(A)=S$ and $V_c(n)=V$ for the quantities in the normalization. The common coefficient list may carry arbitrary signs. Use the extra multipliers only to define the independent site laws. The window sum and its exponent count the $rs$ sites, with multiplicity of equal signed coefficients already handled by $C$.

## An obstruction for rectangular coefficient lists

Let $P,Q>1$ be multiplicatively independent integers. Take finite sets $I,J$ of nonnegative integers containing zero, of sizes $r,s\ge2$. Use all coefficients $P^iQ^j$ for $(i,j)\in I\times J$, each multiplied by every member of the same fixed nonempty list of positive integers. Choose signs independently in the list of coefficients. For each fixed number of progressions, the approximation error defined above is bounded below by a positive constant times $n^h$ for large $n$. The constants need not be effective. We give the compression, valuation and kernel arguments in detail. These methods and the coprime case are due to Jamar Johnson in the cited work. The two successive convolutions below keep separate coordinates for primes that divide both bases.

**Compression of the progressions.** 
Suppose there is a sequence with error $o(N)$ where $N=n^h$. Write $C=\prod_v k_v!$, $\Delta=V_c(n)-\#S_c(A)$. Permutations of equal signed coefficients partition the input into $V_c(n)$ orbits with at most $C$ elements each, and $CV_c(n)=N+O(N/n)$. A set of outputs $W$ receives at most $C(\#W+\Delta)$ inputs. In particular if $A'$ consists of the inputs in any progression of length $m$,

$$
(\#A')^h\le C(1+(m-1)\textstyle\sum_\nu|c_\nu|+\Delta)
$$

by restricting every position to $A'$. Pass to a subsequence on which lengths divided by $N$ have limits and discard the progressions of length $o(N)$. The others have lengths comparable to $N$. Each receives a positive fraction of inputs by the symmetric difference bound.

For two retained progressions $a,b$, fixing all positions except the first allows a positive fraction of first inputs to map into $a$ after a translation. Do this separately for the second position and $b$. Their product with unrestricted remaining inputs still has positive density, so some progression $c$ receives a positive fraction of this product. Fixing all but the first position again, a positive fraction lies in a preimage of an intersection of translates of $a,c$. If the steps are $d_a,d_c$ this intersection has length at most $1+O(N\gcd(d_a,d_c)/\max(d_a,d_c))$ by the least common multiple rule. The preimage under multiplication by the coefficient is a progression no longer than this. The previous inequality bounds the reduced step ratio. The same holds for $b,c$, hence for $a,b$, by multiplying the reduced ratios. The least common multiple $d$ of all retained steps therefore has bounded ratio to each. Split by residues and merge overlapping or adjacent pieces of equal residue to obtain boundedly many disjoint progressions with common step $d$.

Divide inputs and outputs by $dN$. The output law differs by $o(1)$ in total variation from the measure of mass $C/N$ at every progression point. Filling orbits to $C$, removing excess orbits and adjusting the union cost $O(1/n)$, $C\Delta/N$ and $o(1)$ respectively. By fixing all but one input, cover all but $o(n)$ input points by boundedly many intervals of bounded length. Assign each covered point to one interval and write it as left endpoint plus bounded offset. Replace the endpoints by variables. Require that every pair of fully covered input tuples with outputs in the same progression preserve their output difference. This consistent linear system has boundedly many columns, bounded integer coefficients and bounded right sides. Set nonpivot variables to zero and solve on an invertible minor. Its integer determinant has modulus at least one, so the new endpoints are uniformly bounded. Send uncovered points to zero. Each used output progression is translated as a whole, unused ones can be translated to start at zero, and overlaps after translation count with multiplicities. The new output agrees with the corresponding pushforward except on tuples of probability $o(1)$.

Pass to a weak limit of the compactly supported input laws and limits of all translated endpoints. Products converge weakly, and the output limit has a finite step density of heights in $C\mathbb N_0$ by Riemann sums. Grouping the additional multipliers gives independent compactly supported $Y_{ij}$ with identical characteristic function moduli, since changing signs conjugates factors. Their weighted sum with weights $w=P^iQ^j$ has this step density.

**A univariate factor.** 
Let $F_{ij}(u)=\mathbb E e^{uY_{ij}}$. By analytic continuation $G(u)=F_{ij}(u)F_{ij}(-u)$ is independent of the indices. Put

$$
H(u)=u\prod_{i,j} F_{ij}(wu),\qquad
 J_*(u)=H(u)H(-u)=-u^2\prod_{i,j}G(wu).
$$

Integrating the step density writes $H=c_0 e^{\tau u}L(e^{\beta u})$ where $\beta$ is an integer basis of the group of exponent differences and $L$ is an integral Laurent polynomial. Also $H(0)=0$ and $H'(0)=1$.

We need the following elementary division fact for finite exponential sums with real exponents. If their quotient is entire it is bounded in each closed vertical strip. Otherwise translate vertically along a sequence with unbounded values, taking convergent subsequences of the phases and real parts. The limiting denominator is nonzero as a function by independence of distinct exponentials. A small circle around the limiting real part avoiding its zeros and the maximum modulus principle give a contradiction. Far to the left, factoring the lowest denominator term and expanding geometrically gives an absolutely convergent series with locally finite exponents bounded below in the generated group. Vertical long averages after multiplication by $e^{-\lambda u}$ recover each coefficient. Rectangular contour integration using the strip bound moves the average to any vertical line. Far to the right the highest terms give growth at most $O(e^{C_1\Re u})$, so coefficients with $\lambda>C_1$ vanish. This proves the quotient is a finite exponential sum in the same group.

For each $w$ choose some other $w'\ne w$. The single quotient $\big(\prod_w J_*((w/w')u)\big)/J_*(u)$ is entire since the corresponding numerator copies supply all $G(wu)$ and the order at zero suffices. Clear the rational scale denominators by $T$. The division fact gives a Laurent polynomial in $e^{\beta u/T}$. Rational independence gives the resulting identity in independent variables. Thus on the smooth germ $L(e^x)=0$ at the origin some $L(e^{a x})$ vanishes identically for $a=\pm w/w'$. Indeed the product vanishes and the local analytic graph has an integral domain of germs. The graph over its tangent space has no first nonlinear homogeneous term of degree $j\ge2$, as otherwise $a^j=a$. The germ is a hyperplane with integral normal by differentiation of $L$. Choose unimodular coordinates using the primitive normal, orienting the corresponding first exponent $\xi$ positively. The first variable minus one divides $L$ exactly once. Let $m_t$ be the multiplicity of the cyclotomic polynomial of order $t$ in this first variable. It counts the pure factor at any primitive root by rationality, $m_1=1$, and the support is finite.

**Window of zeros.** 
Use all primes dividing $PQ$ as separate coordinates. Write $A,B$ for the valuation vectors of $P,Q$ and $M(z)=m_{\prod_p p^{(-z_p)_+}}$. It vanishes when a coordinate is below a fixed $-L_0$. Write $[v]$ for translation of the argument by the valuation vector of $v$. Let $w_*=P^{\max I}Q^{\max J}$, and set

$$
\mathcal A=\sum_w[w],\qquad \mathcal B=[1/w_*]\mathcal A-1,\qquad
 \mathcal E_k=[1/w_*]\sum_{\ell=0}^{2k}(-\mathcal B)^\ell .
$$

Then $\mathcal E_k\mathcal A=1+\mathcal B^{2k+1}$. Every term of $\mathcal B$ decreases the coordinate sum and increases no coordinate. Thus $g=\lim_k\mathcal E_k M$ stabilizes pointwise, has the same lower cutoff and satisfies $\sum_{i,j}g(z+iA+jB)=M(z)$.

For $t=n\prod_p p^{z_p}$, $n\ne0$ integral and coprime to $PQ$, we have

$$
0\le 2g(z)\le\operatorname{ord}_{u=2\pi\mathrm i t/\xi}G(u).
$$

Indeed, let translations now act multiplicatively on functions by rational dilations, with negative coefficients denoting reciprocal factors. Applying $\mathcal E_k$ to $J_*$ gives a nonzero constant times

$$
u^{2d_k}G(u)\,(\mathcal B^{2k+1}\star G)(u),\qquad
 d_k=\frac{1+(rs-1)^{2k+1}}{rs}.
$$

Here $d_k$ is the coefficient sum of $\mathcal E_k$. The expression is entire and all tail factors are eventually nonzero at the specified point since the dilations tend uniformly to zero. Clearing the dilations by a common denominator $T$ gives a Laurent polynomial by the division fact. In the first variable the pure multiplicity at $e^{2\pi\mathrm i t/T}$ is exactly $2(\mathcal E_kM)(z)$, since the dilation $\lambda$ contributes $m_{\operatorname{den}(\lambda t)}$ from each sign, with denominator in lowest terms. Nonzero power substitutions are unramified there and preserve nonzero Laurent polynomials in the other coordinates. This multiplicity is nonnegative and restriction to the exponential curve can only increase it. Thus a positive $g(z)$ forces Fourier zeros at $t/\xi$ for all the sites.

**Two groups of primes.** 
Split primes into $U,V$ across a strict gap in the slopes $B_p/A_p$, with infinite slopes last. Such a gap exists by independence. Put $d=A_U$, $e=B_V$, $D=\prod_U p^{A_p}$ and $E=\prod_V p^{B_p}$. These are coprime integers larger than one. The numbers $\ell=\max_U B_p/A_p$, $b=\max_V A_p/B_p$ satisfy $\ell b<1$. Choose positive $\alpha,\gamma$ with $\alpha>\ell\gamma$ and $\gamma>b\alpha$. For large $L$ call $(a,c)$ interior if both entries differ from $(\alpha L,\gamma L)$ by at most a sufficiently small fixed multiple of $L$. The strict inequalities then have margins linear in $L$. Use a slightly smaller neighborhood whenever shifts are needed.

Write $z=(v,w)$ in these groups, $k_D(v)=\min_U\lfloor v_p/A_p\rfloor$ and define $k_E(w)$ analogously. Put

$$
X(z)=\sum_{j\in J}g(z+jB),\qquad
 Y(z)=\sum_{i\in I}g(z+iA).
$$

In the nonnegative orthant each window contains exactly one unit, so $g=XY$. To solve $\sum_{i\in I}X(z+iA)=M(z)$ for the highest term, back substitute using the lower cutoff. Only $M(z-tA)$ for $0\le t\le k_D(v)+L_0+1$ can occur in $X(z)$, since beyond that bound a shallowest coordinate kills every term. Thus $X(v,w)=X_0(v)$ once $w\ge(k_D(v)+L_0+1)A_V$. Symmetrically $Y(v,w)=Y_0(w)$ once $v\ge(k_E(w)+L_0+1)B_U$. On nonnegative arguments

$$
\sum_{i\in I}X_0(v+i d)=1,\qquad \sum_{j\in J}Y_0(w+j e)=1 .
$$

For a fixed sufficiently large $C_0$, truncating $v,w$ from above at $ad,ce$ coordinatewise determines the entire window whenever

$$
k_D(v)<a-C_0,\qquad k_E(w)<c-C_0 .
$$

Indeed any unknown coordinate in the first group remains nonnegative in the back substitutions for $X$. Unknowns in the second group remain nonnegative by $c>ba$ with linear margin. Only the negative parts matter for $M$. For $Y$ use $a>\ell c$. Increasing $C_0$ absorbs all fixed shifts in the window. The same argument determines the one-group marginals under the respective single depth restriction.

**Interior estimate.** 
Project the law of any $Y_{ij}/\xi$ to the circle to get $\mu$. Write $H_m$ for the order $m$ subgroup, $U_0$ for an arc of length $\delta$,

$$
u(m)=\sum_{x\in H_m}\mu(U_0+x),\quad
 \theta=1/(rs),\qquad B_\delta=(\delta\log(2/\delta))^\theta .
$$

For $m\delta$ small, $u(m)\ll B_\delta m^\theta$. Indeed the pushforward under multiplication by $m$ puts this mass on $mU_0$. Sum $rs$ independent copies with weights $P^iQ^j$. An arc of length $O(m\delta)$ receives at least $u(m)^{rs}$. At frequency $k\ne0$ the characteristic function has modulus $O(1/(m|k|))$ by the common moduli and the step density. A translated Fejer kernel of order $n\asymp1/(m\delta)$ with sufficiently small proportionality constant is at least a constant times $n$ on the arc. Its integral is $O(1+m^{-1}\log n)$, giving the claim. Set $L=\lfloor c_*\log(1/\delta)\rfloor$ with $c_*$ sufficiently small that all subgroup orders used below, including fixed multiples, are at most $\delta^{-1/2}$. Their logarithms are $O(L)$ with constants chosen before $c_*$.

We show for interior $(a,c)$ that

$$
u(D^a E^c)\ll B_\delta (D^a E^c)^\theta e^{-\epsilon L}
$$

for some $\epsilon>0$. Along $d$ the binary sequence $X_0$ is periodic from its initial point, with a common period for all rays. Indeed each state of length $\max I$ determines the next and previous bits by the window rule, so the finite state recurrence is reversible on its occurring states. Take a large period multiple $R$, put $N=D^R$, and let $\mathcal S$ consist of nonzero residues whose first-group valuations $v$ satisfy $k_D(v)<R-C_0$ and $X_0(v)=1$. Truncation makes this independent of the lift. It is symmetric. Except for the boundedly many multiples of $D^{R-C_0-\max I}$, each frequency is sent into $\mathcal S$ by some multiplier $D^i$.

If a probability on $H_N$ has Fourier zeros on $\mathcal S$, the sum of $r$ independent copies weighted by $D^i$ has at most a bounded number of nonzero Fourier coefficients. Its atom at zero is $O(1/N)$ by inversion. Thus the original atom is at most $(C/N)^{1/r}$. Maximizing this atom with equality constraints for normalization and the indicated sine and cosine moments is a feasible finite linear program. Its dual minimizes the constant term of a polynomial dominating the indicator of zero. By strong duality and division by this positive constant we get a nonnegative trigonometric polynomial $\Phi$ on $H_N$, with mean one, spectrum in $\{0\}\cup\mathcal S$ and $\Phi(0)\ge(N/C)^{1/r}$. Obtain $\Psi$ for $M_1=E^{R'}$ analogously. Fix the periods large enough to choose

$$
N^\theta<\beta_1<\Phi(0),\qquad M_1^\theta<\beta_2<\Psi(0).
$$

First take $a,c$ multiples of $R,R'$ and put $A_0=D^aE^c$. On the first axis use

$$
\sigma_k=\sum_{x\in H_{N^{k+1}}}(\Phi(N^k x)-1)\delta_x
$$

and on the second use $\sigma'_l$ defined with $\Psi,M_1$. Summing along fibers shows that the first multiplier is supported on frequencies $N^k n$ with $n\bmod N\in\mathcal S$. For $0\le k,l\le H_*=\lfloor c_1 L\rfloor$ with small fixed $c_1>0$, a common surviving frequency $n$ gives depths of $A_0n$ in $[a,a+(k+1)R)$ and $[c,c+(l+1)R')$. Both marginals have stabilized by the linear margins. Periodicity and the spectra force both to be one, so $\widehat\mu(A_0 n)=0$. The pushforward of $\mu$ by $A_0$ convolved with $\sigma_k*\sigma'_l$ is the zero measure by Fourier uniqueness.

Sum these identities on $A_0U_0$ with weights $\beta_1^{-k}\beta_2^{-l}$. Coprimality gives a unique pair of axis coordinates at each center. At a point first appearing at layer $t$, the first undiscounted coefficient is at least $-1$, and every later coefficient is $\Phi(0)-1$. Its discounted sum is $O(\beta_1^{-t})$ and nonnegative unless $t>H_*-C_1$ for a fixed $C_1$, since $(\Phi(0)-1)/(\beta_1-1)>1$. The second axis has the same property. The origin coefficient is bounded below by a positive constant. For first levels $t,v$ the aggregate arc mass is at most $u(A_0N^{t+1}M_1^{v+1})$. Thus the coarse bound gives

$$
\frac{u(A_0)}{B_\delta A_0^\theta}
 \ll\sum_{\substack{0\le t,v\le H_*\\\max(t,v)>H_*-C_1}}
       (N^\theta/\beta_1)^t(M_1^\theta/\beta_2)^v .
$$

Both ratios are below one. Rounding the exponents up to period multiples costs bounded factors by divisibility monotonicity. This also allows multiplication by fixed integers supported on the chosen primes.

**From the interior to one face.** 
For positive integers $A_0,M_0$ on these primes and weight $T=P^iQ^j$, take the following nonnegative measure on $\mathbb Z/M_0\mathbb Z$ and average under all units:

$$
\rho_T(j)=\sum_{\substack{x\in H_{A_0M_0}\\ A_0x=j/M_0}}
 (T_*\mu)(TU_0+x).
$$

Here $T_*$ denotes the multiplication pushforward. The mass at zero is $u(TA_0)\ge u(A_0)$ and the total is $u(TA_0M_0)$ by taking preimages. For the unnormalized Fourier transform put $s_k=\gcd(k,M_0)$, $b_k=\gcd(M_0,\operatorname{rad}(M_0)s_k)$. Then

$$
|\widehat\rho_T(k)|\le u(TA_0 b_k)\ll B_\delta(A_0 s_k)^\theta .
$$

Indeed unit averaging at modulus $p^j$ annihilates a point $x$ unless $p^{j-1}$ divides $kx$, as is seen by subtracting the sum over multiples of $p$ from the complete sum. Surviving points have additive order dividing $b_k$ and the set of primes is fixed. Moreover $\widehat\rho_T(k)=0$ if $\widehat\mu(TA_0 t)=0$ for every integral lift with $\gcd(t,M_0)=s_k$. To see this replace the arc by a variable Borel set. In the weighted translation sum the circle Fourier coefficients contain a character sum on $H_{A_0M_0}$ forcing the frequency to be $A_0 t$ with $t\equiv\pm k\bmod M_0$ before unit averaging. Averaging preserves the indicated gcd class, so Fourier uniqueness gives the assertion.

For $b'\mid E^c$ put $A_0=D^a b'$, $m=D^{\lfloor\kappa L\rfloor}$, $n=E^c/b'$, $M_0=mn$, with $\kappa$ small enough to stay interior on increasing $a$ by $\lfloor\kappa L\rfloor$ and $\kappa\log D<rs\epsilon$. Use frequency pairs $(f,k)$ modulo $m,n$ with respective gcds $s_f,s_k$. Mark a frequency as terminal in its coordinate if $m/s_f\mid D^{C_0}$ or, respectively, $n/s_k\mid E^{C_0}$. There are boundedly many terminal frequencies per coordinate. All lifts $t$ with the same gcds have valuations of $A_0t$ truncated at the enlarged interior corner equal to

$$
a d+v_U(s_f),\qquad v_V(b's_k).
$$

Here $v_U,v_V$ are valuation vectors. This holds even if $b',n$ are not coprime. A nonterminal coordinate satisfies the corresponding strict depth restriction.

Set $W=*_{i\in I}\rho_{P^i}$ and $Z(y)=W(0,y)$. If both coordinates are nonterminal and $Y_0(v_V(b's_k))=1$, then $\widehat W(f,k)=0$. Indeed the first depth is at least $a$, so $Y$ has stabilized to $Y_0$. Truncation fixes the same index $i$ with $g(z+iA)=1$ for all lifts. This common choice is necessary to kill a factor. Inverting in the first coordinate and using $r\theta=1/s$ yields

$$
|\widehat Z(k)|\ll B_\delta^r(A_0s_k)^{1/s}
 \begin{cases}
 m^{-(1-1/s)},&k\text{ nonterminal and }Y_0(v_V(b's_k))=1,\\
 1,&\text{otherwise}.
 \end{cases}
$$

The first case retains only boundedly many frequencies. The second uses $m^{-1}\sum_f s_f^{1/s}\le\sum_{d'\mid m}(d')^{1/s-1}=O(1)$.

Enlarge the second terminal thickness to $C_0+\max J+1$. Outside this range each $E^jk$ is originally nonterminal, and the second marginal window forces at least one improved factor. Indeed the valuations after adding $je$ to those of $b'$ times a lift give $v_V(b'\gcd(E^jk,n))$ on truncation. Also $\gcd(E^jk,n)\le E^js_k$. Inside the enlarged terminal range use instead

$$
|\widehat Z(k')|\le\|W\|_1
 \ll B_\delta^r(A_0mn)^{1/s}e^{-r\epsilon L}
$$

for all $k'$ by the interior bound. Convolving the pushforwards of $Z$ under the multipliers $E^j$ and retaining the all-zero input gives

$$
\begin{aligned}
 u(A_0)^{rs}&\le Z(0)^s\le n^{-1}\sum_{k\bmod n}
     \prod_{j\in J}|\widehat Z(E^jk)|\\
 &\ll B_\delta^{rs} A_0\left[\tau(n)m^{-(1-1/s)}+m e^{-rs\epsilon L}\right].
 \end{aligned}
$$

Here $n^{-1}\sum_k s_k\le\tau(n)$, the divisor count. For $n=1$ use just the interior estimate. All divisor counts are polynomial in $L$ on this fixed set of primes. Thus both terms decay exponentially. This proves the interior bound with a possibly smaller positive exponent for $D^a b'$ uniformly in $b'\mid E^c$. Interchanging the two groups gives it also for $a'E^c$, $a'\mid D^a$.

**Return to the origin.** 
Take $A_0=1,M_0=D^a E^c$ and convolve all $rs$ measures. Outside both terminal ranges the window and truncation supply one fixed zero factor. In a terminal range the corresponding group of prime exponents of $Tb_k$ differs from the full group by bounded amounts. Round up that group to the full shifted power and bound the other by a divisor of its shifted power. The resulting multiple is $O(s_k)$, so the one-face bound saves $e^{-\epsilon_1 L}$ on every factor for some $\epsilon_1>0$. Inversion at zero now yields

$$
\mu(U_0)^{rs}\le M_0^{-1}\sum_{k\bmod M_0}
 \prod_{i,j}|\widehat\rho_{P^iQ^j}(k)|
 \ll B_\delta^{rs}\tau(M_0)e^{-rs\epsilon_1 L}.
$$

Since $L$ is proportional to $\log(1/\delta)$ up to rounding, each site gives mass $O(\delta^{\theta+\epsilon_2})$ to intervals of length $\delta$ for some $\epsilon_2>0$. Fixed scaling and projection preserve this upper bound. Near the left endpoint of the weighted sum every site must be within $\delta$ of its own left endpoint since the weights are positive. Independence gives $o(\delta)$ mass, whereas the first positive step gives a positive multiple of $\delta$. This contradiction proves the obstruction.

[Manuscript](proof.md) / [Sources and related work](references.md) / [Related study PC-IDP-01-A008](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008)

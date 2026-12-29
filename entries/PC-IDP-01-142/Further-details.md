# The exact hypotheses of the sixty-point obstruction

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-142](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-142)

## Normalization

Fix nonzero integer coefficients $c=(c_i)_{i=1}^h$ with $h\ge2$. For $A\subset\mathbb Z$ of size $n$, let $S=\sum_i c_iA$, $k_v=\#\{i:c_i=v\}$, $C=\prod_v k_v!$ and $V=\prod_v\binom{n+k_v-1}{k_v}$. Permuting positions with identical signed coefficients gives $V$ input orbits and each orbit gives one output. Thus $V-|S|\ge0$. The approximation error for a union $U$ of at most $K$ finite progressions is $V-|S|+|S\triangle U|$. The budget $K$ stays fixed as $n\to\infty$. See [Johnson, weighted blocks](https://doi.org/10.5281/zenodo.25138893) and [rectangle blocks](https://doi.org/10.5281/zenodo.25168371) for related formulations.

## Checking the base without enumeration

For $t=0,\ldots,4$ set
$$
 (x,y)=(20+33t+a-2b,\ 10+22t+a-b).
$$
When $t$ is even take $a\in\{0,15\}$ and $b\in\{0,5,10\}$. Otherwise take $a\in\{0,5\}$ and $b\in\{0,10,20\}$. The first coordinate modulo five is $3t$, distinguishing the five blocks. Within each block the two choices of $a$ differ by five modulo ten, while $2b$ is divisible by ten. For fixed $a,t$, the successive first-coordinate differences are $-10$ or $-20$, both of additive order three modulo thirty. Hence the thirty points have distinct first coordinates even modulo thirty.

Both coordinates are nonnegative. Their lower bounds at even indices are $33t,22t$ and at odd indices $33t-20,22t-10$. The origin occurs at $t=0,a=0,b=10$. The coordinate maxima within each block occur together at maximum $a$ and $b=0$. They increase strictly from one index to the next since the change in maximum $a$ has magnitude ten. Thus the joint maximum is $(167,113)$.

Translate this base vertically by $202$ and take its union with the original. The height ranges are disjoint. For distinct primes $P,Q$ unique factorization gives sixty distinct magnitudes $P^xQ^y$, with $V=n^{60}$ independent of signs. The maximum of the union is $(167,315)$. Dividing any other weight by that maximum strictly decreases at least one valuation and increases neither. Dividing within the base by its own maximum strictly decreases the first valuation for every other point. These are the two different descent properties needed in the zero-window proof. The analytic two-layer estimate of the accompanying manuscript now applies with $r=30$, $d=202$, giving its fixed-budget lower bound of order $n^{60}$. The residue computation alone would not imply that bound.

[Sources and related work](references.md)


## Estimates for the projected list

## A direct construction

For fixed nonzero integer coefficients $c_1,\ldots,c_h$ put $S_c(A)=\sum_i c_i A$, $n=\#A$, and $V_c(n)=\prod_v\binom{n+k_v-1}{k_v}$ where $k_v$ is the multiplicity of the signed value $v$. Approximation asks for $V_c(n)-\# S_c(A)+\#(S_c(A)\triangle U)=o(n^h)$ on a sequence with $n\to\infty$ and $U$ a union of boundedly many finite progressions. Write $w_i=\lvert c_i\rvert/\gcd_j\lvert c_j\rvert$. Multiplicative rank means affine dimension of their prime valuation vectors. A mask is the Laurent polynomial whose exponents are the vectors of the finite set and whose coefficients count multiplicities.

Suppose the $w_i$ are distinct powers $B^{e_i}$ and the finite exponent set $E$ tiles $\mathbb Z$ by translations $T$ with unique representations. Shift so that $\min E=0$, $\max E=L$. Let $A$ consist of all integers with arbitrary base-$B$ digits on $T\cap[0,m]$ and zero elsewhere. Each digit position belongs to at most one translate $e_i+(T\cap[0,m])$, and every position in $[L,m]$ occurs. Negative coefficients only translate the resulting digit box, by replacing digits with their complements. All $n^h$ sums are distinct. The outer positions are contained in two strips of total length at most $2L$, so before rescaling the box is a union of at most $B^{2L}$ progressions of step $B^L$. This proves sufficiency for every arity without any limiting measure argument.

For $E=\{0,a,b,a+b\}$ with distinct positive coprime $a,b$, suppose $a$ is odd and $v_2(b)=s>0$. Modulo $2^{s+1}$ the two bit positions zero and $s$ are provided by $a,b$. Taking the other bits freely gives a direct complement by the least differing bit. If both are odd, any tiling is periodic because the tile equation determines the next indicator from the preceding $a+b$ indicators and also determines the previous one. In a period of length $N$ the complement has size $N/4$. The mask $(1+x^a)(1+x^b)$ vanishes among primitive binary orders only at order two. Thus the complement mask is divisible by $\Phi_{2^j}$ for every $2\le j\le v_2(N)$. Evaluating at one contradicts $v_2(N/4)=v_2(N)-2$.

## An obstruction in two coordinates

Set $u=(1,0)$, $v=(0,2)$, $w=(2,2)$ and take the union of $\{0,v\}+\{0,3w\}$ and $u+\{0,3v\}+\{0,w\}$. At heights $0,2,6,8$ the horizontal gaps are $1,3,5,3$. Their oddness supplies divisibility by $1+X^u$. Each piece supplies the factors for $v,w$ since the step multipliers are odd. The three binomials are relatively prime in pairs because the directions are nonparallel. Apply $(x,y)\mapsto(x+2y,x+4y)$. The steps become $(1,1),(4,8),(6,10)$ and both coordinates have three different binary valuations. A direct sum with a two-point factor along $u$ would have equal gaps on every occupied horizontal line, impossible before the injective transformation and hence afterwards. This refutes the weakened algebraic test.

For an extra check on the residual planar problem, encode the two perfect matchings by edge colors on the same vertices. Their union, counting coinciding edges twice, consists of even alternating cycles. Along each cycle every linear projection has zero sum of oriented edge differences by telescoping. Conversely compatible vector differences on a cycle determine positions up to a common translation by partial sums. This supplies linear constraints also for cross-group cycles, while distinctness, valuations and simultaneous occupancy remain separate.

## An obstruction for rectangular coefficient lists

Let $P,Q>1$ be multiplicatively independent integers. Take finite sets $I,J$ of nonnegative integers containing zero, of sizes $r,s\ge2$. Use all coefficients $P^iQ^j$ for $(i,j)\in I\times J$, each multiplied by every member of the same fixed nonempty list of positive integers. Choose signs independently in the list of coefficients. For each fixed number of progressions, the approximation error defined at the start is bounded below by a positive constant times $n^h$ for large $n$. The constants need not be effective. We give the compression, valuation and kernel arguments in detail. These methods and the coprime case are due to Jamar Johnson in the cited work. The two successive convolutions below keep separate coordinates for primes that divide both bases.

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

## Compression and a restriction on the directions of the mask

#### Scope.

Distinct powers of an integer base after gcd removal, with the exponents tiling the integers, are necessary and sufficient for every prime or semiprime arity, including a prime square, with no initial equality of steps. We give a restriction on decompositions into independent groups of directions at any arity. The external inputs are Jamar Johnson's *When nearly maximal weighted sumsets fill arithmetic progressions*, version 2, specifically the theorems *Powers of a rational base* and *Rank and the equality case*, and the distinctness argument preceding the lattice identity. The other main input is the rectangular obstruction proved above. No priority claim for this combination is intended.

#### Step sizes.

The compression argument up to taking a common multiple in the rectangular obstruction uses only $h\ge2$ and nonzero coefficients. Indeed let $N=n^h$. The orbit bound there shows that any progression capturing a fixed positive fraction of $A$ must have at least $cN$ terms. All $h$ inputs can be restricted to this progression, their images have at most a constant times its length many values, and $\Delta=o(N)$. The approximating union has size $V_c(n)+o(N)$. Pass to a subsequence on which the lengths divided by $N$ converge. Discard lengths of order $o(N)$. Each retained progression has order $N$ terms, hence receives a fixed positive fraction of ordered inputs by the symmetric difference bound.

For two retained progressions choose the dense preimages in two different input slots. The joint restriction still has positive density by independence of the slots. Only $o(N)$ ordered inputs have outputs outside the retained union, by the orbit bound. Choose a third output progression receiving a positive fraction of the restricted tuples. Fixing all other slots separately for each of the original two slots produces at least $c'n$ inputs whose dilates by that slot's coefficient lie in an intersection of two translates. The preimage is contained in a progression of at most the length of the intersection. Its lower length bound and the least common multiple formula force both steps divided by their gcd to be bounded. Applying this to each original step and the third step bounds the reduced ratios of all pairs. The least common multiple divided by any one step is at most the product of the other reduced ratios. Splitting accordingly therefore costs only boundedly many pieces. With a single retained progression there is no comparison to make. This verifies the common-step hypothesis needed for necessity, since the question asks for existence of a sequence.

#### A product with groups of directions.

Write $V$ for the prime-exponent vectors of coefficient magnitudes. Rank zero is excluded by Johnson's rational-base theorem with all exponents zero. In positive rank use Johnson's distinctness result. In the notation of his lattice identity the obstruction to repetition can also be seen directly. For nonnegative integral $x$ one has $\sum_i k(x+v_i)=1$ with $k$ nonnegative and integral. Choose $x$ so deep that all $x+v_i-v_j$ are nonnegative. A positive summand at $x+v_i$ would be counted twice or more at $x+v_i-v_j$ if $v_j$ were repeated. Thus the mask has $h$ distinct terms.

By the cited rank theorem the factors of the mask with absolute value exceeding one at the all-ones point are, up to units,

$$
               \Phi_{\ell_j^{a_j}}(X^{d_j}),\qquad
               \prod_j\ell_j=h ,
$$

with $\ell_j$ prime. The directions $d_j$ are nonzero, primitive, nonnegative and span the difference space. Different factors may have the same direction.

Partition the indices into nonempty classes $J_1,\ldots,J_b$ whose rational spans are in direct sum. Set $H_i=\sum_{j\in J_i}\mathbb Z d_j$ and $h_i=\prod_{j\in J_i}\ell_j$. The coset calculation in Johnson's equality case works with whole classes. Reduce the exponents modulo the subgroup generated by the directions of any subcollection of factors. Each of those monomials becomes one, so that product of factors becomes the corresponding product of primes. The other factor of the mask has integer coefficients in the quotient group ring, even in the presence of torsion. Thus each coset count is divisible by the product of the chosen primes. Reversing all exponents only negates the coset labels.

Using every factor puts $V$ in a single coset of $\bigoplus_i H_i$. Subtract a representative and use the unique coordinates in this direct sum. Project to $H_i$ by forgetting all other coordinates. Applying the coset calculation to all classes except $J_i$ shows that each occupied fiber has size divisible by $h/h_i$. There are at most $h_i$ coordinate values. The product of the projection sizes is at least $|V|=h$ and at most $\prod_i h_i=h$. Therefore every size is maximal and every combination occurs, including when directions within a class are dependent.

#### Excluding two one-dimensional classes.

Suppose two classes are one-dimensional. In each, all primitive nonnegative directions agree. Its coordinate set is an integer set on this direction, of size $h_i\ge2$. Shift each of the two minima to zero. The two directions give multiplicatively independent integers $P,Q>1$ by taking the products of the coordinate primes to the indicated powers. For each choice of the other class coordinates, the value at both minima is an actual coefficient magnitude, hence a positive integer. These values are precisely common additional multipliers for the two-dimensional product. The rectangular obstruction permits arbitrary signs and excludes the result. In particular if the distinct directions are independent, group parallel directions together. Rank at least two is then impossible.

#### Consequences.

Write $r$ for the multiplicative rank and $\Omega(h)$ for the number of prime factors counted with multiplicity. For $r\ge2$ the preceding conclusion gives

$$
                  r+1\le\#\{d_j\}\le\Omega(h).
$$

For $h$ prime or a product of two primes this is impossible. In rank one take a primitive integral generator of the rational line of differences, oriented so that the corresponding product $R$ of prime powers exceeds one. This is possible by unique factorization. Differences are integral multiples of that generator by the Bezout identity for its coordinates. Subtract the least scalar coordinate. The magnitudes are $gR^e$ with $g$ the smallest magnitude, $R$ rational and minimum exponent zero. Johnson's rational-base theorem forces $R$ integral and the distinct exponents to tile $\mathbb Z$. The least magnitude is then the gcd. The digit construction gives the converse. In particular for $1,B^a,B^b,B^{a+b}$ with $B\ge2$ an integer and $a,b$ distinct coprime positive integers, apply the rational-base theorem directly with $R=B$. The tiling calculation in the first section gives exactly opposite parity.

For $2\le h\le23$, this leaves only $8,12,16,18,20$ for further examination by these arguments. At $8,12,18,20$ only rank two with three distinct directions remains. At $16$ the possibilities left here are rank two with three or four distinct directions and rank three with four. For general $h=p^k$, every remaining rank greater than one needs at least one more distinct direction than its rank and at most $k$ such directions. These are necessary restrictions. They leave the dependent masks to be analyzed.

## Removing a common direction in the nine-cell problem

#### Proposition.

Let $p=3$ in the residual array. A matching whose slope is neither zero nor one cannot be internal to every cell. In particular every noncoordinate matching must have a crossing between cells. The conclusion allows parallel matchings subject to the original distinct-level condition. It concerns the residual array and makes no claim that this array is a necessary reduction of every weighted sumset.

Write $\lambda$ for the internal noncoordinate slope and $\eta$ for the other one. If $\eta$ is not integral at three, its matching cannot leave any group, by the crossing residue test. This would close all groups under both colors. We can therefore assume that $\eta$ is integral at three. No such extra assumption on $\lambda$ is required.

#### A cubic identity for four positions.

For a list $w$ of four positions let

$$
 P(w)=(w_1+w_2-w_3-w_4)(w_1-w_2+w_3-w_4)(w_1-w_2-w_3+w_4).
$$

This is symmetric, as is seen by the three adjacent transpositions. In each cell number the positions so that $1,2$ and $3,4$ are the first matching pairs. For the last two contrasts in the product the $s$ contrast is $\lambda$ times the $x$ contrast and the $t$ contrast is $(1-\lambda)$ times the $x$ contrast. The first contrasts simply add. Hence

$$
                  P(x)=P(s)/\lambda^2+P(t)/(1-\lambda)^2 .
$$

This uses no division by a contrast. In particular the sum of $P(x)$ over the cells of a group is independent of the group because the right side uses each row and column once.

Suppose every group has some odd level. Here an odd level means an $x$ value occurring an odd number of times in a cell. Rescale both coordinates temporarily by $3^{-\alpha}$. The row and column means $a_i,b_j$ are integral at three with residues $i,j$, respectively. The group mean $\mu=\sum_i(a_i+b_i)/3$ is integral at three too, since the sum vanishes modulo three. A four-polygon group, if present, has constant cell mean and hence index congruent to $\mu$. Each of the two groups of indices different from $\mu$ modulo three must have exactly two polygons at distinct levels $A,B$, with the other two positions at a common level $C$ in each cell. Write $M_r=(A+B)/2$ in such a group. Then

$$
       P(A,B,C,C)=(A-B)^2(A+B-2C)
                   =4(A-B)^2(M_r-a_i-b_j).
$$

Averaging gives the same nonzero number $4(A-B)^2(M_r-\mu)$ for these two groups. The two differences $M_r-\mu$ are units with opposite residues modulo three. Their ratio would be a rational square. A rational square that is a unit at three has residue one, a contradiction. Thus there is an even group. Return to the original coordinates.

#### A parity and symmetry reduction.

A level with odd multiplicity in one cell of a group has odd multiplicity in all its cells, since every polygon contributes once per cell at a common level. Some group must have such a level. Indeed the mask of all points, counted with multiplicities, is divisible by both step binomials. They are coprime for nonparallel directions as in the group argument above. They are also coprime in the parallel case. In a primitive direction a common root of $1+z^a$ and $1+z^b$ would have order of binary valuation both $1+v_2(a)$ and $1+v_2(b)$, which are distinct. On projection to $x$ the resulting product has value four at one. If all coefficients were even, this product would still divide the halved mask over the integers by monic division after clearing Laurent units and signs. Its value four cannot divide $36/2$.

Choose an even group. In each of its cells the internal matching with nonzero $x$ displacement forces two distinct levels, each occupied twice. Both edges join the levels. They translate the lower pair by the same vector to the upper pair. Both marginal lists are therefore centrally symmetric, allowing repetitions. Since a group visits every row and column, all lists have this symmetry.

Every group with an odd level now has constant cell mean. With four polygons this is immediate. With two polygons at distinct levels the symmetry equations of the crossing count force the remaining pair to lie at their midpoint, since $\lambda$ and $1-\lambda$ are nonzero. There is at most one constant-mean group by the common mean and its residue. Hence there is exactly one group with an odd level, say $G_r$. Its cells have one common $x$ list and mean $M$. Both other groups have even levels and cannot have four polygons. In each such cell at least one same-level pair has finite gap valuation, so its absolute $s$ gap $G$ is positive. Translation makes that gap the same at both levels.

#### A common product of widths.

Write $a_i,b_j$ for the row and column means, so $a_i+b_{r-i}=M$. For a centered list of four numbers written $(\pm u\pm v)/2$ with both signs independent and $u,v\ge0$, the unordered pair of widths is unique. The maximum absolute value and the minimum absolute value give the two widths by sum and difference. Put $l=|\lambda|$ and $b_*=|1-\lambda|$. In an even cell with level separation $D$ the widths are

$$
                 \{lD,G\}\quad\hbox{and}\quad\{b_*D,G\}
$$

for the $s$ and $t$ coordinates, respectively. The product of row widths divided by $l$ and the product of column widths divided by $b_*$ are both $DG$. The six even cells form a connected cycle on the three rows and three columns. These six normalized products therefore have one positive value $K$.

#### The exceptional group.

In a cell of $G_r$ first consider two parallel matching edges of equal absolute $x$ length $d$. Orient them with increasing $x$. Their midpoints have coordinate differences $U,V$ in the two coordinates. The widths in the two lists are $\{ld,|U|\}$ and $\{b_*d,|V|\}$. Thus $|U|=|V|=K/d$. Opposite signs would put the two midpoints at the same $x$ level, making the entire list even. Hence $U=V$ and this cell is a parallelogram with one direction of slope $\lambda$ and the other of slope $1/2$ in $(x,s)$, allowing collinear sides.

If the two lengths $d_1,d_2$ differ, each matching edge joins opposite positions in each centered list. Indeed in a four-position centrally symmetric list any partition other than the opposite pairing has equal absolute gaps, by writing the list as $w,-w,z,-z$. Thus the $x$ list has offsets $\pm d_1/2,\pm d_2/2$. Its centered $s$ list has widths $l(d_1+d_2)/2,l|d_1-d_2|/2$, and the column widths have $b_*$ in place of $l$. Equality of the two normalized products forces $l=b_*$, so $\lambda=1/2$. Every centered point then has identical $s$ and second-coordinate offsets. This also follows for the equal-length case when $\lambda=1/2$.

#### When the choice of length varies.

If $\lambda\ne1/2$, only the equal-length case occurs. The common $x$ list in $G_r$ determines the unordered pair $\{d,2K/d\}$ by the width formula. To fix which width is the first one, note that $d$ has the prescribed binary valuation of the first step. If the two different widths are both admissible, we still need consistency across cells. In an even cell $(i,j)$ let $d_i,d'_j$ be the lengths in the two exceptional cells on its row and column. Then

$$
           \{lD,G\}=\{ld_i,K/d_i\},\qquad
           \{b_*D,G\}=\{b_*d'_j,K/d'_j\}.
$$

If $d_i\ne d'_j$ then $d_i d'_j=2K$. With no swap in either equality the lengths agree. With one swap the product would be $K/l$ or $K/b_*$, forcing $l=1/2$ or $b_*=1/2$. With two swaps the alternative is $ld_i=b_*d'_j$. The two exceptional cells at these indices also determine the even cell obtained by exchanging them, namely $(r-j,r-i)$ modulo three. The two-swap equation cannot hold in both orders for distinct positive lengths. Hence at least one order has a single swap, forcing $\lambda=3/2$ or $-1/2$ since $\lambda=1/2$ was set aside.

Write $\delta$ for the common valuation of the first projected edge lengths. In the varying case both possible widths $d_i,2K/d_i$ in the exceptional $x$ list have valuation $\delta$. They are distinct, so the four levels are distinct, all occupied by polygons. We have $v_2(K)=2\delta-1$ and $\beta=v_2(G)=\delta-1$ in every even cell. The $s$ coordinate of the lowest polygon in row $i$ is

$$
                a_i-\lambda d_i/2-(2K/d_i)/4.
$$

All these values agree modulo $2^{\beta+1}$. The change of the subtracted part on switching the lengths is $(2\lambda-1)(d_i-d'_j)/4$ up to sign, of valuation at least $\delta$, since $2\lambda-1=\pm2$. It follows that all $a_i$ agree modulo $2^\delta$. Congruences of rational numbers here and below mean inequalities on the valuation of the difference.

All even cell centers $a_i+b_j=M+a_i-a_{r-j}$ are then congruent to $M$ modulo $2^\delta$. Their levels have offsets $\pm D/2$ of valuation $\delta-1$. The exceptional levels, with offsets $(\pm d_i\pm(2K/d_i))/2$, are congruent to $M$. Thus at the binary split modulo $2^\delta$ the two classes have sizes 24 and 12, and agree modulo $2^{\delta-1}$. A second projection of valuation below $\delta-1$ is impossible. At valuation $\delta-1$ the sizes must agree. At any higher valuation no edge can leave $G_r$. Below we rule this out also for parallel slopes.

#### Obtaining a uniform parallelogram side.

Temporarily set aside the case just found that would close $G_r$. For $\lambda\ne1/2$ all remaining exceptional lengths are the same $d$. In an even cell the two width equations above give $D=d$. Indeed $D\ne d$ would require swaps in both lists and $l=b_*$. Hence $G=K/d$ throughout.

For $\lambda=1/2$, all exceptional cells have identical centered coordinate lists, since their two offsets agree pointwise and sum to the given $x$ offset. Their two positive widths $u,v$ are common to all rows and columns. An even cell has $\{D/2,G\}=\{u,v\}$. If $u,v$ have different valuations, $D/2$ must always be the one of valuation $\delta-1$, so $D=d$ and $G$ are common. If their valuations agree, both are of valuation $\delta-1$, and $\beta=\delta-1$. In this last case, when $u\ne v$, all four exceptional levels are distinct. The $s$ coordinates at the lowest level are $a_i-(u+v)/2$, so the same polygon congruence gives $v_2(a_i-a_j)\ge\delta$. The same 24 versus 12 argument forces $G_r$ closed, with exceptional offsets $\pm u\pm v$. Set this case aside too. When $u=v$ there is only one choice of $D,G$ anyway. This covers all possibilities. For $\lambda=1/2$ the exceptional points can be paired along the side of $s$ width $d/2$ since the two centered coordinates coincide. This pairing need not be the one originally specified.

#### The two cases set aside.

In each case the second valuation $\delta_2$ is strictly larger than $\delta$ and $G_r$ is closed. For nonparallel directions the proof in the section on one internal matching and one closed group applies verbatim. Its only use of integrality at three for the first matching was to keep edges in a cell once the group was closed, and the first matching here is already internal.

For parallel directions consider the three lines of slope $\eta$ on the index array. Each contains one cell of $G_r$ and two even cells. No second edge can be internal to an even cell, where every nonzero projected gap has valuation $\delta$. Thus the two even cells must send all their points to each other. In the varying case with $\eta=\lambda=3/2$ the lines are rows. The averages of the invariant $s-\eta x$ would agree in the two cells, forcing their column means equal. For $\eta=-1/2$ interchange the coordinates. For $\eta=\lambda=1/2$ the cells have indices $(i,r-l),(l,r-i)$. Their invariant lists about their respective means are two copies of each of $\pm G/2$. Equality of the lists gives equal widths $G$ and hence the same separation $D=K/G$. Their $x$ centers differ by $2(a_i-a_l)$ of valuation at least $\delta+1$ by the polygon congruence. Pairing opposite offsets would give a gap of valuation $\delta$, so the projected differences all have magnitude $|2(a_i-a_l)|$. As the three lines give all pairs, their common finite valuation is impossible. This disposes of both cases.

#### Removing the factor.

We may therefore write all four points in any cell, with multiplicity, as the two translates by $\pm h_0/2$ of its two residual points, where $h_0$ has coordinate components $(\lambda d,(1-\lambda)d)$. In $(s,t)$ coordinates the residual points are

$$
 (a_i,b_j)\pm(G/2,G/2)\quad\text{on }G_r,\qquad
 (a_i,b_j)\pm(G/2,-G/2)\quad\text{elsewhere}.
$$

This follows from the equal-length midpoint description and from translation of the two even levels. Each residual point has the original cell residues since it is a midpoint of two positions in the same cell and two is invertible at three.

Let $k$ denote the second step. Work in a lattice with a common denominator for all exponents, and denote its Laurent monomials by $X^w$. The mask is the residual mask times $X^{-h_0/2}(1+X^{h_0})$. The binomial $1+X^k$ is coprime to this factor, so divides the residual mask. In parallel directions this uses $v_2(d)=\delta$, unchanged even if the chosen pairing differs from the given one, and the distinct level of $k$. Enlarging the lattice changes both levels by the same amount. This still gives an actual matching. In each coset of $\mathbb Z k$ the coefficients of the residual mask along the integer translates have zero alternating sum, by expanding the product with $1+X^k$. Hence there are equally many even and odd positions counting multiplicities. Pairing them arbitrarily gives displacements that are odd multiples of $k$. In particular all projected gaps have one finite binary valuation.

#### Three lines.

The residual matching stays on lines of direction $(\eta,1-\eta)$ modulo three. Each line has one cell of $G_r$ and two even cells. In either even cell the two residual points have the same $x$ coordinate, so they cannot match each other. Counting ends forces at least one edge between those two cells. Either the exceptional points are paired internally or there is one edge between each pair of cells on the line.

For the invariant $s-\eta x$ the two even cells each have absolute gap $G$ and the exceptional cell has gap $|1-2\eta|G$. Internal matching requires the last gap to vanish. In the triangle case, traversing the three matches and the three within-cell differences gives a zero sum of signed gaps, so the last gap is zero or $2G$. Consequently $\eta$ is $1/2,3/2$ or $-1/2$.

For $\eta=3/2$ the lines are rows. On the required edge between the two even cells the absolute $s$ gap is $G$, since the row center is the same and the slope is nonzero. The difference between their column means thus has magnitude $2G/3$. As the exceptional cells occupy each column once, all three pairwise distances of the column means would be the same positive number. This is impossible on a line. For $\eta=-1/2$ interchange the coordinates. Finally $\eta=1/2$ gives lines of constant $i-j$. On writing $j=r-l$ the two even cells on each line correspond to $(i,l)$ and $(l,i)$ with $i\ne l$. Their $x$ difference is $2(a_i-a_l)$ up to sign. All three differences would have the same finite binary valuation, again impossible. The contradiction finishes the exclusion of an internal noncoordinate matching. It leaves the case of two matchings moving between cells and the case of an internal coordinate direction. A change of cell inside a group is possible for a slope not integral at three. For slopes integral at three the result forces a group crossing for every noncoordinate color.


# Ferromagnetic spin and cluster observables

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-O007 · First edition · v1.0.0

**Subject** · Mathematical physics

Which finite and asymptotic estimates follow from the specified current and field comparisons? The scale-dependent conclusions have analytic inputs beyond the finite identities.

## Definition and normalization

## Estimates and logical dependence

Use the nearest-neighbor ferromagnetic Ising model on $\mathbb Z^3$ in zero field and the infinite-volume free state unless another boundary is specified. Write $G_{ij}=\langle\sigma_i\sigma_j\rangle$, $X_R=\sum_{\lVert x\rVert_\infty\le R}G(0,x)$, $\chi=\lim_R X_R$, and $U_4$ for the four-spin expectation minus the sum of the three paired products. Below criticality take $r$ to be the first integer radius collecting at least half the susceptibility. A pointwise lower bound of order $R^{-3/2}$ on a shell of order $R^3$ sites yields $X_R\gtrsim R^{3/2}$. Conversely, a pointwise upper bound by $CX_R/R^3$ and $X_R\le C'R^{2-\epsilon}$ imply decay at least as fast as $R^{-1-\epsilon}$. These implications require no exponent limits.

For a finite graph set $h_z=\sum_a f(a)G(a,z)$ with $f,b\ge0$ and $\kappa=(1+1/\sqrt3)/3$. The proposed observation refinement is

$$
\left(\sum_z b_z h_z^4\right)^2
 \le -6\kappa U_4(f,f,f,f)\sum_{z,w} b_zb_w h_z^2h_w^2
 \left(\frac{G(z,w)}{1+G(z,w)}\right)^2 .
$$

Here multilinear arguments mean smeared spins. The comparison of currents leading to this inequality must be checked separately. In a random-cluster configuration the sum over clusters of the product of their four intersection sizes equals the number of ordered site quadruples in a single cluster by direct expansion. This is an identity even for overlapping boxes.

Normalize $\sum_x f(x/R)\sigma_x$ by $\sqrt{R^3X_R}$. Suppose $f$ is nonnegative and bounded below on four boxes containing order $R^3$ sites each. If $-U_4$ is nonnegative everywhere and bounded below by $c(X_R/R^3)^2$ on quadruples from those boxes, the negative normalized cumulant is at least a positive constant since $R^{12}(X_R/R^3)^2=(R^3X_R)^2$. Convergence through fourth moments then excludes a centered Gaussian limit. Neither the four-point premise nor uniform integrability follows from this algebra.

## An explicit matrix implication

Write $C_{xy}(tv)$ for the covariance at imaginary field $itv$, $V=\operatorname{diag}(v)$ with $v\ge0$, and $R_{xy}=\sqrt{C_{xy}}$ entrywise. Assume nonnegative continuous entries before the first zero and the derivative estimate

$$
\left\lvert\frac{d}{dt}\sqrt{C_{xy}(tv)+\delta}\right\rvert
 \le (RVR)_{xy},\qquad\delta>0.
$$

Integrate and let $\delta$ decrease to zero. With $P=R(0)$ this gives $R\le P+\int_0^t RVR$. The nonnegative series $Y=P(I-tVP)^{-1}$ converges for $t\rho(V^{1/2}PV^{1/2})<1$ and satisfies $Y'=YVY$. On a common compact interval the largest positive entry of $R-Y$, or zero, is bounded by a fixed constant times its own integral, using $RVR-YVY=(R-Y)VR+YV(R-Y)$. Gronwall gives $R\le Y$. This deduction retains the first-zero restriction. The next argument proves the derivative bound and excludes a premature first zero.

## From stability to a zero-free interval

Here we supply the derivative premise and the continuation argument for the finite graph estimate. They use no scaling-limit assumption. Let the underlying Ising graph be finite, have nonnegative couplings and no field before introducing the variables. Put

$$
f(t)=\mathbb E\exp(i\sum_x t_x\sigma_x),\qquad
 \Delta_{xy}=f_x f_y-ff_{xy}.
$$

Subscripts are real partial derivatives. Spin reversal makes $f$ real for real $t$. We use the multivariate Lee--Yang theorem in its disk form: a finite ferromagnetic partition function is nonzero when all local ratios of the positive to negative spin weights are strictly inside the unit disk. The real stability test used below is the bivariate Rayleigh difference criterion, associated with Branden and with Wagner and Wei's discriminant argument. The corrected Ursell function argument of Camia, Jiang and Newman is a separate route to positivity.

**A denominator-free inequality.** 
For fixed real $t$ consider

$$
Q(s)=\mathbb E\left[\exp(i\sum_x t_x\sigma_x)\prod_x(1+i s_x\sigma_x)\right].
$$

For all $\Im s_x>0$ the local ratios have modulus
$|(1+i s_x)/(1-i s_x)|<1$. Thus this real multiaffine polynomial is stable. It is not identically zero since the local substitution is invertible. For $x\ne y$ set all other variables to zero by a limit from the upper half-plane. By Hurwitz's theorem $f+s_x f_x+s_y f_y+s_xs_y f_{xy}$ is stable or zero identically. If $\Delta_{xy}<0$, solving for $s_y=-(f+s_x f_x)/(f_y+s_x f_{xy})$ sends the open upper half-plane to itself, a contradiction. For $x=y$ one has $\Delta_{xx}=f_x^2+f^2$. This proves $\Delta_{xy}\ge0$ at every real point, including a zero of $f$.

**The three-index inequality.** 
Where $f\ne0$, put $M_z=-f_z/f$, $C_{xy}=\Delta_{xy}/f^2$ and $K_{xyz}=\partial_z C_{xy}$. The shift $t\mapsto t+u e_z$ replaces $f$ by $cf+sf_z$ with $c=\cos u,s=\sin u$. Write $g=c-M_z s$. The identity
$\Delta_{xy}(fg)=g^2\Delta_{xy}(f)+f^2\Delta_{xy}(g)$ follows from the product rule. Since $\partial_x M_z=C_{xz}$, we obtain

$$
\Delta_{xy}(cf+sf_z)/f^2=C_{xy}g^2+K_{xyz}gs+C_{xz}C_{yz}s^2 .
$$

This holds with repeated indices and without dividing by $g$. Homogeneity and the invertible map $(c,s)\mapsto(g,s)$ show that the quadratic form is nonnegative on the whole plane. Its discriminant gives $|K_{xyz}|\le2\sqrt{C_{xy}C_{xz}C_{yz}}$, including the zero cases.

**Spectral bound for a signed direction.** 
In fact take any real vector $v\ne0$, with either sign allowed, and $V=\operatorname{diag}(|v_x|)$. Along $t v$, differentiating $\sqrt{C_{xy}+\varepsilon}$ and using the last estimate yields the majorant in the previous section, with this $V$. The initial matrix $P_{xy}=\sqrt{G_{xy}}$ is entrywise nonnegative. The nonzero eigenvalues of $VP$ agree with those of $V^{1/2}PV^{1/2}$ by the product identity for characteristic polynomials. Thus the comparison remains bounded on every compact interval below the inverse spectral radius. If a first zero $a$ occurred inside this interval, $f(tv)$ would have a finite order $m\ge1$ there since it is entire and equals one at zero. But

$$
v^{\mathsf T} C(tv)v=-\frac{d^2}{dt^2}\log|f(tv)|
        =\frac m{(a-t)^2}+O(1)
$$

would contradict entrywise boundedness. This proves the zero-free interval
$|t|<1/\rho(V^{1/2}PV^{1/2})$. For the uniform direction it implies the further lower bound $(\max_x\sum_y\sqrt{G_{xy}})^{-1}$ by the row-sum bound. On independent spins $P$ is the identity, and the exact first positive zero is $\pi/(2\max_x|v_x|)$, consistent with the result. No scalar square root of a matrix in the operator sense is used.

**Consequences for cumulants.** 
For the uniform direction the positive zero heights $a_i$, with multiplicities and periodic copies, satisfy

$$
\log f(t{\bf1})=-\sum_{j\ge1}\frac{t^{2j}}j\sum_i a_i^{-2j},
                  \qquad |t|<a_1 .
$$

Indeed the polynomial in the exponential of twice the field has Lee--Yang roots on the unit circle. The resulting real zeros of the even entire characteristic function have linear counting growth. Pairing opposite zeros in its order-one Hadamard product cancels the linear factors in the exponent. Evenness and $f(0)=1$ remove the remaining exponential. Expanding the logarithms is absolutely legitimate inside the first zero. With $S_j=\sum_i a_i^{-2j}$ this gives $(-1)^{j-1}\kappa_{2j}=(2j)!S_j/j$, where $\kappa$ denotes the ordinary real-field cumulant. Cauchy--Schwarz gives $S_j^2\le S_{j-1}S_{j+1}$ for $j\ge2$, hence

$$
S_1(S_2/S_1)^{j-1}\le S_j\le S_1 a_1^{-2(j-1)}.
$$

For example, bounds $S_2/S_1\ge cL$ and $a_1^{-2}\le CL$ give two-sided comparisons for every fixed order. These two hypotheses are separate from the finite-graph argument. Transferring them uniformly in the three-dimensional critical regime requires the indicated correlation estimates.

**Susceptibility shells.** 
For an infinite-volume translation-invariant two-point function suppose the shell masses out to radius $r$ total at most $\chi$ and the sums on $jr<\|x\|_\infty\le(j+1)r$ are bounded by $C\chi e^{-bj}$ for $j\ge1$ with $b>0$. There are at most $C_0(j+1)^2r^3$ sites on such a shell, including $j=0$ after adjusting the constant. Cauchy--Schwarz on each shell and summation give $\sum_x\sqrt{G(0,x)}\le C_1\sqrt{\chi r^3}$. If finite free correlations are bounded by the infinite-volume ones, the same first-zero lower estimate follows uniformly in the finite graph. This establishes the precise role of exponential tail control. A half-mass identity by itself supplies no estimate on distant shells.

## The observation term in the current comparison

This derivation uses Huang's two-current identities and the comparison just before the last estimate of the double hit in the cited Theorem 4.2. We specify those inputs to separate the finite calculation from the question of uniform critical scales. For a finite ferromagnetic graph take one current with sources $a,d$ and an independent sourceless current. Let $C$ be the component of $a$ in the union of the supports. Denote probability and expectation multiplied by $G(a,d)$ by $\mathcal P,\mathcal E$, using zero measure when that factor is zero. For $g=G(z,w)$ write $D=g-G_{C^c}(z,w)$, with the restricted correlation defined as zero if a marked vertex is deleted. The two inputs are

$$
\begin{aligned}
 \mathcal P(z\in C)&=G(a,z)G(d,z),\\
 M_{ad}=\mathcal P(z,w\in C)
 &=g\{G(a,z)G(d,w)+G(a,w)G(d,z)\}-\mathcal E D^2 .
 \end{aligned}
$$

If either observation vertex is hit then $D=g$. Inclusion and exclusion therefore give

$$
\mathcal E D^2\ge g^2\{G(a,z)G(d,z)+G(a,w)G(d,w)-M_{ad}\}.
$$

Sum with weights $f(a)f(d)$, calling the summed hit mass $M_f$. This gives

$$
(1-g^2)M_f\le2g h_z h_w-g^2(h_z^2+h_w^2)\le2g(1-g)h_z h_w .
$$

Thus $M_f\le2g h_zh_w/(1+g)$. At $g=1$ use the single hit bound $M_f\le\min(h_z^2,h_w^2)$.

In the notation $J=-U_4/2$ the comparison input for four labeled sources is

$$
\left(\sum_z b_z\prod_{i=1}^4G(a_i,z)\right)^2
 \le\kappa J(a_1,a_2,a_3,a_4)
           \sum_{z,w}b_zb_w\sum_{ij|kl}M_{a_i a_j}(z,w)M_{a_k a_l}(z,w).
$$

This is the common-hit Cauchy--Schwarz step. The two factors on the right are from the two separate current pairs for a fixed pairing. To allow coincident labels attach one new leaf of coupling $K>0$ per label and move the labels there. Conditioning each leaf spin on its neighbor multiplies the single-spin correlation row by $\tanh K$ and the multilinear cumulant by $(\tanh K)^4$. For a labeled leaf its incident current is odd in the corresponding source current and even in the sourceless one. Summing edge multiplicities leaves the old current laws unchanged, so each weighted $M$ gains $(\tanh K)^2$. The factors cancel. Take square roots, sum over the four labels with product weights and use Cauchy--Schwarz once more. For equal weights the three pairings give $3M_f^2$, proving the opening observation estimate.

For finite susceptibility in a translation-invariant free state write $B_*=\sum_x(G(0,x)/(1+G(0,x)))^2$ and $D_4^+=-\sum_{a,b,c}U_4(0,a,b,c)$. Take the two test functions to be the same growing box indicator. The mean of $h_z^4$ in the box tends to $\chi^4$ since a fixed-width boundary layer has vanishing density and the inner row sums dominate the corresponding truncation. The right side is at most $6\kappa |V|^2 D_4^+\chi^4 B_*$ on a box $V$ by $J\ge0$. Finite supports pass to the free limit through spin moments. Division yields

$$
D_4^+\ge(3-\sqrt3)\chi^4/(4B_*).
$$

**Unequal weights.** 
Write $h_i(z)=\sum_a f_i(a)G(a,z)$, $H_{ij}=h_i(z)h_j(w)+h_i(w)h_j(z)$, and use $M_{ij}$ for the hit mass summed with weights $f_i,f_j$. The single hit formula implies $G(a,w)G(w,z)\le G(a,z)$, and likewise with $w,z$ exchanged. For $0<g<1$ put

$$
t=(1-g)/(1+g),\quad a_i=(h_i(z)+h_i(w))/2,\quad
 y_i=(h_i(z)-h_i(w))/(2a_i).
$$

If $a_i=0$ all terms involving that label vanish. Otherwise $|y_i|\le t$. Substituting the hit loss and collecting terms gives

$$
M_{ij}\le2a_i a_j\frac{g}{1+g}(1-y_i y_j/t),\qquad H_{ij}=2a_i a_j(1-y_i y_j).
$$

Sum products over the three pairings. After dividing out $g^2/(1+g)^2$ the ratio of the two sums is bounded by

$$
\frac{3-t^{-1}\sum_{i<j}y_iy_j+3t^{-2}\prod_i y_i}
      {3-\sum_{i<j}y_iy_j+3\prod_i y_i}.
$$

It is fractional linear separately with positive denominator and attains its maximum at a vertex. For four equal signs it is $(1-t)^2/(1-t^2)^2$ and for three equal signs $(1-t^2)/(1-t^4)$, both at most one. For balanced signs it is $(3+2t+3t^2)/(3+2t^2+3t^4)\ge1$. Thus the coefficient multiplying $\sum H_{ij}H_{kl}$ is

$$
\frac{g^2}{(1+g)^2}\frac{3+2t+3t^2}{3+2t^2+3t^4}\le\frac{g^2}{(1+g^2)^2}.
$$

The last bound follows also by maximizing each ratio separately at $y_i y_j=-t^2$. At $g=0$ use the double hit formula and at $g=1$ the single hit estimate. This optimizes the indicated algebraic comparison only.

**A scale estimate without an exponent limit.** 
Use the critical three-dimensional axis bound of Duminil-Copin and Panis together with axial monotonicity and the infrared upper bound. Precisely, with $u_j=G(0,je_1)$ the inputs are $u_j\le CX_j/j^3$, $X_{4R}\le CX_R$, $X_j\le Cj^2$ and

$$
u_R\ge c\left(X_{4R}+R\sum_{j\le4R}(j+2)u_j\right)^{-1}.
$$

If $X_j\le C_\beta j^\beta$ for $\beta>1$ and $M=X_R$, splitting at $M^{1/\beta}$ gives

$$
\sum_{j=0}^{4R}(j+2)u_j
 \le C_\beta\left(1+\sum_{j=1}^{4R}\min(j^{\beta-2},M/j^2)\right)
 \le C'_\beta M^{1-1/\beta}.
$$

Because $M^{1/\beta}\le C'_\beta R$ this gives $CM/R^3\ge c_\beta/(RM^{1-1/\beta})$, hence $M^{2-1/\beta}\ge c'_\beta R^2$. Taking $\beta=2$ yields the power $4/3$. Taking $\beta$ down to $\alpha_+=\limsup\log X_R/\log R$ yields $\liminf\log X_R/\log R\ge2\alpha_+/(2\alpha_+-1)$. These are growth statements and leave open the extra hypotheses of the uniform four-point estimates.

## From mass estimates to observables

**A moment hypothesis that can be removed.** 
Consider a finite graph at zero field with couplings $J_e\ge0$, absorbing inverse temperature into $J$. For $2s$ labeled spin insertions (allowing repetitions), their joint moment is at most the sum over pairings of the products of two-spin moments. Here is a direct counting proof of this standard Ising inequality. Expand every interaction exponential. After summing over spins the numerator is a sum of $\prod_e J_e^{m_e}/m_e!$ over multigraphs with odd vertices exactly those carrying an odd number of marks. The denominator is the corresponding sum for no marks. Multiply the numerator by the denominator and fix the combined edge multiplicities. Color the distinguishable copies red and blue. After factoring out the combined factorial denominators, the count is precisely that of colorings with all the prescribed sources red and no blue sources, by the binomial formula.

In the component of the first mark in the combined graph there is another mark, since every component has an even number of marks. Fix the least such partner and a path between them using only the combined graph. An empty path works at coincident sites. Reversing colors on this path is injective and moves the two source labels to blue, retaining all others in red. Summing over partners bounds the product by the sum of products with the paired sources separated. Divide by the squared partition sum and iterate on the remaining marks. Finite-volume limits preserve this inequality.

For bounded $f\ge0$ supported in a fixed cube let $Y_R$ be the spin sum normalized as above. A row sum gives $\mathbb E Y_R^2\le C_f X_{\lceil C_fR\rceil}/X_R\le C'_f$ by doubling. Expanding and applying the pairing bound gives

$$
\mathbb E Y_R^{2s}\le (2s-1)!!\,(\mathbb E Y_R^2)^s.
$$

In particular the fourth-moment contribution on $|Y_R|>L$ is at most $15(C'_f)^3/L^2$. Truncation at continuity points now gives convergence of moments through order four along any weakly convergent subsequence. Thus in this setting the uniform cumulant deficit suffices without a separate moment convergence assumption. The deficit itself still needs a spatial estimate.

**Two ways to obtain shell estimates.** 
Use the critical inputs of the preceding scale estimate and the axial comparisons
$u_{3j}\le G(0,x)\le u_j$ for $\|x\|_\infty=j$ from the Messager--Miracle-Sole inequalities. First suppose that for some $\delta>0$,
$X_j/X_R\le C(j/R)^{1+\delta}$ for $1\le j\le R$. Doubling and the axial upper estimate give

$$
\sum_{1\le j\le4R}(j+2)u_j
 \le C\sum_{1\le j\le4R}X_j/j^2
 \le C_\delta X_R/R.
$$

The term at zero can be included since $X_R/R$ is bounded below under this hypothesis. The axial lower estimate gives $u_R\ge c/X_R$. Comparing to $CX_R/R^3$ proves $X_R\ge c R^{3/2}$. If one also has $X_R\le C R^{3/2}$ this directly gives the target lower bound. In general one needs a further argument. Choose a large fixed $b$ with $X_{\lfloor R/b\rfloor}\le X_R/2$. At least half the mass lies at radii above $R/b$, so $u_{\lfloor R/b\rfloor}\ge c X_R/R^3$. Apply this at $R=3bj$ with integer $b$ to conclude
$G(0,x)\ge c X_j/j^3$. This also supplies the corresponding estimate on any fixed-ratio annulus.

Alternatively suppose the following critical input holds for some $0<\epsilon<1/4$,

$$
(j/R)^{3/2-\epsilon}\lesssim u_R/u_j
       \lesssim (j/R)^{1+\epsilon}\qquad(1\le j\le R).
$$

The outer half-shell and the axial comparisons give $X_R\gtrsim R^3u_R$. Conversely sum $Cj^2u_R(R/j)^{3/2-\epsilon}$ and absorb the origin using $u_R\gtrsim R^{-3/2+\epsilon}$. Thus $X_R\asymp R^3u_R$ and

$$
(R/j)^{3/2+\epsilon}\lesssim X_R/X_j
       \lesssim (R/j)^{2-\epsilon}.
$$

This proves both power improvements at criticality given that input. It does not extend a critical estimate uniformly to all subcritical temperatures.

**Annular mass and the free arm.** 
In the infinite-volume free FK law let $A=\{x:n\le\|x\|_\infty\le2n\}$ and $Z$ count its points in the origin cluster. Assume the shell estimates just obtained. Coloring each component with an independent fair sign shows that the probability that an even number of prescribed labels are all together is bounded above by their spin moment. The moment counts all partitions having even occupancy in each component. Consequently

$$
\mathbb EZ\asymp X_n,\qquad
 \mathbb EZ^3\le3X_{2n}|A|X_{4n}\le C n^3 X_n^2,\qquad
 \mathbb EZ^5\le15X_{2n}(|A|X_{4n})^2 .
$$

In each pairing sum the label paired to the origin first. Sum each remaining pair using one row bound. Following the Holder step of van Engelenburg, Garban, Panis and Severo, apply exponents three and $3/2$ to $Z{\bf1}_{Z>0}$. A nearest-neighbor path hits the inner surface before it exits, hence

$$
\Pr(0\leftrightarrow\{\|x\|_\infty=n\})
 =\Pr(Z>0)\ge(\mathbb EZ)^{3/2}(\mathbb EZ^3)^{-1/2}
 \ge c\sqrt{X_n/n^3}\ge c n^{-3/4}.
$$

No four-point lower estimate enters this implication.

**A cluster in a prescribed size interval.** 
Write $E_{ij}$ for connection of two labels and $E_*$ for common connection of all four. The same coloring rule gives the four-spin moment as
$\sum_{ij|kl}\Pr(E_{ij}\cap E_{kl})-2\Pr(E_*)$.
Association of the edge law gives $\Pr(E_*)\ge-U_4/2$. Thus a uniform lower bound on $-U_4$ of order $(X_n/n^3)^2$ for at least $c n^9$ triples from $A$ with first mark zero implies
$\mathbb E Z^3\gtrsim X_n T^2$, where $T=\sqrt{n^3 X_n}$. The contribution outside $[aT,bT]$ is bounded by

$$
a^2T^2\mathbb E Z+(bT)^{-2}\mathbb E Z^5
 \le C(a^2+b^{-2})X_n T^2.
$$

Fix $a>0$ small and $b$ large. Divide the surviving third moment by $(bT)^3$ for the lower probability and use the first moment divided by $aT$ for the upper one. The probability of that interval is therefore comparable to $X_n/T$. For four specified boxes the same lower bound follows for the expected product summed over clusters by summing $-U_4/2$ over their ordered quadruples. This last assertion bounds an expectation, without claiming concentration.

**Counting zeros with a quantitative cutoff.** 
In the notation of the finite-volume product formula put $L=\chi r^3$ with $r\ge1$ in the regime under consideration. Suppose $a_1^{-2}\le CL$ and $S_2\ge cL S_1$ in the same finite free volume. Then $a_1^{-2}\ge cL$ since $S_2\le a_1^{-2}S_1$. Terms with $a_i>\sqrt{2/(cL)}$ contribute at most $(cL/2)S_1$ to $S_2$. Each remaining term contributes at most $C^2L^2$. Thus the number of remaining zeros with multiplicities satisfies

$$
\frac{c S_1}{2 C^2 L}\le
 \#\{i:a_i\le\sqrt{2/(cL)}\}
 \le \frac{2S_1}{cL}.
$$

The upper bound sums their contributions to $S_1$. If $S_1\asymp |\Lambda|\chi$, the count is comparable to $|\Lambda|/r^3$. The cumulant formula gives $|\kappa_{2j}|\asymp_j |\Lambda|\chi^j r^{3(j-1)}$ for fixed $j$. These conclusions are finite-volume implications. They require the lower second reciprocal moment and variance bounds at the stated volume. They do not derive either bound by taking a thermodynamic limit.

## Recent inputs and a field estimate

For clarity, the critical relative estimate on $u_R/u_j$ above is equation (2.1) of Li, Mei and Xia, who credit Huang, Theorem 7.5. Their Section 2 records statements without proofs. Proposition 3.1 of their paper gives a separate reflection proof of a free arm lower estimate in terms of $u_{2R+2}$. The shell argument here identifies which inputs are needed for the mass method. The absolute spin bound of Wang and the relative bubble bound of Huebner are related results. Huebner's version 2 credits the earlier statement by Wang. An upper bound on the ratio of sums of squares does not by itself give the same ratio for sums of correlations. This study has not certified the cited formal developments or the full construction by Huang.

**Consequences of the wired estimate.** 
Let $1+e=\liminf_{R\to\infty}(-\log u_R)/\log R$ and let $\pi_w(R)$ be the critical wired probability of reaching the external vertex boundary of the radius $R$ cube. The infrared and axial bounds give $e\ge0$. In fact $e\le1/2$. Otherwise choose $1/2<b<\min(e,1)$. Then $u_j\le C_b j^{-1-b}$ for $j\ge1$. By summing shells $X_{4R}\le C_b R^{2-b}$, and $R\sum_{j=0}^{4R}(j+2)u_j\le C'_bR^{2-b}$. The axial lower estimate gives $u_R\ge c_b R^{-2+b}$, a contradiction for large $R$.

Invoke the wired lower exponent estimate in Theorem 1.1, equation (1.2), of Li, Mei and Xia. In particular it gives

$$
\liminf_{R\to\infty}\frac{-\log\pi_w(R)}{\log R}\ge \frac12 .
$$

Thus $\pi_w(R)\le C_s R^{-s}$ for each $0<s<1/2$, increasing $C_s$ over a finite initial interval. This already covers the weaker powers below $7/78$. It neither verifies the proposed mixed-current deletion step nor requires that step as an input.

Let $m_R^+(h)$ be the central spin mean in this cube with plus boundary and uniform dimensionless field $h\ge0$. Conditioning outside the cube and using monotonicity in boundary spins gives $M(h)\le m_R^+(h)$. Its derivative is the sum of central covariances with each interior spin. Fixed exterior plus spins are equivalent to additional nonnegative fields on the neighboring interior spins. By the Griffiths--Hurst--Sherman inequality each covariance decreases weakly as those fields and $h$ increase. At zero fields the finite free covariance is at most its infinite-volume counterpart by ferromagnetic monotonicity in the couplings. Integration and the wired spin identity now give

$$
M(h)\le m_R^+(0)+hX_R\le C_s R^{-s}+C h R^2 .
$$

Take $R=\lceil h^{-1/(2+s)}\rceil$ for $0<h<1$. The resulting exponent $s/(2+s)$ approaches $1/5$ from below, giving $M(h)\le C_a h^a$ for each $0<a<1/5$. This implication of the cited arm estimate includes powers below $1/13$. It does not give an endpoint estimate or identify a critical exponent. See also the separate field results claimed by Goel. These deductions use preprint results as stated and carry no claim of priority.

[Research article](../../articles/PC-IDP-01-A007/README.md) · [Problem family](../../families/PC-IDP-01-F007/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-111](../../entries/PC-IDP-01-111/README.md) | An observation loss in the bubble bound | Partially Resolved |
| [PC-IDP-01-112](../../entries/PC-IDP-01-112/README.md) | Combining the three pairings | Partially Resolved |
| [PC-IDP-01-113](../../entries/PC-IDP-01-113/README.md) | Growth of box susceptibility | Partially Resolved |
| [PC-IDP-01-114](../../entries/PC-IDP-01-114/README.md) | Four-point comparison at unequal separations | Partially Resolved |
| [PC-IDP-01-115](../../entries/PC-IDP-01-115/README.md) | Non-Gaussian subsequential limits | Partially Resolved |
| [PC-IDP-01-116](../../entries/PC-IDP-01-116/README.md) | A critical pointwise lower bound | Partially Resolved |
| [PC-IDP-01-117](../../entries/PC-IDP-01-117/README.md) | One arm and large clusters | Partially Resolved |
| [PC-IDP-01-118](../../entries/PC-IDP-01-118/README.md) | One cluster meeting four boxes | Partially Resolved |
| [PC-IDP-01-119](../../entries/PC-IDP-01-119/README.md) | A subcritical extension | Partially Resolved |
| [PC-IDP-01-120](../../entries/PC-IDP-01-120/README.md) | Strictly subquadratic growth | Partially Resolved |
| [PC-IDP-01-121](../../entries/PC-IDP-01-121/README.md) | Consequences for critical powers | Partially Resolved |
| [PC-IDP-01-122](../../entries/PC-IDP-01-122/README.md) | An interior four-point lower bound | Partially Resolved |
| [PC-IDP-01-123](../../entries/PC-IDP-01-123/README.md) | Free one-arm and neighboring two-arm events | Partially Resolved |
| [PC-IDP-01-124](../../entries/PC-IDP-01-124/README.md) | Wiring, energy mixing and external fields | Partially Resolved |
| [PC-IDP-01-125](../../entries/PC-IDP-01-125/README.md) | The Lee--Yang edge scale | Partially Resolved |
| [PC-IDP-01-126](../../entries/PC-IDP-01-126/README.md) | A spectral zero-free interval in any real direction | Partially Resolved |
| [PC-IDP-01-127](../../entries/PC-IDP-01-127/README.md) | Comparing correlation lengths | Partially Resolved |
| [PC-IDP-01-128](../../entries/PC-IDP-01-128/README.md) | Zeros in a finite box | Partially Resolved |
| [PC-IDP-01-129](../../entries/PC-IDP-01-129/README.md) | Higher even cumulants | Partially Resolved |
| [PC-IDP-01-130](../../entries/PC-IDP-01-130/README.md) | An alternative saturation argument | Partially Resolved |
| [PC-IDP-01-131](../../entries/PC-IDP-01-131/README.md) | Wired one-arm powers | Partially Resolved |
| [PC-IDP-01-132](../../entries/PC-IDP-01-132/README.md) | Magnetization in positive field | Partially Resolved |
| [PC-IDP-01-133](../../entries/PC-IDP-01-133/README.md) | Overlap on all-scale non-Gaussianity | Literature review |
| [PC-IDP-01-134](../../entries/PC-IDP-01-134/README.md) | Scope of a formalization in three dimensions | Literature review |

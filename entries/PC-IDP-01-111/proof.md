# An observation loss in the bubble bound

In the free translation-invariant zero-field ferromagnetic Ising model on $\mathbb Z^d$ with finite susceptibility, the integrated fourth cumulant satisfies $D_4^+\ge (3-\sqrt3)\chi^4/(4B_*)$ with $B_*=\sum_x(G_{0x}/(1+G_{0x}))^2$.

The switching argument uses the squared loss on the union of two hit events. The finite inequality is proved first. Passing to cubes uses finite susceptibility. Strict deletion corrections use positive nearest-neighbor coupling.

## Proofs and computations for this entry

The following papers give the direct argument. Other approaches in the entry use the hypotheses stated with them.

[A finite check of the four-colour estimate for the Ising model](Common-visits.md) / [PDF](Common-visits.pdf) / [TeX](Common-visits.tex)

[moments.py](moments.py) / [Output](moments.txt)  
[visits.py](visits.py) / [Output](visits.txt)  

[Sharp two-site bounds for Ising current visits](Two-sites.md) / [PDF](Two-sites.pdf) / [TeX](Two-sites.tex)

[sharp.py](sharp.py) / [Output](sharp.txt)  

[A strict correction to the integrated Ising bubble bound](Midpoint.md) / [PDF](Midpoint.pdf) / [TeX](Midpoint.tex)

[midpoint.py](midpoint.py) / [Output](midpoint.txt)  
[deletion.py](deletion.py) / [Output](deletion.txt)

## Setting

Which finite and asymptotic estimates follow from the specified current and field comparisons? The scale-dependent conclusions have analytic inputs beyond the finite identities.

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

## Half-mass radii, field zeros and separated scales

#### What follows from reflection and the finite bound.

Work below criticality, close enough to criticality that the exponential length $\xi$ is at least one. Use the maximum norm for shells. Write $u_j=G(0,je_1)$ and $\xi^{-1}=-\lim_j j^{-1}\log u_j$. The axial sequence is log-convex. For completeness, reflection through a site plane gives a positive quadratic form by conditioning on the plane and taking the square of the conditional expectation. For a bond plane, expand each crossing factor as $\cosh\beta(1+\tanh\beta\,\sigma_x\sigma_{x'})$. Each subset of chosen bonds gives a nonnegative weight times a square of a half-space spin sum. Passing from reflected free boxes to the limit proves positivity for both types of plane. Using the two sites $0,e_1$ and the plane at $(j+1)/2$ gives $u_{j-1}u_{j+1}\ge u_j^2$. This is also the reflection argument in Section 4 of Goel's thermal paper.

Thus $u_{j+1}/u_j$ increases to $\exp(-1/\xi)$ by the limit of the logarithmic averages. The axial comparisons above give $u_l\le C\chi/l^3$ by summing over the cube of radius $\lfloor l/3\rfloor$ for $l\ge3$. Enlarging the constant covers one and two. For $j\ge2$ start at $l=\lfloor j/2\rfloor$ to obtain

$$
        G(0,x)\le u_j\le C\chi j^{-3}\exp(-j/(2\xi)),
                   \qquad \|x\|_\infty=j .
$$

In particular the mass outside $L\xi$ is at most $C\chi\sum_{j>L\xi}j^{-1}e^{-j/(2\xi)}$, which is less than $\chi/2$ for a sufficiently large absolute $L$. Summing square roots instead costs at most $C\sqrt{\chi}\sum_{j\ge1}j^{1/2}e^{-j/(4\xi)}$ besides the origin. Comparison on successive intervals of length $\xi$ gives

$$
                r\le C\xi,\qquad \sum_x\sqrt{G(0,x)}
                         \le C\sqrt{\chi\xi^3}.
$$

Here $r$ is the least radius of half the susceptibility. These inequalities require no assertion that $\xi\le Cr$.

#### The analytic radius in infinite volume.

Let $\mathcal R$ be the radius of the Taylor series of the pressure at zero field. Let $D_{2j}$ be its signed real-field derivatives at zero. The earlier symbol $D_4^+$ denotes the sum of the negated truncated correlations. Under the zero-field assumptions above we obtain, when $D_4<0$,

$$
         c(\chi\xi^3)^{-1/2}\le\mathcal R
                         \le \sqrt{6\chi/(-D_4)} .
$$

Indeed finite free correlations are bounded by the infinite-volume correlations. The spectral bound for the uniform direction and the Lee--Yang theorem give a common disk free of zeros of radius $a=c(\chi\xi^3)^{-1/2}$. For a box of size $V$ write $s_j=V^{-1}\sum_i a_i^{-2j}$ in terms of its positive imaginary zero ordinates, with periodic repetitions. The earlier finite formula gives $2s_1\le\chi$ and $s_j\le s_1 a^{-2(j-1)}$. Thus the logarithm of the partition function divided by $V$, with its value at zero subtracted, has a uniformly summable Taylor majorant on each smaller closed disk. Extract coefficient limits by a diagonal subsequence. Every resulting analytic limit agrees on the real interval with the thermodynamic pressure difference and hence is unique. This proves convergence of the full sequence of coefficients and the claimed lower bound. For real fields existence of the thermodynamic limit also follows by tiling large cubes by fixed smaller ones. Each deleted bond changes the log partition function by at most $\beta$, so the limiting error per site tends to zero with the inverse side of the smaller cubes.

The variance per site tends to $\chi$ by monotonicity and exhaustion. For the lower limit first keep sites a fixed distance from the boundary and sum over a finite set of offsets using a free box centered at each site, then increase the distance and the set. Thus the limits of $s_1,s_2$ are $\chi/2,-D_4/12$. The inequality $s_j\ge s_1(s_2/s_1)^{j-1}$ passes to the limit for each $j$. The absolute coefficient of degree $2j$ is the limit of $s_j/j$. Taking $2j$th roots gives the upper bound $\sqrt{6\chi/(-D_4)}$. This concerns the analytic radius, without assuming convergence of the first zero of every sequence of boxes.

#### Logarithmic scales using a thermal input.

## Critical and external-field inputs

In the normalization $A_r=\chi_r/r^3$, the two powers in [Huang v1, (7.12)](https://hexagonmath.org/pdf/2612.02399v1#page=57) appear in [Huang v2, (7.1)](https://hexagonmath.org/pdf/2612.02399v2#page=46), following Corollary 5.5. The [revision notice](https://hexagonmath.org/2612.02399v2) flags the estimate following (3.8) in the first proof of Theorem 3.3. The [replacement continuation argument](https://hexagonmath.org/pdf/2612.02399v2#page=40) is Theorem 6.1. The relative powers are taken as inputs.

[Goel v3, first-page footnote](https://hexagonmath.org/pdf/2612.03270v3#page=1) lists seven formal statements using six external results. [Reference 15](https://hexagonmath.org/pdf/2612.03270v3#page=20) identifies Huang v1. The six inputs are Theorem 1.1, the upper estimate in Theorem 14.4, (4.20), (7.12), Corollary 14.7 together with (14.19), and (15.9), in that version's numbering. The [Lean source](https://github.com/david44hello/paper_3d-ising-magnetic-mass-gap/tree/v3/lean) concerns the deductions under these inputs. A correspondence for one power estimate does not certify the other five. [Thermal exponents](https://hexagonmath.org/2612.03280v1) require a distinct set of hypotheses.

### Thermal input

We use the hypotheses and notation of D. Goel, [Thermal Critical Exponents and Hyperscaling Proved for 3D Ising Magnets](https://hexagonmath.org/2612.03280v1), Theorem 1.1, Lemma 4.1 and equations (1.3)--(1.5). The paper uses the critical construction of T. C. Huang, [Construction of the three-dimensional Ising conformal field theory](https://hexagonmath.org/2612.02399v1). These are external manuscript inputs. No verification of their full construction is asserted here. Put $t=\beta_c-\beta$, $L=t^{-\nu}$, $p=2\Delta\in(1,3/2)$ and $b=3-p$. The conclusions used are

$$
 \xi=L^{1+o(1)},\quad \xi_2=L^{1+o(1)},\quad
 \chi=L^{b+o(1)},\quad
 (-1)^{j-1}D_{2j}=L^{jb+3(j-1)+o(1)},\quad
 X_c(s)=s^{b+o(1)} .
$$

Here $j$ is fixed, $\xi_2$ is the second-moment length, and $X_c$ denotes critical box susceptibility. The last estimate follows by summing the critical comparison (1.4) over shells with upper and lower powers $-p\pm\epsilon$ and letting $\epsilon$ decrease. Since $\chi/2\le X_\beta(r)\le X_c(r)$, we have $r\ge L^{1-o(1)}$. Combining with the upper bound just proved gives

$$
 r=L^{1+o(1)},\qquad
 \mathcal R=L^{-(b+3)/2+o(1)},\qquad
 \frac{(-1)^{j-1}D_{2j}}{\chi^j}=r^{3(j-1)+o(1)} .
$$

For the middle assertion insert $j=2$ in the upper estimate for $\mathcal R$. Neither logarithmic equivalence of lengths nor the powers of the derivatives imply bounded ratios. The edge estimate holds in this sense without identifying the nearest limiting singularity by a separate zero-density theorem.

#### Relative growth away from a narrow range of scales.

Write $1<p_-<p_+<3/2$ for the two critical powers in the cited equation (1.3). From (1.3)--(1.4), or Huang's Theorem 7.5, the critical shell summation above gives

$$
 (R/s)^{3-p_+}\lesssim X_c(R)/X_c(s)\lesssim(R/s)^{3-p_-}
                     \qquad(1\le s\le R).
$$

For every fixed sufficiently small $\delta>0$, the stability estimate of Lemma 4.1 gives $X_\beta(s)\asymp X_c(s)$ through $s\le L^{1-\delta}$. Indeed take $\alpha=\nu\delta$ there and take the tolerance smaller than half the lower comparison constant in (1.4). This proves both relative bounds when the larger radius is in that interval. For the upper bound the smaller radius alone need be there, because $X_\beta(R)\le X_c(R)$ for all $R$.

For every fixed $\sigma>0$ the same upper bound holds whenever $R\ge s^{1+\sigma}$, uniformly over subcritical temperatures. It remains to consider $s>L^{1-\delta}$. By monotonicity in radius and comparison at $\lfloor L^{1-\delta}\rfloor$,

$$
 \frac{X_\beta(R)}{X_\beta(s)}
    \le \frac{\chi}{X_\beta(\lfloor L^{1-\delta}\rfloor)}
    \le L^{b\delta+o(1)},\qquad
 R/s\ge L^{\sigma(1-\delta)} .
$$

Choose $\delta$ with $b\delta<(3-p_-)\sigma(1-\delta)$. The claim follows close to criticality. Away from criticality use bounded susceptibility and $X_\beta(s)\ge1$. The constants can depend on $\sigma$. Consequently a sequence violating a uniform upper bound with exponent $3-p_-$ must have $\log s/\log L\to1$ and $\log(R/s)/\log s\to0$. For the upper restriction on $s$ use $r=L^{1+o(1)}$, since $s\ge r$ gives ratio at most two. Bounded $R/s$ is excluded by doubling. No claim of a uniform bound in the remaining regime is made.

#### Strict improvement of the field powers under a weaker input.

Return to criticality. Independently of the thermal construction, use Wang's Theorem A, equation (1.2), which gives a $\kappa>0$ with $e\ge\kappa/2$ and $X_R\le CR^{2-\kappa/2}$. Huebner's Corollary 1.2 gives the same type of bound and acknowledges Wang. Put $d=\kappa/2$, so $0<d\le e\le1/2$. The second inequality of (1.2) in Li, Mei and Xia gives the lower wired exponent at least

$$
                         s_*=\tfrac12+\frac{d}{2(3-4d)}
$$

because the expression increases on this interval. Every $0<s<s_*$ therefore gives $\pi_w(R)\le C_sR^{-s}$. In the earlier field argument choose $R=\lceil h^{-1/(2-d+s)}\rceil$. It gives $M(h)\le C_s h^{s/(2-d+s)}$. In particular every exponent strictly below $s_* /(2-d+s_*)$ is obtained. This threshold exceeds $1/5$. This deduction uses only the indicated estimates and asserts no endpoint power or priority.

## A pairing estimate in the thermal stability range

#### The coefficient in the common observation bound.

Here is an algebraic way to pass from Huang's Proposition 3.1 to the coefficient $\kappa=(1+1/\sqrt3)/3$ in the current comparison of Section 4. We retain the proposition as an explicit external input. On one fixed multigraph with four distinct odd vertices let $R_i$ be the coloring count for pairing $i$ with two other colors sourceless. Let $T$ count those colorings in which the four marks are connected in the union of the two source colors. Huang gives a common $T$, nonnegative $B_i=R_i-T$, and $\sum_{i<j}B_iB_j\le T^2$.

Group one vacuum color with each source color. Let $S_z$ count colorings with a different mark joined in parity to $z$ in each of four colors. For every pairing this is the number of its colorings for which both marked components in the respective groups contain $z$. Indeed, first fix the partition of edges into groups. Within one group the two possible boundary prescriptions are equivalent by toggling colors on a path from one mark to $z$. The split with one mark per color requires such a path by parity. This also proves the assertion for multigraphs with isolated vertices. Let $Q_i$ sum the square of the weighted number of such common visits over the $R_i$ colorings. Thus $(\sum_z b_z S_z)^2\le R_iQ_i$. If $T=0$, at least two $R_i$ vanish and the left side is zero.

Otherwise put $a_i=B_i/T$, $P=\sum a_i$, $Q=\sum_{i<j}a_i a_j$ and $D=a_1a_2a_3$. We have $Q\le1$ and $D^{1/3}\le1/\sqrt{3}$ by the arithmetic-geometric mean inequality. Consequently

$$
 \sum_i\frac{T}{R_i}
 =2+\frac{1-Q-2D}{1+P+Q+D}
 \ge 2-\frac{2D}{(1+D^{1/3})^3}
 \ge 2-\frac{2}{(1+\sqrt{3})^3}=\frac1\kappa .
$$

Here equality in both numerical bounds holds when all three $a_i=1/\sqrt3$. The denominator bound uses $P\ge3D^{1/3}$ and $Q\ge3D^{2/3}$. Multiply the three square estimates by $T/R_i$ and add. This gives the fixed-total inequality of Huang's Lemma 4.1.

To make the normalization explicit, let $Z_0$ be the sum of weights of sourceless currents with the independent spin factor removed. Sum with weights $\prod_e J_e^{m_e}/m_e!$ divided by $Z_0^4$, where $J_e$ includes inverse temperature. The multinomial theorem recovers the four independent current weights. The weighted sum of $S_z$ becomes the product of the four correlation rows at $z$. That of $Q_i$ becomes the two-visit product summed against $b_z b_w$, since now the groups factor. For $T$, fix the vacuum colors first. On the remaining edges each feasible parity assignment has equally many splits by path toggling. If the marks are together all three pairings work, and if split only their own pairing works. A single color carrying all four marks works in either case. Hence the latter count is $\sum_i R_i-2T$. Upon summation it gives the four-spin moment and the three $R_i$ give the three products of correlations, so the weighted sum of $T$ is $J$. Applying Cauchy--Schwarz to the weighted square-root estimate proves the comparison before discarding the two-visit losses. Coincidences follow by the leaf construction above.

#### Spatial comparison.

The critical statement and the smallest-triple scale are due to Wang, Theorem B(ii) and equation (10.1). See also the critical work of Nihilist Narwhal cited below. We give the transfer to a subcritical range using Huang's common observation estimate and Goel's stability estimate. Fix $\delta>0$ sufficiently small and $K$ finite. For four sites let $R$ be their diameter in the maximum norm, raised to one if necessary. Let $s$ be the smallest diameter of a triple, also raised to one. Throughout $R\le K L^{1-\delta}$ sufficiently near the critical point,

$$
            J_\beta\asymp\min_{ij|kl} G_\beta(a_i,a_j)G_\beta(a_k,a_l)
                    \asymp A_s A_R .
$$

Here $A_j$ is the critical two-point profile in Goel's equations (1.3)--(1.4). Constants can depend on $K,\delta$. The only spatial inputs needed are $G_\beta(x,y)\asymp A_j$ at distance $1\le j\le 6K L^{1-\delta}$ and

$$
 (l/j)^{p_-}\lesssim A_j/A_l\lesssim(l/j)^{p_+}
                \qquad(1\le j\le l),\qquad 2p_+<3 .
$$

Use the stability lemma with an enlarged constant, or replace $\delta$ there by $\delta/2$ to absorb that factor. At criticality the range restriction can be dropped.

Choose a minimizing triple $b,c,d$ and call the other point $a$. Translate $b$ to zero. Take the uniform probability on $s^3$ sites with first coordinate between $3s$ and $4s-1$ in the direction opposite to the first coordinate of $a$, and the other two coordinates in $[0,s-1]$. Either sign works for a zero coordinate. Distances to $b,c,d$ lie between $2s$ and $5s$. Distance to $a$ is at least $3s$ and at least $R-5s$ if $R>s$, and is at most $5R$. Thus the four rows there are comparable to $A_R,A_s,A_s,A_s$, respectively.

Use this probability for the observation weights. The left side of the common observation inequality is at least $c_0 A_R^2 A_s^6$. For any pairing, the two-visit upper estimate from Section 4 bounds the product of its two masses by $C G_\beta(z,w)^2 A_R A_s^3$. This substitution is made before free exhaustion so only spin moments have to converge. For any fixed $z$ in the cube, the average over $w$ of the squared correlation is bounded by

$$
 C s^{-3}\left(1+\sum_{j=1}^s j^2 A_j^2\right)
 \le C' s^{-3}\left(1+A_s^2 s^{2p_+}\sum_{j=1}^s j^{2-2p_+}\right)
 \le C'' A_s^2 .
$$

The diagonal is absorbed since $A_s\gtrsim s^{-p_+}$. Division now gives $J_\beta\gtrsim A_R A_s$.

For the upper bound use the meeting count above, which gives $T\le R_i$ separately for each pairing and hence $J_\beta\le\min_i G_{ij}G_{kl}$. If $R\ge4s$, pair two of the triple at its diameter and the remaining one with $a$. These distances give the required upper bound, allowing a coincidence when $s=1$. If $R<4s$ and $s>1$, the pairs shorter than $s/3$ are disjoint, since two sharing a vertex would violate the triple condition. Of the three perfect matchings at least one avoids all such pairs. Its lengths are comparable to $R$ and $s$. Bounded $R$ when $s=1$ uses $G\le1$.

#### Two consequences.

Fix $K\ge1$. For all quartets of diameter at most $K n$ with $1\le n\le L^{1-\delta}$ this yields $J_\beta\gtrsim_K (X_\beta(n)/n^3)^2$ by profile comparison and shell summation. If nonnegative site weights are bounded above, supported in a cube of side $K n$ and have sum at least $c n^3$, the negative fourth cumulant of their spin sum is therefore at least a constant times $n^{12}A_n^2$. Its variance is at most $C n^3 X_\beta(\lceil K n\rceil)\le C' n^6 A_n$. After variance normalization the fourth moment stays below three by a fixed amount. Truncation excludes Gaussian subsequential limits. Indeed the fourth moments bound the tails of the second moments by $3/M^2$ above magnitude $M$. Weak limits therefore have variance one, and bounded truncations of the fourth power give the same strict upper bound by monotone convergence. This deduction includes very close and coincident sites. It does not extend the thermal input to a uniform comparison all the way to the half-mass radius.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Required input

Use the four-current comparison with the same couplings, sources, deleted component and normalization as in Huang's input.

## Inference and scope

In the two-current expectation of the squared correlation loss, restrict to the union of the two observation hits. On this union the deleted correlation vanishes. Inclusion and exclusion gives the sum of the two single hits minus the double hit, with the whole expression multiplied by the squared original correlation. Moving the resulting double hit term to the left accounts for the denominator before applying the four-current comparison.

## Scope of the deduction

Suppose a two-sided observation estimate produces a factor $1+G$ before squaring. This factor is strictly positive for ferromagnetic $0\le G\le1$. The replacement kernel then lies between $G^2/4$ and $G^2$. This algebra is independent of the four-current comparison which must use the same deleted set. The algebraic bound on the harmonic sum over the three pairing counts follows from the product bound on their excesses. The squared two-visit loss is retained before the free limit.

## Keeping the full loss on a union
With $A=\{z\in C\}$ and $B=\{w\in C\}$ the deterministic inequality is $D^2\ge g^2(1_A+1_B-1_{A\cap B})$. After summing, the last term transfers $g^2M_f$ to the left of the double-hit identity. For $0<g<1$ the resulting right side equals $2g(1-g)h_zh_w-g^2(h_z-h_w)^2$. Dropping the square and dividing by $1-g^2$ gives $2gh_zh_w/(1+g)$. Taking two pair factors yields precisely the advertised squared denominator. The case $g=0$ gives no double hit and $g=1$ follows from the two single-hit bounds. These endpoint arguments avoid division by zero. The implication uses the specified current comparison.

## Dependence on the inputs

For $0\le g\le1$, $g^2/(1+g)^2$ lies between $g^2/4$ and $g^2$. The refinement can therefore affect constants, with strict reduction for $g>0$. In the deletion estimate the squared loss is retained on the union of the hit events. Replacing that union by a product would demand a separate joint bound.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## The finite common-visit estimate

The [finite proof](Common-visits.md) derives the input to the observation inequality by switching, a sign test on the four-colour allocations and an estimate for three elementary symmetric functions. The argument also derives the squared loss in the two-visit identity. The lattice limit still requires the state and summability hypotheses in the [integrated argument](Derivation.md).

[Paper](Common-visits.pdf) / [TeX](Common-visits.tex) / [Sign test](moments.py) / [Counts](moments.txt) / [Two-current examples](visits.py) / [Output](visits.txt)

Run **python -B moments.py** and **python -B visits.py** with Python 3.11 or later. The sign test treats all 256 local assignments. The rational checks on three four-vertex models include repeated marks and zero couplings. Both programs use the standard library with assertions enabled.

## Equality at fixed observation sites

At two fixed observations, the optimal visit masses for all pairs of nonnegative functions are attained simultaneously by functions supported on the two observations. For four functions there is equality in the optimized pairing ratio exactly at the balanced endpoint rows when the two-site correlation lies strictly between zero and one and no row vanishes. This also permits four distinct sources on a graph. The maximizing functions may depend on the observations.

[Proof](Two-sites.md) / [Paper](Two-sites.pdf) / [TeX](Two-sites.tex) / [Computation](sharp.py) / [Output](sharp.txt)

Run **python -B sharp.py** with Python 3.11 or later and assertions enabled. The finite four-colour input has its own [proof](Common-visits.md), [paper](Common-visits.pdf) and [source](Common-visits.tex). Run **python -B visits.py** and **python -B moments.py** for the [current test](visits.txt) and [sign counts](moments.txt). All three programs use the standard library.

## A strictly smaller integrated denominator

For uniform positive finite coupling on the nearest-neighbour lattice at finite susceptibility, a source pair at a common neighbour can have a singleton component missing both observations. Its contribution to the squared loss gives a positive explicit subtraction from the integrated denominator. The correction is valid in all dimensions. Its size need not stay bounded away from zero near criticality.

[Proof](Midpoint.md) / [Paper](Midpoint.pdf) / [TeX](Midpoint.tex) / [Spin calculation](midpoint.py) / [Output](midpoint.txt)

Use **python -B midpoint.py** with Python 3.11 or later and assertions enabled. The program checks the loss at common neighbours in 189 weighted examples and the displacement counts through dimension four.

## Deletions at all separations

In the zero-field nearest-neighbour model at finite susceptibility, the sum of squared correlation changes under deletion of one site gives a smaller denominator than the common-neighbour estimate. The loss is positive at every nonzero displacement in dimension at least two. In dimension one it is positive at distances at least two.

See [Theorem 2 and its path proof](Midpoint.md#a-deletion-bound-at-every-separation), [PDF](Midpoint.pdf) and [source](Midpoint.tex). Run **python -B deletion.py** with Python 3.11 or later. The [finite test](deletion.py) compares exact spin sums on the 1,024 labelled simple graphs of order five with the [expected counts](deletion.txt). The convergence proof is separate.

## Companion argument

[Observation losses and cluster sizes in the Ising model](Observations.md) / [PDF](Observations.pdf) / [TeX](Observations.tex) / [Program](observations.py) / [Output](observations.txt)

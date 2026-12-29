# Rigidity from a single support

An equality state sharing one labeled support with a member of the trace family belongs to that family. The support need not determine the ray.

At the given support the sign polynomial is fixed. A phase moment condition, followed by elimination in balanced ternary digits or the small-field rank certificate, leaves only quadratic and linear trace phases. The conclusion is membership of the family, without uniqueness of the ray.

## Setting

Which states attain the measurement bounds, and what information determines their rays? All measurements refer to a specified complete family. Support rigidity is stronger than existence.

## Equality in complete measurements

In $\mathbb F_q$, $q=p^n$ odd, use the coordinate basis and vectors $q^{-1/2}(\chi(ax^2+bx))_x$ for each fixed $a$, with $b$ varying and $\chi$ the additive character of the field trace. These are the standard Wootters--Fields bases. Orthogonality and the quadratic Gauss sum give squared cross overlaps $1/q$. Put $m=(q+1)/2$. For rank-one measurement projectors $E_{ji}$ the traceless diagonal spaces in the bases are orthogonal of total dimension $q^2-1$. Projection onto them gives, with $p_{ji}=\operatorname{tr}(\rho E_{ji})$,

$$
\rho=\sum_{ji}p_{ji}E_{ji}-I,\qquad
 \sum_{ji}p_{ji}^2=1+\operatorname{tr}(\rho^2)\le2 .
$$

Cauchy--Schwarz gives total support at least $(q+1)m$. Jensen for $-\log$ with weights $p_{ji}/(q+1)$ gives total entropy at least $(q+1)\log m$. In both cases equality means purity and equal nonzero probabilities $1/m$.

Suppose $p\ge5$ and equality holds. For $x\ne y$ the inversion formula expresses $qm\rho_{xy}$ as a sum of $\chi((x-y)(a(x+y)+b))$ over supported labels. Raising the primitive root to $r\in\mathbb F_p^*$ sends this entry to the one with the same midpoint and difference multiplied by $r$. A nonzero entry stays nonzero. By purity any two supported coordinates therefore force their entire prime-field line except possibly its midpoint. Using a second pair with a different midpoint fills the line. Translate the support to contain zero. Closure under lines implies closure under scalars and addition by taking midpoints and doubling. Its size $m>1$ is prime to $p$, a contradiction. Compactness gives a positive gap. It gives no effective rate.

## A ternary example and its scope

Use $\mathbb F_9=\mathbb F_3[i]$, $i^2=-1$, $C=\{\pm1,\pm i\}$. Take the vector with coefficient $-1/\sqrt5$ at zero, $1/\sqrt5$ on $C$ and zero elsewhere. In a quadratic basis the numerator after scaling by $\sqrt{45}$ is

$$
-1+\omega^a u+\omega^{-a}v,\quad
 a\in\mathbb F_3,\quad u,v\in\{2,-1\},\quad \omega=e^{2\pi i/3}.
$$

Here the opposite pairs contribute $2$ or $-1$ according to the linear trace, and the two squared coordinates have opposite signs. For $a=0$ the values are $3,0,-3$. Otherwise equal $u,v$ give $-1-u$ and unequal values have modulus three. Thus every squared modulus is zero or nine. Parseval forces five outcomes. Dilation, translation and quadratic and linear phases preserve the basis system. The phases on $C$ span the three-dimensional zero-sum subspace over $\mathbb F_3$ by the two odd linear traces and one even quadratic trace. The two distinct dilates of $C$ are distinguished after finding the center from the sum of the five supported coordinates. This gives $9\cdot2\cdot27=486$ distinct rays. Exhaustiveness requires a further converse.

For support two, let the weights be $t,1-t$ with relative phase $\theta$. The coordinate entropy is binary entropy. In any other basis the masses are $q^{-1}(1+2\sqrt{t(1-t)}\cos(\theta+2\pi j/p))$ each repeated $q/p$ times, since the linear trace is surjective. This parametrizes the restriction exactly.

The proposed all-degree construction uses the normalized projection discussed by Katz. Its existence as a projection and its measurement statistics are separate issues. Finite censuses through degree five do not prove completeness at degree six. For a real candidate whose reflection products all have order five and generate five-reflection blocks with unique pair incidence, the count $r$ satisfies $4\mid r-1$ and $10\mid\binom r2$. These necessary tests leave five in $[2,10]$.

## All ternary degrees and the measurement calculation

For $q=3^n$ take a nonsquare $D$. Katz attributes the underlying property to the work of Amburg, Sharma, Sussman and Wootters and gives a direct proof by Ron Evans in Theorem 8.1. For the odd-degree construction compare Amburg, Sharma, Sussman and Wootters, equation (49). We derive the line probabilities, including even extension degrees. Let $\eta$ be the quadratic character extended by zero at zero. Put $G=\sum_x\chi(x^2)$. Counting square roots gives
$\sum_x\eta(x)\chi(ax)=\eta(a)G$, and conjugation gives $\overline G=\eta(-1)G$. The change of variables $(x,y)\mapsto(x-y,x+y)$ in $|G|^2$ gives $q$ by character orthogonality. Thus $G^2=\eta(-1)q$.

For $z=(u,v)$ let

$$
A(z)_{jk}=\mathbf1_{j+k=2u}\chi(v(j-k)),\qquad
 Q(z)=Du^2-v^2,\qquad [z,(a,b)]=ub-va.
$$

Each $A(z)$ is Hermitian with trace one. The two index constraints in a product force equal first coordinates in the trace, and summing the remaining character gives $\operatorname{tr}(A(z)A(w))=q\mathbf1_{z=w}$. In a triple the three constraints determine the three indices uniquely, giving $\operatorname{tr}(A(z)A(w)A(r))=\chi(2[z-r,w-r])$. Set

$$
U_t=q^{-1}\sum_z\chi(tQ(z))A(z),\quad
 V_t=\eta(1-Dt^2)U_t,\quad V_\infty=\eta(-1)A(0).
$$

Then $U_0=I$ by summing over $v$, and $V_t^*=V_{-t}$.

**The product including its linear phase.** 
For $s\ne0$, $\sum_z\chi(sQ(z))=\eta(-D)G^2=-q$. Completing the first square gives

$$
\operatorname{tr}(U_sU_t A(r))
 =-q^{-1}\sum_w\chi\!\left(tQ(w)+Q(w-r)/(Ds)-2[r,w]\right).
$$

The term $-2[r,w]$ comes from the triple product and must be retained. With $w=r+a$, $r=(r_1,r_2)$ and $c=t+1/(Ds)$, the phase is

$$
tQ(r)+cQ(a)+2(Dtr_1+r_2)a_1-2(tr_2+r_1)a_2 .
$$

For $c\ne0$ the second completion subtracts
$\big((Dtr_1+r_2)^2/D-(tr_2+r_1)^2\big)/c=(t^2-1/D)Q(r)/c$.
The remaining coefficient of $Q(r)$ is $(s+t)/(1+Dst)$. When $c=0$, both linear coefficients vanish only at $r=0$ because $Dt^2\ne1$. The resulting trace is $-q\mathbf1_{r=0}$. Since the $A(r)$ are an orthogonal basis this proves

$$
U_sU_t=\begin{cases}
 U_{(s+t)/(1+Dst)}&1+Dst\ne0,\\
 -A(0)&1+Dst=0 .
 \end{cases}
$$

The first square at $w=0$ also gives $U_s A(0)=-U_{1/(Ds)}$. Using
$(1+Dst)^2-D(s+t)^2=(1-Ds^2)(1-Dt^2)$
shows $V_s V_t=V_{(s+t)/(1+Dst)}$ with projective conventions. For a zero denominator use $\eta(-D)=-\eta(-1)$, and for one infinite parameter use $\eta(1-1/(Ds^2))=\eta(-D)\eta(1-Ds^2)$. Also $V_\infty^2=I$. Multiplication by any parameter permutes the projective line since $1-Ds^2\ne0$ for finite $s$. Hence
$\rho=(q+1)^{-1}\sum_t V_t$
over that line is a Hermitian projection. For $t\ne0$ finite, $\operatorname{tr}U_t=-1$. Counting solutions of $(x-y)(x+y)=D^{-1}$ gives $\sum_t\eta(t^2-D^{-1})=-1$, whence $\sum_t\eta(1-Dt^2)=\eta(-1)$ over the finite field. The trace of the average is therefore one.

To compare with Katz, page 2, take $\psi=\chi$ and $a=D/16=D$ in characteristic three. For finite $t\ne0$, fixing the first coordinate at $(j+k)/2$ and completing the square in the second gives
$$
 (V_t)_{jk}=\frac{\eta(t(1-Dt^2))}{G}
 \chi\!\left(\frac{Dt(j+k)^2+(j-k)^2/t}{4}\right),
$$
since $\eta(-t)G/q=\eta(t)/G$. The substitution $u=1/(4t)$, $v=Dt/4$ runs once through $uv=a$ and gives $\eta(u-v)=\eta(t(1-Dt^2))$. Thus the finite nonzero terms sum to Katz's $S(j,k)$. The terms at zero and infinity add $\mathbf1_{j=k}+\eta(-1)\mathbf1_{j=-k}$, so $\rho=P/(q+1)$ in his notation.


**Line probabilities.** 
A line $\ell=z+\mathbb F_q w$ with $w\ne0$ gives the projector $E_\ell=q^{-1}\sum_{r\in\ell}A(r)$. Vertical lines give the coordinate basis. For $v=2au+b$ substitution gives the quadratic basis with phase $ax^2+bx$. Write $B(z,w)=(Q(z+w)-Q(z)-Q(w))/2$ and $h=Q(z)-B(z,w)^2/Q(w)$. The form is anisotropic. Its value at $z-wB(z,w)/Q(w)$ is $h$, so $h=0$ precisely for a line through zero. Orthogonality and completion of the line sum give

$$
(q+1)\operatorname{tr}(\rho E_\ell)=
 1+\eta(-1)\mathbf1_{h=0}
 +\frac{G\eta(Q(w))}{q}\sum_t\eta(t-Dt^3)\chi(th).
$$

Indeed the nonzero finite $t$ contribute the quadratic Gauss sum on the line, the zero parameter gives one and the infinite parameter tests incidence with zero. Now $L(t)=t-Dt^3$ is linear over the prime field and has trivial kernel by nonsquareness. The nondegenerate trace pairing therefore gives a unique $h'$ with $\chi(th)=\chi(L(t)h')$ for all $t$, and $h'=0$ exactly when $h=0$. The sum is $G\eta(h')$. As $G^2/q=\eta(-1)$ the displayed quantity is zero or two. Normalization forces precisely $m$ equal nonzero probabilities per basis. Together with the characteristic obstruction this proves the asserted dimension criterion.

## Trace signs and recovery from labeled supports

Use $k=\mathbb F_{3^n}$, $d=(q-1)/2$, $m=d+1$, $\omega=\exp(2\pi i/3)$ and $\pi=1-\omega$. A field trace and an ordinary matrix trace are distinguished by their arguments. We first give two necessary conditions for an arbitrary equality state.

**Signs and phases.** 
In the coordinate basis write the amplitudes as $z_x/\sqrt m$. Inversion gives $qz_x\overline{z_y}\in\mathbb Z[\omega]$ off the diagonal. When both coordinates are occupied this integer has norm $q^2$. If three divides $a^2-ab+b^2$, it divides $a+b$, so $\pi$ divides $a+b\omega$. Iterate and use $\pi^2=-3\omega$. An element of norm one is one of the six units, by solving $a^2-ab+b^2=1$. Up to a common phase, therefore, $z_x=s_x\omega^{e_x}$ with $s_x\in\{0,\pm1\}$ and $e_x\in\mathbb F_3$.

Let $v(x)$ list the $2n$ prime-field coordinates of $x,x^2$. For every linear form $L$ in these coordinates,

$$
\pi^n\mid\sum_x s_x\omega^{e_x+L(v(x))}.
$$

Indeed each sum has squared modulus zero or $q$ by the equality probabilities and nondegeneracy of trace. Take forward differences in the coefficients of $L$ with multi-index $h$ and evaluate at zero. This replaces the linear character by $\prod_j(\omega^{v_j(x)}-1)^{h_j}$. Divide by $(-\pi)^{|h|}$ and reduce modulo $\pi$. Also conjugate the original sum, reversing the parameters of $L$ first. Subtract the two differenced sums and divide out one more $\pi$ using $\omega^e-\omega^{-e}\equiv-2e\pi\bmod\pi^2$. We obtain

$$
\sum_x s_xv(x)^h=0\quad(|h|\le n-1),\qquad
 \sum_x s_x e_xv(x)^h=0\quad(|h|\le n-2)
$$

over the prime field.

After extending scalars, the coordinate functions span the powers $X_i=x^{3^i},X_i^2$ for $0\le i<n$, by trace duality and the Frobenius expansion. The coefficient of $x^{q-1-j}$ in the degree-at-most-$q-1$ interpolant of $u$ equals $-\sum_x u(x)x^j$ for $0\le j<q-1$, by summing field powers. A power with $r$ nonzero ternary digits uses $r$ of the listed factors. Subtracting from $q-1$ complements each digit. Thus the interpolant of $s$ uses only digits zero and one, while that of $se$ uses at most one digit two. In particular the sign polynomial has degree at most $d$ and exactly $d$ distinct roots. Its leading coefficient belongs to $\{\pm1\}$ since cubing rotates the ternary digits modulo $q-1$, fixes the all-one exponent and cubes the coefficients. Choose the sign making it monic. Its roots now determine it uniquely.

**The matrix product.** 
Let $D$ be nonsquare and choose the unique $c$ with $c^3=-1/D$. Set $c_i=c^{3^i}$ and

$$
T_i=\begin{pmatrix} X_i&c_i\\1&0\end{pmatrix},\qquad
 f_c(x)=\operatorname{tr}(T_{n-1}\cdots T_0).
$$

The trace is fixed by cubing since the factors cycle. Expansion gives a monic polynomial of degree $d$ with digits at most one. We show that the real ray of the projection for $Q=Du^2-v^2$ has coordinates $[f_c(x)]/\sqrt m$, using representatives $0,1,-1$. In particular the trace is taken over the finite field before the signed lift.

Sum the phase in $v$ in the projection formula, using $4=1$ and changing variables to $t$ equal to $D$ times the original parameter. This gives

$$
(q+1)\rho_{jk}=\mathbf1_{j=k}+\eta(-1)\mathbf1_{j=-k}
 +G^{-1}\sum_{t\ne0}\eta(Dt-t^3)
 \chi\big((j+k)^2t+(j-k)^2D/t\big).
$$

Indeed the sum over $v$ contributes $\eta(-t/D)G$ and the completed square contributes $(j-k)^2D/t$. The prefactor uses $G^2/q=\eta(-1)$. The matrix is real by pairing $t$ and $-t$ and using $\overline G=\eta(-1)G$. Let $v_x$ solve $Dv_x^3-v_x=x^2$, uniquely by nonsquareness. Since
$\operatorname{Tr}(t x^2)=\operatorname{Tr}((Dt-t^3)v_x^3)$
and $t\mapsto Dt-t^3$ is a permutation, the diagonal satisfies

$$
(q+1)\rho_{xx}=1+\eta(-1)\mathbf1_{x=0}+\eta(v_x).
$$

The additive polynomial $y^9-xy^3-cy$ has nine distinct roots in the algebraic closure, a two-dimensional prime-field space. For a basis of roots the columns $(y^3,y)^{\mathsf T}$ are independent since the ratio of two basis roots is outside $\mathbb F_3$. Successive cubing shows the matrix product represents the $q$th power map on that space in conjugate coordinates. Its determinant is $\operatorname N(-c)=-1$. Trace zero is equivalent to an eigenvalue $1$ or $-1$. This is equivalent to a nonzero root $y$ with $y^q=\pm y$, or to a root $Z=y^2$ in $k$ of $Z^4-xZ-c=0$.

For $x\ne0$ the four quartic roots are distinct, since at a zero of the derivative the polynomial equals $-c$. For a partition into two pairs factor it as
$(Z^2-lZ+a)(Z^2+lZ+b)$. Then $U=l^2=a+b$, $ab=-c$ and

$$
x^2=U(a-b)^2=U^3+cU .
$$

The three partitions give distinct values of $U$. Equal pair sums up to sign would identify two roots after swapping complementary pairs. Since $-c$ is nonsquare, the cubic has exactly one root in $k$. Thus Frobenius fixes precisely one partition, so its permutation on the four roots is a transposition or a four-cycle. The former preserves the two pairs separately and the latter interchanges them. Since $l\ne0$, the former occurs exactly when $l\in k$, equivalently $U$ is square. Only the former has a fixed root. For $r^3=D$ we have $U=r v_x$, and $r$ is nonsquare. The rational-root condition is therefore $\eta(v_x)=-1$. At $x=0$ the condition is that $c$ be a fourth power, true for odd $n$ since $q\equiv3\bmod4$ and $c$ is square, false for even $n$ since $c$ is nonsquare. These are precisely the zeros of $\rho_{xx}$. As the projection is real of rank one, its normalized sign polynomial is $f_c$ by uniqueness. This proves the equivalence of the signed product and the projection.

**A complex two-dimensional representation.** 
In the preceding root-space basis the $q$th power action is a matrix $M_x\in\mathrm{GL}_2(\mathbb F_3)$ with determinant $-1$ and field trace $f_c(x)$. The following character calculation explains the complex trace convention with a common multiplier. Write $G_0=\mathrm{GL}_2(\mathbb F_3)$ of order 48, $Z_0=\{\pm I\}$, $U$ the upper unitriangular group and $T=\mathbb F_9^\times$ embedded by multiplication. Take $\xi$ on $Z_0U$ sending $-I$ to $-1$ and a generator of $U$ to $\omega$. For a generator $z$ of $T$ take $\theta(z)=\exp(2\pi i/8)$. Consider the virtual character

$$
\Psi=\operatorname{Ind}_{Z_0U}^{G_0}\xi-\operatorname{Ind}_T^{G_0}\theta.
$$

The two degrees are eight and six. On $\pm I$ the difference is $\pm2$. A nontrivial unipotent class has eight elements, centralizer of size six and two members in $U$, giving value $\omega+\omega^2=-1$ by induction. The negative class has value one. The split class of distinct eigenvalues has twelve elements and meets neither subgroup. A nonsplit noncentral class has six elements, centralizer $T$ up to conjugacy and intersection $\{z^j,z^{3j}\}$ with $T$. These centralizers follow by commuting with a single Jordan block, a diagonal matrix with distinct entries, or multiplication by a generator of the quadratic field. Thus the difference there is $-\theta(z^j)-\theta(z^{3j})$, zero for $j=2$ and equal to one of $\pm i\sqrt2$ for odd $j$. The counts exhaust 48 elements. The squared character norm is $(2\cdot4+16+12\cdot2)/48=1$. Integer irreducible multiplicities and positive degree therefore give a genuine irreducible complex representation of degree two. On determinant $-1$ the split class has zero trace, and the two other classes represented by $z,-z$ have opposite nonzero traces in both conventions. Thus $\Psi(M_x)=\gamma[f_c(x)]$ for one constant $\gamma$ with $\gamma^2=-2$. Dividing by $\gamma\sqrt m$ gives the same unit vector at all coordinates.

**Reading a direction.** 
Allow arbitrary anisotropic $Q=Au^2+2Buv+Cv^2$ with discriminant $D=B^2-AC$, and translate the phase points by $p\in k^2$. Rescaling the form does not change the average, by a change of its summation parameter. Making $C=-1$ yields $Q=Du^2-(v-Bu)^2$. The shear is conjugation by diagonal phases $\chi(Bj^2/2)$, while translation acts by coordinate translation and linear phase. Thus these are equality states. For direction $w$ write the line label as $\lambda=[z,w]$. In a basis $v,w$ with $[v,w]=1$ the discriminant is unchanged, the last coefficient becomes $Q(w)$, and the coordinate across the lines is $\lambda$. Rescale to make the last coefficient $-1$ and remove the cross term by shifting the along-line coordinate. The line sum then has exactly the preceding diagonal probabilities with

$$
D_w=D/Q(w)^2,\qquad x=\lambda-[p,w].
$$

For $n\ge3$ these two parameters are recoverable from the labeled support. The centered trace polynomial has leading term $\prod_i X_i$, no terms missing one digit and coefficient $c_{i+1}$ at the monomial missing adjacent digits $i,i+1$ (indices modulo $n$). Indeed a departure from the first index in the matrix product must return at the next factor, replacing two consecutive diagonal entries by $c_{i+1}$. Write $u=[p,w]$ so that $x=\lambda-u$. In the monic polynomial $f_c(\lambda-u)$ the coefficient missing just digit $i$ is $-u^{3^i}$, by expanding the leading product. All lower terms already lack at least two digits. This determines the translation, and the centered polynomial gives $c$ and the discriminant parameter. This argument concerns labeled supports, not unlabeled spectra.

**Fixed and adaptive directions for $n\ge3$.** 
Two distinct directions recover the center. Normalize forms to a common nonsquare discriminant, leaving an overall sign. At a common center two distinct forms agree in a direction precisely when $Q-Q'$ or $Q+Q'$ vanishes there. Each has at most two projective roots, so distinct forms up to sign give distinct rays. Four agreements force a harmonic quadruple. Indeed take the two roots of the difference to the axes. The difference is a nonzero multiple of $XY$ and equality of discriminants forces the sum to have no cross term. Its roots are then slopes $t,-t$, giving the configuration $\{\infty,0,1,-1\}$ after rescaling. Conversely, $X^2-Y^2\pm2bXY$ agree on these four directions when $1+b^2$ is nonsquare. Such nonzero $b$ exist since $\sum_b\eta(1+b^2)=-1$ by counting $(y-b)(y+b)=1$. An invertible coordinate change preserves the example. Any ordered triple can be mapped to $\infty,0,1$ by a projective transformation. Thus no fixed triple suffices, and the successful quadruples are exactly the nonharmonic ones.

After measuring along two axes, fix the sign of the first coefficient. The squared last coefficient allows two choices, and $B^2=D+AC$ gives at most two middle coefficients for each. At most six pairs of candidates each coincide on at most two further directions. Since $q-1>12$, one additional measurement separates all candidates. Conversely for a fixed first direction make it the last axis and normalize $C=-1$. Fixing its support fixes one center coordinate and $D$, leaving $q$ possibilities each for $B$ and the other coordinate. The resulting $q^2$ rays are distinct by the agreement bound. A second direction, even chosen from the first answer, has at most $q(q-1)/2$ possible answers because the discriminant parameter is nonsquare. Thus three adaptive measurements are necessary and sufficient.

## Rigidity at one support of the trace family

An arbitrary equality ray sharing a labeled support with a trace-family ray belongs to that family. This is weaker than recovery of the individual ray. We give the linear argument, including the wraparound in the exponent calculation.

Work first in the coordinate basis, after translating the prescribed support to the zero center. Write $f=f_c$ and $Z$ for its zeros. The sign polynomial of the unknown ray is $f$ by the monic normalization. Let $\mathcal V$ be the $k$-span of monomials in the $X_i$ with exponents in $\{0,1,2\}$ and at most one exponent two. These are distinct powers of $x$ of degree at most $q-1$, hence independent as functions. The phase condition puts $g=fe$ in $\mathcal V$, zero on $Z$. We claim

$$
\{g\in\mathcal V:g|_Z=0\}= f\operatorname{span}_k\{1,X_i,X_i^2:0\le i<n\}.
$$

For $n\ge5$ the listed products are independent. We treat these degrees first. In the following proof degree means total degree in the ternary digits. All indices are cyclic.

**Normalization.** 
In $f$ the top term is $F=\prod X_i$ and each lower term deletes disjoint adjacent pairs $X_i X_{i+1}$, contributing $c_{i+1}$ for each deletion as seen from the product. Since $X_i^3=X_{i+1}$, all products on the right lie in $\mathcal V$. The degree $n+1$ part of $fX_i$ is $FX_i$. For $M_{i,j}=X_i^2\prod_{\ell\ne i,j}X_\ell$ with $i\ne j$, the degree $n$ part of $fX_i^2$ is

$$
M_{i+1,i}+c_i M_{i,i-1}+c_{i+1}M_{i,i+1}.
$$

The last monomial occurs in no other such top part. This proves independence and permits subtracting the products to remove degree $n+1$, $F$ and every $M_{i,i+1}$. Suppose a nonzero remainder has highest degree $d_0\le n$.

**Reduction to signed words.** 
Every $x=t^3-c/t$ for $t\ne0$ belongs to $Z$ by the quartic criterion, taking $Z$ in the quartic equation equal to $t$. Thus $g(t^3-c/t)=0$ on $k^\times$. Set $U_i=t^{3^i}$, $V_i=t^{-3^i}$ and $a_i=-c_i$. In this substitution $X_i=U_{i+1}+a_iV_i$. Mark a position by $+$ for $U_i$ and $-$ for $V_i$. Opposite signs cancel, decreasing total degree by two. Equal signs carry by

$$
U_i^2=V_iU_{i+1},\qquad V_i^2=U_iV_{i+1}.
$$

These rules preserve degree. Each sign has only one source, so without cancellations only the squared factor can start a carry. It travels forward, stopping at a vacant position or losing degree at an opposite sign. A repeated position guarantees a vacancy since total degree is at most $n$. After any loss of degree, repeated positions can again be treated this way. The resulting words have digits $0,\pm1$, giving exponents between $-(q-1)/2$ and $(q-1)/2$. Balanced ternary is unique on this interval. Modulo $q-1$ only the all-positive and all-negative words coincide. Character independence here follows by reducing powers modulo $t^{q-1}-1$ and interpolating on the nonzero elements. Hence every other word of weight $d_0$ has zero coefficient, with no contribution from lower degrees.

**List of possible sources.** 
Call an adjacent $-+$ a mark, without skipping zero positions. Outside a carry, a plus at $j$ uses $X_{j-1}$ and a minus uses $X_j$.

1. Without a carry each mark uses the cross term of $X_j^2$ at its minus position, with coefficient $2a_j\ne0$. At most one mark is possible.
2. A positive carry starting at $j$ gives a segment $-^r+$ with $r\ge1$. It uses the positive terms of $X_{j-1}^2,X_j,\ldots,X_{j+r-2}$, with $r-1$ single factors. It must start at the first minus in its run, since a preceding minus would need $X_{j-1}$ again. Its terminal mark is the only mark.
3. A negative carry starting at $j$ gives $+^r-$ and uses the negative terms of $X_j^2,X_{j+1},\ldots,X_{j+r-1}$. Every mark must touch its initial plus or final minus. An untouched mark would require a second square.

In all cases ordinary factors outside the segment are determined and cannot duplicate used factors. This exhausts the possible sources because a carry sends only one sign to the next position. Each admissible source contributes a nonzero multiplier to its monomial coefficient.

**Both neighbors present.** 
Consider $X_i^2\prod_{j\in J}X_j$ with both neighbors in $J$, and let $L$ count consecutive ordinary factors immediately to its left. Take the negative square, negative terms in these $L$ factors and positive terms in the rest. From $i-L$ through $i+2$ the word is $-^L+-+$, with only pluses and zeros elsewhere. There are two marks. Only a negative carry can touch both. Starting at $i$ gives the chosen monomial. The other possibility starts at $i+2$ and must run around to the minus at $i-1$, requiring no zero and $L=1$. Thus the coefficient vanishes if $d_0<n$ or if $L\ge2$.

**Degree $n$.** 
The only remaining terms at this degree are $M_{i,j}$. Cyclic differences $i-j=3,\ldots,n-2$ were just excluded. For a word $-^r+^{n-r}$ ending its negatives at $k$, $2\le r\le n-1$, the list gives the direct, positive and negative sources respectively as

$$
M_{k,k-r},\quad M_{k-r,k},\quad M_{k+1,k-r+1}.
$$

Indeed the positive carry starts with the first minus, and the negative one must start with the first plus, since the first minus is not the last. For $r=n-2$ the first and third coefficients vanish, excluding cyclic difference two. For $r=n-1$ these same two coefficients vanish by normalization, excluding cyclic difference one. No degree $n$ term survives.

**Lower degrees.** 
For $d_0<n$ any square-free term can use all its positive terms. This word has no minus and has a vacancy, so no carry can give it and the direct source is unique. Its coefficient vanishes, including for the constant. For a term with a square, both neighbors present was already treated. The three remaining cases are as follows.

If neither neighbor is present, take the negative square and negative terms elsewhere. The result has $+-$ at $i,i+1$, a vacancy at $i-1$ and otherwise only minuses or zeros. A direct source would be square-free. A positive carry needs a mark. Only the indicated negative carry remains.

If only the left neighbor is present, let $L$ be its consecutive run length, $J_0=J\setminus\{i-L,\ldots,i-1\}$ and $E=J_0\cup\{i+1\}$. Taking all negative terms gives $-^L+-$ from $i-L$ through $i+1$, preceded by a vacancy, with no other pluses. The unique negative carry is the chosen term. By the source list, the direct and positive alternatives are

$$
X_{i-1}^2\prod_{j=i-L}^{i-2}X_j\prod_{j\in E}X_j,\qquad
 X_{i-L-1}^2\prod_{j=i-L}^{i-2}X_j\prod_{j\in E}X_j .
$$

The middle run has $L-1$ factors, taken negative in the first source and positive in the second. The $E$ factors are negative in both. If $L\ge2$, change all the $E$ factors to positive in both sources. The new word has $-^L+0$ on that interval, with only pluses or zeros elsewhere. Indeed $L\le n-3$ and the vacant predecessor prevents a shifted factor from entering the interval. A negative carry cannot start at the marked plus because of the following vacancy, and cannot end at the marked minus because the negative run has length at least two. Thus only the two displayed sources contribute. Both multipliers changed by $\prod_{j\in E}a_j^{-1}$, so their combined contribution also vanished in the original word. This eliminates the chosen coefficient.

If $L=1$ and $i-3\notin J$, both alternative squares lack ordinary neighbors and were excluded. Otherwise take the cross term at $i$, the negative term at $i-1$ and positive terms for $J_0$. The word has $--+0$ from $i-1$ through $i+2$ and only pluses or zeros elsewhere. Again a negative carry is impossible. Its positive carry starts at $i-1$, using the square at $i-2$ with both neighbors present. This leaves only the chosen direct contribution.

Finally if only the right neighbor is present, take all positive terms. For a consecutive right run of length $R$ the word starts at $i+1$ with $-^{R+1}+$ and has a vacancy at $i$, with only pluses or zeros elsewhere. The negative carry is impossible because the negative run has length at least two and the positive run ends at a vacancy. The positive carry is the chosen term. The direct term has its square at $i+R+1$ with left neighbor present, already excluded. This completes the elimination.

**Descent and small dimensions.** 
On the support, $e$ is a linear combination of $1,X_i,X_i^2$. Cubing leaves its values unchanged. Independence after multiplication by $f$ forces the constant to lie in the prime field and the two coefficient lists to cycle by cubing. Hence
$e(x)=b_0+\operatorname{Tr}(bx+ax^2)$.
Such phases simply conjugate the projection by a linear and quadratic phase and give members of the family.

For $1\le n\le4$ the supplied `phase-rank` test compares the dimension of the kernel of evaluation on $Z$ in $\mathcal V$ with the rank on the support of the constant and the $2n$ trace phases $\operatorname{Tr}(b x^j)$, $j=1,2$, with $b$ in a prime-field basis. Multiplication by $f$ preserves this rank on the support and gives inclusion in the kernel by the digit rule. A prime-field matrix has the same rank over the extension, by minors. The dimensions agree in all cases,

$$
\begin{array}{c|rrrr}
 q&3&9&27&81\\\hline
 \text{parameters tested}&1&4&13&40\\
 \text{common dimension}&2&4&7&9
\end{array}
$$

The program builds the field by a monic modulus, checks every nonzero inverse and uses exact elimination with normalized pivots. The scaled phase $fe$ has prime-field values, so equality of these dimensions gives the asserted trace representation over the prime field as well. This argument does not assume a preceding enumeration of equality rays.

For an arbitrary direction use a quadratic phase and the finite Fourier transform to move it to the coordinate direction. The phase gives the shear already described, and direct multiplication with kernel $q^{-1/2}\chi(jk)$ sends $A(u,v)$ to $A(-v,u)$. These maps preserve the family and permute the measurement projectors. Returning to the original direction proves the support rigidity claim.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

Agreement of a labeled support is stronger than agreement up to a permutation of outcomes. Fix the labeling before imposing the zero constraints. A rank test must remove the global phase direction and justify any passage from local to global uniqueness.

## Recovering a phase from the scaled phase function
Normalize the direction to the coordinate basis and the support to that of $f_c$. The sign is fixed by its roots and monicity. The phase computation gives $f_c e=f_c(\operatorname{Tr}(ax^2+bx)+c_0)$ as functions. Division is needed only on the support, where $f_c$ is a unit. At its zeros both lifted vectors vanish, whatever value was assigned to $e$. The resulting diagonal operator is allowed, and its conjugate by the map normalizing the direction preserves the family as well. The argument gives orbit membership without requiring uniqueness of the phase parameters on a small support.

## Application

If a phase difference has the form $\operatorname{Tr}(ax^2+bx)+c$, multiplication by its ternary character is a product of an allowed quadratic phase, a modulation and a global scalar. Undoing the initial normalization thus places the original ray in the orbit. The support alone cannot distinguish these diagonal actions.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

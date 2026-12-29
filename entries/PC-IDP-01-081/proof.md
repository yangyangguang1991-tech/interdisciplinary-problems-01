# Equality in total measurement entropy

In the standard complete bases of odd prime-power order $q$, the proposed attainable dimensions for $(q+1)\log((q+1)/2)$ are exactly the powers of three.

The cyclotomic propagation argument excludes the other odd characteristics. In characteristic three the normalized projection has measurement values zero or $2/(q+1)$ on every affine line by a linearized cubic substitution. The proof includes even extension degrees.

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

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

Equality in the entropy bound requires equality in the collision estimate and in the averaging step across bases. These force a common nonzero probability on every support. Existence of the resulting simultaneous phase assignment is a separate issue.

## Why the prime field determines attainability
For a mixed state the collision sum is at most two. Saturation forces purity since the eigenvalues are nonnegative and sum to one. Thus the off-diagonal support is the full set of distinct pairs from a support of size $m=(q+1)/2$. If $p>3$, a pair on a line forces all $p-1$ points other than its midpoint by the conjugate-entry formula. Among these pick two with a different midpoint, possible since $p-1\ge4$. Their conjugates include the omitted point. After translating one support point to zero, scalar closure and midpoint closure give a prime-field subspace. Its size would be divisible by $p$, whereas $2m\equiv1\bmod p$. For $p=3$ every nonzero scalar in the prime field is a sign and this argument only interchanges the original pair. The anisotropic construction supplies the required distribution in that case for each extension degree.

## Application

Write $c_j=\sum_i p_{ji}^2$. Jensen's inequality gives $\sum H_j\ge-\sum\log c_j\ge(q+1)\log((q+1)/2)$ since $\sum c_j=1+\operatorname{tr}(\rho^2)\le 2$. Equality requires a pure state. It also requires every $c_j=2/(q+1)$ and every nonzero probability in that row to equal $c_j$. Thus the exclusion argument need only rule out these two-valued rows. The ternary construction supplies them simultaneously.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

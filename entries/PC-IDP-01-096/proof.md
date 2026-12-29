# A positive entropy gap outside characteristic three

For prime dimension $q=p\ge5$ the proposed gap is at least $1/(1200q^{1+2(p+1)/(3p-9)})$.

Use the basis of least rounding cost. Group the off-diagonal entries by affine line and midpoint. A nonzero algebraic integer has norm of modulus at least one. Counting restricted sums and bounding the combined exterior mass give the displayed rate, with a separate exponent for extension fields.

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

## Quantitative separation and exact rounding

Use natural logarithms. For a density matrix $\rho$ let $\Delta$ be the sum of the measurement entropies minus $(q+1)\log m$. Put $t_{ji}=mp_{ji}$, $s_{ji}={\bf1}_{t_{ji}\ge1/2}$, $S_j=\{i:s_{ji}=1\}$ and $f(t)=t(t-1-\log t)$, with $f(0)=0$. The collision identity gives

$$
\Delta=m(1-\operatorname{tr}\rho^2)+m^{-1}\sum_{ji} f(t_{ji}).
$$

Indeed $\sum t_{ji}=2m^2$ and $\sum t_{ji}^2=m^2(1+\operatorname{tr}\rho^2)$. For $t<1/2$, $f(t)\ge t/6$. For $t\ge1/2$, integration gives $t-1-\log t\ge(t-1)^2/(2\max(1,t))$. Thus $|t_{ji}-s_{ji}|^2\le4f(t_{ji})$ in both cases. Set

$$
H=m\rho,\qquad U=\frac m q I+\sum_{ji}s_{ji}(E_{ji}-I/q).
$$

The traceless subspaces are orthogonal. Subtracting the mean of the rounding errors in each basis can only reduce their squared norm. Hence

$$
\|H-U\|_F^2\le4m\Delta,\qquad
 \sum_j\sum_{i\notin S_j}p_{ji}\le6\Delta,\qquad
 (|S_j|-m)^2\le4q\sum_i f(t_{ji}).
$$

The last bound uses Cauchy--Schwarz and $\sum_i t_{ji}=m$.

In basis $j$ write $D'_j$ for the sum of squared moduli of entries of $U$ in rows outside $S_j$, and $D_j$ for the sum outside $S_j\times S_j$. Since $\rho^2\preceq\rho$,

$$
D_j\le2D'_j,\quad
 D'_j\le2\|U-H\|_F^2+2m^2\sum_{i\notin S_j}p_{ji}.
$$

The average of $D'_j$ is at most $14m\Delta$. This bound also holds in the basis minimizing $\sum_i f(t_{ji})$, since that cost is at most $\Delta/2$.

Any one basis may be taken as coordinate basis. Cancel its quadratic phase, then apply the finite Fourier transform. Linear characters go to coordinate vectors, the old coordinate basis goes to linear characters, and completing the square in a nonzero quadratic produces a quadratic with a constant phase and amplitude $q^{-1/2}$ by the Gauss sum. In these coordinates, for $x\ne y$,

$$
qU_{xy}=\sum_{a}\sum_{b\in S_a}
              \chi((x-y)(a(x+y)+b)).
$$

In particular this is a cyclotomic integer even if basis support sizes differ.

**The ternary case.** 
If $p=3$ and $\Delta<1/(56mq^2)$, then each squared size error is at most $4qm\Delta<1$, so every size equals $m$. Thus $U$ has diagonal $s_{ji}$ in each basis. A nonzero Eisenstein integer has modulus at least one, since its squared modulus is a positive integer. Each positive $D'_j$ is therefore at least $1/q^2$. Its average is less than $1/(4q^2)$. In more than three quarters of the bases, the entire range of $U$ lies in the selected coordinate subspace.

Let the rank be $r$. The trace is $m$, so $r>0$. The orthogonal projection onto the range divided by $r$ is a density matrix. In each of those bases its collision probability is at least $1/m$, giving a total strictly above $3/2$. The collision identity gives $1+1/r$, so $r=1$. Now $\sigma=U/m$ is Hermitian of rank one and trace one, hence positive. Its probabilities are precisely $s_{ji}/m$. The inversion formula implies uniqueness for those supports and gives

$$
2(1-\operatorname{tr}\rho\sigma)
 =1-\operatorname{tr}\rho^2+\|\rho-\sigma\|_F^2\le5\Delta/m.
$$

In fact this state uniquely maximizes overlap among equality states. For any such state overlap is the sum of the measured probabilities on its supports divided by $m$, minus one. The threshold separates all selected entries strictly from all omitted entries. This rank argument is necessary because two trace constraints alone do not imply positivity.

**A quantitative gap for $p\ge5$.** 
The following bound applies also to extension fields,

$$
\Delta\ge\frac{1}{1200q^{1+2\theta}},\qquad
 \theta=\begin{cases}
 (p+1)/(3p-9)&q=p,\\
 p/(3p-12-2\sqrt p)&q>p,\ p\ge11,\\
 1/2&q>p=7,\\
 1&q>p=5 .
 \end{cases}
$$

We may assume $\Delta<1/(1200q)$. In the minimum-cost basis write $S=S_j$. Its squared size error is at most $2q\Delta<1$, hence $|S|=m$. For distinct $x,y\in S$, $0<|U_{xy}|\le3/2$. Indeed $\|U-H\|_F\le2\sqrt{m\Delta}<1/10$, and the selected diagonal entries of $H$ differ from one by less than $1/10$ by the coefficient error estimate. Every two-by-two principal minor of $H$ is nonnegative and their sum is $m^2(1-\operatorname{tr}\rho^2)/2\le m\Delta/2$. This bounds $H_{xx}H_{yy}-|H_{xy}|^2$ and gives both assertions.

Each ordered pair of different points has a unique affine prime-field line and midpoint. For a fixed line and midpoint the $p-1$ values of $qU_{xy}$ are all conjugates, counting embeddings, since the difference scales by the prime-field unit specifying the automorphism while the sum stays fixed. Keep any collection of such groups each containing an internal pair, meaning both endpoints belong to $S$. Write $G,B$ for their total numbers of internal and external pairs. Every conjugate product is a nonzero integer in modulus. Bounding internal factors by $3q/2$ and applying arithmetic-geometric mean to squared external moduli yields, if $B>0$,

$$
28m\Delta\ge D_j\ge
        \frac{B}{q^2}(3q/2)^{-2G/B}.
$$

Here are the required counts. On a line with $r$ selected points, at least $\min(p,2r-3)$ midpoints occur among distinct selected points. This is the two-summand restricted sum theorem of Dias da Silva and Hamidoune. For completeness, if $2r\ge p+3$ then reflection in any midpoint gives at least three common points, enough to avoid coincidence. For $2\le r\le(p+1)/2$, if the sums were covered by $2r-4$ values in $C$, the polynomial
$(X-Y)\prod_{c\in C}(X+Y-c)$ would vanish on the selected square in affine coordinates. Its coefficient at $X^{r-1}Y^{r-2}$ is
$\binom{2r-4}{r-2}-\binom{2r-4}{r-1}=\binom{2r-4}{r-2}/(r-1)$,
nonzero modulo $p$. Reducing on a subgrid of size $r$ by $r-1$ by its two monic vanishing polynomials decreases total degree in every reduction, so this top coefficient persists, contradicting interpolation. Counts for $r<2$ are immediate.

When $q=p$, keep all occupied midpoints. There are at least $p-2$, so $G=m(m-1)$ and $B\ge(p-1)(3p-9)/4$. In an extension there are $q(q-1)/(p(p-1))$ affine lines by counting ordered distinct pairs. For a uniformly chosen line the same incidence count gives

$$
\mu=\mathbb E r=pm/q,\qquad
 \mathbb E r(r-1)=(p-1)\mu/2,\qquad
 \operatorname{Var} r=\mu((p+1)/2-\mu)\le p/4 .
$$

For $p\ge11$ use all occupied midpoints. Since $2\mu\le p+1$,
$\mathbb E(2r-3-p)_+\le\mathbb E(2r-2\mu)_+ =\mathbb E|r-\mu|\le\sqrt p/2$.
The mean external count per line is therefore at least
$(p-1)(3\mu/2-3-\sqrt p/2)$, versus internal count $(p-1)\mu/2$. This gives $G/B\le\theta$ using $\mu\ge p/2$. In both cases considered so far $B\ge q(q-1)/4$.

For extensions in characteristics five and seven,
$\mathbb E[(r-1)(r-(p+3)/2)]=(p+3)/2-2\mu\le-(p-3)/2$.
The greatest magnitude of a negative value on integers is respectively two and four. Thus at least half the lines have $2\le r\le(p+1)/2$. Choose one occupied midpoint with the fewest internal pairs on each such line. It has exactly two. Indeed the count is even and at most $r$, and for $r=4,p=7$ there are at least five occupied midpoints sharing twelve pairs. Consequently $G/B=2/(p-3)$ and $B\ge q(q-1)/(4p)\ge q(q-1)/28$.

Finally $\theta\le1$. Insert these counts into the norm bound. For the first two cases use $m/(q-1)\le3/4$, and for the last two use $q\ge25$ and $m/(q-1)\le13/24$. The larger denominator constant is bounded by $28^2(13/24)(3/2)^2<1200$. This proves the gap. It does not identify an entropy minimizer.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

The denominator $3p-9$ is positive in the stated range. At $p=5$ the full exponent is three. The bound therefore gives $1/150000$ in the first prime case. No estimate for extension fields follows by merely replacing $p$ by a prime power.

## The prime-field norm estimate with constants
Here $G=(p^2-1)/4$ and $B\ge3(p-1)(p-3)/4$, whence $G/B\le\theta=(p+1)/(3p-9)\le1$. Divide the norm bound by $28m$ and use $(3/2)^{-2\theta}\ge4/9$. The coefficient of $p^{-1-2\theta}$ is at least

$$
 \frac{(p-1)(p-3)}{42p(p+1)}\ge\frac{(4/5)(2/6)}{42}>\frac1{1200}.
$$

The case omitted at the outset, $\Delta\ge1/(1200p)$, already satisfies the weaker claimed bound. No limit in $p$ is used in this step.

## Application

For $p\ge5$ the exponent is $(5p-7)/(3p-9)$, decreasing from $3$ at $p=5$ to a limit of $5/3$. The algebraic norm step requires a nonzero entry before bounding its conjugates. When all such entries vanish the rounded equality alternative must first be excluded. The prime exponent uses $q=p$ throughout.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

[Discrete norm estimate for prime powers](Discrete-gap.md)

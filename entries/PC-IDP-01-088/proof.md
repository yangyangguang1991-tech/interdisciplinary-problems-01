# Two-coordinate entropy profiles

For a state supported on two coordinates in any standard basis the minimum total entropy is $V_q=\log2+q(\log q-D_p)$ with $D_p$ given in the two-coordinate calculation.

Nonnegative Fourier coefficients determine the best phase. Concavity in the squared contrast compares the two endpoints. The minimizing state is an equal-amplitude difference with a relative phase given by a prime-order root of unity.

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

## Two occupied coordinates

This restriction concerns a state supported on a pair of vectors in one standard basis. Merely having rank at most two is different. Compare the dimension-five calculation in the Open Quantum Problems project led by Bruneton. Set $f(t)=(1-t)\log(1-t)+t$, $D_p=p^{-1}\sum_{j=0}^{p-1} f(\cos(2\pi j/p))$ and $V_q=\log2+q(\log q-D_p)$. For diagonal probabilities $u,1-u$ and off-diagonal entry $-r e^{i\theta}/2$ we have $r\le2\sqrt{u(1-u)}$. The other bases give the cosine profile with a minus sign in this phase convention, since the constant quadratic phase difference can be absorbed by shifting the linear trace index. The total entropy $S$ satisfies

$$
S-V_q\ge(q/4-\log2)(1-r^2)
 +\frac{q\,2^{1-p}}{p(p-1)}r^p(1-\cos(p\theta)).
$$

Indeed the coordinate entropy is at least $h((1+\sqrt{1-r^2})/2)$ for binary entropy $h$. Use the absolutely convergent expansions on the closed unit interval

$$
f(t)=\sum_{k\ge2}\frac{t^k}{k(k-1)},\qquad
 h((1+z)/2)=\log2-\sum_{j\ge1}\frac{z^{2j}}{2j(2j-1)}.
$$

All Fourier coefficients of a cosine power are nonnegative by the binomial formula. Averaging over the phases keeps only multiples of $p$, so zero phase maximizes the entropy deficit. Retaining frequency $p$ in the degree $p$ term gives the second term of the bound. At zero phase the lower bound on the sum is concave in $r^2$ because the subtracted powers $(1-r^2)^j$ and $(r^2)^{k/2}$ are convex with nonnegative coefficients. Interpolate between the endpoints and use $D_p\ge1/4$ from the quadratic term. This proves the inequality. Its first coefficient is positive. Equality at the minimum requires and is attained by $r=1$ and $\theta$ a multiple of $2\pi/p$.

**A better state in each extension of degree at least two.** 
Take independent $x,v$ over the prime field. Use equal amplitudes with opposite signs on $x+\mathbb F_pv$ and $-x+\mathbb F_pv$, normalized by $\sqrt{2p}$. The coordinate entropy is $\log(2p)$. For a quadratic basis $a$ put $\alpha=\operatorname{Tr}(av^2)$ and $\beta=\operatorname{Tr}(axv)$, where here $\operatorname{Tr}$ is the field trace. These are independent uniform values as $a$ varies by nondegeneracy. The two phase sums on the cosets have quadratic coefficient $\alpha$ and linear coefficients $\operatorname{Tr}(bv)\pm2\beta$. For $\alpha\ne0$ their moduli are $\sqrt p$ and their relative phase ranges uniformly over the $p$th roots as $\operatorname{Tr}(bx)$ varies at fixed $\operatorname{Tr}(bv)$. The deficit from $\log q$ is $D_p$. If $\alpha=0\ne\beta$, the linear sums have disjoint supports of size $q/p$, giving deficit $\log(p/2)$. If both vanish the supports coincide and interference gives deficit $\log p+D_p$. Subtracting $V_q$ gives

$$
\log p-\frac q{p^2}\big[(p-1)(\log(p/2)-D_p)+\log p\big].
$$

Jensen with weights $(1-\cos(2\pi j/p))/p$ bounds $D_p$ by $\log(3/2)$ as the mean square of cosine is $1/2$. Thus the difference is negative for $p\ge5$ or $p=3,q>9$. In dimension nine the explicit equality state gives $10\log5<\log2+9\log6=V_9$.

**Prime dimensions.** 
For $p\ge23$ a Haar pure state has expected entropy $H_p-1$ per basis, where $H_p=\sum_{j=1}^p1/j$. Indeed normalized independent complex Gaussians have independent exponential squared moduli before normalization, giving the uniform simplex law for their proportions. Each marginal has density $(p-1)(1-x)^{p-2}$. Differentiate the beta integral $\int_0^1 x^s(1-x)^{p-2}dx=(p-2)!/\prod_{j=1}^{p-1}(s+j)$ at $s=1$ and multiply by $-p(p-1)$.

For the competing value, expand $\log(1-\cos t)=-\log2-2\sum_{k\ge1}\cos(kt)/k$ off zero by taking radial limits in the logarithm series. After multiplication by $1-\cos t$ the constant is $1-\log2$ and the coefficients at $k\ge2$ are $1/(k-1)+1/(k+1)-2/k$. The series is absolutely convergent and extends by continuity to zero. Discrete averaging now gives

$$
D_p=1-\log2+\sum_{k\ge1}\frac{2}{kp((kp)^2-1)}
 \le1-\log2+\frac3{p(p^2-1)}<0.308.
$$

Use $\sum k^{-3}\le3/2$. Convexity of $1/x$ and trapezoid summation from $p$ to infinity give $H_p\le\log p+\gamma+1/(2p)$, with $\gamma<H_{1024}-\log1024<0.578$. Thus the expected excess over $V_p$ is at most $\log(p/2)-0.114p+0.078+1/(2p)$, negative at 23 and decreasing thereafter.

For $p=7,11,13,17,19$ take amplitudes $(1,-1,-1,1)/2$ at $1,-1,2,-2$. With $c_j=\cos(2\pi j/p)$ the probabilities in the other bases after relabeling are $z_{ja}/p$ where

$$
z_{ja}=1-(c_{2j}+c_{4j})/2-(c_j-c_{3j})c_a .
$$

Indeed pairing opposite coordinates gives squared sines of the first two harmonics and a cross term $-2\sin(t)\sin(2t)\cos(2\pi a/p)$ after multiplying the original quadratic index by three. With $g(x)=x\log x$, $g(0)=0$, the excess is
$\log2+\sum_jg(1-c_j)-p^{-1}\sum_{j,a}g(z_{ja})$.
The exact rational program in `four-site` gives the following enclosing integer endpoints after multiplication by a million.

$$
\begin{array}{c|rrrrr}
p&7&11&13&17&19\\\hline
\text{lower}&-8115&-310523&-477798&-821885&-995973\\
\text{upper}&-8114&-310522&-477797&-821884&-995972
\end{array}
$$

It brackets $\pi$ by the alternating arctangent series in Machin's identity. Reduce angles to $[0,\pi]$. The degree-32 cosine polynomial also has the degree-33 Taylor remainder bound $|x|^{34}/34!$. Including rounding, cosine error is below $2\cdot10^{-13}$ and the displayed formula propagates less than $10^{-10}$ to each $z$. The zero terms at $j=0$ are omitted exactly. The program checks positivity of all remaining lower endpoints. Scale inputs by powers of two into $[1,2]$ and use $y=(x-1)/(x+1)$. After 17 terms of $2\operatorname{atanh}(y)$ the remainder is at most $2y^{35}/(35(1-y^2))$. This also verifies the harmonic and logarithmic bounds above. These strict comparisons exclude every two-coordinate minimizer for $q\ge7$.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

For a pure pair with populations $u,1-u$, the interference magnitude is $r=2\sqrt{u(1-u)}\le1$. Optimization over phase has to respect its simultaneous action in the other bases. Include the continuous value $0\log0=0$.

## Identifying the minimizers on the pair
In the displayed deficit bound $q/4-\log 2>0$ even at $q=3$. Vanishing forces $r=1$ and hence $u=1/2$ by positivity of the two-by-two minor. The minor then vanishes, giving a pure state. The second term requires $p\theta\in2\pi\mathbb Z$. Conversely these shifts just permute the trace labels in every other row, so every such phase realizes the computed value. A diagonal chirp and the normalized Fourier transform move any selected standard basis to the coordinate basis, permuting the family by completion of squares. Thus the restriction is valid for a pair in any one basis.

## Application

With equal magnitudes and opposite relative phase the occupied basis contributes $\log2$. In each other basis the intensities have the form $(1-\cos(2\pi a/p))/q$, each phase index occurring $q/p$ times. Substitution in $-\sum x\log x$, with $0\log0=0$, gives $\log q-D_p$. There are $q$ such bases, so the endpoint comparison gives the stated value.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

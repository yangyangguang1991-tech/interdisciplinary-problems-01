# Excluding two-coordinate global minima

For odd prime powers $q\ge7$ the proposed global entropy minimum cannot have support two in a standard basis.

For extension fields compare a difference of coset states, using the explicit equality state at order nine. At large primes compare the Haar average. The remaining five primes have a four-coordinate competitor with an exact interval certificate.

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

To exclude all two-coordinate candidates it is enough to exhibit one state below their common lower bound in each dimension. A tie does not exclude them. Check the first allowed prime power separately if the comparison is asymptotic.

## From competitors to exclusion of a global minimizer
For the extension competitor the three cases $(\alpha\ne0)$, $(\alpha=0,\beta\ne0)$ and $(\alpha=\beta=0)$ have multiplicities $q(p-1)/p,q(p-1)/p^2,q/p^2$. In the difference formula the bracket exceeds $\log p$ for $p\ge5$ because $\log(p/2)-D_p\ge\log(p/3)>0$. For $p=3$ it is at least $\log3$, sufficient for $q>9$. At nine the strict integer comparison below applies. For the prime cases where an average is used, a mean strictly below $V_q$ forces at least one strict competitor. A mixed density supported on the pair cannot evade this comparison, since the two-coordinate deficit already used the positive semidefinite minor bound.

## Application

It suffices to produce one strict competitor below $V_q$, even if the competitor is not itself optimal. The extension case includes $q=9$, where $\log 2+9\log 6>10\log5$ since $2\cdot6^9>5^{10}$. Prime orders require their own strict comparisons because the coset argument needs a proper subfield.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

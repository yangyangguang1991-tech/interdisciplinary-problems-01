# A product-measure bound for the three-terminal comparison

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-249](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249)

## Abstract

A product-measure comparison improves the leading constant in a sufficient degree bound for the two three-terminal inequalities. At the independent endpoint the all-connected event is increasing and the all-separated event is decreasing. In either of two parametrizations one of the two events is positively correlated with the weight that changes the parameter. This saves one degree factor in a bound on the product of their masses.

## 1. Statement

Consider a finite connected multigraph with $n$ vertices, $M$ edges, nonnegative finite activities $v_e$, two distinct roots and a third marked vertex. At $0<q<1$, each open set $F$ has weight $q^{k(F)}\prod_{e\in F}v_e$, with isolated vertices included in $k(F)$. Conditional on separation of the roots, let $a,b$ be the probabilities that the mark reaches the first and second root, respectively. Put $u=a+b$. Let $m$ be the probability of reaching the identified root in the network obtained by wiring the two roots, using the same activities.

**Theorem.** Take $j=n-1$ or $j=M-n+1$, and set $d=2j+1$. For $d\ge5$ and $K\in\{2,4\}$ the two finite-graph inputs below imply

$$
\frac{1-q}{q}\le\frac{K}{2(d+11)^2}
\quad\Longrightarrow\quad
(1-q)(m^2-u^2)\le Kqab .
$$

The corresponding sufficient interval for $1-q$ has length $K/(2(d+11)^2+K)$. The ratio of this length to the one obtained with denominator $\mathrm e^2(d+2)^2$ in the [entry argument](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249) tends to $\mathrm e^2/2$. Use the better interval at small degrees. No assertion for arbitrary $q$ follows, and the proof below does not apply without modification to mixed edge scalings.

**Inputs.** For a finite random-cluster graph with parameter in $(0,1)$ we use the incident-edge inequality and the inequality for wiring an unwired target, in [OpenAI, Site pressure and boundary gluing](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex). The former gives nonpositive covariance for the opening indicators of edges with a common endpoint. The latter says that identifying a target set cannot increase its hitting probability. No claim about nonincident edges is used.

## 2. Interpolation and the two input inequalities

Vary $t$ in $(0,1]$. For $j=n-1$ retain the activities and divide all masses by $t$. For $j=M-n+1$ use activities $t v_e/q$ and divide by $t^n$. The two exponents of $t$ are respectively $k(F)-1$ and $|F|+k(F)-n$. The first decreases weakly with the edge set. The second increases weakly, since an added edge lowers the component count by at most one. In each case the exponent lies between zero and $j$. The desired model is recovered at $t=q$.

Use $N,A,B,C,D$ for the masses of all three terminals separate, the mark joined only to the first root, the mark joined only to the second root, just the roots joined, and all three joined. All have nonnegative coefficients. Define

$$
U=A+B,\quad S=N+U,\quad Z=S+C+D,\quad
T=S+t(C+D),\quad E=DN-CU.
$$

The empty configuration ensures $S,T>0$. At $t$ the conditional probabilities are $a=A/S$ and $b=B/S$. Wiring divides the weight of separated roots by $t$, so $m=(U+tD)/T$ and $m-u=tE/(ST)$. The difference between the unwired hit probability $(U+D)/Z$ and $m$ is $(1-t)E/(ZT)$. The wiring input therefore gives $E\ge0$ for $t<1$.

Insert a probe of positive activity $\ell$ between the mark and the first root. In terms of their connection probability $x$ in the graph without the probe, its opening odds are $\ell(1-(1-t)x)/t$. Add a root-to-root edge with variable positive activity. Differentiating the probe probability in the logarithm of this activity gives the covariance of the two edge indicators. The incident-edge input makes it nonpositive. From zero activity to infinite activity the endpoint connection probability thus rises from $x=(A+D)/Z$ to $m$. Infinite activity contracts the added edge, as seen by keeping the leading power in the partition function. Now

$$
ZT(m-x)=BT-(1-t)E .
$$

Interchange the roots for the other bound. By continuity at the endpoints, $F_0=(1-t)E$ obeys $0\le F_0\le AT,BT$ on $[0,1]$.

If either attachment vanishes at $q$, this already proves $m=u$. Otherwise relabel so that $B(q)\le A(q)$ and set $y=B(q)/U(q)$, $R=m(q)/u(q)-1=qE(q)/(T(q)U(q))$. It suffices to prove

$$
R(2+R)\le 2(d+11)^2 y(1-y).
$$

## 3. Comparing with the independent endpoint

At $t=1$ the edges have a product law, with odds $v_e$ or $v_e/q$ according to the convention. Write $L$ for the exponent from Section 2 and $w=t^L$. At fixed activities $w$ and the indicator of the all-connected event are increasing. With scaled activities $w$ and the indicator of complete separation are decreasing. Two functions of the same monotonicity under a product law have nonnegative covariance. Indeed, condition on the last bit and use induction within each section. The covariance of the two conditional means is the product of their increments times the variance of the last bit, which is nonnegative.

Thus either $D(t)/Z(t)\ge D(1)/Z(1)$ or $N(t)/Z(t)\ge N(1)/Z(1)$. The other mass is at least $t^j$ times its value at one, since every exponent is at most $j$. As $T(t)\le Z(t)$, in both cases

$$
\frac{D(t)N(t)}{T(t)}\ge t^j\frac{D(1)N(1)}{Z(1)}.
$$

Also $T(q)\ge q^{j+1}Z(1)$ by its degree. For $0<t\le q$, nonnegative coefficients and Section 2 give

$$
\begin{aligned}
 R &\le q\,\frac{D(q)N(q)}{T(q)U(q)}
 \le q^{-j}\frac{D(1)N(1)}{Z(1)U(q)}\\
 &\le (qt)^{-j}\frac{D(t)N(t)}{T(t)U(q)}
 \le (qt)^{-j}\left(\frac1t+\frac{y}{1-t}\right).
\end{aligned}
$$

For the last step write $DN=CU+E$, use $tC\le T$, $E\le BT/(1-t)$, and bound $B(t),U(t)$ by their values at $q$. The argument never divides by the probability of all three terminals being connected.

**The range $dy\ge1$.** Take $t=j/(j+1)$. This is at most $q$ because $(1-q)/q\le2/(d+11)^2\le1/j$. Also $t^{-j}\le\mathrm e$ and

$$
 q^{-j}\le\exp\left(\frac{d}{(d+11)^2}\right)
 \le 1+\frac1{d+21}.
$$

Here $d/(d+11)^2\le 1/(d+22)$ and $\exp(x)\le1/(1-x)$ for $0\le x<1$. Since $j\ge2$ and $1/\mathrm e<3/8$, we obtain $1+R\le\mathrm e(2+(d+3)y/2)$. Indeed the constant term after division by $\mathrm e$ is at most $3/8+(3/2)(27/26)<2$ and the coefficient of $y$ is at most $(d+1)(1+1/(d+21))/2$.

## 4. Endpoint bounds and small attachments

The ratio $(2+(d+3)y/2)^2/(y(1-y))$ is convex on $(0,1)$. For $a_0=2$ and $b_0=(d+3)/2$ it equals $a_0^2/y+(a_0+b_0)^2/(1-y)-b_0^2$. Its maximum on $[1/d,1/2]$ occurs at an endpoint. At $1/2$ the ratio times $\mathrm e^2$ is $\mathrm e^2(d+11)^2/4<2(d+11)^2$. At $1/d$ use $d\ge5$ to bound it by $8(14/5)^2(5/4)d<88d\le2(d+11)^2$. Since $R(2+R)\le(1+R)^2$, this proves the desired estimate in the first range.

**The range $dy<1$.** We give both estimates needed near zero. First $F_0$ and $BT$ have degree at most $d$. For $q\le v\le1$,

$$
|F_0'(v)|\le d^2 B(1)T(1)/v .
$$

In fact on $[0,v]$ the polynomial ranges between zero and $B(1)T(1)$. Rescale interval and range to $[-1,1]$. At one the derivatives of the cardinal interpolation polynomials for nodes $\cos(k\pi/d)$ have signs $(-1)^k$, by differentiating the product formula. Their absolute values sum to the derivative at one of the polynomial $\cos(d\arccos x)$, namely $d^2$ by the sine quotient. Undoing the scaling gives the bound. Integrating to $F_0(1)=0$ and using $B(q)T(q)\ge q^dB(1)T(1)$ gives

$$
R\le d^2 q^{-d} y,\qquad q^{-d}\le 1+2/(d+20).
$$

The second bound follows from $2d/(d+11)^2\le 2/(d+22)$ as in Section 3. Next set $s=\sqrt{dy}$, $t=q(1-s/d)$, $f=(1-s/d)^{d-1}$. Since $DN$ has degree at most $d-1$ and $CU$ is nondecreasing, $f E(q)\le E(t)+(1-f)C(q)U(q)$. Multiply by $q/(T(q)U(q))$, use $1-t\ge qs/d$ and Section 2, to get $fR\le dy/s+1-f$. Also $f^{-1}\le\exp(s)$ by $-\log(1-x)\le x/(1-x)$. Thus $R\le\exp(s)(1+s)-1\le(2\mathrm e-1)s$ by convexity on $[0,1]$. The exponential series through order five and a geometric bound of ratio $1/7$ on the tail starting at order six give $8/3<\mathrm e<68/25$, so $R^2\le20dy$. Combining,

$$
\frac{R(2+R)}{y(1-y)}
\le \frac{2d^2+24d}{1-1/d}\le 2d^2+33d < 2(d+11)^2.
$$

The middle inequality uses $7d\ge33$. Since $ab=u^2y(1-y)$, this completes the proof of the theorem.

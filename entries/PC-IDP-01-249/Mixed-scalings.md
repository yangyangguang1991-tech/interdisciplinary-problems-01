# Mixed edge scalings in the three-terminal comparison

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-249](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249)

## Abstract

We obtain an activity-independent interval for the three-terminal inequalities below cluster weight one. The degree depends on a partition into fixed and scaled edges. The loss for mixing the two conventions is bounded by the rank shared by the two sides. The proof takes separate lower envelopes for the connected and separated events under a product measure. The same argument gives an activity-dependent refinement at one explicit interpolation point.

## 1. Statement

Consider a finite connected multigraph with $n$ vertices, $M$ edges, nonnegative finite activities $v_e$, two distinct roots and a third marked vertex. At $0<q<1$, each open set $F$ has weight $q^{k(F)}\prod_{e\in F}v_e$, with isolated vertices included in $k(F)$. Conditional on separation of the roots, let $a,b$ be the probabilities that the mark reaches the first and second root, respectively. Put $u=a+b$. Let $m$ be the probability of reaching the identified root in the network obtained by wiring the two roots, using the same activities.

Partition the edges into $X,Y$. Let $r$ be graphic rank, $r(U)=n-k(U)$, and $\nu(U)=|U|-r(U)$. Put

$$
 j_0=r(X)+\nu(Y),\quad
 \kappa=r(X)+r(Y)-r(E),\quad
 j=j_0+\kappa,\quad d=2j+1.
$$

**Theorem.** If $j\ge2$ and $K\in\{2,4\}$, the two finite-graph inputs below imply

$$
 \frac{1-q}{q}\le\frac{K}{2(d+11)^2}
 \quad\Longrightarrow\quad (1-q)(m^2-u^2)\le Kqab.
$$

One can minimize over the partitions. Taking one side empty gives $j=n-1$ or $j=M-n+1$. For an example with a genuine gain, let $X$ be a complete graph on $s\ge5$ vertices and $Y$ a path of length $s^2$ between two distinct clique vertices with fresh interior vertices. Then $\kappa=1$ and $j=s$, whereas the pure parameters are $s^2+s-2$ and $(s-1)(s-2)/2+1$. This example illustrates the numerical bound on the given presentation of a graph. A separate network simplification may improve it further. The theorem makes no assertion for arbitrary $q$.

**Inputs.** For a finite random-cluster graph with parameter in $(0,1)$ we use the incident-edge inequality and the inequality for wiring an unwired target, in [OpenAI, Site pressure and boundary gluing](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex). The former gives nonpositive covariance for the opening indicators of edges with a common endpoint. The latter says that identifying a target set cannot increase its hitting probability. No claim about nonincident edges is used.

## 2. Interpolation and the two input inequalities

Vary $t$ in $(0,1]$. Keep activities fixed on $X$, use $t v_e/q$ on $Y$, and divide all masses by $t^{n-r(X)}$. The exponent of $t$ is

$$
 L(F)=r(X)+|F\cap Y|-r(F).
$$

It lies in $[0,j_0]$ because $r(F)\le r(X)+|F\cap Y|$ and $r(F)\ge r(F\cap Y)$. The desired law is recovered at $t=q$. For increasing open sets $L$ is nonincreasing in $X$ and nondecreasing in $Y$, since adding one edge changes rank by zero or one.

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

At $t=1$ the edges are independent with odds $v_e$ on $X$ and $v_e/q$ on $Y$. Denote this law by $\mu$. For $F=U\cup V$ with $U\subseteq X,V\subseteq Y$ put $w(F)=t^{L(F)}$. Define

$$
 g(U)=w(U\cup Y),\qquad f(V)=w(V).
$$

Here $g$ is increasing in $U$ and $f$ is decreasing in $V$. Both are pointwise lower bounds for $w(F)$. Using separate bounds matters because $w$ itself may have neither monotonicity. The all-connected event is increasing and the all-separated event is decreasing. Two functions of the same monotonicity under a product law have nonnegative covariance. Indeed, condition on the last bit and use induction in the sections. The covariance of the two conditional means is the product of their increments times the variance of the bit. We obtain

$$
 D(t)\ge D(1)\mathbb E_\mu g,\qquad
 N(t)\ge N(1)\mathbb E_\mu f.
$$

The crucial point is that $f$ and $g$ use disjoint independent coordinates. For disjoint sets write $\ell(U,V)=r(U)+r(V)-r(U\cup V)$. By submodularity this number is nondecreasing in either set. Direct subtraction gives

$$
 \begin{aligned}
 L(U\cup Y)+L(V)-L(U\cup V)
 &=j_0+\ell(U,Y)-\ell(U,V)\\
 &\le j_0+\ell(X,Y)=j.
 \end{aligned}
$$

For instance, the terms in $|V|$ cancel and the remaining expression is $r(X)+|Y|-r(U\cup Y)-r(V)+r(U\cup V)$. Therefore $g(U)f(V)\ge t^jw(F)$. Multiplying the previous two bounds and using $\mathbb E_\mu w=Z(t)/Z(1)$ and $T(t)\le Z(t)$ gives

$$
 \frac{D(t)N(t)}{T(t)}
 \ge t^j\frac{D(1)N(1)}{Z(1)}.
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


## 5. A check using the actual product law

Take an integer $a\in[\max(2,j_0),j]$, put $t=a/(a+1)$ and use the preceding product measure with the activities for the specified $q$. It suffices to verify

$$
  \mathbb E_\mu g\ \mathbb E_\mu f\ge t^a\mathbb E_\mu w
$$

to replace $j$ by $a$ throughout the interval, with $d=2a+1$. Indeed Section 3 uses its product estimate only at this $t$, and the degree arguments in Sections 2 and 4 use only $j_0\le a$. The displayed test involves no terminal events. Its answer can depend on $q$, so it is a pointwise test unless verified throughout an interval. In the extreme case $a=j$ it always holds by the rank calculation. No division by an event probability is required.

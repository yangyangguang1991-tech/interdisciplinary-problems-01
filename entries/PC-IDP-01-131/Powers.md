# Arm events and magnetic fields without assuming a two-point exponent

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-131](README.md) / [Paper](Powers.pdf) / [TeX](Powers.tex) / [Sources](references.md)

## Conventions and input

Work at criticality for the nearest-neighbor Ising model on $\mathbb Z^3$ with zero background field and unit couplings. Let $M(h)$ be the infinite-volume spin mean in the free state in uniform dimensionless field $h>0$. Write $G(x)$ for the zero-field free two-point function, $\Lambda_R$ for the lattice cube of radius $R$ in maximum norm, $X_R=\sum_{x\in\Lambda_R}G(x)$, and $g(R)=G(Re_1)$. Use integer $R\ge2$.

Let $\pi_f(R)$ be the probability of a connection from zero to the shell $\Lambda_{R+1}\setminus\Lambda_R$ in the infinite free FK-Ising state, and $\pi_w(R)$ the corresponding probability with that shell wired and all edges meeting the cube retained as potential bonds. Write
$$
 e=\liminf_R\frac{-\log g(R)}{\log R}-1,\qquad
 E=\limsup_R\frac{-\log g(R)}{\log R}-1.
$$
Denote the lower and upper limits of $-\log\pi_w(R)/\log R$ by $w,W$, and those of $\log M(h)/\log h$ as $h\downarrow0$ by $a,A$. Define
$$
 b(x)=\frac12+\frac{x}{2(3-4x)},\qquad
 F(x)=\frac{1+x}{5-x},\qquad B(x)=\frac{b(x)}{2-x+b(x)} .
$$

We use [Li, Mei and Xia, Theorem 1.1, (1.1) and (1.2)](https://arxiv.org/pdf/2612.27027v1#page=1) in the form
$$
 b(e)\le w\le(1+e)/2\le W\le (1+E)/2 .
$$
In particular the bounds using this display depend on their theorem. For the zero-field estimates we use the [included interior argument](Interior.md), which gives
$$
 g(R)\asymp X_R/R^3,\qquad cR^{3/2+\xi}\le X_R\le C R^{2-\epsilon}
$$
with $\xi,\epsilon>0$. Thus $0<e\le E<1/2$. The strict exponents in this input are used to make the conclusions strict. The comparisons of lower and upper limits below require only the first estimate and $0\le e\le E\le1/2$.

## Two bounds at an arbitrary scale

For every $R$ and $h>0$,
$$
 c\min\{hX_R,\sqrt{X_R/R^3}\}\le M(h)\le \pi_w(R)+hX_R . \tag{1}
$$
For the upper bound, condition outside $\Lambda_R$ and dominate by the plus boundary law. At zero field the central mean with this boundary is the probability of reaching the wired shell, by the Edwards-Sokal coupling. The derivative in the interior field is the sum of central covariances over the cube. By the Griffiths-Hurst-Sherman inequality these covariances cannot increase when the nonnegative interior and boundary fields are turned on. In their absence the finite free correlations are bounded above by the infinite free ones by the Griffiths inequalities. Integration proves the upper bound.

For the lower bound, let $S$ be the sum of the spins over $\Lambda_{2R}$ and put $\psi(t)=\log\langle\exp(tS)\rangle$ in the infinite zero-field state. By ferromagnetic monotonicity,
$$
 |\Lambda_{2R}| M(h)\ge \psi'(t)\ge \psi(t)/t \quad(0<t\le h).
$$
Indeed in a larger finite free box the tilted field is supported on $\Lambda_{2R}$ and is bounded by the uniform field. Send the larger box to infinity at fixed $R,t,h$. Local expectations in the tilt are ratios with a strictly positive denominator. Translation invariance in the uniform free limit gives the left side. Convexity and $\psi(0)=0$ give the second inequality. By spin symmetry and $\cosh z\ge1+z^2/2$,
$$
 \psi(t)\ge\log(1+t^2\langle S^2\rangle/2)
 \ge\log(1+t^2|\Lambda_R| X_R/2).
$$
The last estimate retains only first sites in $\Lambda_R$ and offsets in $\Lambda_R$. Take $t=\min\{h,(R^3X_R)^{-1/2}\}$. The last logarithm is at least $c t^2 R^3X_R$, since $t^2R^3X_R\le1$. Division proves (1). This lower bound uses no arm estimate.

## Four bounds for the field powers

The following chain retains both wired limits.
$$
 B(e)\le\frac{w}{2-e+w}\le a\le F(e)
       \le\frac{W}{2-e+W}\le A\le F(E). \tag{2}
$$
To see this, fix a sufficiently small $\delta>0$. For all large $R$ we have
$$
 R^{2-E-\delta}\le X_R\le R^{2-e+\delta}
$$
by the definitions and $g(R)\asymp X_R/R^3$. In particular, for every $0<s<w$ the upper bound in (1) at $R=\lceil h^{-1/(2-e+\delta+s)}\rceil$ yields $M(h)\le C h^{s/(2-e+\delta+s)}$. Take the lower limit of the logarithmic quotient before taking $s$ up to $w$ and $\delta$ down to zero. The sign of $\log h$ is negative. This gives the lower bound for $a$. For any $0<s<W$ there are arbitrarily large radii with $\pi_w(R)\le R^{-s}$. At these radii take $h=R^{-(2-e+\delta+s)}$. The same calculation along this sequence gives the lower bound for $A$.

For $R=\lceil h^{-2/(5-E-\delta)}\rceil$ both terms in the minimum in (1) are at least a constant times $h^{F(E+\delta)}$ by the lower estimate for $X_R$. This gives the upper bound for $A$ on sending $\delta$ to zero. Finally choose radii on which $\log X_R/\log R$ tends to $2-e$, and put $h=(R^3X_R)^{-1/2}$. Both terms in the minimum now equal $\sqrt{X_R/R^3}$. Their logarithms divided by $\log h$ tend to $F(e)$, so $a\le F(e)$. The other comparisons in (2) follow by monotonicity of $s/(2-e+s)$ and the cited wired bounds.

In particular if the critical isotherm exponent exists, even without presupposing existence of the two-point exponent, then $a=A=F(e)$ and $W=(1+e)/2$. If instead $e=E$, the chain recovers the magnetic conclusion of [Li, Mei and Xia, Corollary 1.2](https://arxiv.org/pdf/2612.27027v1#page=2). Their historical discussion credits Buckingham and Gunton and Fisher for the earlier exponent inequality. The reasoning here does not assume the existence of either exponent to obtain (2). No priority is claimed.

Since $w\ge b(e)>1/2$ and $a\ge B(e)>1/5$, the bounds $\pi_w(R)\le C R^{-1/2}$ and $M(h)\le C h^{1/5}$ do follow with the strict zero-field improvement. The weaker non-strict lower limits alone do not imply these endpoints. At the improved lower limits $b(e),B(e)$ a uniform constant is not asserted.

## Distinct clusters

For distinct vertices $v_1,\ldots,v_k$ ask that each reach the shell of radius $R+1$ about it and that their clusters be pairwise distinct. For fixed $k$ the probability is bounded by
$$
 \pi_f(R)^k\le\pi_w(R)^k\le C_{k,s} R^{-ks}\qquad (0<s<b(e)).
$$
In a finite free graph expose the component of $v_1$. The required event fails if this component contains any other marked vertex. Otherwise the law on the induced complement is free, since the exposed component accounts for a separate factor of two and every edge leaving it is closed. By induction on the number of marks, the conditional probability of the remaining event is at most the product of the respective connection probabilities on that complement. Free domain monotonicity bounds each factor by the original one, as the target set can only shrink. Multiplying by the probability of the first connection proves the finite product bound. In an increasing coupling of the free boxes every one of the finitely many connection indicators, including those between marks, converges almost surely. Thus the bound passes to the infinite free limit. Wiring the shell maximizes the probability of reaching it by boundary monotonicity. For two neighboring marks this yields an upper power strictly greater than one. The condition concerns different clusters. It does not bound all occurrences of two edge-disjoint paths within a single cluster.

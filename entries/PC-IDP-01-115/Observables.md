# Macroscopic clusters and normalized spin sums in the cubic Ising model

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-115](README.md) / [Paper](Observables.pdf) / [TeX](Observables.tex) / [Sources](references.md)

## Estimates used here

Use the nearest-neighbor zero-field ferromagnetic Ising model on the cubic lattice with unit coupling and free boundary conditions. Take the critical temperature or a temperature sufficiently close to it on the high-temperature side. Use the maximum norm. Let $R\ge1$ be an integer, $G(x)$ the infinite-volume two-point function, $X_R$ its sum over the cube $\Lambda_R$ about zero, and $r$ the first radius containing half the susceptibility, with $r=\infty$ at the critical point. Fix $A\ge1$ and take $R\le Ar$. Put
$$
          V=R^3,\qquad g=X_R/V,\qquad L=\sqrt{V X_R}.
$$
Constants may depend on the fixed geometric parameters. The included paper on [interior estimates](Interior.md) proves the following bounds with any fixed enlargement of the window.
$$
 \begin{aligned}
 c(v/u)^{3/2+\xi}&\le X_v/X_u\le C(v/u)^{2-\epsilon}
               &&(1\le u\le v\le Ar),\\
 G(x)&\asymp g &&(R\le |x|\le K R),\\
 J(x_1,x_2,x_3,x_4)&\ge c_K g^2 &&(\operatorname{diam}\{x_i\}\le K R)
 \end{aligned}
$$
Here $\xi,\epsilon>0$ and $J=-U_4/2$ for the fourth cumulant $U_4$. At criticality $X_R\ge cR^{3/2+\xi}\ge cR^{4/3}$. Applying the first two inequalities with $u=1$ and $R=|x|$ gives
$$
 c(1+|x|)^{-3/2+\xi}\le G(x)\le C(1+|x|)^{-1-\epsilon}.
$$
This proves strict decay improvements without assuming existence of a power-law exponent.

For critical comparisons see [Huang](https://hexagonmath.org/2612.02399v2) and [Wang](https://hexagonmath.org/2612.02303v2). The connection with non-Gaussianity is explicit in [Nihilist Narwhal](https://hexagonmath.org/2612.01832v1). The companion paper supplies the temperature dependence, detailed attributions and the current proof of the even-moment pairing bound. We transfer these estimates to arbitrary dense sets in one box. No priority assertion is made.

## Spin sums

Take a set $D$ of diameter at most $K R$ with at least $c_0 V$ sites. Suppose $0\le f\le1$ is supported in $D$ with $\sum f\ge c_0 V$. For $S=\sum_x f(x)\sigma_x$,
$$
     \mathbb E S^2\asymp L^2,\qquad
     3(\mathbb E S^2)^2-\mathbb E S^4\ge c L^4 .
$$
For the upper variance estimate fix one site and sum over all offsets of size at most $KR$, costing $O(X_R)$ per row. For the lower estimate, $J(a,b,a,b)\le G(a-b)^2$ by the pairing bound, and the interior bound applies also with repeated marks. Thus $G(a-b)\ge c g$ on $D$. For the second assertion sum $2J$ against the product of the four weights. This gives at least $2c_K g^2(c_0 V)^4$. The normalized sum has mean zero by spin reversal, variance one and fourth moment at most $3-c'$ for a fixed positive gap. Its second moments are uniformly integrable since the part above absolute value $M$ is bounded by $3/M^2$. Every subsequential distributional limit therefore has the same mean and variance. Its fourth moment is at most $3-c'$ by first testing bounded continuous truncations of the fourth power. This excludes a Gaussian limit. No joint convergence is asserted.

## Random-cluster interpretation

Use the free random-cluster model with cluster weight two and edge probability $p=1-e^{-2\beta}$ for inverse temperature $\beta$. In a finite free box give each cluster an independent fair spin. Expanding the spin weight on each edge as
$$
 e^\beta [(1-p)+p\,\mathbf 1_{\sigma_x=\sigma_y}]
$$
gives the random-cluster weight on summing over spins and the asserted conditional law. The spin moment of an even list equals the probability of even multiplicity of the marks in every cluster. In particular, writing $C_4$ for a common cluster of four given labels,
$$
    \Pr(C_4)\ge J(x_1,x_2,x_3,x_4).
$$
In fact the sum over pairings of the probabilities that both specified connections hold counts the all-four event three times and all other even configurations once. Subtract the spin moment and divide by two. Positive association bounds each pairing probability from below by the corresponding product of two correlations. Positive association here is the finite FKG inequality, whose lattice condition holds since component count is supermodular by submodularity of graph rank. Repeated labels obey the same counting rule.

These finite comparisons give the required inequalities for the free infinite-volume law. The conditional edge probability is $p$ when the ends are already connected and $p/(2-p)$ otherwise. Monotone single-edge updates therefore couple free boxes increasingly under exhaustion, with absent edges closed. For each pair of nested boxes run the updates with common uniforms to stationarity and then combine successive couplings by conditional sampling. A finite list of connections in the union is witnessed in a finite stage since paths are finite. The four-point lower bound passes by monotone convergence and convergence of local spin moments. For any even list the all-connected event is bounded above by the spin moment by coloring, hence by the sum of pairing products. These statements require no assumption on the number of infinite clusters.

## One specified cluster meeting three sets

Fix a vertex $o$ and three sets $D_i$ with at least $c_0 V$ sites each. Require only that their union with $o$ have diameter at most $K R$. With $C_o$ the cluster of $o$, we claim that for a fixed sufficiently small $\delta>0$
$$
 \Pr\left(\min_{1\le i\le3}|C_o\cap D_i|\ge\delta L\right)
                  \asymp\sqrt g .
$$
Write $Z_i=|C_o\cap D_i|$, $Z=|C_o\cap(\bigcup_iD_i)|$. Summing the four-point lower bound gives $\mathbb E Z_1 Z_2 Z_3\ge c V^3g^2=c X_R L^2$. For $j=0,1,2$ one has
$$
                  \mathbb E Z^{2j+1}\le C X_R L^{2j}.
$$
Indeed the paired site of $o$ costs at most $C X_R$ after summation, and each remaining pair costs at most $C V X_R$. Repetitions cause no restriction. Thus $\mathbb E Z^2\le (\mathbb E Z\,\mathbb E Z^3)^{1/2}\le C X_R L$. The part of the product expectation where any $Z_i<\delta L$ costs at most $\delta L\mathbb E Z^2$. On $Z>M L$ it costs at most $\mathbb E Z^5/(M L)^2$. Take $\delta$ small and $M$ large to retain at least half of the lower bound. Divide by $(M L)^3$ to obtain the lower probability since $X_R/L=\sqrt g$. The upper probability follows by Markov's inequality for $Z$.

Taking all three sets equal to the annulus $R\le |x-o|\le2R$ gives a lower bound $c R^{-3/4+\xi/2}$ at criticality for the probability of an open path from $o$ to distance $R$. The matching upper bound just proved concerns the mass threshold and does not give the same upper bound for the one-arm probability.

## A common cluster for four dense sets

Let $D_1,\ldots,D_4$ each have at least $c_0 V$ sites and their union $D$ have diameter at most $KR$. With probability at least $c>0$ some single cluster contains at least $\delta L$ sites in every one of the sets. Both constants are uniform in the stated temperature and scale window. The sets may overlap.

For a cluster $C$ let $n_C=|C\cap D|$ and put
$$
 M=\sum_C n_C^2,\qquad W=\sum_C\prod_i|C\cap D_i|.
$$
Summing the all-four bound over ordered quadruples gives $\mathbb E W\ge c L^4$. Also $W\le M^2$. In a finite box, given the clusters, the second moment of the sum of spins on $D$ is $M$. Conditional Jensen and then the spin pairing bound give
$$
 \mathbb E M^4\le\mathbb E\left(\sum_{x\in D}\sigma_x\right)^8
        \le105\left(\sum_{x,y\in D}G(x-y)\right)^4\le C L^8.
$$
Here finite free correlations were bounded above by their infinite-volume limits. The left side passes to the free limit since the finitely many pair indicators increase to their final values. By Cauchy-Schwarz, $W\ge cL^4/2$ has probability bounded below uniformly. Using the fourth moment of $M$, we can simultaneously impose $M\le B L^2$ for a sufficiently large fixed $B$ while retaining at least half this probability. If every cluster had fewer than $\delta L$ sites in some one of the four sets, then
$$
 W\le \delta L\sum_C n_C^3\le \delta L M^{3/2}\le\delta B^{3/2}L^4 .
$$
Choosing $\delta<c/(2B^{3/2})$ gives the assertion. In particular the proof obtains simultaneous volume thresholds without assuming independence of connection events or the existence of a scaling limit.

# The isotherm from one-arm decay

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-132](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-132)

## Wired upper powers

Use the critical nearest-neighbor Ising model on the cubic lattice. Write $\pi_w(R)$ for the probability of reaching the wired boundary of a radius-$R$ cube in the corresponding $q=2$ random-cluster law. Let $G$ be the free two-point function and put $e=\liminf_{j\to\infty}[-\log G(je_1)/\log j]-1$. The external preprint input is [Li, Mei and Xia, Theorem 1.1, Eq. (1.2)](https://arxiv.org/pdf/2612.27027v1#page=1), in the form
$$
 0\le e\le 1/2,\qquad
 \liminf_{R\to\infty}\frac{-\log\pi_w(R)}{\log R}
 \ge b(e),\qquad b(e)=\frac12+\frac{e}{2(3-4e)} .
$$
For $0<s<b(e)$, an infinite sequence of radii with $\pi_w(R)>R^{-s}$ would contradict this liminf. Absorb finitely many exceptions into a constant. Since $b(e)\ge1/2$, this yields $\pi_w(R)\le C_s R^{-s}$ for each $0<s<1/2$ without assuming that $e$ is positive.

## Passing to positive field

Let $m_R^+(h)$ be the center magnetization with fixed positive boundary spins. At zero field independent symmetric coloring of the other clusters gives $m_R^+(0)=\pi_w(R)$. Fixed boundary interactions are nonnegative external fields on the interior. Differentiating the finite sum in the dimensionless uniform interior field gives
$$
 (m_R^+)'(h)=\sum_{y\ {\rm interior}}\mathrm{Cov}_{+,h}(\sigma_0,\sigma_y)
 \le\sum_{|y|\le R}G(y).
$$
Indeed the GHS inequality makes each covariance nonincreasing as nonnegative fields increase, including the fields from the fixed boundary. Removing all fields leaves the free interior correlation, bounded above by the infinite free one by ferromagnetic monotonicity. The infrared bound supplies $\sum_{|y|\le R}G(y)\lesssim R^2$. Integrate on $[0,h]$ and use domination by positive boundary conditions after conditioning on exterior spins. This gives $M(h)\le C_s R^{-s}+ChR^2$ for the infinite-volume magnetization.

## Choosing the radius

Given $0<a<1/5$, $s=2a/(1-a)$ belongs to $(0,1/2)$ and $s/(2+s)=a$. For $0<h\le1$ the integer $R=\lceil h^{-1/(2+s)}\rceil$ is between $h^{-1/(2+s)}$ and twice that value. Hence $R^{-s}\le h^a$ and $hR^2\le4h^a$, proving $M(h)\le C'_a h^a$.

If the additional estimate $G(x)\lesssim(1+|x|)^{-1-\delta}$ is assumed for $0<\delta\le1/2$, then $e\ge\delta$ and the derivative bound improves to $CR^{2-\delta}$ by summing shells of order $j^2$. Choose $s=(2-\delta)a/(1-a)$ and $R=\lceil h^{-1/(2-\delta+s)}\rceil$. This proves the same assertion through all $a<b(\delta)/(2-\delta+b(\delta))$ with $a>0$.

[Sources and related work](references.md)

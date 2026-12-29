# Wired one-arm upper bounds with and without a strict exponent

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-131](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-131)

## Wired upper powers

Use the critical nearest-neighbor Ising model on the cubic lattice. Write $\pi_w(R)$ for the probability of reaching the wired boundary of a radius-$R$ cube in the corresponding $q=2$ random-cluster law. Let $G$ be the free two-point function and put $e=\liminf_{j\to\infty}[-\log G(je_1)/\log j]-1$. The external preprint input is [Li, Mei and Xia, Theorem 1.1, Eq. (1.2)](https://arxiv.org/pdf/2612.27027v1#page=1), in the form
$$
 0\le e\le 1/2,\qquad
 \liminf_{R\to\infty}\frac{-\log\pi_w(R)}{\log R}
 \ge b(e),\qquad b(e)=\frac12+\frac{e}{2(3-4e)} .
$$
For $0<s<b(e)$, an infinite sequence of radii with $\pi_w(R)>R^{-s}$ would contradict this liminf. Absorb finitely many exceptions into a constant. Since $b(e)\ge1/2$, this yields $\pi_w(R)\le C_s R^{-s}$ for each $0<s<1/2$ without assuming that $e$ is positive.

## A strict improvement under an additional input

Suppose [Wang, Theorem A](https://hexagonmath.org/pdf/2612.02303v2) supplies $G(je_1)\le Cj^{-1-\delta}$ for some $\delta>0$. Taking logarithms and using $\log C/\log j\to0$ gives $e\ge\delta$. Differentiating gives $b'(e)=3/[2(3-4e)^2]>0$. The same proof now works for every $0<s<b(\delta)$, in particular at $s=1/2$. The liminf alone does not give a bound with a constant at its own endpoint. For example $R^{-s}\log R$ has exponent limit $s$ but unbounded ratio to $R^{-s}$.

[Sources and related work](references.md)

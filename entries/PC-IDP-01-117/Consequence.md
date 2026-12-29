# The free one-arm estimate from the bubble comparison

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-117](README.md)

Work in the infinite-volume free, zero-field, nearest-neighbor ferromagnetic Ising model on $\mathbb Z^3$ at $\beta_c$. Use the maximum norm. Put $G(x)=\langle\sigma_0\sigma_x\rangle$, $g(n)=G(ne_1)$, $Q_R=[-R,R]^3\cap\mathbb Z^3$ and

$$
X_R=\sum_{Q_R}G(x),\qquad B_R=\sum_{Q_R}G(x)^2,\qquad A_R=X_R/R^3.
$$

Radii are positive integers. Constants in comparison signs are uniform in the radii. The axial comparison $g(\|x\|_1)\le G(x)\le g(\|x\|_\infty)$ and monotonicity of $g$ are the Messager--Miracle-Sole inequalities, in the form of [Li, Mei and Xia, equation (2.1)](https://arxiv.org/pdf/2612.27027v2#page=5).

Use [T. C. Huang, Theorem 3.2, equation (3.9)](https://hexagonmath.org/pdf/2612.02399v2#page=21) and [Theorem 5.1, equation (5.1)](https://hexagonmath.org/pdf/2612.02399v2#page=35) as explicit preprint inputs. In the notation above these give

$$
G(x)\asymp A_R\quad(\|x\|_\infty=R),\qquad B_R\asymp R^3 A_R^2.
$$

In particular $B_R\le C R^3 g(R)^2$ for a fixed $C$. The shell $Q_R\setminus Q_{\lfloor R/2\rfloor}$ has at least $R^3$ sites, each contributing at least $g(3R)^2$ to the bubble. The same input at $3R$ gives $g(3R)\gtrsim A_{3R}\ge A_R/27\gtrsim g(R)$. Hence a fixed positive fraction of the bubble lies in that shell. Choose $0<a<1$ small enough that $B_{\lfloor R/2\rfloor}\le(1-a) B_R$ for $R\ge2$. Iterate through $\lfloor\log_2 R\rfloor$ steps, noting $B_1\ge1$. With $\rho=-\log_2(1-a)>0$ this yields

$$
B_R\gtrsim R^\rho,\qquad g(R)\gtrsim R^{-3/2+\rho/2}.
$$

The argument uses the full uniform estimates. A bound on a sparse sequence would not justify the iteration.

Let $\pi_f(R)$ be the probability for the origin to reach $Q_{R+1}\setminus Q_R$ under the infinite-volume free FK-Ising law at criticality. Its value is positive for every finite $R$. [Xinyi Li, Wenjiu Mei and Aoteng Xia, Proposition 1.3](https://arxiv.org/pdf/2612.27027v2#page=2) states $\pi_f(R)\asymp\sqrt{g(R)}$ under the hypothesis $B_R\lesssim R^3g(R)^2$. That hypothesis is exactly the upper comparison obtained above. Consequently

$$
\pi_f(R)\gtrsim R^{-3/4+\rho/4}\gtrsim R^{-3/4}.
$$

If the target shell is at distance $R$, reaching the next shell implies reaching this one by nearest-neighbor steps. The same lower estimate follows. The free event is measured in infinite volume. Nothing here replaces it by an event with free boundary in a box. The uniform input and Proposition 1.3 are essential to this derivation.

[Entry argument](proof.md) / [Sources](references.md) / [License](LICENSE)

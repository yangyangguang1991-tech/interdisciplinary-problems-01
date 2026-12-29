# Deriving the box bound from a finite-scale inequality

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-113](README.md)

Work in the infinite-volume free, zero-field, nearest-neighbor ferromagnetic Ising model on $\mathbb Z^3$ at $\beta_c$. Use the maximum norm. Put $G(x)=\langle\sigma_0\sigma_x\rangle$, $g(n)=G(ne_1)$, $Q_R=[-R,R]^3\cap\mathbb Z^3$ and

$$
X_R=\sum_{Q_R}G(x),\qquad B_R=\sum_{Q_R}G(x)^2,\qquad A_R=X_R/R^3.
$$

Radii are positive integers. Constants in comparison signs are uniform in the radii. The axial comparison $g(\|x\|_1)\le G(x)\le g(\|x\|_\infty)$ and monotonicity of $g$ are the Messager--Miracle-Sole inequalities, in the form of [Li, Mei and Xia, equation (2.1)](https://arxiv.org/pdf/2612.27027v2#page=5).

For an argument independent of the recent scaling-limit estimates use [Duminil-Copin and Panis, equations (1.6) and (1.19)](https://arxiv.org/pdf/2404.05700#page=6). At the critical point in dimension three these imply $g(k)\le C/(1+k)$, including $k=0$ after changing $C$, and for all sufficiently large $n$,

$$
1\lesssim g(\lfloor n/4\rfloor)\left(X_n+n\sum_{k=0}^n(k+2)g(k)\right).
$$

The constant absorbs the fixed positive inverse temperature. Write $M=X_n$. On the cube $Q_{\lfloor\lfloor n/4\rfloor/3\rfloor}$ each correlation is at least $g(\lfloor n/4\rfloor)$. Thus the prefactor is at most $CM/n^3$. We also have $\sum_{k\le n}(k+1)^2 g(k)\lesssim M$. To see this, group the indices by $j=\lfloor k/3\rfloor$. For $j\ge1$ all $24j^2+2$ points on the maximum-norm shell of radius $j$ have correlation at least $g(3j)\ge g(k)$. There are at most three indices per group, and the $j=0$ contribution is bounded by a constant.

Split the weighted axial sum at $m=\lceil\sqrt M\rceil$. The infrared estimate bounds the portion through $m$ by $C(m+1)$. For $k>m$ use $k+2\le 2(k+1)^2/m$, giving a bound $CM/m$. Consequently the sum is at most $C\sqrt M$. The infrared estimate summed on shells gives $M\le C n^2$, hence $M\le C n\sqrt M$. Substitution gives

$$
1\lesssim \frac{M}{n^3}\left(M+n\sqrt M\right)
\lesssim \frac{M^{3/2}}{n^2}.
$$

Taking the power $2/3$ proves $X_n\gtrsim n^{4/3}$. The origin handles the finite remaining range. No limiting exponent or unstated stronger lower bound is used. The finite-scale estimate is the input to this deduction.

[Entry argument](proof.md) / [Sources](references.md) / [License](LICENSE)

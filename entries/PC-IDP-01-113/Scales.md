# Explicit powers from the bubble ratio

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-113](README.md) / [Main argument](proof.md) / [Sources](references.md)

## An estimate from selected bubble scales

Use the zero-field nearest-neighbour ferromagnetic Ising model on the cubic lattice in the free state at criticality. Write $G(x)$ for the correlation with zero, $g(n)=G(ne_1)$, $Q_n=[-n,n]^3\cap\mathbb Z^3$, $X_n=\sum_{Q_n}G$ and $B_n=\sum_{Q_n}G^2$. For integers $j\ge1$ put
$$
 C_j=\frac{B_j}{j^3g(j)^2},\qquad L_n=\sum_{j=1}^n\frac{1}{j C_j}.
$$
Denominators are positive by comparison with a finite path. Write $\pi_f(R)$ for the probability of reaching the outside of $Q_R$ from zero under the infinite-volume free FK-Ising law. The Messager--Miracle-Sole comparison gives $G(x)\ge g(\|x\|_1)$ and $g$ is nonincreasing. The Edwards--Sokal correspondence represents $G(x)$ by a connection probability. The Lebowitz inequality bounds a four-spin expectation by the sum over the three pairings. We use the free-state identities and conventions of Li, Mei and Xia, including equation (2.1).

**Claim.** For each $n\ge1$,
$$
 g(n)\ge\frac{\exp(2L_n)}{\sqrt{C_n}\,n^{3/2}} .
$$
For integers $R\ge1$ and any integer $n\ge12R$ one has
$$
 \begin{aligned}
 \min_{x\in Q_R}G(x)&\ge g(n),\qquad X_R\ge(2R+1)^3g(n),\\
 \pi_f(R)&\gtrsim C_n^{-1/2}\,n^{-3/4}\exp(L_n).
 \end{aligned}
$$
No uniform upper bound on the $C_j$ is needed for these inequalities. One may retain any subset of the summands in $L_n$.

**Proof of the correlation bound.** Set
$$
 F_n=1+\sum_{j=1}^n (4j^2+2)g(j)^2 .
$$
There are $4j^2+2$ sites of $\ell^1$ distance $j$. With $a$ nonzero coordinates the count is $\binom{3}{a}2^a\binom{j-1}{a-1}$, by choosing coordinates, signs and a composition. The diamond of radius $n$ lies in $Q_n$, so $F_n\le B_n$. Consequently
$$
 \frac{F_j-F_{j-1}}{F_j}
 \ge\frac{4j^2+2}{j^3C_j}\ge\frac4{j C_j}.
$$
The left side is less than one. The inequality $-\log(1-u)\ge u$ gives $\log F_n\ge4L_n$ by telescoping from $F_0=1$. Now $C_n n^3g(n)^2=B_n\ge F_n$. All points in $Q_R$ have $\ell^1$ distance at most $3R$, proving the cube estimates.

**Proof of the arm bound.** For $a=\lfloor n/3\rfloor$ put $D=Q_a\setminus Q_{\lfloor a/2\rfloor}$ and let $Y$ count the vertices of $D$ connected to zero. All these vertices are outside $Q_R$ and $|D|\gtrsim n^3$. Since $3a\le n$,
$$
 \mathbb EY=\sum_{x\in D}G(x)\gtrsim n^3g(n).
$$
For an ordered triple $x,y,z$ in $D$, connection of all four vertices forces every cluster to carry an even number of marks, counting repetitions. In a finite box the parity probability is the spin expectation by independent colouring. The resulting upper bound on the connection probability passes to infinite volume by first restricting connecting paths to a fixed finite region, taking the free limit and then increasing the region. The two-point identity follows by monotone convergence of finite free connection probabilities, using stochastic domination by the free limit in one direction and the fixed-region argument in the other. Thus the pairing inequality gives
$$
 \mathbb EY^3\le 3\mathbb EY\sum_{y,z\in D} G(y-z)
     \le 3\mathbb EY\,|D| X_n .
$$
Here $D-D\subset Q_n$ since $2a\le n$. By Cauchy--Schwarz,
$$
 X_n\le |Q_n|^{1/2}B_n^{1/2}\lesssim \sqrt{C_n}\,n^3 g(n).
$$
Applying Hölder's inequality to $Y\mathbf1_{\{Y>0\}}$ gives
$$
 \pi_f(R)\ge\Pr(Y>0)\ge
 \frac{(\mathbb EY)^{3/2}}{(\mathbb EY^3)^{1/2}}
 \gtrsim C_n^{-1/4}\sqrt{g(n)} .
$$
Substitution gives the factor $C_n^{-1/2}$ and proves the claim.

**Stronger one-arm comparison.** Li, Mei and Xia, Proposition 2.1, equation (2.4), prove $\pi_f(R)\ge\frac12\sqrt{g(2R+2)}$ without a uniform bubble bound. Thus for every integer $n\ge 2R+2$, monotonicity and the first estimate give
$$
 \pi_f(R)\ge\frac12 C_n^{-1/4}n^{-3/4}\exp(L_n).
$$
This permits a smaller radius and improves the dependence on the measured ratio. The preceding moment proof uses no three-point comparison.

## From finite scales to powers

If $C_j\le C$ for all $j$ then $L_n\ge C^{-1}\log n$. With $n=12R$ this gives the explicit powers
$$
 \begin{aligned}
 \min_{x\in Q_R}G(x)&\gtrsim_C R^{-3/2+2/C},\\
 X_R&\gtrsim_C R^{3/2+2/C},\\
 \pi_f(R)&\gtrsim_C R^{-3/4+1/C}.
 \end{aligned}
$$
Here $C$ uses the exact cube and axial normalization above. A qualitative bound with an unspecified constant gives no numerical value of the improvement.

More generally let $J$ be a set of indices with $C_j\le C$ on $J$. For any $n\in J$ with $n\ge12R$, the same estimates hold in the following form. If
$$
 \sum_{j\in J,\ j\le n} \frac1j\ge\theta\log n-b
$$
for fixed $\theta\in[0,1]$ and $b\ge0$, replace $\exp(L_n)$ by $e^{-b/C} n^{\theta/C}$ in the arm bound, and $\exp(2L_n)$ by its corresponding lower bound in the correlation estimate. No control of $C_j$ off $J$ was used. To obtain powers at every radius one must specify how the chosen $n$ depends on $R$. For example if one can always choose $n\le A R^\alpha$ with $\alpha\ge1$, the arm bound is of order at least $R^{-\alpha(3/4-\theta/C)}$. The sign of the exponent follows from $B_j\ge F_j\ge (4/3)j^3g(j)^2$. A sequence with uncontrolled gaps gives only the finite-scale comparisons.

For the qualitative power improvement by bubble iteration see also their equation (3.24). The uniform hypothesis is (UB) in Li, Mei and Xia, Proposition 1.3. That result compares both arm probabilities and the magnetization to the square root of the axial correlation. Here the arm argument uses only a moment estimate at the selected scale. The finite-scale calculation neither proves (UB) nor assumes existence of a critical exponent.

[Li, Mei and Xia, Proposition 1.3](https://arxiv.org/pdf/2612.27027v2#page=2) / [Axial comparison](https://arxiv.org/pdf/2612.27027v2#page=5) / [Proposition 2.1](https://arxiv.org/pdf/2612.27027v2#page=6) / [Equation (3.24)](https://arxiv.org/pdf/2612.27027v2#page=14)

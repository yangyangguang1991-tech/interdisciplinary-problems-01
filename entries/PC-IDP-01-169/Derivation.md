# Boundary tests for the high-noise claim

**PC-IDP-01-169** / Yang-Guang Yang

## Degenerate channel parameters

On the uniform sign cube define $T_\rho f$ by independent sign flips with probability $(1-\rho)/2$. Take $q>0$ and $K_q(t)=((1+t)^q+(1-t)^q-2)/(2q(q-1))$ with the continuous limit at one. Consider $J_q(f)=\mathbb E K_q(T_\rho f)-K_q(\mathbb E f)$ for a sign-valued function.

At zero correlation all noisy inputs are uniform independently of the original input. Thus $T_0 f$ is constant and $J_q(f)=0$. At $\rho=1$ the channel is the identity. At $\rho=-1$ it reverses all signs deterministically, still preserving the uniform measure. In both cases evenness yields $J_q(f)=K_q(1)-K_q(\mathbb E f)$. Writing $p=(1+\mathbb E f)/2$ gives exactly
$$
 J_q(f)=\frac{2^{q-1}}{q}\frac{1-p^q-(1-p)^q}{q-1}.
$$
Thus the entropy convention matters by the displayed positive factor. At $q=1$ the quotient tends to $-p\log p-(1-p)\log(1-p)$, using $0\log0=0$. For $|t|<1$ the second derivative of $K_q$ is $((1+t)^{q-2}+(1-t)^{q-2})/2>0$. Evenness and continuity on the closed interval make the minimum unique at zero. Balanced functions therefore maximize the endpoint value. In dimension at least two the product of the first two signs is balanced and is no signed dictator, excluding endpoint uniqueness.

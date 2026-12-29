# Exact two-point optimum with all mixed constraints

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-107](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-107)

Consider the deterministic record model in the [local manuscript](proof.md), using natural logarithms. Set
$$
p=m/z,\qquad a=p^2(1-z^2),\qquad b=2p(1-p),\qquad c=(1-p)^2,
\qquad s=\frac{2z}{1+z}.
$$
Assume $0<m<z$ and $0.675\le z\le0.70$. Let $h$ be binary entropy and write
$$
T=(2^{4/3}-1)^{-1},\quad
M=\log2-3\log((1+T)/2),\quad
A_0=\sqrt M,\quad B_0=\sqrt{\log2}.
$$
In particular $A_0>B_0>0$.

**Theorem.** The optimum is
$$
5p h(z)-6a[h(s)+s\log2]-6b h(z)+K,
$$
where
$$
K=\begin{cases}
\displaystyle \frac{a^2M}{a+c}+b\log2,
 & aA_0\ge(a+c)B_0,\\[6pt]
\displaystyle \frac{(aA_0+bB_0)^2}{a+b+c},
 & aA_0<(a+c)B_0.
\end{cases}
$$

The first expression alone is an upper bound in both cases. Its excess over the second expression is
$$
\frac{b(a+c)}{a+b+c}\left(B_0-\frac{aA_0}{a+c}\right)^2.
$$
In particular the first expression is unattainable in the second case, which includes all sufficiently small positive $m$ at fixed $z$.

## Upper bound

Let $A,B,C$ denote records with sorted pairs $(z,z),(z,0),(0,0)$. Let $G_i=g_i-6D_i$ where $D_i$ is the divergence of the true conditional law from the mixture for record $i$. The variable term is $aG_A+bG_B+cG_C$. For arbitrary mixtures and vectors the pair constraints imply
$$
\begin{aligned}
G_i+\|v_i\|^2&\le L_i^2 &&(i=A,B),\\
G_C+\|v_C\|^2&\le 0,\\
G_i+G_C+2\langle v_i,v_C\rangle&\le0 &&(i=A,B),
\end{aligned}
$$
where $L_A=A_0,\ L_B=B_0$. For $A,A$ use $q=\rho,t=T$ and maximize each of the first four masses at $(1-T)/2$. For $B,B$ condition the reference on neither input being in state two. Its probability is at least $(1-R_B(2))^2$ by Jensen's inequality. Conditioning therefore costs divergence at most $2D_B$, and at $t=0$ only one binary entropy contributes. In any pair involving $C$, the reference mass of class five is at least $R_C(3)$. Concentrating on that class at $t=0$ gives a right side at most $3D_C$ before the scalar adjustments, proving both mixed bounds. In particular the $B,C$ bound cannot be omitted.

Put $w_A=a,w_B=b$ and let $\gamma$ be the unique positive solution of
$$
c\gamma=\sum_{i=A,B}w_i(L_i-\gamma)_+ .
$$
Existence and uniqueness follow from strict increase of the left side and weak decrease of the right side, with opposite ordering at zero and $A_0$. Put $\alpha_i=(L_i-\gamma)_+$, $d_i=w_i\gamma/(\gamma+\alpha_i)$ and $e_i=w_i-d_i$. Multiply each diagonal inequality at $i$ by $d_i$ and each mixed inequality by $e_i$. Multiply the diagonal inequality at $C$ by
$$
c-\sum_i e_i
=\sum_i\frac{w_i\alpha_i^2}{\gamma(\gamma+\alpha_i)}
=\sum_i e_i^2/d_i\ge0.
$$
The scalar terms add to the objective's variable part and the vector terms to $\sum_i d_i\|v_i+(e_i/d_i)v_C\|^2$. Hence the variable part is at most $\sum_i d_i L_i^2$. When $aA_0\ge(a+c)B_0$, the solution is $\gamma=aA_0/(a+c)\ge B_0$. Otherwise $\gamma=(aA_0+bB_0)/(a+b+c)<B_0$. Substitution yields exactly $K$.

## Attainment

Use the true mixtures and common equiprobable labels $\epsilon=\pm1$. For either sign put

$$
\begin{aligned}
 R_{A,\epsilon}&=\left((s+\epsilon u_A)/2,(s+\epsilon u_A)/2,1-s-\epsilon u_A\right),\\
 R_{B,\epsilon}&=(z+\epsilon u_B,0,1-z-\epsilon u_B),\\
 R_{C,\epsilon}&=(0,0,1).
\end{aligned}
$$

Take $u_A=\sqrt{2(1-T)-s^2}$ and $u_B=\sqrt{1/2-z^2}$. Since $0.805<s<0.824$ and $0.6579<T<0.6580$, we have $0<u_A^2<s^2$ and

$$
2(1-T)<0.6842<0.805^2+0.195^2\le s^2+(1-s)^2.
$$

Thus $u_A<1-s$. Also $0<u_B\le1-z<z$ by $(1-z)^2-u_B^2=2(z-1/2)^2$. These probability vectors average to the true mixtures, so every $D_i$ vanishes. Both active entries of the first vector move together. Consequently the average of their product is $(s^2+u_A^2)/4$, and the average of either one times the active entry of the second vector is $(sz+u_Au_B)/2$. This equiprobable construction gives the same reference masses as the split with weights $4/5,1/5$ in the main argument.

Take real vectors and scalars
$$
v_C=\gamma,\quad g_C=-\gamma^2,\qquad
v_i=-\alpha_i,\quad g_i=L_i^2-\alpha_i^2\quad(i=A,B).
$$
Each mixed test with $C$ has left side $(L_i^2-(\gamma+\alpha_i)^2)/2\le0$ and the $C,C$ test has value zero. The corresponding right sides equal zero since the reference is concentrated on class five.

For $A,A$ each of the first four reference masses is $(s^2+u_A^2)/4=(1-T)/2$. The supporting-plane inequality in the manuscript at this reference gives all five coefficient ratios equal to $\exp M$, using $(1+1/T)^3=16$, and the test attains $M$. For $B,B$ the reference has two masses $1/2,1/2$ on one active class and class five. If the active mass is $x$, then $W(t,q)\ge h(x)$ since $\Lambda(t,1)\ge\Lambda(t,x)$. Adding $3D$ gives at least $3\log2-2h(x)\ge\log2$, attained at $t=0,x=1/2$.

For $A,B$ the three positive masses are $w/2,w/2,1-w$ with $w=sz+u_Au_B$. Here $0.54\le w\le0.63$ by $0.805<s<0.824$, $0.6579<T<0.6580$, $u_A<0.191$ and $u_B<0.211$. For
$$
Z=2(w/2)^{3/2}+(1-w)^{3/2},\qquad d=(w/2)^{3/2}/Z
$$
the supporting-plane inequality on the face at $(d,d,1-2d)$ yields coefficients $d^2,d^2,(1-2d)^2$. Indeed the minimizing parameter is $d^2/(1-2d)$ from the two-factor minimum equation, and the face follows by approximating the two zero active masses by positive masses. The three ratios are $Z^{-2}$. Differentiating in $w$ gives decreasing $Z$ up to $2/3$, so $Z\le Z(0.54)<0.60$. Thus the right side is at least $-2\log Z>1$, while the left side is
$$
(M+\log2-(\alpha_A-\alpha_B)^2)/2\le(M+\log2)/2<1.
$$
All six tests hold. The completed squares in the upper bound vanish, and a mixed constraint with positive multiplier has $\alpha_i+\gamma=L_i$, hence is tight. This proves attainment throughout the stated range.

At $m=0.5988888,z=0.68792$, one has $a>0.39$, $c<0.017$, $A_0>1.12$ and $B_0<0.84$. These imply $aA_0>(a+c)B_0$, so the negative numerical obstruction uses the first case.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

Run `python -B two_point_bounds.py` in this directory. The [rational check](two_point_bounds.py) bounds the logarithms by the odd-power series for the inverse hyperbolic tangent, with a geometric remainder. The [output](two_point_bounds.txt) gives one example in each range and encloses the numerical obstruction by rational intervals.

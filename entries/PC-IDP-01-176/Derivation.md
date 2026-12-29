# Harmonic covariance in two-color rooted forests

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-176](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-176)

The proposed nonnegative covariance concerns the determinant-weighted rooted model raised by Basdekis.

## Two-color rooted forests on a directed graph

The determinant-weighted question is credited to [James Basdekis](https://doi.org/10.6084/m9.figshare.35281558.v1). The following proof also treats asymmetric weights. For $w_{ij}\ge0$ define $(L_Af)_i=\sum_{j\in A}w_{ij}(f_i-f_j)$ and $K_A(x)=L_A+\operatorname{diag}x_A$. Use $x\ge0$ and $\zeta>0$ as the two root weights. A red set $A$ has probability

$$
\mu(A)=\frac{\det K_A(x)\det K_{V\setminus A}(\zeta)}{\det K_V(x+\zeta)}.
$$

On positive-mass sets let $G_A$ be the inverse red matrix padded by zeros, and set $H=G_Ab$ for a real column $b_i=x_i y_i$. Then $\operatorname{Cov}(H_u,H_s)\ge0$. It is positive exactly if both vertices reach a common vertex with $b_t\ne0$ along positive directed edges, allowing empty paths.

**A convolution with matrix perturbations.**
For an arbitrary real matrix $B$ with principal restriction $B[A]$,

$$
\sum_A\det(K_A(x)+B[A])\det K_{V\setminus A}(\zeta)
             =\det(K_V(x+\zeta)+B).
$$

Expand by rows, using outgoing edge differences, either root row or a row of $B$. Cycles give dependent rows. Every remaining component is directed toward a single nonedge row. Color the component by that root, treating perturbation rows as red. With red coordinates first the blue rows vanish on red columns, giving exactly the product of the two blocks. This proves the identity and normalizes the measure. In particular an induced matrix is invertible exactly if every vertex can reach a positive root within that set.

Write $G=K_V(x+\zeta)^{-1}$. For strictly positive $x$, divide by the unperturbed determinant and compare arbitrary minors of $B$ in the expansions of $\det(I+G_AB)$ and $\det(I+GB)$. This gives $\mathbb E\bigwedge^kG_A=\bigwedge^kG$. For general $x$ it holds for columns supported on positive red roots. Add a small weight at zero roots and pass to the limit. The equation for $G_A b$ bounds its magnitude by $\max_i |y_i|$ by the maximum principle along paths to a positive root. Consequently disappearing masses contribute zero even for products of entries in the indicated columns. Without the column restriction a single vertex with $x=0,\zeta=1$ disproves the assertion. In particular $\mathbb E H=h=Gb$ and for admissible $b,c$ the second minors give

$$
\operatorname{Cov}((G_Ab)_i,(G_Ac)_s)=
 \operatorname{Cov}((G_Ac)_i,(G_Ab)_s).
$$

**Elimination of a red vertex.**
For $u\ne s$ write $J=V\setminus\{u\}$, $a_i=w_{ui}$, $c_i=w_{iu}$ and $\phi=h_u$. Use primes for the smaller model with $x'=x_J+c,\zeta'=\zeta_J$. With $b'=b_J+c\phi$ put $H^*=G'_A b'$ and $\omega=G'_A c$. The maximum principle gives $0\le\omega_i\le1$. The block equations for the full potential and the $u$ column of $G$ give $\mathbb E'H^*=h_J$ and $\mathbb E'\omega_s=G_{su}/G_{uu}$. Write

$$
\begin{aligned}
 d_A&=x_u+\sum_{i\in A}a_i(1-\omega_i),\\
 r_A&=b_u-x_u\phi+\sum_{i\in A}a_i(H_i^*-\phi)\\
    &=\sum_{i\in J}a_i(H_i^*-h_i)+\phi(\zeta_u+\sum_{i\in J\setminus A}a_i).
 \end{aligned}
$$

The last equality uses row $u$ of the full equation. The Schur complement when $u$ is red gives

$$
\mu(A\cup\{u\})=G_{uu}d_A\mu'(A),\quad
 H_u=\phi+r_A/d_A,\quad H_s=H_s^*+\omega_s r_A/d_A .
$$

A singular reduced red block has a vertex unable to reach either a red root or $u$, so it contributes nothing. When $d_A=0$, $x_u=b_u=0$. Increasing $x_u$ by a positive amount while fixing $b$ and passing to zero gives $r_A=0$ by the uniform maximum principle. Define $r_A^2/d_A$ as zero there.

Only red $u$ contributes to $\mathbb E[H_u(H_s-h_s)]$. Substitution and division by $G_{uu}$ give

$$
\mathbb E'[(d_A\phi+r_A)(H_s^*-h_s)]
          +\phi\mathbb E'[\omega_s r_A]+\mathbb E'[\omega_s r_A^2/d_A].
$$

Since $d_A\phi+r_A=b_u+\sum_J a_i(H_i^*-\phi\omega_i)$, the first term contains $-\phi\sum_J a_i\operatorname{Cov}'(\omega_i,H_s^*)$. Indeed $H_s^*-\mathbb E'H_s^*$ is centered so the deterministic term $b_u$ drops out and the remaining cross terms are covariances. The second contains $\phi\sum_Ja_i\operatorname{Cov}'(H_i^*,\omega_s)$. These cancel by the second-minor identity. Thus

$$
\begin{aligned}
 \frac{\operatorname{Cov}(H_u,H_s)}{G_{uu}}
  ={}&\sum_{i\in J}a_i\operatorname{Cov}'(H_i^*,H_s^*)\\
    &+\phi^2\mathbb E'[\omega_s(\zeta_u+\sum_{i\in J\setminus A}a_i)]
       +\mathbb E'[\omega_s r_A^2/d_A].
 \end{aligned}
$$

The smaller problem has the required source form because $b'_i=0$ whenever $x_i+c_i=0$, so define $y'_i=b'_i/(x_i+c_i)$ on positive entries and zero elsewhere. Every term is nonnegative by induction on vertices, using the variance on the diagonal. In the one-vertex base case $H$ takes the values $y$ and zero with probabilities $x/(x+\zeta)$ and $\zeta/(x+\zeta)$ when $x>0$, and is identically zero otherwise.

## Strictness in the directed graph

The inverse entry on an induced red set is positive exactly for directed reachability. Indeed division by the diagonal gives a substochastic transition matrix with eventual absorption, so the convergent series of its powers detects paths. In the diagonal case take as red set a shortest path to any nonzero source. Only the endpoint contributes a nonzero source. Compare with the all-blue event to obtain a positive variance. Without such a path the potential vanishes.

For distinct vertices, first suppose $s$ cannot reach $u$. Then $\omega_s=0$ and $c$ vanishes at every vertex reachable from $s$. The first sum gives exactly the common-source test by induction, taking the first step on a simple path from $u$. If instead $s$ reaches $u$, a common source exists exactly when $u$ reaches a nonzero source. Suppose it does but covariance vanishes. Since $\mathbb E'\omega_s>0$ and $\zeta_u>0$, the second term forces $\phi=0$. The first sum forces $b'=b_J$ to vanish at every vertex jointly reachable within $J$ from $s$ and any $i$ with $a_i>0$.

Let $S$ be a simple path from $s$ to $u$ with $u$ removed. It has positive reduced mass since its last vertex has positive $c$. Every vertex of $S$ is reachable from $s$ within the smaller graph. For $a_i>0$ with $i\in S$, a nonzero source reached from $i$ in $S$ would contradict vanishing of the first sum, so $a_iH_i^*=0$. With $\phi=0$ this gives $r_S=b_u$. A zero denominator is harmless since $d_A=0$ implies $r_A=0$. On $A=S$ one has $\omega_s>0$ and $r_A=b_u$, so the last term forces $b_u=0$. Take a shortest path from $u$ to a nonzero source and omit $u$, obtaining $P$. It misses $S$ or the source would be reachable from $s$ within $J$, contradicting the first sum. On $A=S\cup P$ both paths end at positive roots and $\omega_s>0$. The only nonzero source reachable from any active neighbor inside $A$ is the endpoint of $P$, and it is reached from the first vertex of $P$. Hence $r_A=\sum_i a_iH_i^*\ne0$, a contradiction. This proves strictness. Together with the second-minor identity, it shows that the symmetric source covariance matrix on the allowed columns has rank equal to the number of jointly reachable positive red roots. The result concerns this determinant-weighted law only.

## The symmetric rooted specialization
To test a particular red root $v$ take $y_v=1$ and all other source values zero. Then $H_u=x_v(G_A)_{uv}$ and $H_s=x_v(G_A)_{sv}$. The directed covariance result applied with equal weights in both directions gives the symmetric specialization, with the inverse entries padded by zeros for blue vertices. A general real source vector is handled by the same quadratic form, without inferring signs of its individual mixed entries. The determinant in the sampling law must be retained when averaging over sets.

In particular with $w_{ij}=w_{ji}$ the induced matrix is the ordinary symmetric weighted Laplacian plus the diagonal red activities. The potential on an active red set solves
$$
 x_i(H_i-y_i)+\sum_{j\in A} w_{ij}(H_i-H_j)=0.
$$
Its extension is zero at blue sites. This is exactly the harmonic field under the determinant-weighted two-color law, so the covariance comparison holds for this field without any normalization by the random number of roots. Choosing an arbitrary real $y$ is legitimate because the elimination uses nonnegative multiples of a square and no sign condition on $b$.

[Source notes and prior work](references.md)

# Excluding two-coordinate global minima

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-089](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-089)

## Finite-field measurements and equality

Let $q=p^n$ with $p$ odd. Write $\chi(x)=\exp(2\pi i\operatorname{Tr}(x)/p)$ using the absolute trace. Include the coordinate basis and, for each $a\in\mathbb F_q$, the vectors $q^{-1/2}(\chi(ax^2+bx))_{x\in\mathbb F_q}$ indexed by $b$.

For the prime-power construction see [Wootters and Fields](https://doi.org/10.1016/0003-4916%2889%2990322-9). [Klappenecker and Roetteler, Theorem 2 and the paragraph preceding it](https://arxiv.org/pdf/quant-ph/0309120#page=3) give this convention and distinguish Ivanovic's prime-dimensional antecedent. Their Theorem 1 treats a different construction related to sequences of Alltop. The calculation below uses only the displayed basis formula.

The trace polynomial has degree $p^{n-1}<q$ and leading coefficient one, so the trace is nonzero and hence onto the prime field. For $d\ne0$ translation by an element $u$ with $\chi(du)\ne1$ gives $\sum_x\chi(dx)=0$. This proves orthogonality within a basis. For $a\ne0$,

$$
 \left|\sum_x\chi(ax^2+bx)\right|^2
 =\sum_t\chi(at^2+bt)\sum_y\chi(2aty)=q.
$$

We put $x=y+t$ and used odd characteristic. Dividing by $q^2$ gives squared overlap $1/q$ across quadratic bases. Coordinate overlaps give the same value directly.

Let $\rho$ be positive semidefinite of trace one, $E_{ji}$ the rank-one projectors for basis $j$ and $p_{ji}=\operatorname{tr}(\rho E_{ji})$. In the space of traceless Hermitian matrices the $q+1$ traceless diagonal subspaces are orthogonal by the overlap calculation. Each has dimension $q-1$, so the dimensions add to $q^2-1$. Projecting $\rho-I/q$ onto each gives $\sum_i(p_{ji}-1/q)E_{ji}$. Summing and taking squared norms gives

$$
 \rho=\sum_{j,i}p_{ji}E_{ji}-I,\qquad
 \sum_{j,i}p_{ji}^2=1+\operatorname{tr}(\rho^2)\le2.
$$

The inequality follows from the nonnegative eigenvalues summing to one, with equality exactly at rank one. Put $m=(q+1)/2$. On all positive outcomes apply Jensen to $-\log$ with weights $p_{ji}/(q+1)$. Total Shannon entropy is at least $(q+1)\log m$. Cauchy--Schwarz on these outcomes gives total support at least $(q+1)m$ since their sum is $q+1$. Both equalities require purity and all positive entries identical, thus $1/m$, with exactly $m$ per basis. Conversely these probabilities attain both equalities.

## Minimization within a pair

Assume a state is supported in the span of two vectors in one of the displayed bases. It suffices to use the coordinate pair. Multiplication by an inverse quadratic phase sends the indicated quadratic basis to the Fourier basis and permutes the others. The inverse finite Fourier transform maps the Fourier basis to coordinates. Completing the square in a transform of a nonzero quadratic phase gives a constant of modulus one times a quadratic phase with the new linear parameter varying bijectively, so this operation also preserves the family.

Write the diagonal entries $u,1-u$ and the off-diagonal entry $-r e^{i\theta}/2$. Positivity gives $0\le r\le2\sqrt{u(1-u)}$. For distinct sites $x,y$ the linear trace of $b(x-y)$ takes each value $q/p$ times. The constant offset from a quadratic coefficient only permutes this list. Thus every other basis contributes $\log q$ minus the average of $(1-r\cos\phi)\log(1-r\cos\phi)$ on $\phi=\theta+2\pi j/p$.

Since the average cosine vanishes, add $r\cos\phi$ before averaging. The power series for $(1-v)\log(1-v)+v$ is $\sum_{k\ge2}v^k/[k(k-1)]$, absolutely convergent through both endpoints. Expanding each cosine power into exponentials and averaging leaves only multiples of $p$, with nonnegative coefficients. Their real part is maximal at $\theta=0$. At that angle each averaged power is nonnegative by the same expansion. Therefore the average is at most $r^2D_p$ where $D_p$ is the average at $r=1,\theta=0$. Its quadratic term alone gives $D_p\ge1/4$. At $r>0$ equality in the angular bound requires $\cos(p\theta)=1$ by the term of degree $p$.

For $s=r^2$ the smallest possible binary entropy of $u$ is the binary entropy at $(1+\sqrt{1-s})/2$. Its derivative is $\operatorname{arctanh}(\sqrt{1-s})/(2\sqrt{1-s})$, decreasing in $s$ by the power series. Concavity puts this entropy above the chord $s\log2$. Consequently the total exceeds $\log2+q(\log q-D_p)$ by at least $(q/4-\log2)(1-r^2)$. The coefficient is strictly positive even at $q=3$. Equality forces $r=1$, $u=1/2$, a rank-one block and $\theta$ a multiple of $2\pi/p$. The two equal amplitudes with opposite signs realize it.

## Application to the stated problem

The two-coordinate calculation above fixes the exact value that must be beaten. In the ternary extension with $q\ge9$, $D_3=\log(3/2)$ and the equal-support construction has entropy $(q+1)\log((q+1)/2)$. The difference from the pair value is $\log(4/(q+1))+q\log(4q/(3(q+1)))$. Its derivative in the real variable $q$ is $\log(4q/(3(q+1)))>0$ for $q>3$. At nine positivity is equivalent to $2\cdot6^9>5^{10}$. Thus the entire ternary extension case follows. Other characteristics require the additional competitors in the local manuscript.

[Manuscript](proof.md) / [References](references.md)

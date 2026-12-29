# The equality rays in dimension nine

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-085](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-085)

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

## Necessary equations in characteristic three

Suppose $q=3^n$ and equality holds. Put $\omega=\exp(2\pi i/3)$ and $\pi=1-\omega$. Write a normalized state as $c/\sqrt m$ with $|c_x|=1$ on a support $S$ of size $m$, zero elsewhere, and fix a supported coordinate to have phase one. For distinct $x,y\in S$ the reconstruction formula gives

$$
 q c_x\overline{c_y}=\sum_{(a,b)\text{ supported}}\chi\big(a(x^2-y^2)+b(x-y)\big)\in\mathbb Z[\omega].
$$

The norm of $A+B\omega$ is $A^2-AB+B^2$, congruent to $(A+B)^2$ modulo three. Divisibility of the norm by three implies divisibility of the element by $\pi$, since the quotient by $(\pi)$ is $\mathbb F_3$. Dividing by $\pi$ lowers the norm by a factor three. The sum has norm $3^{2n}$, hence is $\pi^{2n}$ times an element of norm one. Since $\pi^2=-3\omega$ and $(2A-B)^2+3B^2=4$ gives just the six units, $c_x=s_x\omega^{d_x}$ with $s_x\in\{1,-1\}$ and $d_x\in\mathbb F_3$.

For any $a,b$ the unnormalized amplitude

$$
 L(a,b)=\sum_{x\in S}s_x\omega^{d_x-\operatorname{Tr}(ax^2+bx)}
$$

has norm zero or $q$, so $\pi^n$ divides it. For $n\ge2$, reduce modulo $\pi^2$. First $\sum s_x$ is zero modulo three by reducing modulo $\pi$, so it already vanishes modulo $\pi^2$. Use $\omega^j\equiv1-j\pi\bmod\pi^2$ and vary $a,b$ independently. Nondegeneracy of the trace pairing gives

$$
 \sum s_x\equiv0\pmod3,\qquad
 \sum s_xd_x=0,\qquad \sum s_xx=0,\qquad \sum s_xx^2=0.
$$

The last two sums are in the full field. These are necessary conditions. Sufficiency requires the amplitude test or a separate proof.

## The complete classification for $q=9$

There are exactly **486 projective states** attaining both bounds for the specified measurements.

Use $\mathbb F_9=\mathbb F_3[i]$, $i^2=-1$. Five signs summing to a multiple of three consist of four equal signs and one opposite sign. By a global unit set the exceptional coefficient to $-1$. Translate its coordinate to zero. This preserves the measurements since translation of a quadratic changes only the linear and constant terms. The four remaining positions $T$ satisfy $\sum_T x=\sum_T x^2=0$ and $\sum_T d_x=0$.

They form two opposite pairs. Given one pair, the other follows by the zero sum. Without a pair all four lines in $\mathbb F_3^2$ occur once. With independent $u,v$ this gives signed choices of $u,v,u+v,u-v$. The first coordinate forces equal signs on $u,u+v,u-v$ since three signs sum to zero modulo three only when all coincide. The second requires opposite signs on $u+v,u-v$, a contradiction. Write $T=\{\pm r,\pm s\}$. The square sum gives $(s/r)^2=-1$. Thus $T=rC$, where $C=\{\pm1,\pm i\}$ has two cosets in $\mathbb F_9^*$.

On $rC$ the linear traces $\operatorname{Tr}(bx)$ give all functions odd on the pairs, by the trace pairing and independence of $r,ri$. The quadratic traces $\operatorname{Tr}(ax^2)$ give all even functions with opposite values on the pairs, since $\operatorname{Tr}(ar^2)$ takes every value. Their sum has dimension three and is the space of phase labels of sum zero. Multiplication by such a phase permutes the bases and their labels. Dilation reduces sufficiency to the vector with value $-1$ at zero and one on $C$, divided by $\sqrt5$.

Its unnormalized amplitudes have the form $-1+\omega^j u+\omega^{-j}v$ with $u,v\in\{2,-1\}$ from the two opposite pairs. For $j=0$ the values are $3,0,-3$. For $j\ne0$ and $u=v$ the value is $-1-u$. For $u\ne v$ use $1+\omega^j+\omega^{-j}=0$ to get $3\omega^{\pm j}$. Each basis has five probabilities $1/5$ by normalization.

For any translated support the sum is five times the center and recovers that center. The four remaining points determine the coset. The central coefficient fixes the phase uniquely. Hence the count is $9\cdot2\cdot3^3=486$. All these rays attain entropy $10\log5$ and total support $50$.

## Independent finite verification

Run [nine_check.py](nine_check.py) with Python 3.11 or newer, with assertions enabled. The script tries all $\binom95 6^4=163296$ possibilities after fixing the phase of the first supported coordinate. It tests the amplitude norm in each quadratic measurement using integer pairs in $\mathbb Z[\omega]$. Only after a vector passes are the sign split, the two cosets and the exponent constraint tested. It gives 18 translated supports with 27 phases each.

[Manuscript](proof.md) / [References](references.md)

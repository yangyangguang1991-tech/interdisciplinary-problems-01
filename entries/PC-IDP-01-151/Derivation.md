# A sufficient lifting condition for a product of masks

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-151](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-151)

## Projection and the order of a zero

For a finite integer mask $F(\mathbf X)=\sum_u a_u\mathbf X^u$ choose an integral linear form $l$ and specialize $\mathbf X^u\mapsto z^{l(u)}$. This is a ring homomorphism of Laurent rings. If a product of factors divides $F$ and the specializations are nonzero, the order at $\xi\ne0$ is at least the sum of the specialized orders. For a required total order $m$ the exact tests on the projected mask are
$$
 \sum_u a_u l(u)^j \xi^{l(u)}=0,\qquad 0\le j<m.
$$
For $j=0$ set $l(u)^0=1$ also at zero, retaining the factor $\xi^{l(u)}$. Applying $(z\,d/dz)^j$ gives the displayed sums. In ordinary derivatives this operator is triangular with diagonal $\xi^j$ at $\xi$, hence the tests are equivalent to vanishing of all derivatives of orders below $m$. Negative exponents cause no problem at a nonzero root.

## When division implies directness

Let $F$ be a zero-one Laurent mask, and $D_i$ nonempty zero-one masks in the same variables. If $F=H\prod_i D_i$ with $H$ a nonnegative integral Laurent polynomial, every coefficient of $H$ is at most one. Indeed any term of higher weight, multiplied by a fixed monomial from each $D_i$, contributes at least two to one coefficient of $F$. Each coefficient of $F$ now counts representations as one choice from each support. It is zero or one, so the support of $F$ is their direct sum. If $F(\mathbf1)=\prod_iD_i(\mathbf1)$ then $H$ consists of a single monomial, giving only a translation.

Nonnegative division is necessary for this conclusion with the stated factors. For example $1+z^3=(1+z)(1-z+z^2)$ has the required binary zero but the quotient has a negative coefficient. If the full set of factors and their product mass are prescribed, one can test directness by ordinary Laurent multiplication and translation. The translation is forced by subtracting the sums of the componentwise minima of the supports from those of $F$. This test needs the actual factors. The two theorems below show why neither full torsion-root multiplicity data nor a predetermined finite list of moment values suffices in general.

## What projected multiplicities cannot determine

For a finite nonempty integer set $A$ put $P_A(z)=\sum_{a\in A}z^a$. A nontrivial direct sum is a representation $A=B\oplus C$ with unique pairwise sums and $|B|,|C|>1$. We distinguish the orders of vanishing at roots of unity from the actual values of derivatives. For integer $l$ and a root of unity $\xi$ the projected moment of degree $a\ge0$ is
$$
 M_a(A;l,\xi)=\sum_{x\in A}(lx)^a\xi^{lx},
$$
with $0^0=1$. These are the values of iterated logarithmic derivatives $(z\,d/dz)^a$ applied to the polynomial $P_A(z^l)$, without division by its value.

**Theorem 1.** For every composite integer $m$ there are two sets of size $m$ whose masks have the same orders of vanishing at every root of unity after every integral projection. Exactly one admits a nontrivial direct sum. Both sets tile the integers by translates of $m\mathbb Z$.

**Proof.** Start with $I=\{0,\ldots,m-1\}$ and $U_m=P_I$. Choose $j=m-1$ unless $m-1\equiv1\pmod6$, in which case choose $j=m-2$. In the second set $J$ replace $j$ by $m+j$. Each set is a complete system of residues modulo $m$. For a proper factorization $m=bc$ with $b,c>1$, we have
$$
 I=\{0,\ldots,b-1\}\oplus b\{0,\ldots,c-1\}.
$$
On the other hand
$$
 P_J=U_m-z^j+z^{m+j}=U_m\{1+z^j(z-1)\}.
$$
A zero of the last factor on the unit circle would satisfy $|1-z|=1$, forcing $z=\exp(\pm\pi\mathrm i/3)$. At either point $1-z=z^{-1}$, so the equation reduces to $z^{j-1}=1$, excluded by the choice of $j$. Hence this factor contributes no zero at any root of unity, even after substituting $z^l$ for any integer $l$. For $l=0$ both values are $m$.

In a nontrivial direct sum the gap from the largest to the second largest point is the smaller of the corresponding gaps of its summands. The gaps of the summands differ, since equal gaps would give two representations of the same sum. Each is at most the diameter of its summand, so the smaller is strictly less than half the total diameter. The top gap of $J$ is $m+1$ if $j=m-1$, and $m-1$ if $j=m-2$. These are at least half the corresponding diameters $2m-1$ and $2m-2$. This proves indecomposability.

For $m=4$ the masks have supports $\{0,1,2,3\}$ and $\{0,1,2,7\}$. Both are divisible by $(1+z)(1+z^2)$. Thus even simultaneous divisibility at the full product mass does not enforce a nonnegative quotient. The examples embed along one coordinate in any positive dimension. A decomposition of a set on that coordinate line can, by translating the factors in opposite directions, be taken on the line because all differences within each factor belong to the line.

## A finite list of actual moments

**Theorem 2.** Fix a finite list of roots of unity and any finite upper bound on the degrees of moments. There are two finite sets of equal size with the same actual moments at all the listed roots and degrees, for every integer $l$. Exactly one admits a nontrivial direct sum. The size and diameter are allowed to depend on the tests.

**Proof.** Choose an integer $r\ge2$ larger than every tested degree. Let $L\ge1$ be a common multiple of the listed orders. Use steps $w_i=L3^i$ for $0\le i<r$, and let $D=\sum_i w_i$. Split their subset sums into sets $E,O$ according as the number of chosen steps is even or odd. The sums are distinct by base-three expansion. Both sets have size $2^{r-1}$ by toggling the first step. The cancellation is the classical parity construction for equal sums of powers, as in the [account of Prouhet by Allouche and Shallit, Section 5.1](https://cs.uwaterloo.ca/~shallit/Papers/ubiq15.pdf#page=5). Here the odd ratios of the steps will also guarantee coprimality. We have
$$
 P_E-P_O=\prod_i(1-z^{w_i}),\qquad
 P_E+P_O=\prod_i(1+z^{w_i}).
$$
For any integer $T>3D$ take $A=E\cup(T+E)$ and $B=O\cup(T+E)$. Their mask difference is $P_E-P_O$. For $l\ne0$ each factor of the projected difference vanishes at every listed root. The order is at least $r$, so all requested moment values agree. Constant projection also gives equality by the equal sizes.

Clearly $A=E\oplus\{0,T\}$. The polynomials $P_E,P_O$ have no common complex zero. A common zero would give $z^{w_i}=1$ and $z^{w_j}=-1$ for some $i,j$. The larger step is an odd multiple of the smaller, which rules out both orders of the indices.

Suppose $B=U\oplus V$ nontrivially. Translate $B$ to minimum zero and normalize the two factors to minimum zero. Each normalized factor is a subset of the normalized sum since the other contains zero. Write $b=\min O$. The low block is in $[0,D-b]$ and the high block in $[T-b,T+D-b]$. If both factors meet the high block, their largest sum is at least $2(T-b)>T+D-b$. If neither does, it is at most $2(D-b)<T-b$. Exactly one meets it, say $U$. Adding $V$ cannot move any low point of $U$ into the high block, and no high point can move down. Thus the mask of $V$ divides both $z^{-b}P_O$ and $z^{T-b}P_E$. Its constant term is one and it has positive degree, so it has a nonzero complex root. This contradicts coprimality.

**Boundary of the assertions.** No fixed finite collection of these moment tests decides directness on all finite sets. The theorem allows arbitrarily large support. With a known bound $0\le x<N$, the $N$ values at the $N$-th roots of unity for $l=1$ already determine the mask. Multiply the value at each root by its $(-x)$-th power and average. By geometric summation this recovers the coefficient at $x$. After translation to minimum zero every normalized summand is a subset of the recovered support, so testing all pairs of subsets decides directness. Nor do the counterexamples contradict a theorem requiring independent prescribed directions, an analytic origin for the mask, or a nonnegative integral quotient.

**Reproduction.** With Python 3.11 or later and assertions enabled run **python -B moments.py** and compare **moments.txt**. The program tests every composite size through 100 and checks the two possible top gaps and the polynomial identity. For the second theorem it compares the sums of each power in each residue class, which certifies all integral projections for the tested orders. A separate search partitions normalized supports into translates without using the polynomial argument.

[Sources and related work](references.md)

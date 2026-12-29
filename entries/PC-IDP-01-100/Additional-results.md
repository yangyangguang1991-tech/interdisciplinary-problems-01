# An exact fixed-space dimension for a rotation acting on displacement operators

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-100](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-100)

Let $q=729$, $\omega=\exp(2\pi i/3)$ and $K=\mathbb Q(\omega)$. Suppose a unitary $U$ over $K$ satisfies $U^5=cI$. Put $a=c^{146}/\det U$. The determinant equation gives $a^5=c$, and $|a|=1$. Thus $V=U/a$ is unitary and $V^5=I$. Every $K$-represented ray stabilized by $U$ is fixed pointwise by $V$, since its eigenvalue belongs to $K$ and no primitive fifth root belongs to a quadratic number field.

Assume additionally that conjugation by $U$ permutes the displacement operators up to nonzero scalar multiples, with a nonidentity $\mathbb F_q$-linear action $R$ on their two labels. Concretely, for $s,t\in\mathbb F_q$ take
$$
 D_{s,t}e_x=\omega^{\operatorname{Tr}(tx)}e_{x+s},\qquad
 V D_{s,t}V^*=\alpha_{s,t}D_{R(s,t)} .
$$
The $q^2$ operators are an orthogonal basis of the matrix space. Two different shifts give zero diagonal in the adjoint product, and for equal shifts the trace reduces to the sum of a nontrivial character unless the frequencies agree. Thus $R^5=I$ follows from $V^5=I$. The map $R$ has no nonzero fixed label. If one eigenvalue were one, the other would be its determinant, a fifth root in $\mathbb F_q^*$, necessarily one because $5\nmid728$. Separability of $X^5-1$ would force $R=I$.

Conjugation on matrix space therefore has trace one in the displacement basis, since only the identity operator contributes. In the matrix-unit basis that trace is $\sum_{i,j}V_{ii}\overline{V_{jj}}=|\operatorname{tr} V|^2$. In particular $|\operatorname{tr} V|=1$. The four primitive fifth roots have equal multiplicity $b$ in the characteristic polynomial over $K$, because adjoining one to $K$ gives the fifteenth cyclotomic field of degree eight over $\mathbb Q$, hence degree four over $K$. If $m$ is the fixed-space dimension then
$$
 729=m+4b,\qquad \operatorname{tr} V=m-b=729-5b.
$$
The only integer of modulus one congruent to $729$ modulo five is $-1$. Therefore $b=146$ and $m=145$.

This conclusion requires the indicated nontrivial linear action on displacement labels. Under that hypothesis the full search for a stabilized equality state can be restricted to the 145-dimensional image of $(I+V+V^2+V^3+V^4)/5$. Membership in this image alone does not imply the entropy equations.

## Why measurement symmetries act semilinearly

For completeness, suppose a projective unitary or antiunitary on the space of dimension $q=729$ permutes the rays of the full standard measurement system. We derive the needed action directly. The automorphism group of the standard finite-field system is part of the theory of Desarguesian spreads. See K. Abdukhalikov, *Symplectic spreads, planar functions, and mutually unbiased bases*, Journal of Algebraic Combinatorics 41 (2015), 1055-1077, doi 10.1007/s10801-014-0565-y. The following verification uses only the coordinate formulas.

Write $\chi(x)=\exp(2\pi i\operatorname{Tr}(x)/3)$ and $D_{a,b}e_x=\chi(bx)e_{x+a}$. The coordinate basis corresponds to the vertical line of labels $(0,b)$. For any $h$ the basis of vectors $q^{-1/2}(\chi(hx^2+bx))_x$ consists of the common eigenlines for the labels $(a,2ha)$. Substitution gives eigenvalue $\chi(-ha^2-ba)$, and distinct $b$ give different characters of $a$ by nondegeneracy of the trace pairing. Thus the measurement bases correspond to the lines through zero in the label plane.

Complex conjugation sends $(a,b)$ to $(a,-b)$. The diagonal multiplier $\chi(hx^2)$ sends it to $(a,b+2ha)$, and the normalized Fourier transform with entries $q^{-1/2}\chi(xy)$ sends it to $(-b,a)$, always ignoring operator phases. These formulas follow by evaluating on $e_x$. Each transformation preserves the whole measurement system. A symmetry maps bases to bases because orthogonality holds exactly within each basis for distinct rays. After removing conjugation if necessary, compose the symmetry on the left with these shears and the Fourier transform to fix the coordinate and Fourier bases separately as sets. Indeed a finite slope can first be made horizontal, then vertical by Fourier transform. A further shear fixes the vertical line and makes the second slope horizontal.

The resulting unitary maps $e_x$ to $\alpha_x e_{\pi(x)}$ and the Fourier vector of frequency $b$ to $\beta_b$ times that of frequency $\sigma(b)$, with $\pi,\sigma$ permutations. Comparing coordinates gives
$$
 \alpha_x\chi(bx)=\beta_b\chi(\sigma(b)\pi(x)).
$$
Divide by the identity at $b=0$ and then by that at $x=0$. For $L(x)=\pi(x)-\pi(0)$ this gives
$$
 \operatorname{Tr}(bx)=\operatorname{Tr}((\sigma(b)-\sigma(0))L(x)).
$$
Therefore $L$ is additive by nondegeneracy and surjectivity of the frequency difference. The phase $\alpha_x$ from the equation at $b=0$ is a constant times a linear character. Removing this phase and the translation by $\pi(0)$ leaves the permutation $x\mapsto L(x)$.

This permutation carries each quadratic basis $h$ to some quadratic basis $h'$, where $h\mapsto h'$ is bijective. Compare the image of the frequency-zero vector of each basis with its target, then take the second difference at $x,y,0$. Constants and linear terms disappear, yielding
$$
 \operatorname{Tr}(hxy)=\operatorname{Tr}(h'L(x)L(y)).
$$
Applying the same identity to $xy,1$ gives $L(x)L(y)=L(xy)L(1)$ since $h'$ runs over the field. The map $L(x)/L(1)$ is a field automorphism. Thus $L(x)=d\,x^{3^j}$ for a nonzero $d$, and conjugation by this permutation sends the labels to $(d a^{3^j},d^{-1}b^{3^j})$, by invariance of trace. All factors, apart from the optional complex conjugation, have matrix representatives over $\mathbb Q(\exp(2\pi i/3))$, since $\sqrt{729}=27$.

The kernel on labels has no projective element of order five. Such an element would be unitary since its order is odd. Its conjugation multiplies each $D_{a,b}$ by a scalar whose cube is one since $D_{a,b}^3=I$. Its fifth power is also one by projective order. Thus it commutes with every $D_{a,b}$ and is scalar, since the modulations force diagonality and translations force equal diagonal entries. The field-automorphism quotient has order six and the scalar linear group has order 728. Consequently every projective order-five symmetry acts by a nonidentity linear transformation on the label plane and retains order five even after projectivizing that action.

Hence every projective order-five symmetry of the full standard system satisfies the two action and field hypotheses above. An equality ray has a representative over the indicated field, since its projector is the sum of its occupied basis projectors divided by $m_0=(q+1)/2$, minus the identity, by the measurement reconstruction formula in the local manuscript. A nonzero column provides the representative. This establishes the dimension restriction for such a symmetry without assuming that any additional equality ray exists.

[Local manuscript](proof.md)

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

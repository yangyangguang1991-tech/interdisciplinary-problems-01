# Decision tests for families of crossing matchings

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162)

## Rational slopes on reducible geometric components

Consider the exceptional plane curves from the rank-drop test for the two slope parameters $s,t$. Besides the rational-conic case there is an elementary finite reduction for every irreducible rational factor that splits over the algebraic closure. The point of the reduction is to handle all such factors even when their geometric constituents have large degree.

Let $F\in\mathbb Q[s,t]$ be a nonconstant irreducible factor of the square-free rank locus. Assume it is reducible over $\overline{\mathbb Q}$. Normalize its absolutely irreducible factors to have a fixed leading coefficient one in a fixed monomial order. Their coefficients lie in some finite normal extension of the rationals. The Galois group permutes them transitively. Otherwise the product over a proper orbit would, after normalization, be a nonconstant rational proper divisor. There is no repeated factor. Indeed a repeated factor would, by transitivity, cause $F$ to divide each of its derivatives over the rational field, impossible for a nonconstant polynomial in characteristic zero.

A rational point on one factor is fixed by the group and consequently lies on every factor. At least two distinct factors vanish there. By the product rule both first partial derivatives vanish. In particular, for either nonzero first derivative $G$,

$$
 \{(s,t)\in\mathbb Q^2:F(s,t)=0\}\subseteq\{F=G=0\}.
$$

The two polynomials are coprime over the rationals by irreducibility and the degree drop. If $G$ is a nonzero constant the list is empty. Otherwise apply a rational invertible linear change of variables so the leading coefficients in the second variable are nonzero constants. To find such a direction, test rational directions against both highest homogeneous parts. Only finitely many projective directions are forbidden. The resultant in the second variable is now a nonzero polynomial in the first. Clear denominators, list its rational roots by the rational-root test, and at each root list the common rational roots of the two specializations. Their leading coefficients have not vanished. Undo the change of variables and test every listed point against the original equations, the slope restrictions and the fixed-slope matching test. In particular, a point on a cleared denominator is never accepted merely from the resultant. This covers all affine rational points on $F$. If vertical directions are allowed, use the same argument on the reciprocal slope charts and test their zero-coordinate cases before division.

A splitting certificate can itself be sought by enumerating number fields and positive-degree factors over them and checking polynomial multiplication. This search terminates for a factor with the assumed splitting property. Running the genus-zero test in parallel avoids making a splitting assumption on the factors known to admit that reduction.

## An additional finite obstruction

Take the primitive integral homogenization $F^h$ of any remaining component. Fix a prime $p$ and an integer $l\ge1$. Reduce all triples modulo $p^l$ for which at least one coordinate is a unit. It is enough to set that coordinate to one in each of three charts because the equation is homogeneous. If there is no zero, the component has no rational point. Indeed a rational projective solution would have primitive integer coordinates, at least one prime to $p$, and these would reduce to a zero. This costs at most $3p^{2l}$ polynomial evaluations. One may also lift only zeros at the preceding level, since every solution reduces to a solution there.

For example $F=s^4+t^4-3$ is excluded already modulo five. Every fourth power reduces to zero or one and no such sum of two equals three. If the projective last coordinate vanishes, the other two fourth powers would sum to zero and hence both coordinates would vanish. This example illustrates the obstruction only. It is not asserted to occur in the residual arrays.

Thus a fixed list of patterns can also be decided when every exceptional curve is covered by the genus-zero reduction, geometric splitting or an explicit finite obstruction. For the latter it suffices that the obstructing prime and exponent exist, by dovetailing the finite tests. Passing all tested moduli does not imply a rational point. These arguments do not dispose of absolutely irreducible positive-genus components in general or classify every array at arity thirty-six.

[Manuscript](proof.md) / [References](references.md)

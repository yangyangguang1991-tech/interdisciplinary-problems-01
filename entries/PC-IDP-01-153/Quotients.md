# A rank-three exclusion for a deletion with all residue classes present

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-153](README.md) / [Argument](proof.md) / [Sources](references.md)

Suppose $W$ consists of 36 distinct integer valuation vectors and its mask is divisible in the integer Laurent ring by
$$
 \prod_{i=1}^4(1+X^{e_i}+\cdots+X^{(p_i-1)e_i}),
 \qquad (p_1,p_2,p_3,p_4)=(2,2,3,3).
$$
Here all $e_i$ are nonzero nonnegative integer vectors. Suppose every three columns are independent and their joint rank is three. Write $H_i=\sum_{j\ne i}\mathbb Z e_j$.

**Claim.** If $W$ meets $p_i$ distinct cosets of some $H_i$, the coefficient magnitudes contain a full rectangular product with a common list of additional multipliers. Thus the rectangular obstruction rules out approximation in this case. A sufficient condition for the coset hypothesis is $p_i\mid c_i$, where $\sum c_i e_i=0$ is the primitive relation.

**Proof.** Group by cosets of $H_i$. Each piece retains all factors with $j\ne i$, as multiplication by these factors preserves each coset. Consequently its size is divisible by $36/p_i$. By hypothesis there are exactly $p_i$ pieces of size $36/p_i$. To check the sufficient condition, the class of $e_i$ modulo $H_i$ has order $|c_i|$ by primitivity. On any occupied line $x+\mathbb Z e_i$, reducing the univariate factorization modulo $T^{p_i}-1$ shows that the counts in the $p_i$ parameter residues are equal and positive. These residues imply different cosets if $p_i\mid c_i$.

In each piece take coordinates in the three independent columns $e_j$ for $j\ne i$. Each occupied coordinate line has at least $p_j$ points by the same residue argument. Projecting away one coordinate preserves each remaining line bound by lifting any point of the projection. Induction by projection and counting fibers gives the product lower bound in every coordinate slice. In particular every coordinate takes at most $p_j$ values by the total size of the piece. Equality in the total size forces the piece to be a full Cartesian product
$$
 b_t+\sum_{j\ne i} A_{tj} e_j,\qquad
 \min A_{tj}=0,\qquad |A_{tj}|=p_j .
$$

Project along the rational span of $e_i$, using the lattice quotient by its primitive direction. Write $P_t$ for the projected masks with multiplicities. The sum of the $P_t$ has all coefficients divisible by $p_i$ since the deleted factor becomes $p_i$. The projected columns are nonzero and pairwise nonparallel by the independence of every triple.

If $p_i=2$, the two projected masks are equal over $\mathbb F_2$. Their group ring is a Laurent polynomial ring. For a given projected column choose its oriented primitive lattice direction $w$ and positive multiplier $n$ with $\bar e_j=nw$. Over an algebraic closure every nonconstant univariate mask on this axis splits up to a Laurent unit into binomials $X^w-\lambda$ with $\lambda\ne0$, counting multiplicities even in characteristic two. These binomials are irreducible by extending $w$ to a lattice basis. Distinct lines have no associated factors because exponent differences are unchanged up to sign under multiplication by a monomial. Unique factorization recovers each normalized polynomial $\sum_{u\in A_{tj}} T^{nu}$ separately, since its constant and leading coefficients are one. Reduction modulo two preserves all its individual exponents. Thus each $A_{tj}$ is common to both pieces.

If $p_i=3$, consider any real linear functional nonzero on every projected column. Each of the three projected boxes has a unique maximizing choice of endpoints, of multiplicity one. At the largest value over all boxes the sum of the coefficients is positive, at most three and divisible by three. All three boxes therefore have the same maximum. By continuity their convex hulls coincide, since these functionals form a dense set. The width of each generating segment of a projected box is determined by this hull. Indeed a functional vanishing on just its direction exposes a translate of the entire segment, with all other choices fixed at endpoints. The two binary axes each have just two values in $A_{tj}$, one of them zero. Their widths therefore determine both normalized sets, common to all pieces.

In either case there are two common axes. Taking their minimum indices gives actual members of $W$ for all choices of the remaining indices in all pieces. Their magnitudes form the additional list, and variation along the two nonnegative independent integral axes supplies multiplicatively independent integer bases. This proves the claim.

**Two cosets at a ternary deletion.** If there are just two occupied cosets at a ternary deletion, their sizes are 12 and 24. There is a further sufficient test. Let the twelve-point piece be projected as before. Suppose its projection is injective, and that each projected line parallel to either binary axis contains only the two corresponding points of that projected box. Then the original list is again a rectangle.

Indeed the twelve-point piece is a full box by the same size argument. Its projected mask has twelve unit coefficients. At each of these positions the 24-point piece must contribute at least two by divisibility of the sum by three. Its size forces equality everywhere and no additional positions. Fix one binary axis. Through any point of the 24-point piece the line in that axis has at least two points by the retained factor. Their projections are distinct since the axis survives projection, and there are only two possible projected points on that line. Their difference along the axis is therefore forced and equals the original binary step of the twelve-point box multiplied by its fixed axis gap, up to sign. In particular the two lifts above one projected endpoint translate bijectively to the two lifts above its partner. Doing this for both binary axes produces the same rectangular translates above every binary square, because the two translations commute and the four projected points are distinct. The additional multipliers are the magnitudes at the minimum binary corners.

These tests do not address a dependence supported on fewer than four columns, a single coset at every deletion, or the remaining two-coset configurations without the projected line hypothesis.

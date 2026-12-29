# Incidence tests and a complementary pair of directions in the nine-cell array

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](README.md) / [Paper](Incidence.pdf) / [TeX](Incidence.tex) / [Sources](references.md)

## The residual problem

In a $3$ by $3$ array with indices modulo three put four labeled positions $(s,t)$ in each cell $(i,j)$. The integer coordinates reduce to $i,j$ modulo three. A common power of three may first be divided out before applying these tests. The multiset of the four first coordinates depends only on $i$, and that of the four second coordinates only on $j$. Equal values at different labels are allowed. Put $x=s+t$.

The cells with fixed $i+j$ form a group. Partition the positions in each group into equal-$x$ pieces. Each piece is either a pair from one cell or a triple with one point from each of the three cells. In the arithmetic version the $s$ gaps of all pairs have a common binary valuation and the $s$ values in each triple agree modulo the next power of two. Two perfect matchings have displacements equal to odd multiples of respective nonzero integral steps. Here we consider nonparallel steps for which both coordinates and the coordinate sum are nonzero. Write $\lambda=\Delta t/\Delta s$ and $\mu=\Delta t/\Delta s$ in the two matchings, respectively. Thus $\lambda,\mu,-1$ are distinct nonzero rational numbers. A slope in the convention $\Delta s/\Delta x$ is $1/(1+\lambda)$ or $1/(1+\mu)$.

We prove three restrictions. A deletion test on incidence graphs can force a slope ratio into a list of at most 242 integers. A second test bounds the height of rational exceptions to a generic two-color calculation and the degree of the remaining plane curves. Finally an entire family with both directions crossing every cell is impossible. The last assertion involves $2^{18}$ choices of matching bijections. These are deductions under the array hypotheses. No reduction from a general approximation problem to this array is presumed.

## Color equations

Fix the combinatorial data, including all identifications of equal marginal lists. Use twelve slots for $s$, four per row, and twelve for $t$, four per column. Slots with equal numerical values can still be kept separate. Each position is now a prescribed pair of slots. The two matchings will be two colors. For a third color join every pair in each equal-$x$ piece, using all three edges of a triple. Give this color slope $-1$. Every edge of every color has nonzero differences in both coordinates. For the third color this follows from the prescribed pair gap and from the different row residues in each triple.

Orient each edge once. For a color $A$ let $A_s,A_t$ be the two incidence matrices, one row per edge, mapping the slot lists $u,v$ to their oriented endpoint differences. Thus
$$
                    A_t v=\lambda_A A_s u .
$$
An edge with the same slot at both ends in either matrix gives immediate infeasibility. The graph for $A_s$ may have multiple edges. This construction works unchanged for any finite number of slots with nonzero edge differences.

## A deletion test giving integral ratios

Choose an ordered pair $A,B$ of different colors. Start with their entire edge lists. Repeatedly perform the following deletions until both lists stabilize.

**First deletion.** Discard any $A$ edge whose two $t$ slots lie in different components of the graph for the remaining $B_t$ edges.
**Second deletion.** Discard any $B$ edge whose two $s$ slots lie in different components of the graph for the remaining $A_s$ edges.

The outcome contains any pair of sublists that could survive when tested by themselves. Indeed deletion cannot destroy such a pair as long as it is present. Thus the surviving lists are independent of the deletion order.

**Integral ratio test.** If both lists survive nontrivially, $\lambda_A/\lambda_B$ is an integer of absolute value at most 121. More precisely the bound is the product of the largest lengths in two choices of shortest paths specified below.

Use just the surviving rows of the four incidence matrices. For each surviving $A$ edge choose a simple path in the $B_t$ graph connecting its ends, using oriented edges with signs. Likewise for each surviving $B$ edge choose a path in the $A_s$ graph. Summing the differences on these paths gives integer matrices $P,Q$ with
$$
                 A_t=P B_t,\qquad B_s=Q A_s.
$$
Thus $PQ(A_s u)=(\lambda_A/\lambda_B)A_s u$. This is an eigenvector equation because the edge differences are nonzero. The characteristic polynomial is monic integral, so a rational eigenvalue is integral. The largest absolute row sums of $P$ and $Q$ are at most the corresponding largest path lengths, each at most eleven. The eigenvector equation at a coordinate of maximum absolute value gives the claimed bound. One can also test the eigenvectors for zero entries and use the actual characteristic polynomial.

In particular this order cannot survive if $v_3(\lambda_A)<v_3(\lambda_B)$. If both orders survive, the two ratios are reciprocal integers, hence the ratio must be $-1$ by distinctness. For example two directions reducing to the same nonzero finite slope at three cannot survive both orders. If the graph of $A_s$ and the graph of $B_t$ are connected, both lists survive for the indicated order without any deletion. Full connectivity is unnecessary.

The integer list consists of the nonzero integers between $-121$ and $121$. For a pair of matching colors each fixed ratio leaves one rational parameter, and for a pair involving the equal-sum color it fixes one slope. Thus the [one-parameter procedure](proof.md) applies with no exceptional curve of unknown rational solvability in any of these cases.

## A pencil for two colors and a height bound

Take the same two colors with no deletion assumptions and put $\rho=\lambda_A/\lambda_B$. Use $v'=v/\lambda_B$ in this calculation. Translations in the two lists do not affect edge differences, so fix one slot to zero in each. The two-color system has 22 columns and rows from
$$
 A_t v'=\rho A_s u,\qquad B_t v'= B_s u .
$$
Let $r_0$ be its rank over $\mathbb Q(\rho)$. Suppose some required difference vanishes on the entire kernel over that field. For example, the difference may be either coordinate difference of an edge of the unused color. One may also use any difference of two slots from different row or column residues, since their numerical values must be distinct. Then the reduced numerator and denominator of any feasible $\rho$ have absolute values at most $705432$.

Indeed the difference row lies in the row span over $\mathbb Q(\rho)$, so adjoining it leaves all minors of size $r_0+1$ identically zero. Wherever a chosen nonzero $r_0$-minor stays nonzero, that difference still vanishes on the kernel. Thus only rational roots of that minor need consideration. This reasoning also works when the generic kernel after translations is zero.

To bound the coefficients, take any square minor of size $k\le22$ with $j$ first-coordinate columns. Expand in those columns. Each of the $\binom{k}{j}$ terms is a sign, a power of $\rho$, and two determinants of incidence submatrices. Each determinant belongs to $\{0,1,-1\}$. To see this, expand repeatedly on a row with at most one nonzero entry. If all rows have two entries they have zero sum and the determinant vanishes. Therefore the coefficient magnitudes are bounded by $\binom{22}{11}=705432$ and the degree is at most eleven. Remove powers of $\rho$ and apply the rational root theorem. In practice one uses the gcd of the nonzero maximal minors. A root surviving this test still requires the one-parameter analysis of all equations and arithmetic conditions.

## A bound and a test for the remaining curves

Retain all three colors and treat their three slopes as homogeneous coordinates, normalizing the equal-sum slope to $-1$ in the actual array. This is valid for the rank calculation because rescaling the slopes together amounts to rescaling the first-coordinate columns. Do not impose the residue tests on such rescaled variables. They must ultimately be imposed in the original coordinates. In the same determinant expansion every nonzero term has total slope degree $j\le11$, and each coefficient has the same bound $705432$. Thus each irreducible curve in the rank-drop locus, outside the coordinate lines, has projective degree at most eleven. This is a bound on components of the position matrix. It uses no claim that arbitrary extra equations would respect the incidence form.

There is a further test for the degree of the map to a single ratio. For an ordering $A,B,C$ put $z=\lambda_C/\lambda_B$. Over the field $\mathbb Q(\rho)$ take the full two-color kernel $W$ just described. Define maps on $W$ by $P(u,v')=C_t v'$ and $Q(u,v')=C_s u$. Starting with $W_0=W$, replace $W_i$ by
$$
 W_{i+1}=\{w\in W_i: Pw,Qw\in P W_i\cap Q W_i\}.
$$
This stabilizes in finitely many steps at $W_*$ with $P W_*=Q W_*=U$. At every nonzero $z$ all solutions of $Pw=zQw$ lie in $W_*$ by induction on the steps. This argument is valid over every extension of the coefficient field because all subspaces are obtained by linear elimination.

Choose a right inverse $S:U\to W_*$ for $Q$. Write $T=PS$, $D=P(\ker(Q|_{W_*}))$, and set
$$
 U_0=D+TD+T^2D+\cdots .
$$
This sum stops growing in at most $\dim U$ additions. Let $\bar T$ act on $U/U_0$. Then for a nonzero $z$ a drop in rank of $P-zQ$ on $W$ from its generic rank occurs precisely at a root of
$$
                         \det(zI-\bar T)=0. \tag{1}
$$
In fact the image on $W_*$ is $(T-zI)U+D$, which equals $(T-zI)U+U_0$ because $T^j d-z^j d\in(T-zI)U$ for every $d\in D$. Its codimension in $U$ is exactly the nullity of $zI-\bar T$. This gives (1) by equality of the kernels on $W$ and $W_*$. For the full three-color system, fixing the rank of the first two colors leaves exactly this remaining rank calculation.

All these operations use rational functions of $\rho$. In a finite elimination, exclude every pole and every zero of the nonzero pivots used to construct bases, to test rank and to form the quotient. Those finitely many rational ratios are handled separately. For the other ratios the calculation specializes without changing any indicated dimensions. If the characteristic polynomial splits into linear factors over $\mathbb Q(\rho)$, all its exceptional slopes are rational functions of one variable. In particular $\dim(U/U_0)\le1$ suffices, even when the clearing of denominators gives an equation of high total degree in the two slopes. Apply this criterion in each of the three possible projections. Use it on the residual irreducible factors individually if only some split.

Equivalently, a nonvertical exceptional component in the $(\rho,z)$ coordinates has degree in $z$ at most $\dim(U/U_0)$. If a component fails all three degree-one projection tests, every one of these three dimensions is at least two. There is also a direct test on a Laurent factor $F(\rho,z)$. If the integer exponent vectors of its monomials have dot products with some primitive integral vector lying in two consecutive integers, extend that vector to a unimodular basis and change torus coordinates by the corresponding monomials. After removal of a monomial either the equation is univariate or it is linear in one variable. In the latter case solve by division, treating zeros of the leading coefficient separately. The inverse change is by integral monomials, so nonzero rational solutions correspond in both directions. For a noncollinear support there are only finitely many vectors to check, since dot products with two independent differences must lie in $\{-1,0,1\}$. For a collinear support use a primitive perpendicular.

These tests supplement the [fixed-direction, one-parameter and conic arguments](proof.md). The full-rank open charts of the original matrix still use the two local fields and rational approximation as there. For rank drops computed by (1), the original slopes are recovered by normalizing the equal-sum color. Exceptional ratios and all specializations where a denominator vanishes must be tested before any division. We have not proved that every remaining component passes these tests.

## Excluding a family with all edges crossing

Suppose the first matching moves between columns within a row and the second moves between rows within a column, with no edges inside a cell. Orient edges of the first matching toward $j+1$ and edges of the second toward $i+1$. There is a unique such orientation modulo three. Along each three-cell line there are exactly two edges on each cell pair, since each cell has degree four. Thus each cell has two incoming and two outgoing ends in each color.

Write $e=-1$ at a source of the first matching and $e=1$ at its target. Similarly let $f$ denote the sign in the second. Make these additional assumptions.

1. Each cell contains one label of each sign pair $(e,f)$.
2. For each fixed sign pair the first coordinate depends only on the row, and the second only on the column.

The second condition concerns ordered lists after indexing by the signs. It is stronger than equality of the unordered marginal lists. We show that this family is impossible even without the binary restrictions and without using the odd-step multipliers.

By the expansion of a function of two signs, write
$$
 \begin{aligned}
 s&=P_i+e a_i+ f b_i+ef c_i,\\
 t&=Q_j+e A_j+ f B_j+ef C_j .
 \end{aligned}
$$
For example, $a_i$ is the average of $e s$ over the four signs. The means reduce to $P_i\equiv i$, $Q_j\equiv j$ modulo three. The distinct slopes are $\lambda$ for the first and $\mu$ for the second. The first has $v_3(\lambda)<0$ and the second $v_3(\mu)>0$ by the cell displacements. Neither is zero or infinite by hypothesis.

In the first matching the other sign $f$ is either preserved on both edges from $(i,j)$ or reversed on both, since they make a bijection between two-element lists. Likewise for $e$ on the second matching. The mean displacement equations at all $i,j$ are
$$
 Q_{j+1}-Q_j+A_{j+1}+A_j=2\lambda a_i,\qquad
 2 B_j=\mu(P_{i+1}-P_i+b_{i+1}+b_i).
$$
It follows that $a_i=a$ and $B_j=B$ are constant. In contrast, the $A_j$ cannot be constant. Otherwise consecutive differences of the $Q_j$ would be constant, hence zero by cyclic summation, in conflict with the residues. The $b_i$ cannot be constant for the same reason.

Taking contrasts in the other sign gives the following alternatives at every $(i,j)$.
$$
 \begin{array}{c|cc}
 &\text{preserved}&\text{reversed}\\ \hline
 \text{first}& C_j+C_{j+1}=2\lambda c_i&
 C_{j+1}-C_j=2(\lambda b_i-B)\\
 \text{second}& c_i+c_{i+1}=2C_j/\mu&
 c_{i+1}-c_i=2(A_j/\mu-a)
 \end{array} \tag{2}
$$
For instance the first displacement in $s$ equals $2a+2 f c_i$ on preservation and $2a-2 f b_i$ on reversal. The corresponding $t$ contrasts are $C_j+C_{j+1}$ and $-2B-C_{j+1}+C_j$, which give the first row.

We prove that $c_i=C_j=0$ for all $i,j$. Suppose first every row $i$ has some first-color preservation and every column $j$ has some second-color preservation. Select one such instance per row and column. For two matrices $R,S$ with two entries $1/2$ in each row and the remaining entry zero, (2) gives
$$
 \lambda c=R C,\qquad C=\mu S c,\qquad c=(\mu/\lambda)R S c.
$$
All entries of $RS$ are integral at three. A nonzero vector $c$ would have a coordinate of least finite valuation at three, while every coordinate on the right would have strictly greater valuation. Thus both vectors vanish.

It remains to handle an entire row of first-color reversals, or an entire column of second-color reversals. In the former case the differences of the $C_j$ are constant by (2), hence $C_j=C$ is constant. We show that $c_i$ is then also constant. Suppose it is nonconstant. In any second-color column three preservations force equality of the three $c_i$ by the three sum equations, and three reversals force it by the three difference equations. With a single reversal at $i$, the other two sums equal the same $2C/\mu$, so $c_i=c_{i+1}$ and $A_j=\mu a$. With two reversals, at $i+1,i+2$, the three values $c_{i+1},c_{i+2},c_i$ in that order form an arithmetic progression. Its common difference is nonzero by assumption, so all three values are distinct. There cannot then be a column with one reversal. The single preservation must be at the same index in every column since the adjacent sums of three distinct values are distinct. Hence the prescribed difference, and therefore $A_j$, is constant in this case as well. Both alternatives contradict the nonconstant $A_j$. This proves constancy of $c$.

An entire column of second-color reversals gives the same conclusion by exchanging coordinates, interchanging the two colors and using the reciprocal slopes in the new coordinate order. If all edges of the first color reversed the other sign, the constant $C$ would make $b_i$ constant by (2). Thus some first-color preservation occurs. Similarly some second-color preservation occurs because the $A_j$ vary. The two constant contrasts satisfy $C=\lambda c=\mu c$, forcing both to vanish.

Consequently the four sums in cell $(i,j)$ have the form
$$
 x=P_i+Q_j+e H_j+ f K_i,\qquad H_j=a+A_j,\quad K_i=b_i+B .
$$
Both lists of offsets are nonconstant. The parity of the multiplicity of each numerical $x$ is the same in the three cells of a group, since pairs contribute zero modulo two and triples contribute equally. If some $H_j=0$, then all multiplicities are even in that column. It meets every group, so all cells would have that property. This is impossible at the intersection of a row with $K_i\ne0$ and a column with $H_j\ne0$, where the extreme values are unique. The same reasoning excludes $K_i=0$.

In every cell the minimum and maximum are therefore unique. They are the extreme values of the common odd-multiplicity list of the group. Their midpoint is $P_i+Q_j$, which must now be constant in each group. Averaging over the three cells makes this constant $(\sum_i P_i+\sum_j Q_j)/3$ independent of the group. But the individual means in different groups have distinct residues modulo three, a contradiction. This completes the exclusion.

## Reproduction

Run **python -B contrasts.py** with Python 3.11 or later and assertions enabled. Compare with [the transcript](contrasts.txt). The program visits the $2^{18}$ choices in (2). Where the valuation argument applies it tests the selected linear system at every value of $\mu/\lambda$ divisible by three by reduction modulo three. In the constant-contrast branch it checks the implications about the other list using exact ranks. The proof above does not depend on this finite calculation. The unordered-list case, the other index directions, and general exceptional curves are not exhausted by the family.

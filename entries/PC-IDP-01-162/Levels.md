# Equal binary levels force agreement of the two slopes at three

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162)

[Paper](Levels.pdf) / [TeX](Levels.tex) / [Rational test](levels.py) / [Output](levels.txt) / [Lift calculation](lift.py) / [Output](lift.txt)

## Statement

Place four labels with integral coordinates $(s,t)$ in each cell $(i,j)$ of a three by three array, with $s\equiv i$ and $t\equiv j$ modulo three. In each cell the first-coordinate multiset depends only on its row, the second-coordinate multiset only on its column. In each group of constant $i+j$ modulo three the labels split into pairs within single cells and triangles meeting all three cells of the group. Within each piece $s+t$ is constant. Repetitions are allowed.

Suppose two perfect matchings preserve the rows. Their displacements are odd integer multiples of two respective fixed steps with slopes $\lambda,\mu$ in the $(s,t)$ plane. The slopes are distinct, finite, nonzero and different from $-1$. The first coordinates of the steps have the same binary valuation $a$. Write $v_p$ for valuation at $p$ on nonzero rationals.

**Theorem.** Under these hypotheses,
$$
 v_3(\lambda-\mu)>\min\{v_3(\lambda),v_3(\mu)\}.
$$
Equivalently the slopes have the same valuation at three and their quotient reduces to one modulo three. In at least two rows the first-coordinate list in a cell consists of four distinct values. Both matchings use two different absolute first-coordinate gaps in each such row selected by the proof. In those rows the alternating components are three quadrilaterals.

This is a necessary condition. No assumptions on binary congruences inside the equal-sum pieces are used. Interchanging coordinates gives the column version with reciprocal slopes and the second-coordinate step levels.

## Two common lists and the shape of a row

Use $T$ for the multiset of twelve second coordinates in a row and also for its generating Laurent polynomial. It is common to all rows. The generating polynomial $P$ of the twelve sums $s+t$ reduced modulo two is also common, because the pairs cancel and each triangle gives the same exponent to all three rows.

We record why $P$ is nonzero. For each matching the integral row polynomial $\sum X^sY^t$ is divisible by $1+X^uY^v$ for its step $(u,v)$. Each matched pair contributes a monomial times one plus an odd power of the step monomial, with the monomial multiplying both terms. The two binomials are relatively prime in the integer Laurent ring. In a lattice basis whose first vector is the primitive direction of one step, any irreducible factor of the first binomial depends only on the first variable up to units. It cannot divide both unit coefficients of the second binomial in the other variable. Therefore the product divides. Specialization to the diagonal gives two nonconstant binomials of product value four at one. Modulo two this product remains nonzero, and the remaining factor has value three at one. This proves the assertion.

Within a row both matchings pair the children of each residue class modulo $2^a$, the children being the two residues modulo $2^{a+1}$. First-coordinate multiplicities are multiples of three. A parent of size six would have just one first coordinate in each child. The second-coordinate lists in those two children would then be translates by both slopes times the same nonzero difference. Equality of means rules this out. Thus there is a single parent of twelve, with two children of six.

For either slope the change in mean second coordinate between children equals that slope times the change in mean first coordinate. Both changes must vanish. Write $C$ for the shared first-coordinate mean. The children have first-coordinate lists $C\pm u$ and $C\pm v$, with each sign repeated three times. The two positions in a child may coincide. All four values are congruent to the row index at three. Differences inside a child are even, so $C,u,v$ are integers, $3\mid u,v$, and $C$ reduces to the row index. Either choice of signs for $u,v$ is allowed. Each of $u+v,u-v$ has binary valuation $a$. Indeed each joins different children. Hence when $uv\ne0$, the valuations of $u,v$ are different and their minimum is $a$, as seen by adding and subtracting two odd multiples of $2^a$.

## At most one row uses a single gap in either matching

Suppose one matching uses a single absolute first-coordinate gap. Relabel the matchings temporarily so this is the one of slope $\lambda$. This also covers the case of a repeated first coordinate. Choose $u\ne0$ and the sign of $v$ so the matching takes $C\pm u$ to $C\pm v$ in sign order. If $v=0$ the partners themselves give the two parts of the repeated list.

Let $A,B$ encode the second coordinates over $C-u,C+u$, respectively, by powers of $X$. For the second matching the two lists of $t-\mu(s-C)$ agree. Putting $d=\lambda(u-v)+\mu v$ gives
$$
 A(X^{\mu u}-X^d)=B(X^{-d}-X^{-\mu u}).
$$
The first bracket is nonzero by the distinct slopes and $u\ne v$. Clearing denominators of rational exponents and cancelling gives $B=A X^{\lambda(u-v)+\mu(u+v)}$. The entire row polynomial for the second coordinates therefore factors as
$$
 T=A(1+X^{\lambda(u-v)})(1+X^{\mu(u+v)}).
$$
For the sum coordinates the factor $A$ gains the factor $X^{C-u}$ and both slopes increase by one. Reduction modulo two leaves both polynomials nonzero since $A$ has odd mass. In the rational function field in characteristic two, put $D=P/\bar T$, with the bar indicating reduction. Dividing the quotient by the same quotient with inverted variable gives
$$
 D(X)/D(X^{-1})=X^{2C}.
$$
Indeed the net exponent from the two binomial ratios is $(u-v)+(u+v)=2u$. The common polynomials determine $C$, which differs modulo three for different rows. This proves the claim. Call a row mixed if both matchings use both gaps. There are at least two mixed rows. They have $uv\ne0$, four different first coordinates and both gaps in both matchings.

## Alternating cycles in a mixed row

Put $\gamma=\lambda-\mu$, $A=\gamma u$, $B=\gamma v$. Here and below $A,B$ are numbers. Both slopes times $u+v$ and $u-v$ are integers since both gaps occur, so all their products with $u,v$ are integral at three. Use $\alpha,\beta$ for the reductions of $A,B$ in the field of three elements.

Over each first coordinate there is one label in each column. Describe a label over $C+ux$ by its sign $x=\pm1$ and its residue $z=t-\lambda(s-C)$ modulo three. For each $z$ both signs occur exactly once. The same holds over $C+vy$ with sign $y$. The first matching preserves $z$, so it sends $x$ to $y=f(z)x$, with $f$ taking values in $\{1,-1\}$. Similarly the second matching assigns signs using $g(w)$ at residue $w=t-\mu(s-C)$. Both functions are nonconstant. One step along the first matching and back along the second is the permutation
$$
 y=f(z)x,\qquad w=z+\beta y,\qquad
 x'=g(w)y,\qquad z'=w-\alpha x'.                                   \tag{1}
$$

On each cycle of this permutation the sums of the signs $x$ and $y$ separately vanish as integers. Indeed closing the cycle in the second coordinate gives $\gamma\sum(vy-ux)=0$. An odd cycle is impossible because the two widths have different binary valuations. In an even cycle each sign sum is zero or has absolute value two, since each sign occurs only three times on its side of the whole row. The equality of the two weighted sums and $|u|\ne|v|$ force both sums to vanish.

If $\alpha,\beta$ are nonzero, change signs to make them equal. A value $f(z)=1$ forces both $g(z+\alpha)$ and $g(z-\alpha)$ to be negative, since a positive value at either residue produces a fixed point in (1). As both functions are nonconstant their positive sets must be the same singleton. Translate it to zero. Then
$$
 (1,0)\longmapsto(-1,-\alpha)\longmapsto(1,-\alpha)
 \longmapsto(1,0)
$$
contradicts the even cycle condition. If $\alpha=\beta=0$, fixed points force $g=-f$, and (1) gives three two-cycles, hence three alternating quadrilaterals.

In the remaining case interchange children to have $\alpha\ne0,\ \beta=0$. Then $w=z$ and $x'=f(z)g(z)x$. The function $fg$ cannot be constantly positive, which would yield three-cycles. If it is negative at two different residues, (1) has a two-cycle between them, by choosing the starting sign to move from one to the other. Balance of $y$ makes $f$ equal at those residues. Since $g=-f$ there and both functions are nonconstant they must also be opposite at the third residue. Then all pairs would give two-cycles and $f$ would be constant. Thus $fg$ is negative at just one residue. Translate it to zero. The two other values of $f$ must be opposite, since there $f=g$ and at zero $f=-g$. Choose the signs of $u,v$ so $f(0)=f(\alpha)=1$. Indeed reversing $v$ negates both sign functions, and reversing both $u,v$ preserves them while interchanging $\alpha,-\alpha$. Starting at $(1,0)$ now gives a six-cycle, with successive signs
$$
 x=(1,-1,-1,-1,1,1),\qquad y=(1,-1,1,-1,-1,1).
$$
Call this a long row. The original matchings form one alternating cycle of length twelve there.

## The second-coordinate data of a long row

Suppose for contradiction that $v_3(\gamma)=\min(v_3(\lambda),v_3(\mu))$. This is the only alternative by the valuation inequality. Set $l=\lambda/\gamma\bmod3$, which is defined and is common to all rows. In a mixed row with $\alpha=\beta=0$ all first-coordinate gaps times either slope vanish modulo three. Thus both matchings are internal to the cells. Each cell is one alternating quadrilateral, since two distinct slopes cannot pair the same two labels. It is a parallelogram by closure in two independent directions. Its $t$ and $s+t$ lists are symmetric about their respective means and its sum polynomial modulo two is nonzero. Indeed the latter is a monomial times two nonzero binomials in characteristic two. Call such a mixed row internal.

For a long row take the signs of the preceding section indexed from zero and use subscripts modulo six. Let $Z_j$ be the common rational value $t-\lambda(s-C)$ along the first edge of step $j$. The second edge gives
$$
 Z_{j+1}=Z_j+B y_j-A x_{j+1}.
$$
The two second coordinates are $Z_j+\lambda u x_j$ and $Z_j+\lambda v y_j$. Remove the common translation $Z_0$. The resulting list is displayed below in successive pairs. Each vector represents the scalar product with $(\lambda u,\mu u,\lambda v,\mu v)$.
$$
\begin{array}{c|rr}
 j& C+ux_j&C+vy_j\\ \hline
 0&(1,0,0,0)&(0,0,1,0)\\
 1&(0,-1,1,-1)&(1,-1,0,-1)\\
 2&(1,-2,0,0)&(2,-2,1,0)\\
 3&(2,-3,1,-1)&(3,-3,0,-1)\\
 4&(3,-2,0,0)&(2,-2,-1,0)\\
 5&(2,-1,-1,1)&(1,-1,0,1)
\end{array}                                                         \tag{2}
$$
Group the entries by residue $0,\alpha,-\alpha$ after removing $Z_0$. In (2) this amounts to taking the scalar product with $(l,l-1,0,0)$ modulo three and then multiplying by $\alpha$. Restoring the translation, let $m_0,m_1,m_2$ be the means in these three columns in that order. Direct summation gives
$$
\begin{array}{c|rrr}
 &4(m_0-Z_0)&4(m_1-Z_0)&4(m_2-Z_0)\\ \hline
 l=0,1 &6A+2B&4A&8A\\
 l=2   &6A&7A+B&5A+B
\end{array}                                                         \tag{3}
$$
The means are distinct because the actual columns have distinct residues and each has four labels. They are fixed across rows, although their order in (3) could initially depend on the row.

## An internal row cannot coexist with another mixed row

In an internal row write $d_j$ for the column means of $t$ in their original order. In group $r=i+j$ the nonzero sum polynomial modulo two is symmetric about $C+d_j$. This polynomial is common to all cells in that group by cancellation of pairs. Any nonzero finite Laurent polynomial has at most one centre of symmetry, half the sum of its extreme exponents. Two rows with reflected sum lists in all cells would therefore have the same $3C+\sum_j d_j$ by summing the three centres, provided the three group polynomials are nonzero. This contradicts the different residues of $C$.

For $l=0,1$ a long row has symmetric sum lists in all cells. To check this in (2), number its entries from 1 to 12 in row order. For $l=0$, the three groups of positions can be paired as
$$
 (1,7),(2,8)\qquad (3,11),(4,12)\qquad (5,9),(6,10).
$$
For $l=1$ the pairs are
$$
 (2,8),(3,9)\qquad (1,5),(4,12)\qquad (6,10),(7,11).
$$
In each group the two vector sums agree. Adding $s$ to $t$ replaces both slopes by their successors in (2) and adds $C$, because $\gamma$ is unchanged. The same symmetries thus hold for the sum lists. The preceding centre argument applies if there is an internal row.

When $l=2$ the three position lists for $t$ in (2) are
$$
 (2,5,8,11),\quad (4,7,9,12),\quad (1,3,6,10).
$$
They cannot all be symmetric. In each list compare the three possible partitions into two pairs with equal sums. For the second list the conditions, up to nonzero factors, are
$$
 -(\lambda+\mu)u+(\lambda-3\mu)v=0,\quad
 (\lambda+\mu)(u-v)=0,\quad 3u+v=0.
$$
For the third they are
$$
 3u-v=0,\quad (\lambda+\mu)(u+v)=0,\quad
 (\lambda+\mu)u+(\mu-3\lambda)v=0.
$$
The cases $v=\pm3u$ contradict the different binary valuations. If $\lambda+\mu\ne0$ the two remaining linear equations add to $-2(\lambda+\mu)v=0$, impossible. If $\mu=-\lambda$ the first list instead requires $v=0$ or $v=\pm3u$, again impossible. Since an internal row has symmetric second-coordinate lists in every column, this finishes the exclusion.

## Two long rows cannot coexist

The common column means determine which one is $m_0$. In fact (3) gives
$$
\begin{aligned}
 l=0,1:\quad &A=m_2-m_1,\qquad B=2m_0-m_1-m_2,\\
 l=2:\quad &A=2(m_1-m_2),\qquad B=2(m_1+m_2-2m_0).
\end{aligned}
$$
Choosing a different distinguished column would replace $u=A/\gamma$ by a signed half of $u+v$ or $u-v$. This would have binary valuation $a-1$, whereas both widths have valuation at least $a$. Hence $v$ and $|u|$ are fixed. Given the signed widths, the mean of $T$ fixes the translation in (2), and the signs on the twelve entries specify all first coordinates relative to $C$. For equal signed widths two rows would then differ only by a nonzero translation in $s$, contradicting the nonzero common $P$.

The variance of (2) about its mean $(9A+B)/6$ before restoring $Z_0$ is
$$
 \frac{(33\lambda^2-48\lambda\mu+33\mu^2)u^2
 +18(\mu^2-\lambda^2)uv
 +(17\lambda^2-16\lambda\mu+17\mu^2)v^2}{36}.
$$
This follows by summing the squares of the twelve scalar products and subtracting the squared mean. Reversing $u$ changes this variance unless $\mu=-\lambda$. In that exceptional case let $r=v/u$, $L=\lambda$. Then $v_3(r)\ge1$, $v_2(r)\ne0$, $v_3(L)<0$ and $L\ne0,\pm1$. The valuation of $L$ follows from $\alpha\ne0$ and $3\mid u$.

Subtract the common mean of $T$ and divide by $u$ in both rows, using the same signed divisor. Reversing $u$ in the parameters leaves the list of centred second coordinates unchanged and negates the corresponding first-coordinate offsets from the row mean. This is checked in (2) by the permutation of positions
$$
 (9,8,7,6,5,4,3,2,1,12,11,10)
$$
in one-line notation. Thus the two sum lists, apart from translation, are $t_*+s_*$ and $t_*-s_*$, where we may omit the same centring term on both sides. In (2) for a vector $(i,j,k,h)$ one has
$$
 t_*=L((i-j)+(k-h)r),\qquad s_*=(i+j)+(k+h)r.
$$
The offset $s_*$ is one of $1,-1,r,-r$. After cancellation of even multiplicities the two supports would have to be nonempty translates by a nonzero amount since the two row means $C$ are different. The following finite rational test rules this out.

## Rational test for the reflected sums

The calculation uses polynomials of degree at most two and exact rational arithmetic. The file **levels.py** implements the following exhaustive test. It reconstructs (2) from the two sign lists, using $\mu=-\lambda$. No bounds on numerator or denominator sizes are imposed.

If the plus list had no repeated value then both lists would need twelve surviving entries. The sums of their entries are equal since $\sum s_*=0$, so the only translation would be zero. Choose a repeated pair in the plus list. Its equality has the form
$$
 L(a+br)+(c+dr)=0
$$
for integer coefficients obtained by subtracting two entries. If the two offsets are identical, the labels over that first coordinate have different second-coordinate residues, so the pair is impossible. For distinct offsets the only potential roots of $c+dr$ are $0,1,-1$. Thus $a+br$ must be nonzero at an admissible solution. Skip identically zero denominators and expressions forcing $L=\pm1$. Substitute $L=-(c+dr)/(a+br)$ and multiply both lists by $a+br$. Each entry is now a polynomial of degree at most two.

Cancel exact polynomial pairs in each list. If one list is empty it stays empty at every specialization. Otherwise let $p$ be the first remaining polynomial of the plus list. Either its value collides with another on that list, or its value must be matched with some polynomial $q$ in the minus list. In the first case include the rational roots of every such difference with $p$. In the second case translate the minus list by $p-q$ and cancel identical polynomial pairs in the combined list. The program verifies that this combined remainder is never empty as a formal list. At a successful specialization every multiplicity would be even, so its first member must agree in value with another remaining member. Include all rational roots of these differences as well. For a quadratic, rational roots require a nonnegative square integer discriminant. Use the quadratic formula, and solve nonconstant linear equations directly.

There are 34 retained choices of the initial pair and 428 candidate ratios counted once per pair. Applying the valuation and denominator conditions leaves two occurrences of $(r,L)=(3/2,-1/3)$. At each retained candidate recompute the twelve original values on each side, cancel even multiplicities, sort and check the displacement determined by the minima. There is no nonzero translation of nonempty supports. This rules out the reflected case and proves that there is at most one long row.

Under the assumed minimum valuation, the at least two mixed rows would have to be either internal or long. Internal rows cannot coexist with any other mixed row, and two long rows are impossible. This contradiction proves the strict valuation inequality of the theorem. Finally, with the strict inequality in force, integrality at three of the products of both slopes with $u,v$ in any mixed row makes $\alpha=\beta=0$. Its three quadrilaterals follow from (1).

## A further necessary condition modulo nine

Under the hypotheses of the theorem, each residue modulo nine occurs an even number of times among the twelve sums $s+t$ in every row. Equivalently $P$ maps to zero modulo $X^9-1$ over the field of two elements. This claim concerns a quotient only. The Laurent polynomial $P$ itself is nonzero.

Indeed, the two slopes have common negative valuation at three. If their common valuation were nonnegative, every mixed row would consist of three internal parallelograms because all first-coordinate differences in a row are divisible by three. The argument comparing centres of symmetry would rule out two such rows. Thus
$$
 d=1/\lambda\equiv0\pmod3,\qquad r=\mu/\lambda\equiv1\pmod3.
$$
We reduce rational quantities integral at three by inverting denominators prime to three. In any mixed row use $U=\lambda u$ and $V=\lambda v$. In each of its three quadrilaterals $z=t-\lambda(s-C)$ is constant modulo three. Each value of $z$ occurs in exactly one quadrilateral by (1). The rational mean $F_z$ of its four second coordinates reduces to $z$, since its first coordinates average to $C$. Reverse the sign of $v$ if needed so the first matching pairs equal signs in two quadrilaterals and opposite signs in one. Write $\epsilon_z$ for this sign choice, negative only at the exceptional index.

Set $H=(1+r)/2$ and $J=(r-1)/2$. In position order $s-C=dU,-dU,dV,-dV$, the four second coordinates are
$$
 F_z+A_z,\ F_z-A_z,\ F_z+B_z,\ F_z-B_z,\qquad
 A_z=HU+\epsilon_z JV,\quad B_z=HV+\epsilon_z JU.
$$
To verify this formula, start at offset $-dU$. Its first and second matching partners differ from it in second coordinate by $U-\epsilon_zV$ and $r(U+\epsilon_zV)$, respectively. The fourth position adds both differences. Subtract their half sum to centre the four positions. No ordering of $U,V$ is required.

For modulus $m=9$ or $27$ store the sorted multiset of second-coordinate residues and the binary vector of parities of the twelve sums $t+(s-C)$ by residue. If two rows occur, their sorted lists agree, and one parity vector is a cyclic shift of the other by a difference of row centres, necessarily prime to three. A nonzero common parity vector modulo nine cannot become zero modulo 27 because reduction to nine adds the three entries above each residue modulo two.

The program **lift.py** first enumerates every parameter pair $(d,r)$ modulo nine satisfying the two congruences. For each pair it takes every $U,V$ modulo nine, every exceptional index and every triple of centres with $F_z\equiv z\pmod3$. It retains only tuples with a nonzero vector and a partner at the same parameter pair and sorted list under a shift prime to three. Each surviving tuple is lifted by adding $0,9,18$ independently to the five residues $U,V,F_0,F_1,F_2$. The exceptional index stays fixed. Each of the two common parameters has three lifts as well. Repeating the partner test then gives
$$
\begin{array}{c|rr}
 (d,r)\bmod 9 & \text{retained modulo nine} &\text{retained over all lifts}\\ \hline
 (3,4),(3,7)&540\ \text{each}&0\\
 (6,4),(6,7)&756\ \text{each}&0\\
 \text{other five pairs}&0&0
\end{array}
$$
The counts are counts of ordered parameter tuples, including possible duplications of a row. No extra matching or geometric conditions are used in this exclusion. If the common projection modulo nine were nonzero, any two mixed rows would have passed both tests, a contradiction. This proves the necessary condition. For example, $1+X^9$ shows why vanishing in this quotient alone does not contradict nonvanishing of a Laurent polynomial.

## Reproduction and scope

Run **python -B levels.py** and **python -B lift.py** with Python 3.11 or later and assertions enabled. Only standard library modules are required. Compare **levels.txt** and **lift.txt**, respectively. The sign analysis and the comparisons between column means do not use a search. The first calculation treats the rational reflection test. The second enumerates the residues and lifts in the additional condition modulo nine.

For the surrounding weighted-block question see [Jamar Johnson](https://doi.org/10.5281/zenodo.25138893). For the distinct binary levels see Yang-Guang Yang, [the row obstruction](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-162/Rows.md). The present argument works within the stated nine-cell hypotheses. The remaining mixed rows are treated in the [common-axis proof](Common-axis.md). No priority claim is made.

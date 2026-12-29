# Excluding parallel directions in the nine-cell matching problem

Yang-Guang Yang | [ORCID](https://orcid.org/0000-0001-9236-7544)

[Typeset paper](Fibers.pdf) / [Source](Fibers.tex) / [Residue calculation](fibers.py) / [Output](fibers.txt) / [Other directions modulo three](Parallel.md)

## Statement

Place four labeled points with integral coordinates $(s,t)$ in each cell of a three by three array. The coordinates are divisible by $3^\alpha$ for a fixed integer $\alpha\ge0$. After division their residues modulo three give the row and column. The multiset of first coordinates depends only on the row, and the multiset of second coordinates only on the column. A group comprises the three cells with a given sum of indices modulo three. Write $x=s+t$.

Partition each group at constant sums, using two kinds of pieces. A pair in a cell has first-coordinate difference of binary valuation $\beta$ for a fixed integer $\beta\ge0$. A triangle has one label per cell of the group and the three first coordinates are congruent modulo $2^{\beta+1}$. At constant $x$ the same conditions hold for the second coordinates. Repeated coordinates are allowed.

In each of two perfect matchings let every displacement be an odd multiple of a fixed nonzero integral vector. The two vectors are $c_1(U,V)$ and $c_2(U,V)$ for a primitive integral vector, with $v_2(c_1)\ne v_2(c_2)$ and $U+V\ne0$.

**Theorem.** The diagonal residue direction $U\equiv V\ne0\pmod3$ is impossible. Together with the row, column and group exclusions in the companion paper, this excludes every parallel direction under the stated hypotheses. The equal-sum conditions here are stronger than those used in the companion paper.

## Diagonals and three values counted with multiplicity

Assume the diagonal residue direction. Divide both coordinates by $3^\alpha$, which preserves binary valuations. Put
$$
 u=\frac U{U+V},\quad v=1-u,\quad L=v-u,\quad
 w=vs-ut=s-ux,\quad s=w+ux,\quad t=-w+vx .
$$
Here $u,v$ are units at three, both congruent to $-1$ modulo three. For rationals we use $a\equiv b\bmod 2^k$ when $v_2(a-b)\ge k$, taking the valuation of zero to be infinite. We use analogous notation at three.

A diagonal consists of the cells with a given difference of indices. Every matching edge stays in one diagonal and fixes $w$. In any nonempty set closed under both matchings the size is a multiple of four. Indeed in the first coordinate the two difference valuations are fixed levels $a<b$. In each class modulo $2^a$ the two children modulo $2^{a+1}$ are equally numerous, and each is even by the second matching. At size four, one parent has two labels in each child and each of these two pairs differs at level $b$. Thus the only pairwise difference valuations are $a,b$. Every partition of these four labels into two pairs gives the same valuation on both pairs. The same facts hold on the second coordinate and on $x$, with their own shifted levels.

Each diagonal sees each of the three row lists and each of the column lists once. Thus its twelve values of $w$ have common mean $C$, independent of the diagonal. Its list consists of three values each repeated four times, with repetitions among the three allowed, and their sum is $3C$. Each group also has mean $C$ for $w$ and a common mean for $x$. The number of triangles in a group is even. At most one group has four triangles. Otherwise its four common levels give the same cell mean of $x$ in two groups, impossible by reduction modulo three since the denominator four is a unit.

Every diagonal therefore contains a designated pair. On the list of three values of $w$ choose the two values $P,M$ used by such a pair, so $v_2(P-M)=\beta$. Call the remaining value $Z$. These letters may depend on the diagonal.

**Residue lemma.** The multiset of the three residues modulo $2^{\beta+1}$ is independent of the diagonal.

For each class modulo $2^\beta$, name its two children modulo $2^{\beta+1}$ in a fixed order. Count labels in the first child minus labels in the second. In the list of twelve, pairs cancel. Each triangle gives the same contribution in every diagonal because it has one label there, with fixed $x$ and congruent $s$. In the list of three, after division by four, $P,M$ cancel and $Z$ supplies the only signed unit. Thus $Z$ has the same residue in every diagonal. Now $P+M=3C-Z$ is fixed modulo $2^{\beta+1}$ and $M\equiv P+2^\beta$ at that modulus. Hence $P$ is fixed modulo $2^\beta$, proving the lemma.

There are two cases. In the first, the three values have one common parent modulo $2^\beta$, with two in one child and one in the other. In the second, $Z$ lies in a different parent from $P,M$.

## Counting the two residue patterns

In the first case call the single child value the minority value. Each diagonal contains four minority labels. Their number per cell depends only on the group, since each designated pair contributes one and each triangle has a fixed residue. These three counts are even. Indeed subtract a representative of the majority residue from each $w$ and divide by $2^\beta$. In the sum over one group every cell has the same parity, and the three group sums are identical. Thus the three counts have the same parity and sum to four. At least two groups have a pair, so the counts are $0,2,2$. The first group consists entirely of triangles.

In the second case the three residues are distinct. Form the matrix of counts of $Z,P,M$ per cell, with one row per group. The rows are well defined by the same pair and triangle rule. Every row and column sums to four. If this matrix were invertible, the equal group sums would force each of the three column totals of values, summed over diagonals, to be $3C$. This is impossible since the sum of the three differences $P-M$ has valuation $\beta$.

Here is the elementary singular-matrix calculation. With each row written $(a,b,4-a-b)$, take the first two rows $(a,b)$ and $(c,d)$ in the first two columns. The third starts with $(4-a-c,4-b-d)$. Keep nonnegative entries with row sum four and require
$$
 (a-c)(3b-4)=(b-d)(3a-4).
$$
Running $a,c$ from zero to four and $b,d$ from zero to $4-a,4-c$ respectively gives, up to row and column permutations,
$$
 \begin{pmatrix}4&0&0\\0&2&2\\0&2&2\end{pmatrix}
 \quad\hbox{or}\quad
 \begin{pmatrix}0&2&2\\2&1&1\\2&1&1\end{pmatrix}.                \tag{1}
$$
In either case the column unlike the two equal columns has total of its three values equal to $3C$. This column must be $Z$. Indeed for $P$ the difference $3P-3C=(P-Z)+(P-M)$ has the same valuation below $\beta$ in all three diagonals by the residue lemma. Three such differences cannot sum to zero. The argument for $M$ is identical. In particular $\sum Z=3C$.

## Coordinates for the two off-diagonal cells

Reindex so the distinguished group in the counts above consists of cells $(i,i)$, reversing the column indices and shifting them. Row $i$ has first-coordinate residue $i$, and column $i$ has second-coordinate residue $r-i$ for one fixed $r$. All index arithmetic is modulo three. The diagonal containing $(i,i)$ now consists of $(i,i),(j,k),(k,j)$, where $j=i+1,k=i-1$. Call it diagonal $i$. The latter two positions describe the other two groups.

First suppose the distinguished group has four triangles and the $w$ values in its cells are all in the majority residue of the first case or all equal to $Z_i$ in the first matrix of (1). Let $X_l$, $0\le l<4$, be its common $x$ list, indexed by the triangles. Write $A_i(l)$ for the $w$ value on triangle $l$ in $(i,i)$, and $B_i$ for its average over $l$. Then $\sum B_i=3C$ and $B_i$ have three distinct residues modulo three. The first and second lists in row and column $i$ are
$$
 A_i(l)+uX_l,\qquad -A_i(l)+vX_l.                              \tag{2}
$$
Consequently the difference of the two off-diagonal cell means of $w$ on diagonal $i$ equals $L(B_j-B_k)$. In the first matrix of (1) the two means are equal, forcing $L=0$.

## The common parent with unequal coefficients

Take the first residue case and $L\ne0$. Name the majority values on diagonal $i$ by $b_i,b_i+H_i$ and the minority by $m_i$. Count occurrences of the second majority value in $(i,i),(j,k),(k,j)$ by $n_i,l_i,l'_i$. If $H_i=0$ the off-diagonal means agree, which is impossible. Thus the three values are distinct. Interchange the majority names to make $n_i\le2$. The off-diagonal cells each have only two majority positions, and they must have unequal counts. Since $n_i+l_i+l'_i=4$ we get $n_i=1$ or $2$, and $d_i=l_i-l'_i=\pm n_i$. Therefore
$$
 H_i=\frac{4L(B_j-B_k)}{d_i},\qquad
 b_i=B_i-\frac{n_iH_i}{4},\qquad m_i=3C-2b_i-H_i,
$$
$$
 m_i-b_i=B_j+B_k-2B_i+\frac{3n_i-4}{d_i}L(B_j-B_k).             \tag{3}
$$
The fraction in the last term is an odd integer. If $v_2(L)>0$, divide the last equation by the least binary power occurring in the differences of the $B$ values. The parities of the three right sides are those of the three scaled differences $B_j-B_k$. Exactly two are odd. If $v_2(L)<0$, divide additionally by $L$ and obtain the same contradiction. All three left sides have the same valuation $\beta$. Hence $v_2(L)=0$. From $2u=1-L$ and $2v=1+L$, $u,v$ are integral at two and one is even. Exchange coordinates if necessary, and use the corresponding indexing, to take $e=v_2(u)>0$.

By (2) the marginal lists modulo $2^{\beta+1}$ are identical from row to row and from column to column. The existence of designated pairs in both projections forces differences of $X$ at levels $a=\beta-e$ and $\beta$. The two matching levels on $t$ cannot have the larger above $\beta$. Otherwise every residue of the list of four second coordinates modulo $2^{\beta+1}$ occurs evenly, since three copies occur in each diagonal and the higher matching preserves residues. But the two different valuations already require at least three residues. With both matching levels at most $\beta$, the two balances pass to the list of four by dividing counts by three. The four-label argument now shows that these levels are exactly $a,\beta$. Index the $X_l$ in two pairs at level $\beta$, in positions $0,1$ and $2,3$. Cross differences have level $a$.

A label in cell $(j,k)$ takes first position $l$ from row $j$ and second position $r$ from column $k$. Its value of $w$ is
$$
 vA_j(l)+uA_k(r)+uv(X_l-X_r).                                 \tag{4}
$$
It is in the minority exactly when $l,r$ are in different pairs of positions. Each off-diagonal cell has two minority labels. A permutation $r\mapsto l$ must therefore switch one position in each pair. On the entire diagonal, each fixed $w$ occurs four times and sees each second-coordinate residue exactly once by the two balances. Thus in the two off-diagonal cells at a fixed $r$, one label is minority and the other has the majority value complementary to $A_i(r)$. Also one of the two pairs of second positions must have equal $x$, since the cell has a designated pair.

## A finite residue calculation

Translate and scale the $B_i$ by taking $B_0=0,B_1=1$ and $B_2\equiv2\pmod3$. More precisely subtract the original $B_0$ from all $w$ values and divide by the original $B_1-B_0$. Divide all $x$ differences by the same unit at three. Write $Y_l=uv(X_l-X_0)$ in this normalization. Work modulo nine. Each of $L,Y_1,Y_2,Y_3$ is zero modulo three, with three lifts. So is $B_2-2$. For each diagonal choose the $n_i$ positions for $b_i+H_i$ and the sign of $d_i$. At $n_i=2$ keep only choices omitting position zero by the symmetry of names. This gives $2(4+3)=14$ choices.

For each tuple compute (3). In each off-diagonal cell try the sixteen permutations switching one position in each pair. Test (4), the majority counts and the complementary assignments at each second position. Finally, with $l$ the image of $r$, test equality on at least one pair of second positions of the quantities
$$
 uY_l+vY_r+uv(A_j(l)-A_k(r)).
$$
These are the $x$ values multiplied by $uv$ up to a common shift, by (2). The transposed cell uses the exchanged indices. All tests compare necessary residues, allowing distinct rational values to have equal residues. The classification as minority or majority uses the position pairs, never an inference from a nonzero residue difference.

The program **fibers.py** uses integer arithmetic. Of $14^3\cdot3^5=666792$ tuples, 24 survive before the equal-sum test and none survive that test. Run **python -B fibers.py** with Python 3.11 or later. The result excludes $L\ne0$ in the first residue case.

## Equal coefficients with a common parent

Now $u=v=1/2$. First consider the common parent. All $w$ in the array are congruent modulo $2^\beta$, so $s-t=2w$ is constant modulo $2^{\beta+1}$. In (2) the $A_i(l)$ in the distinguished group agree modulo $2^{\beta+1}$. Hence any permutation in an off-diagonal cell must match positions having congruent $X_l/2$ at that modulus. Both coordinate lists have the same matching levels, say $a<b$.

If $b\le\beta$, the balances on second coordinates pass to the four positions, which consequently have four different residues. The existence of a pair forces $b=\beta$. All permutations must be the identity. The two transposed cells then have the same $w$ at each position, namely the average of the two corresponding $A$ values. This puts two second coordinates of the same residue in the four-label minority set, impossible.

If $b>\beta$, the second-coordinate list has even multiplicities modulo $2^{\beta+1}$ by the higher matching. A designated pair therefore forces two classes of size two differing at level $\beta$. The lower matching must have $a=\beta$, since otherwise it either has no such partners or both matchings preserve a class of size six on a diagonal. Call the two classes of positions the two signs. Permutations preserve signs. Every four-label value of $w$ has two labels of each sign, and within each sign their first coordinates differ at level $b$.

On diagonal $i$ with distinct majority values, equality of off-diagonal means gives $l_i=l'_i$, hence the counts in the distinguished cell are even. Therefore $A_i$ is constant on each sign, or each sign uses both majority values. If the majority values coincide only the first alternative is needed. Call an index of the second kind mixed.

For one sign on this diagonal, the two transposed cells have equal sums of $w$ on that sign. Indeed permutations preserve the sign, so the $X$ terms cancel in each sum in (4). If $i$ is mixed, their combined four values are two minority values and one of each majority value. Equality of the two sums requires that one cell have both minority values and the other both majority values. The minority value is the midpoint of the majority values. It is therefore $C$, as is $B_i$. Since the $B_i$ have distinct residues at three there is at most one mixed index.

At a mixed index the other two indices have $A$ constant on each sign. In either sign let $\delta$ be the absolute difference of the two $X_l/2$ there. By (4), the absolute gap of the two $w$ values in a transposed cell is zero for the identity assignment and $\delta$ for the interchange. Thus the majority gap is $\delta$, and the minority pair in the other cell has first-coordinate gap $\delta$, of valuation $b$. In the mixed row the two first coordinates of this sign differ by zero or $2\delta$, while in the other two rows the gap is $\delta$. The six first coordinates of this sign cannot be balanced at level $b$. The other two rows balance individually and the mixed row contributes two in one child. This contradiction excludes mixed indices.

Now every $A_i$ is constant on each sign. Fix a sign. After removing the two equal values in the distinguished cell, the two transposed cells together contain two minority values and two equal remaining majority values of that sign. This also holds if the majority values coincide, since then eight labels are at that value and four of them have the given sign. Equal sums force one of each in either cell. Their gap has valuation $\beta$, but by (4) it is zero or the gap of the two $X_l/2$ of that sign, of valuation greater than $\beta$. This finishes the common parent case.

## A separate parent with four distinguished triangles

For the first matrix of (1) we have already shown $u=v=1/2$. Here all $A_i(l)=Z_i$. Write $Y_l=X_l/2$. These four numbers are distinct since a single $Z_i$ carries four labels with two matching levels. On diagonal $i$, the two off-diagonal cells each take the two values $P_i,M_i$ twice. Their difference has absolute value $D_i$ of valuation $\beta$. By (4) the permutation in either cell must take the four $Y$ values to one another by displacements $\pm D_i$, because the two possible $w$ values are equidistant from the mean $(Z_j+Z_k)/2$.

Such a permutation is unique. The graph on the four distinct real numbers joining points at distance $D_i$ is a union of paths. An endpoint must be exchanged with its unique neighbor, and the argument repeats. Thus for either fixed value of $w$ the same two first positions occur in both transposed cells. Comparing corresponding first coordinates gives the nonzero difference $Z_j-Z_k$ of valuation greater than $\beta$. The matching levels on first coordinates include $\beta$, by (2) and the permutation just obtained. Hence all three differences $Z_j-Z_k$ would have to be at the same higher level. Three nonzero differences summing to zero cannot have a common binary valuation.

## Two distinguished triangles in each of two groups

It remains to exclude the second matrix of (1). Write $Z_i=C+z_i$, so $\sum_i z_i=0$ and the $z_i$ are distinct because of their residues at three. All their differences have valuation greater than $\beta$. The values $P_i,M_i$ have mean $C-z_i/2$ and absolute gap $D_i$ of valuation $\beta$. Each off-diagonal group has two triangles at $Z$, common across diagonals by the residue lemma. At least one of these groups has exactly two triangles, since only one group can have four. Choose the cyclic orientation of indices so this group consists of $(j,k)$ with $j=i+1,k=i-1$. Denote the two $x$ levels in its $Z$ positions by $X_{1g}$ and the two in the transposed group by $X_{2g}$, where $g=0,1$.

On each diagonal the four labels at $Z_i$ form a closed set. In particular all four levels are distinct. The two pairs of levels, one in each off-diagonal group, have the same first-coordinate difference valuation, say $a_0$, one of the two matching levels. Across the three cells of the first group the six $Z$ labels are balanced at $a_0$. The twelve labels there have the same first-coordinate list as a diagonal and are also balanced at $a_0$. Thus the remaining six labels are balanced there. They are three designated pairs at level $\beta$. If $a_0\ne\beta$, two balances would force divisibility by four, impossible. Apply the same argument to second coordinates. We obtain
$$
 v_2(u)=v_2(v),\qquad
 v_2(u(X_{r0}-X_{r1}))=v_2(v(X_{r0}-X_{r1}))=\beta
 \quad(r=1,2).
$$
The other matching level, denoted by $b$, is therefore the same for both coordinates. It may be below $\beta$.

Write $a_i,b_i$ for the means of the lists in row and column $i$, and $\bar a,\bar b$ for their averages. The matrix of cell means of $w$ is symmetric, since the two transposed cells in each diagonal have the same counts. Hence $v a_i+u b_i$ is constant. The distinguished cell has mean $C-z_i/2$, giving
$$
 a_i-\bar a=-z_i/(4v),\qquad b_i-\bar b=z_i/(4u).                \tag{5}
$$

## Coincidences between projected positions

In row $i$ two pairs of first coordinates must occur, and in column $i$ two pairs of second coordinates must occur. We call their four listed entries in either projection the prescribed list. They come from two different cells, so coincident values need not supply separate copies. Explicitly the lists are
$$
\begin{aligned}
 & Z_{i-1}+uX_{1g},\quad Z_{i+1}+uX_{2g},\\
 &-Z_{i+1}+vX_{1g},\quad -Z_{i-1}+vX_{2g},\qquad g=0,1 .
\end{aligned}                                                  \tag{6}
$$
If $b<\beta$, the two groups occupy different classes modulo $2^\beta$ by the four-label structure at $Z_i$. Thus no coincidences occur. If $b>\beta$, each group has one position of each of two signs modulo $2^{\beta+1}$ on first coordinates. Index by these signs. Second coordinates induce the same correspondence of positions, since the two scalar factors have equal valuation.

With $d_i=Z_{i-1}-Z_{i+1}$ a coincidence can occur only when
$$
 d_i=u(X_{2g}-X_{1g})\quad\hbox{or}\quad
 d_i=v(X_{2g}-X_{1g})                                         \tag{7}
$$
in the respective projection. Each right side has valuation $b$. At most two of the three $d_i$ have that valuation, as their sum is zero. Thus at least one index in each projection has the entire prescribed list. Its mean, computed from (6), has deviation $-z_i/2$ or $z_i/2$ from the average of the prescribed means.

We claim $u=v$. Otherwise (5) implies at most one index in each projection can have the entire prescribed list, by subtracting at two such indices. Hence $b>\beta$ and two indices have coincidences in both projections. If the two eligible $d_i$ are distinct, each of the two sets of right sides in (7) must equal that same two-element set. Multiplication by $u/v$ permutes this set of nonzero rationals, forcing $u/v=\pm1$. The negative sign is impossible since $u+v=1$.

If the two eligible differences are equal, say to $d$, then the third is $-2d$. The corresponding third $z_i$ is zero, by $\sum z_i=0$ and equality of the two cyclic differences. Exactly one sign gives the coincidences for first coordinates and the other for second coordinates, since $u\ne v$ and both are required. The actual list in each affected row is obtained by replacing one copy of the repeated position in (6). The same holds in each affected column. By (5) and agreement at the third index, the replacement changes the first-coordinate sum by $Lz_i/v$ and the second-coordinate sum by $Lz_i/u$.

In the first off-diagonal group, after removing its two $Z$ positions, the remaining two first coordinates thus have signed gap $u(X_{20}-X_{21})\pm Lz_j/v$, with a fixed choice of sign at all rows because the same position is replaced. The second-coordinate gaps are $v(X_{20}-X_{21})\pm Lz_k/u$, also with a fixed choice. The gaps agree in absolute value in each cell by the designated pair. Summing squares over the three cells gives
$$
 (u^2-v^2)\left(3(X_{20}-X_{21})^2+
 \frac{L^2}{u^2v^2}\sum_i z_i^2\right)=0.
$$
This is impossible for $u\ne v$ and completes the claim.

## Recovering the full lists at equal coefficients

Now $u=v=1/2$. Put $Y_{rg}=X_{rg}/2$, and write $D=|Y_{20}-Y_{21}|$. In each projection at least one prescribed list is exact. By (5) all list sums therefore agree with their prescribed sums. A single coincidence cannot change the list, since three specified values and the sum determine the fourth. A double coincidence in (7) requires
$$
 d_i=Y_{20}-Y_{10}=Y_{21}-Y_{11}.
$$
The same indices are exceptional in both projections. If there is only one such index, each cell $(j,k)$ in the first off-diagonal group has an exact list on at least one side. Removing its two $Z$ positions leaves a pair of gap $D$, so $D_i=D$ on every diagonal. The other side is then also determined by its sum and absolute gap, proving exactness everywhere.

If there are two exceptional indices, let $i$ be the remaining one. Again $D_l=D$ for $l\ne i$. In cell $(i,i)$ both lists are exact. After subtracting $Z_{i-1}+Z_{i+1}$ from the first list it is identical to the second by (6). The assignment in this cell gives a permutation of this multiset with displacements $\pm D_i$, since $2w$ takes the two values $Z_{i-1}+Z_{i+1}\pm D_i$.

For clarity, a permutation of a multiset with displacements $\pm h$, $h>0$, supplies a partition into pairs at distance $h$. On each path of distinct values the directed counts across every cut between successive vertices must agree in both directions. Pair copies according to these counts. Moreover the number of departures to the left at each vertex is determined by the multiplicities, successively from the left endpoint.

The common multiset in cell $(i,i)$ consists of two translates of a pair of gap $D$ by the double coincidence. A pair partition of four positions on a line into two pairs at a common nonzero distance has only two possibilities for that distance, the original gap or the distance between the centers. This follows by listing the three pairings, since the crossed outer gaps have unequal magnitudes unless the centers coincide or the original gap is zero. The centers here differ by a sum or difference of $d_i$ and $Y_{20}-Y_{10}$, both of valuation greater than $\beta$. Thus the center distance cannot be $D_i$ of valuation $\beta$. We obtain $D_i=D$ and all lists are exact.

## Final contradiction

By exactness, $D_i=D$ on every diagonal. For every $i$ the shifted first list in $(i,i)$ equals the second, with a permutation using displacements $\pm D$. One of the two prescribed pairs already has gap $D$. If the other has a different gap, a partition into two pairs of gap $D$ must join points across these prescribed pairs. The two endpoints of the first pair must then move in opposite directions. The new gap is $3D$ and the two original centers must coincide. This cannot occur for all $i$, since equality of the centers would fix $Z_{i-1}-Z_{i+1}$ independently of $i$. Hence both prescribed gaps are $D$.

For the larger of $P_i,M_i$, the first coordinates in cell $(i,i)$ are the upper endpoints of the two prescribed pairs, with multiplicity. Indeed the assignment to lower values has the uniquely determined departure counts just proved, and exchanging each prescribed pair realizes them. In cell $(j,k)$ the designated pair also contributes its upper first coordinate to this larger value. Comparing the two upper coordinates coming from the second group in (6) gives a difference of absolute value $|Z_j-Z_k|$. They are labels at the same $w$ in diagonal $i$. This difference has valuation greater than $\beta$, so it must have the other matching level $b$ on all three diagonals. The three differences cannot have a common valuation. This completes the proof of the theorem.

## Sources and scope

The arithmetic model and the earlier exclusions are given in Yang-Guang Yang, [PC-IDP-01-162](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162) and [Parallel matchings in a nine-cell array](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-162/Parallel.md). For the motivating weighted-block problem see [Jamar Johnson](https://doi.org/10.5281/zenodo.25138893). The proof assumes both congruence conditions on equal-sum pieces. It does not decide the case of two freely varying nonparallel directions.

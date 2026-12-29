# Crossing bounds in the nine-cell array

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · Interdisciplinary Problems, Volume I · PC-IDP-01-162

## Setting and conclusion

Use nine cells $(i,j)$ indexed by $\mathbb F_3^2$, each with four points with real coordinates $s,t$. Write $x=s+t$. The $s$ multiset is fixed on each row, and the $t$ multiset is fixed on each column. A group consists of the three cells with fixed $i+j$. Assume that the four $x$ entries of each cell in a group are assembled from a fixed multiset of levels present in each cell (the polygon entries) and pairs of equal entries within individual cells. The number of polygon entries per cell is even. Assume that the three groups have the same overall mean of $x$ and that cells in different groups have different $x$ means. In the arithmetic application the second condition follows from distinct residues at three after division by the common scale, since averaging four labels preserves the residue. In particular, at most one group can have constant cell means.

There are two perfect matchings in distinct real directions, each with nonzero $x$ projection. For each color the edges joining different cells run on parallel lines with its prescribed direction on the index plane. Count such edges separately by color. Suppose each color has at least one such edge. A direction on the index plane is either group preserving, transverse to the groups with both indices changing, or parallel to an axis. These directions describe indices. The real slope $\lambda=\Delta s/\Delta x$ is a different datum.

At least six crossing edges are required in each of these two cases.

1. One index direction preserves the groups and the other is axial. The real slope of the preserving color is neither zero nor one. The other real direction may have a vanishing coordinate.
2. Both index directions are transverse to the groups, at least one is axial, and neither real slope is zero or one. Here we exclude the possibility that both colors use exactly the same single line for their crossings.

The later sections remove the coincident-line restriction and treat a real coordinate direction under the arithmetic hypotheses. None of these bounds classifies the whole array.

## Local computation

Suppose the total is at most five. The degree of each color at a cell, counting crossing ends, is even since the remaining endpoints are internally paired. Every active line of a color therefore costs at least two edges. Each color uses exactly one active line.

A cell with no crossing ends is called intact. Its two matchings form an alternating parallelogram, since no edge can have both directions and the two opposite displacement vectors in each direction must cancel. The $s,t,x$ lists are centrally symmetric. The $x$ list has a unique minimum and maximum because both step projections are nonzero. Thus the group has four polygon entries or two distinct polygon entries $A,B$. In the latter case the list in any cell of that group is $A,B,C,C$. Set $M=(A+B)/2$ and $d=|A-B|/2>0$. In an intact cell $C=M$, and the absolute $x$ steps are both $d$.

Suppose a cell of this latter type has a full internal matching of real slope $\lambda\notin\{0,1\}$ and a centrally symmetric $s$ list. The matching must pair the two $C$ entries with $A$ and $B$. Let $K_t$ denote the sum of the four cubes of the centered $t$ entries. Then

$$
K_t=\frac38(1-\lambda)^2(A-B)^2(A+B-2C).
$$

Indeed put $u=A-C$, $v=B-C$. If $C=M$ the two matched gaps in $t$ have equal absolute value. Two pairs of this form are centrally symmetric around the average of their midpoints. Otherwise $|u|\ne|v|$, so the two matched gaps in $s$ have unequal absolute value. Reflection of its list must reverse the two pairs individually. A reflection exchanging elements of different pairs would make the two gaps equal in magnitude. Thus the two $s$ midpoints coincide. The two centered $t$ midpoints are now $(A-B)/4$ and its negative, and the half-gaps are $(1-\lambda)u/2$ and $(1-\lambda)v/2$ up to sign. Expand the two sums of cubes around these midpoints to obtain the formula. For a symmetric $t$ list exchange $s,t$ and replace $\lambda$ by $1-\lambda$.

A group with four polygon entries and an intact cell has a symmetric $x$ list in every cell. Under the same full internal matching and symmetric $s$ hypothesis this forces a symmetric $t$ list. If the two matched $x$ gaps have equal magnitude then so do the $t$ gaps. Otherwise the two $x$ midpoints coincide, as do the two $s$ midpoints, so the $t$ midpoints coincide as well.

Consequently, if a cell has both marginals symmetric and a full internal matching with both coordinate projections nonzero, its $x$ mean is the same as in the intact cell of its group. For two groups with two polygons each, the formula also compares exceptional cells in a shared column. If both have the same $d$, a symmetric $s$ list and a full internal matching of the same color, their common $K_t$ forces equal displacements $C-M$. Each displacement contributes $(C-M)/2$ to that cell's mean relative to $M$.

## Recovering gap magnitudes

Write $\lambda,\eta$ for the two real slopes. In an intact cell of a two-polygon group, the centered $s$ entries are all four sign combinations $(\pm\lambda d\pm\eta d)/2$. Their sum of squares is $(\lambda^2+\eta^2)d^2$, so sharing a row determines the same $d$. Sharing a column gives the same conclusion with $\lambda,\eta$ replaced by $1-\lambda,1-\eta$.

We also need a comparison across a rectangle of four intact cells. Suppose one diagonal belongs to two different two-polygon groups and the other diagonal to a third group, possibly with four polygon entries. When both real slopes have both projections nonzero, the two gaps $d$ of the first diagonal are equal. In fact, for a parallelogram with absolute $x$ steps $u,v$, the two absolute step sizes of its $s$ list are recoverable as an unordered pair. The full range and the gap between the middle two sorted values are their sum and the absolute value of their difference. Their product is $|\lambda\eta|uv$. The corresponding $t$ product is $|(1-\lambda)(1-\eta)|uv$. Thus $uv$ agrees along rows and columns of the rectangle. In a two-polygon group it is $d^2$.

## Applying the moment calculation

In each case below the two designated groups have an intact cell. Their ordinary cells have the intact mean, and their exceptional cells share the same exceptional row or column in corresponding pairs. For such a pair the nonsymmetric marginal, if any, is shared, the other marginal is symmetric and the same matching is internal in both cells. If one group has four polygon entries, it forces symmetry of the missing marginal for the other. Both groups would then have constant cell means, which is excluded. If both have two polygon entries with equal $d$, the equal displacements just proved imply that their group means differ by exactly the difference of their intact means. These two intact means differ by hypothesis. Equality of the overall group means is again impossible.

* In case 1 take the axial line to be a column, by exchanging coordinates if necessary. Take the two groups outside the active group of the preserving color. Each has two intact cells and only the designated column can be exceptional. Every row has an intact cell, since the active group and column occupy at most two positions there. The two sets of intact rows overlap. Thus the gap comparison by rows applies. The preserving color is internal throughout these two groups.
* In case 2 with one axial line and one nonaxial line, take the axial line to be a column. Translate indices so that it is column zero and the other line is $i=j$. Use groups $1,2$. They have intact cells $(0,1),(0,2)$ in a shared row. Every row and each nonzero column has an intact cell. Outside column zero each designated cell has both marginals symmetric and at least one full internal color. In column zero the nonaxial color is internal in both designated cells.
* For two different parallel axial lines, take them to be columns. Every group has one intact cell in the remaining common column. Every row meets that column. Use any two groups. In each active column the other color is fully internal. The column comparison determines the two gaps and the moment calculation applies separately to each active column.
* For perpendicular axial lines take the active row and column to have index zero. Use groups $1,2$. The rectangle on the nonzero indices is intact. The two chosen groups occupy $(2,2),(1,1)$ in it, so the rectangle argument applies. Each chosen group has one cell in row zero and one in column zero, away from the intersection. Compare the two row exceptions by their shared $s$ list and the two column exceptions by their shared $t$ list. Each comparison uses the full matching of the color active on the other line.

## Two columns with regular lists

Assume the opening hypotheses, including distinct real directions. Say that a cell has a regular list if its four $x$ values are centrally symmetric with unique extreme entries. If each cell in two entire columns has a regular list, there is a contradiction.

Indeed the two regular cells of any group have the same mean. With four polygon entries their lists are identical. Otherwise each extreme occurs only once and so must be a polygon entry. This forces exactly two distinct polygon entries at the extremes. Their midpoint is the mean of each list by symmetry. Write $a_i$ for the row mean of $s$ and $b_j$ for the column mean of $t$. In columns $j\ne k$ the preceding equality reads

$$
                 a_{r-j}+b_j=a_{r-k}+b_k\qquad(r\in\mathbb F_3).
$$

Summation gives $b_j=b_k$, and translation by $j-k$ generates the three indices, so all row means coincide. Cell means in different groups in a fixed column would agree. Exchanging the coordinates gives the identical obstruction for two entire rows.

In particular, if both colors use only the same axial line, the two other parallel lines are intact, which is impossible. This removes the coincident-line exception in case 2 without any integrality assumption.

## A real coordinate direction under the arithmetic hypotheses

Suppose in addition that $s,t$ are integers divisible by $3^\alpha$ for a nonnegative integer $\alpha$, and that the residues of $s/3^\alpha,t/3^\alpha$ modulo three equal $i,j$, respectively. Let $\beta$ be a nonnegative integer. In each designated pair at a common $x$ level assume $v_2(\Delta s)=\beta$. For each polygon assume that its three $s$ values agree modulo $2^{\beta+1}$. Assume the displacements of each color are odd integer multiples of one fixed integer vector for that color. These assumptions also hold with $s,t$ interchanged, since the polygon levels and the designated pair levels are constant in $x$.

Under these hypotheses the bound of six crossings holds if one direction fixes a real coordinate. Continue to require both colors to cross and their real directions to be distinct. Exchange coordinates if necessary so that red fixes $s$. The other color, blue, changes $s$. Write $\eta=\Delta s/\Delta x\ne0$ for blue.

**Row labels.** Suppose there are at most five crossings. Each color uses just one active line as above. Every particular value of $s$ occurs in one row only and has even total multiplicity because red fixes it. Its multiplicity in any cell of that row is therefore even, since the row repeats the list three times. Every row has a cell with a designated pair. In fact at most one group has four polygons, and each row meets all groups. Hence the row has exactly two $s$ values, twice each, and their difference has valuation $\beta$. Label them by the bit at position $\beta$, using $+$ for one and $-$ for zero, and put $d_i=s_{i,+}-s_{i,-}$. All signed differences below are taken in this order.

In a cell let $\delta$ be the mean of $x$ on the two plus positions minus its mean on the two minus positions. A designated pair contributes zero to this difference, and each polygon contributes one fixed signed value divided by two throughout its group. Thus $\delta=\delta_r$ depends only on the group. In a cell with blue entirely internal each edge exchanges signs, giving

$$
                         \eta\delta_r=d_i.
$$

There are cells with blue internal. The $s$ displacement on any one of their blue edges has valuation $\beta$. Odd multipliers give that valuation to every blue edge, including the crossing edges. All blue edges therefore exchange signs. Summing the blue edge differences with the same orientation throughout the array and dividing by six gives

$$
                   \eta\sum_r\delta_r=\sum_i d_i.
$$

Here each group has three cells with two positions of each sign and each row has the same counts.

**Equality of signed differences.** In coordinates $(i,r)=(i,i+j)$ the possible missing equalities $\eta\delta_r=d_i$ lie on one affine line. If this is a fixed row, the other two rows already give equality of all three $\eta\delta_r$ and those two $d_i$. The sum identity gives the missing equality. The fixed-group case is identical with the roles reversed. Otherwise the line is the graph of a permutation. Any two rows have a common group outside that graph, and each group occurs outside it. All six quantities thus have a common value $d\ne0$.

**Propagation down columns.** In every cell the difference of the two signed means of $t$ is $D=d/\eta-d$. Fix a column. If $D\ne0$, its common four-element $t$ multiset determines the two signed submultisets uniquely. In fact their sums are fixed by $D$ and the total sum. Two choices of the plus pair of equal sum that share an occurrence give the same pair as multisets. Disjoint choices would be complements, forcing $D=0$.

If $D=0$, then $\eta=1$, so blue fixes $t$. The even-multiplicity argument for red applies to blue down every column, giving exactly two distinct $t$ values twice each. Equality of the two signed means then requires one of each value in each signed pair. Thus in either case the signed $t$ lists in a column are independent of the row. Since $d_i=d$ everywhere, the four $x$ values in any fixed column differ between rows only by translation. An intact cell now makes every cell of its column regular.

Every nonintact cell costs at least two crossing ends. With at most five crossings there are at least four intact cells, hence at least two columns containing one. These give the two regular columns just excluded. This proves the bound for a real coordinate direction.

## Scope of the crossing bound

In the integral array with distinct real directions and both colors crossing, these arguments and the accompanying article together cover every pair of index directions. If both index directions change both indices, use the article's nonaxial argument. Otherwise a real coordinate direction is covered above. With neither real direction fixing a coordinate, use case 1 or case 2 and the two-column argument. For parallel real steps at distinct binary levels the article gives a separate proof. These are necessary conditions on a residual array. They do not classify configurations with six or more crossings, decide the remaining rational rank loci or prove that the general approximation problem reduces to this array.

## Finite checks

The [signed-row checker](signed_rows.py) verifies the equality ranks for all subsets of a single line among the twelve possible lines, the two-column equations, and the submultiset rule on a finite grid. Run `python -B signed_rows.py` with Python 3.10 or later and compare the [output](signed_rows.txt). The rank checks exhaust the indicated index configurations. The grid illustrates the multiset argument, which was proved above for arbitrary values.

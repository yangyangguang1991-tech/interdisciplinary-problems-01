# Six crossings of one color in a nine-cell array

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544)  
Interdisciplinary Problems, Volume I · PC-IDP-01-162 · Supplement

## Abstract

Consider two matchings on a nine-cell array with repeated coordinate lists and specified binary congruences. If one matching fixes a real coordinate, the other matching must use at least six edges between cells, regardless of the number of crossings in the first. The argument uses a signed difference in each group and a local replacement of three crossing edges. It treats the arithmetic array itself and assumes no reduction to that array from a more general problem.

## Hypotheses and theorem

Take four labeled points with integral coordinates $(s,t)$ in each cell $(i,j)$ of $\mathbb F_3^2$. Write $x=s+t$. Fix nonnegative integers $\alpha,\beta$. Both coordinates are divisible by $3^\alpha$, and after division their residues modulo three are $i,j$. The four $s$ values as a multiset depend only on $i$, and the four $t$ values only on $j$. The cells with $i+j=r$ form group $r$.

Partition each group into pieces of two types, each at a single $x$ level.

* A pair lies in one cell and has $v_2(\Delta s)=\beta$.
* A triple has one point in each cell of the group, all three $s$ values congruent modulo $2^{\beta+1}$. Call it a polygon.

A red perfect matching fixes $s$. A blue perfect matching has all displacements odd integer multiples of a single integer vector whose $s$ and $x$ projections are nonzero. In particular

$$
                 \eta=\Delta s/\Delta x\in\mathbb Q\setminus\{0\}
$$

is the same on every blue edge. A crossing joins distinct cells.

**Theorem.** There are at least six blue crossings. The statement with the coordinates interchanged also holds. At a fixed $x$ the pair and polygon congruences are unchanged by this interchange.

## 1. Signed differences

Write $a_i,b_j$ for the row mean of $s$ and column mean of $t$. The cell means of $x$ are $a_i+b_j$, so their average over a group is independent of the group. In a group with four polygons every cell has the same mean. There can be at most one such group, since its constant cell mean divided by $3^\alpha$ has residue $r$ at three. Here the denominator four of a cell mean is invertible at three. The number of polygons in a group is even, by counting points in one cell. Thus every row contains a designated pair.

Each $s$ value is confined to one row, occurs evenly often by the red matching and occurs three times its multiplicity in a single cell. Each row list therefore consists of two distinct values twice each, since a designated pair requires two different values. Their difference has valuation $\beta$. Call the two values $s_{i,+},s_{i,-}$ according as the bit at position $\beta$ is one or zero, using residues modulo $2^{\beta+1}$. Put $d_i=s_{i,+}-s_{i,-}\ne0$.

In a cell let $\delta_r$ be the mean of $x$ at the two plus positions minus the mean at the two minus positions. Here the mean difference is oriented from minus to plus. The index $r$ suffices because a designated pair contributes zero and each polygon contributes its fixed level with a fixed sign divided by two.

Suppose there are at most five blue crossings. With the array and red matching fixed, minimize their number among blue matchings with the given step. Each cell has even crossing degree. Thus some cells have only internal blue edges. On one internal edge the $s$ difference has valuation $\beta$, so the same holds on every blue edge by oddness. All blue edges exchange signs. Summing their differences from minus to plus globally and dividing by six gives

$$
                      \sum_i d_i=\sum_r\eta\delta_r.                 \tag{1}
$$

In a cell whose two blue edges are internal we have

$$
                              d_i=\eta\delta_r.                    \tag{2}
$$

The difference of the signed means of $t$ in any cell is $\delta_r-d_i$.

## 2. The constant case is impossible

Suppose all three $d_i$ and all three $\eta\delta_r$ coincide at $d$. The difference of the signed means of $t$ is then the constant $D=d/\eta-d$. In any column its four $t$ values have a unique division into signed submultisets with that difference if $D\ne0$. Indeed two plus pairs of the prescribed sum sharing an occurrence coincide as multisets. If disjoint they are complements and the two signed means agree.

If $D=0$, blue fixes $t$. As in the row argument, each column has two distinct $t$ values twice each, since there is a designated pair in each column and each $t$ value has even multiplicity. Equal signed means require one of each in each signed submultiset. Thus in both cases the signed $t$ lists in a column are independent of the row. Since the centered $s$ values are $\pm d/2$, the four $x$ values in column $j$ are a fixed multiset translated by $a_i$.

At least two groups have fewer than four polygons. In either such group $\delta_r=d/\eta\ne0$ forces two polygons at distinct levels. Zero polygons would give zero, and at a repeated polygon level the two signs would be opposite because the designated pair already uses one of each. The two distinct polygon levels are exactly the levels of odd multiplicity, even if the pair coincides with one of them. Hence the midpoint of the odd levels in a column is $a_i+c_j$ for some $c_j$ depending only on the column. In two different groups $r,u$ these midpoints are constant within each group. Subtraction shows $a_{r-j}-a_{u-j}$ is constant in $j$. Its sum over $j$ is zero. Thus the three row means coincide, contradicting their distinct residues after scaling.

## 3. Which cells can fail (2)?

Divide the blue step by its content to obtain a primitive direction. An actual displacement is an integer multiple of it, with multiplier divisible by $3^\alpha$ because some primitive coordinate is a unit at three. After division by $3^\alpha$ a crossing therefore lies on a line of the reduced direction. All active lines are parallel. Each active line costs at least two crossings by even degrees. There are at most two active lines.

Change index coordinates from $(i,j)$ to $(i,r)$, an invertible linear change. If there is at most one active line, all quantities in (2) coincide. For a missing row or group the other six cells force equality except for the omitted variable, which (1) recovers. Otherwise the omitted line is the graph of a permutation. Every two rows have a common group off the line, and every group has a cell off it. Section 2 gives a contradiction.

There must therefore be two active lines with two and two, or two and three, crossing edges. On a two-edge line the edges are parallel between two cells. On a three-edge line they form a triangle. This follows by even positive degrees and the absence of loops in the crossing graph on three cells. Every affected cell has one internal blue edge.

No affected cell can satisfy (2). Indeed its remaining plus and minus positions then have the same $x$ difference $d_i/\eta$ and the same $s$ difference $d_i$ as its internal blue edge. Pair the two remaining positions inside the cell. Join their former partners to one another. Neither former partner lies in the original cell. The displacement between the two partners is a signed sum of three odd multiples of the step, hence again an odd multiple. Two crossings have been replaced by at most one, contrary to minimality.

If the two active lines are rows, the unaffected row gives equality of all three $\eta\delta_r$, and the two-edge row has one unaffected cell. Equation (1) forces the last equality. The case of lines of fixed group is identical. Otherwise each line is a permutation in $(i,r)$. The intact third line identifies the three row quantities with a permutation of the three group quantities. An unaffected cell on the two-edge line identifies two of the row quantities with each other. They cannot all coincide by Section 2. There are exactly two classes, one occurring twice on each side and the other once. The cells where (2) fails are precisely the four pairs of unequal classes. Since they are exactly the affected cells, the three-edge alternative is excluded.

Translate the two index origins to put the exceptional row and group at $i=r=0$. Translate the column origin correspondingly. The residue conditions are now understood up to fixed additive constants, which preserve all differences. Use the notation

$$
 d_1=d_2=d=\eta z,\qquad \delta_1=\delta_2=z,\qquad
 d_0=\eta z_0,\qquad \delta_0=z_0,\qquad z_0\ne z.
$$

Here $z,z_0$ are nonzero and $v_2(z_0/z)=0$, since all $d_i$ have valuation $\beta$. The four affected cells are $(0,k)$ and $(k,-k)$ for $k=1,2$ in the original row and column coordinates, indexed here as a set, without yet specifying which ones are joined.

## 4. The only remaining slope

Call rows and groups 1 and 2 ordinary. Every group has a fully internal blue cell. There the two signed $x$ lists are translates by $\delta_r$. Hence the $x$ list is centrally symmetric. The mean $M_r$ in such a cell depends only on the group. Indeed for four polygons the whole list is fixed. Otherwise nonzero $\delta_r$ forces distinct polygon levels $A,B$ and one designated pair at $C$. The occurrence of $C$ at both signs, together with translation by a nonzero $\delta_r$, forces $A=C+\delta_r$, $B=C-\delta_r$ in some order. In particular $M_r=C$.

At least one ordinary group has two polygons. In its two fully internal cells, one in column zero and one in a nonzero column $j$, the $t$ multiset has the form, up to translation,

$$
                       \{0,z,D,z+D\},\qquad D=z-d=(1-\eta)z.       \tag{3}
$$

Indeed within either sign its two $x$ values differ by $z$ up to sign, and the signed $t$ lists are translates by $D$. The fully internal cell $(0,0)$ requires two signed lists related by translation by $D_0=(1-\eta)z_0$ in the same column-zero list. For a multiset $\{0,p,q,p+q\}$ the unordered absolute side lengths are uniquely recovered by translating its minimum to zero and taking the middle two sorted entries. Consequently $|D_0|$ is $|z|$ or $|D|$.

The affected cell of group zero in column $j$ has one internal blue edge in an ordinary row. Its signed $t$ gap is $D$. The average of the two signed gaps, using the remaining plus and minus as the second pair, is $z_0-d$. If $D=0$, (3) consists of two double values. The other gap must also vanish, giving $z_0=d=z$, impossible.

Suppose $D\ne0$. If the internal edge joins the two entries of one $D$ side of (3), the other gap has magnitude $|D|$, so $z_0-d$ equals $D$ or zero. The first is impossible. The same conclusion holds for a $z$ side of the same absolute length. The only other pairing uses a diagonal. A diagonal of magnitude $|D|$ requires $z=\pm2D$ since $z\ne0$. Then the other diagonal has magnitude $3|D|$. The center constraint $|D_0|\in\{|z|,|D|\}$ and $v_2(z_0/z)=0$ force $z_0=-z$, since the absolute ratio is one or two and the two signed quantities differ. Now

$$
                        (z_0-d)/D=1-2z/D\in\{-3,5\},
$$

whereas averaging $D$ and $\pm3D$ gives a ratio in $\{2,-1\}$. This rules out the diagonal.

It follows that $z_0=d=\eta z$. The center constraint now gives $|\eta|=1$ or $|\eta(1-\eta)|=1$. The second equation has no rational root, since its quadratic discriminants are $-3$ and $5$. Since $\eta\ne1$, we obtain $\eta=-1$ and $z_0=-z$.

## 5. The two crossing edges cannot match

In column $j$ of (3) the centered $t$ list is now $z(-3,-1,1,3)/2$. In both affected cells the difference of signed $t$ means is zero. The centered $s$ values are $z/2,-z/2$, each twice. The two outer $t$ entries therefore have one common $s$ value and the inner entries the other. If the outer entries have $s=z/2$ after centering, the centered $x$ list is $z(-1,2,-1,0)$. Swapping the assignment reflects this list. Neither is centrally symmetric. Thus neither affected group in this column can have four polygons, as its fully internal cell is symmetric. These groups are zero and the other ordinary group. All three groups now have two polygons, so (3) and the same calculation apply also in the other nonzero column.

Write $e=a_i+b_j-M_r$ for an affected cell's displacement from its group midpoint. It equals $-z$ in the displayed assignment and $z$ in its reflection, since the two levels of odd multiplicity have midpoint $z$ or $-z$ relative to the cell center. Blue at slope $-1$ preserves $s+x$. The four centered values of this invariant in the displayed assignment are $z(-1,5,-3,-1)/2$. The only internal edge joins the repeated values. The two remaining values have midpoint $z/2$. Reflection reverses both signs. Hence the two crossing endpoints in any affected cell have mean invariant

$$
                            2a_i+b_j-e/2.                           \tag{4}
$$

The reduced direction of blue in $(s,t)$ is $(1,-2)$, proportional to $(1,1)$ modulo three. Thus $(0,1)$ and $(1,2)$ are joined by two crossing edges. Their means in (4) must agree.

Subtract the two coordinate means of row and column zero as origins, so $a_0=b_0=0$. Put $a_1=u,a_2=v$. The fully internal cells give $M_0=0$, $M_1=u=v+b_2$ and $M_2=v=u+b_1$. Hence $b_1=v-u$ and $b_2=u-v$. The displacement of $(0,1)$ is $e=v-2u$ and that of $(1,2)$ is $-e$. Equality in (4) requires

$$
                   b_1-e/2=2u+b_2+e/2,\qquad e=2v-4u=2e.
$$

This contradicts $e=\pm z\ne0$ and completes the proof.

## Reproduction and scope

The [exact checker](coordinate_lines.py) enumerates the crossing patterns with at most five crossing edges, grouped by the number of active lines, the cost and the set of affected cells, and verifies the finite sign and affine calculations. Run `python -B coordinate_lines.py` with Python 3.10 or later and compare the [reference output](coordinate_lines.txt). The 235 cases in the finite check split into 190 forcing equality, 36 admitting replacement and 9 with two classes. The proof supplies the reduction and treats arbitrary rational slopes.

The hypotheses in this note define the local problem in full. The conclusion alone does not decide the existence of configurations with larger crossing counts. In this volume PC-IDP-01-162 concerns the broader classification problem. This proof is independent of the other arguments for that problem.

[Collection directory](https://github.com/yangyangguang1991-tech/problems-and-conjectures-mathematics-physics-and-computer-science) · [Text license](https://creativecommons.org/licenses/by/4.0/)

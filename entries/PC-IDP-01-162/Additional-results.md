# A coordinate obstruction for two matchings in nine cells

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162)

## Statement

Take four labeled points with integer coordinates $(s,t)$ in each cell $(i,j)\in\mathbb F_3^2$. For a fixed nonnegative integer $\alpha$, the coordinates are divisible by $3^\alpha$ and the residues after division are $i,j$ respectively. The multiset of four $s$ values depends only on the row $i$, and the multiset of four $t$ values only on the column $j$. Put $x=s+t$. Group $r$ consists of the three cells with $i+j=r$.

Partition each group into pieces at constant $x$. A pair lies in a single cell and satisfies $v_2(\Delta s)=\beta$ for a fixed nonnegative integer $\beta$. A triple has one point in each cell of the group and has the three $s$ values congruent modulo $2^{\beta+1}$. Call such a triple a polygon. Both conditions are unchanged on exchanging $s,t$.

Assume a red perfect matching fixes $s$. Every edge of a blue perfect matching has displacement an odd integer multiple of one fixed integer vector $(U,V)$, where $U(U+V)\ne0$. Write $\eta=U/(U+V)$. There is no bound on the number of edges joining different cells.

**Main theorem.** No such array exists. To prove this, suppose an array is given. The first part of the argument establishes three necessary conditions.

1. $v_2(U)=\beta$.
2. Some blue edge changes row, and some blue edge changes group.
3. $V\ne0$.

In particular, write $(u,v)$ for the primitive direction parallel to $(U,V)$. Then $u$ and $u+v$ are both units at three. The possible reduced directions in $(i,j)$ are confined to $(1,0)$ and $(1,1)$ up to scaling, with the exact real direction $(1,0)$ excluded. The final sections exclude both reductions. The two finite calculations use exact arithmetic. The accompanying programs reproduce the elimination and the residue tables.

## Signs without an internal blue edge

Let $a_i,b_j$ denote the respective means of the row and column lists. The three cell means in group $r$ average to the same number $\mu=(\sum_i a_i+\sum_j b_j)/3$ for every $r$. Each cell mean divided by $3^\alpha$ has residue $r$ at three because its denominator is four. A group with four polygons has constant cell mean $\mu$, so at most one group has four polygons. The number of polygons in each group is even, by counting in one cell. Every row and every column therefore meets a cell containing a pair.

An $s$ value occurs in only one row and has even total multiplicity by the red matching. It occurs three times its multiplicity in that row's list of four. Every multiplicity in the list is even. A pair requires two distinct $s$ values, so the list consists of two values twice each, at distance of binary valuation $\beta$. The six distinct $s$ values each occur six times in the array. Give a point sign $+$ or $-$ according as the bit at position $\beta$ of $s$ is one or zero, using residues modulo $2^{\beta+1}$. In each row write $d_i=s_{i,+}-s_{i,-}$.

Put $\nu=v_2(U)$. Every blue edge switches bit $\nu$. Exactly three of the six distinct values have this bit set. If $\nu<\beta$, the two values in each row have the same bit $\nu$, which would give an even number with that bit set. If $\nu>\beta$, every edge preserves bit $\beta$. Restricting to the three distinct values with bit $\beta$ set, each still of multiplicity six, would require half of three values to have bit $\nu$ set. Thus $\nu=\beta$ and every blue edge switches signs.

In any cell let $\delta_r$ be the mean of $x$ on its two positive positions minus the mean on its two negative positions. The index $r$ suffices because a pair contributes zero and each polygon contributes its fixed level with its fixed sign divided by two. The invariant $Y=\eta x-s$ is constant along blue edges. For any function $f$, the sum of $f(Y)$ over the positive ends minus that over the negative ends vanishes on every union of blue edges. With $f(Y)=Y$ on the whole array this gives
$$
                  \eta\sum_r\delta_r=\sum_i d_i\ne0.                 \tag{1}
$$
The last sum divided by $2^\beta$ is odd.

## Blue cannot preserve the rows

If all blue edges preserve rows, sum $Y$ with signs on each row. This gives $3d_i=\eta\sum_r\delta_r$ for every $i$. Denote the common nonzero value of $d_i$ by $d$. In any row a blue edge directed from minus to plus translates $t$ by the same number $D=d/\eta-d$, necessarily an integer. The unsigned $t$ multiset on the row, encoded by a Laurent polynomial $T(z)$, is independent of the row. If $P_i(z)$ encodes the negative positions there, then
$$
                       T(z)=(1+z^D)P_i(z).
$$
Cancellation gives the same $P_i$ in every row, also for $D=0$. The residue of a $t$ value after scaling identifies its column. Thus the signed $t$ lists in each column are independent of the row. In column $j$ every $x$ list is a fixed multiset translated by $a_i$, since the centered $s$ values are $\pm d/2$ with the indicated signs.

Every group has at most two levels of odd multiplicity in each cell unless it has four polygons. At least one group has a level of odd multiplicity. Indeed a group without four polygons and with all multiplicities even has $\delta_r=0$. If all cells have only even multiplicities, consider the signed lists, which also translate by $a_i$ in each column. In any group without four polygons and with only even multiplicities the signed point masses at every level cancel, since the pairs cancel and any two remaining polygons have a common level and opposite signs. That group meets every column, so by translation the signed masses cancel everywhere, contradicting (1).

The multiset of levels of odd multiplicity is fixed within a group because the pairs contribute evenly. Translation down each column now shows that there are exactly two such levels in every cell. Their midpoint in cell $(i,j)$ is $a_i+c_j$ for some $c_j$. For each group $r$ it is a constant $M_r$. For distinct $r,u$, the difference $a_{r-j}-a_{u-j}=M_r-M_u$ is independent of $j$. Summing over $j$ gives zero for the difference, forcing all three $a_i$ equal. This contradicts their different residues after scaling.

## Blue cannot preserve the groups

Suppose every blue edge preserves its group. The signed sum of $Y$ on group $r$ gives $3\eta\delta_r=\sum_i d_i$. Thus $\delta_r=\delta\ne0$ is independent of $r$. Each group without four polygons now has two polygons at distinct levels, one of each sign. Write their levels as $M_r+\delta$ and $M_r-\delta$ in sign order. In cell $(i,j)$ of such a group the pair has level $C=M_r+2E_{ij}$, where
$$
             E_{ij}=a_i+b_j-M_r,\qquad q_i=\delta-d_i.
$$
There are at least two such groups. The midpoints $M_r$ divided by $3^\alpha$ have distinct residues at three in distinct groups.

Let $K_j$ be the sum of the cubes of the four centered $t$ values in column $j$ in any one cell. The two positive positions have centered $t$ values of mean $q_i/2$ and half-difference $(\delta-2E_{ij})/2$. The negative positions have mean $-q_i/2$ and half-difference $(-\delta-2E_{ij})/2$. Using $(m+h)^3+(m-h)^3=2m^3+6mh^2$ yields
$$
                         K_j=-6\delta q_i E_{ij}.                  \tag{2}
$$
This identity does not require $q_i\ne0$. In any of these groups it follows that
$$
    \sum_{i+j=r}d_i E_{ij}
       =3\delta(\mu-M_r)+\frac{\sum_j K_j}{6\delta}.               \tag{3}
$$

On the other hand, the signed sum of $Y^2$ in a cell equals
$$
  4(\eta\delta-d_i)(\eta M_r-a_i)-4\eta d_i E_{ij}.
$$
Indeed the two polygon terms are the squares of $\eta M_r-a_i\pm(\eta\delta-d_i/2)$ and the two pair terms are the squares of $\eta C-a_i\mp d_i/2$. Subtracting in sign order gives the formula. Summing over the group gives zero because blue preserves it. Since $\sum_i(\eta\delta-d_i)=0$, this makes the left side of (3) equal to
$$
                 -\eta^{-1}\sum_i(\eta\delta-d_i)a_i,
$$
independent of the group. Equation (3) forces equal midpoints in the two groups, a contradiction.

## Blue cannot fix the other coordinate

If $V=0$, blue fixes $t$. By the same parity argument as for the red matching, each column has two distinct $t$ values twice each. In a cell the two-by-two table of counts for the two $s$ values and the two $t$ values has row and column sums two. Either all four combinations occur once, or two opposite combinations occur twice each.

In a group without four polygons each cell has a pair, so the absolute gaps of the two coordinates must agree. Fix such a group. In a cell with all four combinations present the equal gaps give exactly two unique extreme $x$ levels and a doubled center. The mean is the midpoint of the two polygon levels. In the other table a pair with distinct $s$ is possible only if the two occupied combinations have identical $x$, giving a constant $x$ list. Since odd multiplicities agree within the group, either all cells have all combinations present, or all have constant $x$. In the first case $\delta_r=d_i$ for all three rows. In the second case $\delta_r=0$.

There are at least two groups without four polygons. The equal-gap constraints along their cells connect all the row and column indices. Indeed following one group's incidences from a row to a column and returning by the other group's incidences shifts the row by a fixed nonzero index. All absolute gaps therefore equal a common $h>0$. In a four-polygon group the $x$ multiset is fixed. Its range is $2h$ if the table has all combinations or has the two unequal levels twice each, and zero if constant. The first two alternatives are distinguished by their multiplicities. Thus in that group $\delta_r$ is respectively $d_i$, $2d_i$ or zero, with the same case in every cell.

By (1) some group has $\delta_r\ne0$, so all $d_i$ equal a common $d\ne0$. A group with $\delta_r\ne0$ has constant cell mean, being either a four-polygon group or a group with two fixed extreme levels and a doubled center. At most one group has constant cell mean by the residue argument. Now $\eta=1$ and (1) demands $3d$ from this sole nonzero group, whereas it contributes $d$ or $2d$. This is impossible.

Finally, every blue displacement is an integer multiple of the primitive direction, and that multiplier is divisible by $3^\alpha$ because one primitive coordinate is a unit at three. If $3\mid u$ all blue edges preserve rows. If $3\mid u+v$ they all preserve groups. The two exclusions leave the claimed reduced directions.

## An extra restriction when the reduced direction is horizontal

Suppose $3\mid v$ for the primitive direction and put $l=v_3(V/U)\ge1$. Scale both coordinates by $3^{-\alpha}$ for this section, keeping the same notation for means and gaps. This does not change $\eta$ or the signs already assigned to the labels. Then
$$
                d_i\equiv\delta_r\pmod{3^l}
                   \qquad\text{for every }i,r.                     \tag{4}
$$
Congruences of rational numbers here use divisibility at three. In particular if the scaled gap of any row has valuation less than $l$, this direction is excluded.

To prove (4), all blue edges stay in a column and preserve $t$ modulo $3^l$ because $\Delta t=(V/U)\Delta s$. Fix a column. Each residue class of its four $t$ entries has even multiplicity, since across all three cells in that column it has three times its multiplicity and is matched internally as a class. If there is one class, the means of $t$ at the two signs are congruent modulo $3^l$ in every cell. Their difference in cell $(i,j)$ is $\delta_{i+j}-d_i$, as desired.

The other possibility is two classes of two entries apiece. In either class write the entries in the common column list as $t_1,t_2$, retaining separate labels in case of equality. If they agree modulo $3^{l+1}$, blue edges within that class cannot change row. In each cell they therefore use opposite signs. Otherwise such edges cannot stay within a row or join two occurrences of the same $t$ value. For the last assertion equal values would force both coordinates equal, impossible on a blue edge. Thus the three edges of that class link the three occurrences of $t_1$ to the three occurrences of $t_2$. Orient them in that order. Each has the same nonzero difference of $s$ values, namely $(t_2-t_1)U/V$, a unit at three. The induced map on rows is a cyclic shift through the three distinct residues.

If a class uses two equal signs in one row, it uses the other sign twice in another row and opposite signs in the third, since blue edges exchange signs. The second class in this column must then have exactly the complementary sign counts in each row. In particular both classes have cyclic shifts as just described. In the row with opposite signs, start at the $t_1$ occurrence and follow the cyclic shift. In each of the other two rows the arrival and departure values of $s$ coincide because the signs agree there. Accordingly the four successive $s$ values form an arithmetic progression from one $s$ value of the starting row to the other. This applies to both classes. The endpoints are the same unordered pair, so the two intermediate values agree as an unordered pair. Their distinct residues fix which belongs to each intermediate row. This contradicts the complementary signs in those rows, since the two $s$ values there are distinct.

Consequently every class in each cell uses one occurrence of each sign. The two signed sums of $t$ in that cell agree modulo $3^l$, as do their means. This proves (4). Changing the column while holding the row fixed runs through all groups.

In fact the common residue in (4) must be zero. For $l=1$ this follows from the equal row residues of the two $s$ values. For $l\ge2$, suppose it is nonzero. Every column contains a designated pair and the absolute difference of the two $t$ values of that pair equals $|d_i|$ for its row $i$. Thus every column has two classes of two, since its four values cannot all agree modulo $3^l$.

Some blue edge changes row by the theorem. Its class therefore has the cyclic shift described above. In each row, its two entries have opposite signs. Let $\epsilon_i\in\{-1,1\}$ be the sign attached to the $t_1$ entry in row $i$. Since the cyclic edges exchange signs, the sign attached to $t_1$ in the next row of the shift must also be $\epsilon_i$. Hence the three signs coincide, say at $\epsilon$. Summing the three equal $s$ displacements $w=(t_2-t_1)U/V$ along the shift yields $3w=-\epsilon\sum_i d_i$. But $w$ is a unit at three, whereas (4) gives $\sum_i d_i\equiv3d_0\equiv0\pmod9$ because $l\ge2$. This contradiction proves the stronger assertion.

In the original coordinates all row gaps and signed group differences are therefore divisible by $3^{\alpha+l}$. This provides a check on possible slopes without assuming any restriction on the number of crossing edges.

## Excluding primitive directions with second coordinate divisible by nine

In fact in the horizontal case $l=1$ is necessary. We continue in the scaled coordinates and suppose $l\ge2$. Write $h=V/U$, so that $\eta=1/(1+h)$, $h\ne0$ and $h\equiv0\pmod9$. Rational congruences have denominators prime to three after cancellation.

**One class in each column.** In a column with two classes of two modulo $3^l$, a cyclic shift in either class would give $3w=-\epsilon\sum_i d_i$ for a unit $w$ at three, as above. This is impossible since all $d_i$ are divisible by nine. Thus every blue edge in such a column stays in its cell. Choose a designated pair there. Its two $t$ values agree modulo $3^l$ since their difference is a signed row gap. They exhaust their class in that cell, so they must be matched together in blue. This would give slope $-1$, contrary to $U+V\ne0$. Hence each column has just one class.

Consequently the $x$ values of cell $(i,j)$ are all congruent to $a_i+b_j$ modulo $3^l$. A polygon in group $r$ forces $a_{r-j}+b_j$ to be constant modulo $3^l$ as $j$ varies. Two such groups would force the three differences $a_{r-j}-a_{u-j}$ to have a common residue that is a unit at three. Their sum vanishes, impossible modulo nine. By (1) there is exactly one group with polygons. Call it $r$ and put $\delta=\delta_r\ne0$.

**The column identity.** Blue preserves columns. Sum $Y^2=(\eta x-s)^2$ with signs in a fixed column $j$. The signed sum of $x^2$ is independent of the column because pairs cancel and polygons have fixed signs and levels. In one cell the signed sums of $s^2$ and $xs$ are $4a_i d_i$ and $2a_i\delta_{i+j}+2d_i(a_i+b_j)$, respectively. Thus $a_{r-j}\delta+b_j\sum_i d_i$ is independent of $j$. By (1), for a constant $B$,

$$
 b_{r-i}=B-(1+h)a_i.
$$

The means of the three cells in group $r$ are $B-h a_i$, all distinct. Thus the group has two polygons, not four. Write their levels as $M+\delta$ and $M-\delta$ in sign order and set $E_i=B-h a_i-M$. The designated pair in the corresponding cell has level $M+2E_i$.

**The row gaps.** In column $r-i$ the other two cells consist of designated pairs. Each gives a partition of the four $t$ values into two pairs of the same absolute gap. Such a list is centrally symmetric, by interchanging the two pairs and reversing their endpoints. Its centered third moment is zero. The calculation of (2) is local to a cell with two polygons and does not require that blue preserve groups. By (2), $(\delta-d_i)E_i=0$. Since the $E_i$ are distinct, at least two gaps $d_i$ equal $\delta$. All three cannot do so, since $\sum_i d_i=\eta\delta$ and $\eta\equiv1\pmod9$. Denote the exceptional row by $k$. Then

$$
 E_k=0,\qquad d_k=w\delta,\qquad w=\eta-2\equiv-1\pmod9.
$$

Here $w\ne-1$ because $h\ne0$, and $w\ne1$ by the congruence.

Fix a row $i\ne k$ and its column $j=r-i$. In its polygon cell, the centered values $T=2(t-b_j)/\delta$ are the four combinations $\pm1\pm 2E_i/\delta$. This follows by subtracting the two signed $s$ values from the polygon and pair levels. An equal-gap pairing of these four numbers has gap either $2$ or $|4E_i/\delta|$. Indeed the third pairing compares $|2+4E_i/\delta|$ and $|2-4E_i/\delta|$, which differ because $E_i\ne0$. Row $k$ requires gap $2|w|\ne2$. Hence $|2E_i/\delta|=|w|$. For the other ordinary row $i'\ne i,k$ the same reasoning gives the opposite sign since $E_{i'}\ne E_i$.

**A contradiction in one column.** Keep column $j$. Write $A_s=2h(a_s-a_k)/\delta=-2E_s/\delta$ for row indices $s$. Then $A_i=\pm w$, $A_{i'}=-A_i$, $A_k=0$. For a position of sign $\sigma$ in row $s$, the quantity

$$
 T-A_s-\sigma h d_s/\delta
$$

is constant across a blue edge since it is a translate and rescaling of $t-hs_{\rm coord}$, where $s_{\rm coord}$ denotes the first coordinate. The signed lists must therefore coincide. The following table gives the values at positive positions.

$$
\begin{array}{c|cc}
 \text{row}&\text{first value}&\text{second value}\\
 i&1-h&-2A_i-1-h\\
 i'&-1-h&2A_i-1-h\\
 k&2h&2+2h
\end{array}
$$

For row $i$, the positive polygon and positive pair positions have $T=A_i+1$ and $T=-A_i-1$. In row $i'$ the positive positions have $T=\pm A_i-1$, by the gap-two pairing. In row $k$ they have $T=\pm1-w$ by the other pairing, and $w(1+h)=-1-2h$. The negative list is the negation of the displayed positive list as a multiset. Since $h\equiv0$ and $w\equiv-1$ modulo nine, only $2h$ in the positive list is zero modulo nine. Equality with the negative list would force $2h=-2h$ in the rationals, a contradiction.

Thus the primitive horizontal case requires $3\mid v$ and $9\nmid v$. We analyze valuation one next.

## A restriction when the valuation is one

Even for $l=1$, at least two groups have nonzero $\delta_r$. Suppose there is exactly one. The column identity still applies with $\eta\equiv1\pmod3$. No group can have four polygons. Indeed, constant cell means in a group $u$ would imply $a_{u-j}=(1+h)a_{r-j}+C$ for some constant $C$. This affine map permutes the three distinct row means with order dividing three. Applying it three times to two distinct values gives $(1+h)^3=1$, impossible for nonzero rational $h$.

In a group with $\delta_u=0$, two polygons, if present, have opposite signs and the same level. Their two occurrences in a cell can be treated as another pair of equal level and opposite signs. Consequently the argument using centered third moments and equal gaps applies without change. In that argument only $w\ne\pm1$ is needed, which follows from $h\ne0$ and $\eta\equiv1\pmod3$. The positive list must contain $-2h$. Comparing with $1-h,-1-h,2h,2+2h$ gives respectively $h=-1,1,0,-1/2$, all excluded. Comparing with $-1-h\pm2w$ gives $1-h=\pm2w$. Substituting $w=-(1+2h)/(1+h)$ gives one of
$$
 h^2+4h+1=0,\qquad h^2-4h-3=0.
$$
Their discriminants are 12 and 28, neither a rational square. This excludes the last possibility in the single nonzero group case.

## A binary restriction in the horizontal case

Under the hypotheses of the statement above, assume that the primitive direction has second coordinate divisible by three. Then

$$
                     v_2(V)=v_2(U)=\beta.
$$

In particular both coordinates of the primitive direction must be odd. Together with the restriction at three, this leaves $v_3(v)=1$ and $u,v$ odd in the horizontal case. The argument allows red edges between different cells.

**Setup.** Work with the original integral coordinates and write $h=V/U$, $\gamma=v_2(V)$ and $D=\sum_i d_i$. We use $V\ne0$ and $v_2(U)=\beta$ from the theorem above. Every blue edge changes sign, stays in its column and satisfies $\Delta t=h\Delta s$. We have $v_3(h)\ge1$. In a column, each of the four slots in its common list of $t$ values occurs once in each row. Equal entries can be assigned to different slots in any order. The two signs occur twice each in a cell. The $s$ values of row $i$ are $a_i\pm d_i/2$, with $v_2(d_i)=\beta$ and $v_2(D)=\beta$. Equation (1) reads

$$
                  \sum_r\delta_r=(1+h)D.
$$

There is a polygon, since otherwise the left side would be zero. Its three first coordinates are congruent modulo $2^{\beta+1}$. As the two values in each row are congruent modulo $2^\beta$, all first coordinates have a common residue modulo $2^\beta$. At most one group has four polygons. Every other group has a designated pair in each cell. The row means are distinct because their scaled residues at three differ.

**Exclusion of a larger binary valuation.** Suppose $\gamma>\beta$. A blue edge preserves the $t$ residue modulo $2^\gamma$. In the four-slot list each such residue has even multiplicity, because its total multiplicity over three cells must be even. Every column contains a designated pair whose $t$ difference has valuation $\beta$. Hence there are exactly two classes of size two in each column.

Fix a class. Its two values $t_1,t_2$ are distinct since an edge cannot have zero second displacement. Orient its three blue edges from $t_1$ to $t_2$. The first displacement is a common $w=(t_2-t_1)/h$. Reducing $w/3^\alpha$ modulo three shows that the edges either preserve rows or define a cyclic shift on the three rows.

Each class uses opposite signs in each row. This is immediate for a row-preserving class. Otherwise, if a class uses equal signs in any row, the six occurrences in it have three of either sign. The sign counts must be two positive, two negative and one of each in the three rows, in some order. The other class has complementary counts and must also be cyclic. In the row with opposite signs, start at the slot $t_1$ and follow the three directed edges in order of the shift, switching from the arrival slot to the departure slot in each intermediate row. These switches preserve $s$ since the two signs there agree. The first coordinates form a four-term arithmetic progression from one first coordinate of the starting row to the other. The two classes therefore have the same unordered pair of intermediate values. Their scaled residues at three prescribe their rows. This contradicts the complementary signs at the two intermediate rows.

The signed difference of the two $t$ values in row $i$ of a class, positive minus negative, equals $h d_i$ for a row-preserving class. For a cyclic class, the sign $\sigma$ at $t_1$ is constant across rows because the edges exchange signs and the two slots have opposite signs in each row. Summing the three first displacements gives $3w=-\sigma D$, so the signed $t$ difference is $-\sigma h w=hD/3$.

Let $c_j$ count the cyclic classes in column $j$. The difference of the positive and negative means of $t$ in cell $(i,j)$ equals $\delta_{i+j}-d_i$. Averaging the two class differences gives

$$
 \delta_{i+j}-(1+h)D/3
 =\left(1+\frac{2-c_j}{2}h\right)(d_i-D/3).
$$

Each multiplier is a unit at three. If the vector $(d_i-D/3)_i$ were nonzero, comparing two consecutive columns would make it an eigenvector of a cyclic shift with rational eigenvalue. The cube of that eigenvalue is one, so the vector is constant. Its sum is zero, a contradiction. Thus all $d_i$ agree. Now every cyclic shift would have $w=-\sigma d_i$, divisible by $3^{\alpha+1}$ because both first coordinates of the row have the same scaled residue. Such a displacement preserves rows, contrary to cyclicity. All blue edges would preserve rows, already excluded.

**Exclusion of a smaller binary valuation.** Suppose $\gamma<\beta$. Blue switches the bit of $t$ in position $\gamma$, so each column has two slots of each bit. Call these the two sides. The first coordinate has a common residue modulo $2^{\gamma+1}$. Consequently every polygon, having constant $x=s+t$, belongs to a fixed side across its three cells. A designated pair also stays on one side, with absolute gap $|d_i|$. In a column each side has just two slots. If a group has two polygons, both polygons are on the side opposite its designated pair. Their signs are opposite, so their levels in sign order are $M_r+\delta_r,M_r-\delta_r$ for a constant $M_r$. The signed $t$ difference on their side is $2\delta_r-d_i$ and the mean on that side is $M_r-a_i$.

First suppose a group $r$ with two polygons satisfies $v_2(\delta_r)<\beta$, taking $v_2(0)=+\infty$. Its polygon side has a gap whose valuation differs from $\beta$. Indeed, if $v_2(2\delta_r)=\beta$, subtraction of $d_i$ raises the valuation, and if it is smaller the valuation stays smaller. The same side is therefore unusable for a designated pair in every column. All groups without four polygons must have two polygons on this side. For two such groups $r,u$ the common side mean gives

$$
                M_r-a_{r-j}=M_u-a_{u-j}\qquad\text{for every }j.
$$

Summing over $j$ makes $M_r=M_u$, contrary to distinct row means.

It remains that every group without four polygons has $v_2(\delta_r)\ge\beta$. But $v_2((1+h)D)=\gamma$ since $v_2(h)=\gamma-\beta<0$. There must be a four-polygon group $r_0$. Fix one of its two sides. Let $M_0$ be the mean of the two polygon levels on that side and $c$ the mean of their signs, with the signs regarded as $1,-1$. Both are independent of the column. For a two-polygon group $r$ using this side for its polygons, compare the means in column $r_0-k$. We obtain

$$
 a_{k+r-r_0}-a_k=M_r-M_0+c d_k/2
                   =c(d_k-D/3)/2,
$$

where the second equality follows by summing the first over $k$. In particular $c\ne0$. The other side has sign mean $-c$. If both remaining groups had two polygons, the two differences from $a_k$ to the other row means would either coincide for all $k$ or be opposites for all $k$. The former contradicts distinctness. The latter puts every row mean at the mean of all three.

At least one remaining group thus consists entirely of pairs. It uses both sides, so the two absolute gaps in each column are equal. There must also be a two-polygon group with nonzero $\delta_r$, by the valuation-one result immediately above and $v_3(h)=1$. In its cells we have $|2\delta_r-d_i|=|d_i|$. Squaring gives $d_i=\delta_r$ for every row. The last mean identity would then force two distinct row means to agree. This excludes $\gamma<\beta$ and proves the binary restriction.

## Exclusion of the horizontal reduction

**Theorem.** In the array of the statement, the primitive blue direction reduces to $(1,1)$ up to scaling modulo three. This does not impose a bound on the number of crossing edges. The proof of this last exclusion uses a finite calculation over the integers and the rationals.

Suppose $3\mid v$. We work in coordinates divided by $3^\alpha$ except in references to the original binary bits. Put $h=V/U$. We have $v_3(h)=1$, $v_2(h)=0$, and at least two of the three $\delta_r$ are nonzero. The calculation of the signed second moment in a column, now keeping all three terms, gives
$$
       D b_j + \sum_i a_i\delta_{i+j}=\text{constant},\qquad
       D=\sum_i d_i\ne0.                                           \tag{5}
$$
Indeed the signed sum of $x^2$ is column independent, as is that of $s^2$. In the signed sum of $xs$ the remaining terms, after subtracting $2\sum_i d_i a_i$, are twice the left side. Since $Y^2$ has zero signed sum in each column and $\eta\ne0$, equation (5) follows. In particular a constant triple of signed differences is impossible, since the $b_j$ have different residues modulo three.

**Choosing two columns.** In each column label the four slots of the common list of second coordinates, breaking ties arbitrarily in each cell. Split them by the original bit $\beta$. Every blue edge switches that bit. There are two slots on each side since every slot occurs three times. A designated pair also switches sides. A column is split if the blue matching uses two disjoint pairs of slots only. The two classes in a split column satisfy the argument for the larger binary valuation above. For clarity, each slot pair is joined three times with constant first displacement, hence acts on rows by a translation. If one pair takes equal signs in a row, both classes must have complementary sign counts and a cyclic translation. Starting in the mixed row gives the same two intermediate first coordinates for both classes, which is impossible. The signed second-coordinate difference in each class is therefore $hd_i$ or $hD/3$ as its row translation is trivial or cyclic.

Consequently a split column satisfies
$$
 \delta_{i+j}-(1+h)D/3
   =\big(1+(2-c_j)h/2\big)(d_i-D/3),
$$
where $c_j$ counts its cyclic classes. The factor is a unit at three. Two split columns would make the nonzero centered vector of signed differences an eigenvector of a three-cycle with a rational eigenvalue. Only eigenvalue one is possible over the rationals, and a constant vector with sum zero would vanish. Thus two columns are nonsplit. Translate column labels to make them 0 and 1, in cyclic order. Translate row labels independently so that group 0 has four polygons if such a group exists. If none exists, assign label 0 to a group with zero signed difference if possible and otherwise choose any group. These translations can be implemented by translating the scaled coordinates, keeping the original signs as labels. All differences used below are invariant under such translations.

**Slot patterns.** In either nonsplit column the blue edge multiplicities on the two sides form a two-by-two table with row and column sums three. A zero entry would force a split. Label the two sides $0,1$ and $2,3$. With $t_a$ the value of slot $a$, put
$$
 \kappa_a=(t_a-t_0)/h\pmod3 .
$$
These residues exist since the column values agree modulo three and $v_3(h)=1$. A blue edge preserves $g=i-\kappa_a$, because its displacements satisfy $\Delta t=h\Delta s$. At each $g$ there is one position in each slot. The matching there is one of the two bijections between sides. Both occur, so order the slots on the second side to make $0\mapsto2,1\mapsto3$ the majority bijection.

There are $3^3$ choices of the three remaining residues and three choices for the exceptional $g$. Choose a sign on each of the six first-side positions. The signs on their matched partners are forced. Keep two of each sign per row. Thus there are only $3^4 2^6$ trials before filtering. A designated pair in group 1 or 2 is chosen from opposite sides and opposite signs with equal $x$. Each such group has at least one pair in every cell because only group 0 can have four polygons.

**Linear calculation.** Let $S$ list the five first-coordinate differences from $s_{0,-}$ in order $0+,1-,1+,2-,2+$. Adjoin five variables $T=hS$. Write $S_{0,-}=T_{0,-}=0$. Each blue edge from position $p$ to position $q$ specifies $t_q-t_p=T_q-T_p$, with subscripts on $T$ read from row and sign. The connected slot graph determines all $t_a-t_0$ by three edges, for instance those on the slot pairs $02,03,13$. Impose the equations for all six edges, including repeated slot pairs. It follows that every $x$ in the column, up to a common translation, is a linear form in ten variables.

Add the two chosen pair equalities. In each group form twice $\delta_r$ by subtracting the two negative $x$ values from the sum of the two positive ones. Equate all three forms to their counterparts in the other column. One more comparison is needed. If $\delta_1\delta_2\ne0$, each of these two groups has exactly two polygons, so the mean of the two remaining levels in each cell is its polygon midpoint. The difference of the two midpoints is independent of the column. If $\delta_k=0$ for $k=1$ or 2, then group 0 has four polygons by the labeling rule. Impose that zero and compare the whole cell mean in group 0 with the polygon midpoint in the remaining group. In both cases multiply the difference by four to clear denominators. These comparisons do not use the unknown column translations. If a group has several possible pairs, the enumeration includes the actual designation.

Clear rational equations to primitive integer rows. Every row must annihilate the following vectors modulo the indicated primes.
$$
\begin{array}{c|cc}
 &S&T\\ \hline
 2 &(1,0,1,0,1)&(1,0,1,0,1)\\
 3 &(0,1,1,2,2)&(0,0,0,0,0)
\end{array}
$$
For the first test divide the differences by $2^\beta$ before reducing. All first coordinates have a common lower residue by the existence of a polygon. Scaling by the odd integer $3^\alpha$ leaves these binary differences unchanged. For the second test the scaled row differences have the stated residues and $h$ is divisible by three.

Eliminate with integer row operations and divide by common factors. A pure equation on $S$ is also valid on $T$ and conversely, since $h\ne0$. Eliminate in both block orders to expose pure equations and repeat after adjoining their copies, stopping when the row space stabilizes. Every strict enlargement increases rank. The tests only discard impossible rows. Reducing a linear form modulo the row space preserves its value on every solution. The program combines identical reduced constraints and forms, retaining all possible midpoint choices.

Discard constant $\delta$ triples by (5). The remaining systems have rank nine in the ten variables, as checked by elimination. Set the sole free variable equal to one. A zero value for that variable would give the zero vector, contrary to $d_0\ne0$. Recover $h$ from the first components $T_{0,+}/S_{0,+}$, check all five proportionalities and the two valuations, and normalize the differences by $D$. The test $\sum_r\delta_r/D=1+h$ follows from (1).

**Counts.** Of the 5,184 slot and sign trials, 924 pass the row counts and the initial equation tests. The two columns give 813 and 804 distinct combinations of a reduced system and its signed forms. These counts can depend on the elimination order because the modular tests are necessary conditions only. Joining the two systems leaves 4,255 combinations at the first step and 370 after equating signed differences. The midpoint equations, the zero and nonzero requirements, closure and the exclusion of constant signed differences leave 24 systems counted with multiplicity. After proportionality and valuation tests there are 18 distinct normalized candidates. The implementation checks these counts and the final classes.

**Output and residue test.** In every surviving case the three signed differences have a unique exceptional index $e$. Write $L$ for the common value at the other two indices after division by $D$ and set $K=\delta_e/D-L$. Then (5) reads $b_j=B-Ka_{e-j}$. Since $b_{j+1}-b_j$ and $a_{e-j}-a_{e-j-1}$ both have residue one, $K$ must have residue one. The residue test removes ten candidates. The program checks that the other eight consist of six cases in the first row and two in the second.
$$
\begin{array}{c|ccc}
 h& K & L & \delta_e/D\\ \hline
  3&1&1&2\\
 -3&1&-1&0
\end{array}
$$
In both rows the normalized gaps are $-1,1,1$ in some order. If $k$ has the negative normalized gap, the three row means after subtracting $a_k$ and dividing by $D$ are $-1/3,0,1/3$. The program checks the full list against these identities, including the location of the middle mean.

**Excluding the last two rows.** Translate and divide the first coordinates by $D$ so that $a_k=0$. Translate and divide the second coordinates by the same scale so that $b_j=-a_{e-j}$. The signs stay attached to the original labels. Group $e$ has constant cell mean. Hence neither other group can have four polygons, by the distinct-residue argument applied before the normalization. Both have nonzero signed differences and thus have two polygons. Call them groups $+$ and $-$ for this paragraph, oriented so that their row offsets from the row of group $e$ are $+1$ and $-1$ in the cycle of rows ordered by increasing mean. This ordering is a cyclic ordering in one of the two directions. The means of the three cells in each column are then
$$
\begin{array}{c|rrr}
 \text{row mean in group }e & -1/3 &0&1/3\\ \hline
 \text{cell mean in group }+ &1/3&1/3&-2/3\\
 \text{cell mean in group }- &2/3&-1/3&-1/3
\end{array}
$$
The centered third moment of the column list, computed in either ordinary cell, is $-6L(L-d_i)E_{ij}$ by (2), now in normalized coordinates.

For $h=3$, $L=1$. Each outer column contains a row of gap $1$ in one ordinary group and the middle row of gap $-1$ in the other. Thus the third moment vanishes there and $E_{ij}=0$ in the middle row. The polygon midpoints of the two ordinary groups must be $1/3,-1/3$ respectively. In the central column both ordinary cells therefore have $E_{ij}=0$. In either, subtracting the two first coordinates from the pair and polygon levels gives the centered second-coordinate list $-1/2,-1/2,1/2,1/2$. In the row of mean $-1/3$ the negative member of the designated pair has first coordinate $-5/6$, the least first coordinate in the array, and second coordinate $1/2$, the greatest in the column. A blue edge must increase the first coordinate strictly, so cannot have positive slope in this column.

For $h=-3$, $L=-1$. In each outer column the negative gap forces the third moment to vanish and the other ordinary row now has $E_{ij}=0$. Thus the two polygon midpoints are $-2/3,2/3$. In the central column the two ordinary rows have $E_{ij}=1,-1$ and the same gap $1$. Formula (2) gives opposite nonzero third moments for a single list, a contradiction. This finishes the exclusion.

**Reproduction.** Run `python -B horizontal.py` with Python 3.12 in the entry directory and compare with `horizontal.txt`. The program uses only the standard library and requires assertions. It proves the finite classification used in this section. The two contradictions above and the reduction to nonsplit columns are mathematical steps outside the calculation.

## Exclusion of the diagonal reduction

**Theorem.** Under the stated hypotheses no blue matching has primitive direction proportional to $(1,1)$ modulo three. Together with the preceding exclusions this proves the nonexistence of the array with a coordinate matching.

Suppose to the contrary that $h=V/U$ has residue one. Set $H=1+h$, so $H\equiv2\pmod3$. Use the scaled coordinates and keep the original signs. The quantity $x-Hs$ is constant on a blue edge. In particular the matching preserves the diagonal $q=i-j$. Each diagonal visits every row and every group exactly once. By (1) and the signed second moment as in (5),
$$
 \sum_r\delta_r=H D,\qquad
 \sum_i (a_i\delta_{-i-q}+d_i b_{i-q})=\text{constant in }q.           \tag{6}
$$
In fact $j=i-q$ and $r=2i-q=-i-q$ modulo three. Every group contributes its fixed signed second moment in $x$ to each diagonal, and the signed second moment in $s$ depends only on the row. The signed moment in $xs$ gives (6) after subtracting the row terms.

The gaps $d_i$ cannot all be equal. If they were, the first sum inside the second identity would be constant on cyclic shifts. A nonconstant real triple and its cyclic shifts span the plane of zero-sum triples after subtracting the mean. Indeed a one-dimensional span on that plane would give a real eigenvalue of order dividing three, hence a fixed vector. Applying this to the distinct $a_i$ forces all $\delta_r$ equal. Their value is $Hd_i$, nonzero and different from $d_i$. In either of two groups without four polygons the third moment (2) now forces the same $E_{ij}$ in a fixed column. The two polygon midpoints would then differ by the same difference of row means in every column. Summing over columns forces this difference to vanish, contradicting the distinct row means.

Classify each group by the number of polygons. If two polygons have $\delta_r=0$, their levels agree. Replace their two positions in each cell by a pair. This is valid because the signs are opposite and the row gap has binary valuation $\beta$. Thus every group of type 2 has $\delta_r\ne0$. At most one group has type 4. The all-pair case contradicts (6).

**A useful form of (6).** Suppose one row has gap $B$ and the other two have gap $d\ne B$, and two groups have the same difference $\delta_*$. Translate row and column indices so the exceptional row and the remaining group both have index zero. Translation simply permutes the diagonals. The term of (6) depending on $q$ is now
$$
   (\delta_0-\delta_*)a_{-q}+(B-d)b_{-q}.
$$
It follows that
$$
   b_j=C+K a_j,\qquad K=(\delta_0-\delta_*)/(d-B),\qquad K\equiv1\pmod3.   \tag{7}
$$
The residue follows by division of the difference for indices 1 and 0, both mean differences being units with residue one. If group 0 has constant cell means, then $a_i+K a_{-i}$ is constant. Comparing indices 1 and 2 gives $K=1$. By translating the coordinates separately we can then write $a_0=b_0=0$, $a_1=b_1=P$, $a_2=b_2=-P$.

## Four polygons and two groups of pairs

This case admits a direct proof. Take group 0 to have four polygons. Set $\delta=\delta_0=HD\ne0$. Let the two positive levels have half-gap $f\ge0$ and the two negative levels have half-gap $g\ge0$, independent of the column. The centered second coordinates in the cell of row $i$ in this group are
$$
  (\delta-d_i)/2\pm f,\qquad -(\delta-d_i)/2\pm g .
$$
The other cells in the column consist of pairs. Their second coordinates are centrally symmetric because they can be paired into two equal absolute gaps. Thus the third centered moment $3(\delta-d_i)(f^2-g^2)$ vanishes in every row. Since the $d_i$ are nonconstant, $f=g$. Write $C_0=2f$. The list is now the four independent combinations $\pm(\delta-d_i)/2\pm C_0/2$. The only possible common gaps in a partition into two pairs of equal absolute gap are $|\delta-d_i|$ and $C_0$. The third partition would require $|(\delta-d_i)+C_0|=|(\delta-d_i)-C_0|$, so one term is zero and the resulting gap is already listed. Consequently
$$
                 |d_j|\in\{|\delta-d_i|,C_0\}\quad(j\ne i).          \tag{8}
$$

If at least two gap magnitudes differ from $C_0$, then for each of those rows $i$ the common magnitude away from $C_0$ equals $|\delta-d_i|$. Indeed one can compare both exceptional magnitudes in the third row. As $\delta\ne0$, each exceptional signed gap is $\delta/2$. Applying (8) in the third row gives $\delta/2$ or $3\delta/2$ there. The first is constant, the second gives $H=2/5\equiv1\pmod3$, impossible.

If exactly one gap magnitude differs from $C_0$, the other two signed gaps agree. Otherwise they are opposites, and the two equalities for the exceptional magnitude in (8) would force $\delta=0$. If all three magnitudes equal $C_0$, two signed gaps agree by counting. In either case write the gaps as $B,d,d$, where $B\ne d$. Equation (7) and the constant means of group 0 give the symmetric row and column means there and $\delta=d-B$. Also $C_0=|d|$ and
$$
                 H=(d-B)/(2d+B).
$$

Consider diagonal zero. In the two ordinary cells the centered list has the form $\pm d/2\pm B/2$ up to signs. Pairing with signed gap $d$ makes the positive second coordinates $-d/2\pm B/2$ relative to their column means. This also holds when $|B|=|d|$, since the two middle entries then coincide. In the exceptional cell the positive second coordinates are $(\delta-B)/2\pm d/2$. Hence the six positive values of $x-Hs=t-hs$ are
$$
       Hd\pm d/2,\qquad -Hd/2\pm W\pm B/2,\qquad W=(1-h)P,
$$
with independent signs in the second list. The negative values are the negatives of these as a multiset. By the matching, the positive list must therefore split into three opposite pairs, including any zero values in pairs. The first two cannot pair together since $Hd\ne0$. Two of the last four must pair together. Their possible sums require $Hd=\pm B$ or $Hd=\pm2W$.

In the first alternative put $w=B/d$. Substitution of $w=H$ or $w=-H$ gives $H^2+3H-1=0$ or $H^2-H+1=0$, with no rational root. In the other alternative the two remaining values from the last four are $-Hd\pm B/2$. Pairing with the first two requires $|B|=|d|$. Then $B=-d$, $H=2$, $h=1$ and $W=0$, contradicting $Hd=\pm2W$. This excludes type $(4,0,0)$.

## A finite reduction modulo nine and twenty-seven

Translate and rescale the coordinates by units at three so that $a_0=b_0=0$ and $a_1=1$. Specifically subtract $a_0,b_0$ and divide both coordinates by the old $a_1-a_0$, which has residue one. Retain the original labels and signs. The row and column residues are unchanged. Every $d_i$ and $\delta_r$ is divisible by three. The three nonzero row gaps retain a common binary valuation because they were rescaled by one rational factor. After a cyclic group relabeling the six shapes in the table below exhaust the remaining cases. The normalization is performed after relabeling.

**Tables of levels.** For a cell of mean $c=a_i+b_j$, the following lists place the two positive positions first. Each expression is computed modulo $n=9$ or 27. All divisions are by units at three.
$$
\begin{array}{c|l}
 \text{type}& \text{levels of }x\\ \hline
 0 & c+w,\ c-w,\ c+w,\ c-w\\
 2 & M_r+\delta_r,\ 2c-M_r,\ M_r-\delta_r,\ 2c-M_r\\
 4 & c+\delta_r/2\pm f,\ c-\delta_r/2\pm g
\end{array}
$$
In type 0 the offset is local to the cell. In type 2 the midpoint $M_r$ is common to its group and has residue $r$. In type 4 the mean and both offsets must be common to all three cells. Every offset is divisible by three. These lists are forced by the pair and polygon definitions and the mean. An offset in type 0 or 4 may be negated by permuting positions within signs. Thus at nine one need only try 0 and 3 for these offsets.

Try the three lifts modulo nine of each of $a_2,b_1,b_2,d_0,d_1,d_2,H$ from the prescribed residues. For each group form the three cell lists above. Subtracting $a_i\pm d_i/2$ in sign order gives the second-coordinate multiset in each cell. Require these three column multisets to agree across the three groups. Require the first identity in (6) and equality of the positive and negative multisets of $x-Hs$ over the whole array. These are necessary conditions. If any $d_i$ or $\delta_r$ is nonzero modulo nine, try all lifts of that whole record to 27. Lift every free coordinate, midpoint, signed difference and offset by adding $0,9,18$ to its chosen representative. If necessary exchange slots first to use the selected offset sign modulo nine. Reapply the same tests. No such record lifts.

**Exact use of the zero residues.** In the remaining records all $d_i$ and $\delta_r$ vanish modulo nine. For the three shapes without a group of type 4, partition the array by the residue of $x-Hs$ modulo nine. This is a union of whole blue edges in each class, so the signed sum of this quantity in that class vanishes as a rational number. In a cell each designated pair belongs to one class and contributes $-Hd_i$. The two polygon positions in a type 2 cell also lie together in a class and contribute $2\delta_r-Hd_i$. Thus these are exact linear equations in the three $Hd_i$ and the $2\delta_r$ for type 2 groups.

Reduce over the rationals and clear denominators. A pure relation on the first three unknowns with odd coefficient sum is impossible. Divide out the common nonzero $H$ and the common binary scale of the gaps and reduce modulo two. A forced zero at a type 2 group is impossible by our reclassification. In each surviving system the solution space is one-dimensional. Dividing its first three entries by their sum gives a permutation of $(-1,1,1)$. Each remaining entry divided by that same sum is $2/m$, where $m$ is the number of type 2 groups.

For the three shapes containing type 4 the program checks directly that in every cell the positive and negative level lists agree modulo nine and each contains two distinct residues. No linear elimination is needed in those rows.

$$
\begin{array}{c|r|rrrrr}
 \text{shape}&\text{records}&\text{no lift}&\text{odd}&\text{zero}&\text{two gaps}&\text{split}\\ \hline
 (2,0,0)&243&0&240&0&3&0\\
 (0,2,2)&129&12&108&0&9&0\\
 (2,2,2)&99&18&72&9&0&0\\
 (4,0,2)&9&0&0&0&0&9\\
 (4,2,0)&9&0&0&0&0&9\\
 (4,2,2)&9&0&0&0&0&9
\end{array}
$$
The last five columns are disjoint. The last two require the exact arguments below. In particular no conclusion about arbitrarily high valuations is inferred from the absence of a nonzero residue at one fixed modulus.

## Resolving the last two columns of the table

**Two signed gaps.** In either remaining case without a four-polygon group write the gaps as $-d,d,d$ and hence $D=d$. A group with only pairs makes every column list centrally symmetric. By (2), in every type 2 cell one must have $E_{ij}=0$ or $\delta_r=d_i$. Relabel as in (7). Translate so that $a_0=b_0=0$ and write $a_1=P$, $a_2=Q$. Thus $b_j=K a_j$.

With just one type 2 group its difference is $\delta_0=Hd$, so $K=H/2$. The possibility $\delta_0=d$ gives $h=0$. If $\delta_0=-d$, the two regular rows of this group have $E=0$, so $P+KQ=Q+KP$. This is impossible since $K=-1/2$ and $P\ne Q$. In all other cases every cell of group 0 has $E=0$. The constant means give $K=1$, $H=2$. At row 0 the centered second coordinates in this group are then $\pm5d/2,\pm d/2$. They cannot be paired with common gap $|d|$, since $5d/2$ has no partner at this distance. The other groups require such a pairing.

With two type 2 groups we have $\delta_1=\delta_2=Hd/2$. Unless this equals $d$ or $-d$, both groups have constant means, impossible. The latter value gives $H=-2$, which has residue one. Thus $H=2$, $K=-1/2$ and $\delta_1=\delta_2=d$. At row 0 the two midpoint errors vanish, so $M_1=-P/2$ and $M_2=-Q/2$. In column 0 the two ordinary cells have gaps $d$ and errors $3P/2$ and $3Q/2$. Their centered second-coordinate lists have the form $\pm E\pm d/2$ with independent signs. Comparing second moments gives $P^2=Q^2$ and hence $Q=-P$. In column 1, group 2 now has $E=(P+Q)/2=0$ and gap $d$, so its centered list consists of $\pm d/2$ twice each. Group 1 in the same column has $E=0$ and gap $-d$, giving $\pm3d/2,\pm d/2$. The two lists differ.

**Two residue classes in every cell.** Group 0 has four polygons. Its levels split modulo nine into two classes, each with one position of each sign. The difference in their means has nonzero absolute value $G$, independent of the column. Passing to second coordinates subtracts $a_i$ from both class means and preserves this absolute difference. In any column the second coordinates have exactly two residue classes, so the common column list gives the same $G$ in each cell. Here we used $d_i\equiv0\pmod9$.

In any type 2 cell the two classes consist respectively of both polygon positions and the designated pair. Their second-coordinate means differ by $2E_{ij}$ up to sign. Consequently $|2E_{ij}|=G>0$ in every type 2 cell. If there is a type 0 group, every third moment vanishes, forcing all three gaps to equal the same nonzero difference of the type 2 group. This was excluded after (6).

It remains to consider type $(4,2,2)$. For any list of four numbers take the three absolute differences between the means of two complementary pairs. The three partitions give an unordered multiset with multiplicity. In a type 2 cell this multiset for the second coordinates is
$$
               \{|\delta_r|,\ |\delta_r-d_i|,\ |2E_{ij}|\}.
$$
Indeed the three partitions separate the two signs, the two kinds of positions, or the two diagonals in the resulting two-by-two array. Subtracting the corresponding first coordinates gives the displayed values. Remove one occurrence of $G$ from both lists in each column. If $|\delta_1|\ne|\delta_2|$, we obtain $|\delta_1-d_i|=|\delta_2|$ and $|\delta_2-d_i|=|\delta_1|$ for every row, since both groups visit every row. Subtracting the squared equalities gives $d_i=\delta_1+\delta_2$ throughout.

If $\delta_2=-\delta_1$, the remaining comparisons give $\sum_i(\delta_1-d_i)^2=\sum_i(\delta_1+d_i)^2$, contrary to $\delta_1 D\ne0$. Hence $\delta_2=\delta_1=\delta\ne0$, and $|\delta-d_i|$ is constant by comparison at consecutive rows. This constant is positive since the gaps are nonconstant.

Since group 0 has constant cell means, $b_j=C-a_{-j}$. Apart from the common $C$, the two ordinary groups therefore have cell means given by the cyclic differences $a_{i+1}-a_i$ and their negatives as multisets. These differences are not all equal, since they sum to zero and the row means are distinct. Each of the two groups takes exactly two mean values separated by $G$. Its polygon midpoint is halfway between them because all its errors have magnitude $G/2$. The two triples of errors are consequently negatives of one another as multisets. Their products are opposite and nonzero. Multiplying (2) over the three columns in each group now gives opposite nonzero values for the product of the same three column moments. This final contradiction excludes the diagonal direction.

**Reproduction.** Run `python -B diagonal.py` with Python 3.12 and compare with `diagonal.txt`. The calculation requires assertions and uses only integer and rational arithmetic. It checks the table, including the one-dimensional systems, the two sign patterns and every attempted lift. No floating-point test is used.

**Parallel coordinate directions and scope.** The argument treats a red matching fixing $s$ and a blue matching with $U(U+V)\ne0$. By exchanging $s,t$ it also covers a red matching fixing $t$ if $V(U+V)\ne0$. If both matchings fix $s$, and their second displacements have two distinct fixed binary valuations, that additional case is impossible as well. Each first-coordinate value has exactly six occurrences by the row argument. On these six positions the matching of smaller valuation switches the corresponding bit of the second coordinate and hence gives three of each bit. The matching of larger valuation preserves this bit and would have to pair each set of three internally. The same reasoning applies with the coordinates exchanged. No exclusion of parallel coordinate matchings at the same binary level is asserted. Two noncoordinate directions remain outside this theorem.

[Integer elimination](horizontal.py) / [Expected counts](horizontal.txt) / [Residue calculation](diagonal.py) / [Expected table](diagonal.txt)

[Related six-crossing bound](Coordinate-lines.md) / [Statement and sources](README.md)

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

[Directions manuscript](Directions.pdf) / [TeX source](Directions.tex)

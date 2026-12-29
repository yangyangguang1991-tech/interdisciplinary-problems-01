# A row crossing and a difference-diagonal crossing cannot coexist

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](README.md) / [Paper](Diagonal.pdf) / [TeX](Diagonal.tex) / [Sources](references.md)

## Statement

In a three-by-three array, cell $(i,j)$ contains four labeled integer points $(s,t)$ with $s\equiv i$ and $t\equiv j$ modulo three. The multiset of first coordinates in a cell depends only on $i$, and that of second coordinates only on $j$. Repetitions are allowed. Write $x=s+t$. In each group $i+j=g$ modulo three there is a partition into pieces of constant $x$. Each piece is either a pair within one cell or a triple with one point from each of the three cells. For a fixed nonnegative integer $\beta$, assume that the pairs have $v_2(\Delta s)=\beta$ and that the three first coordinates in each triple agree modulo $2^{\beta+1}$.

**Theorem.** There are no two perfect matchings $A,B$ of the 36 points satisfying all the following conditions.


**First matching.** Every $A$ edge stays in a row and changes columns. Its differences satisfy $\Delta s=\rho\Delta t$, where $\rho$ is a fixed nonzero rational.

**Second matching.** Every $B$ edge stays on a difference diagonal $i-j$ modulo three and changes cells. Its differences satisfy $\Delta t=\sigma\Delta s$, where $\sigma$ is a fixed nonzero rational.

**Valuations.** The valuation $v_2(\Delta s)$ is constant on $A$ and constant on $B$. The two constants may differ.

Since each slope is fixed, constancy of the valuation of the second-coordinate gap would be equivalent in either matching. The argument uses three ternary digits of the coordinates and one binary digit. The position of that binary digit is allowed to depend on the array. The finite part is reproducible from the [program](diagonal.cjs) and [transcript](diagonal.txt). No bound is placed on the coordinates or on the slopes.

## First-coordinate slots and the first two ternary digits

The two slope conditions force $v_3(\rho)\ge1$ and $\sigma\equiv1\pmod3$. In particular both slopes are integral at three. Write $P_i,Q_j$ for the means of the four first and four second coordinates in a cell. We may suppose that
$$
P_i\equiv i,\qquad Q_j\equiv (1+3u)j\pmod9,\qquad u\in\{0,1,2\}.
$$
Indeed, translation of all first coordinates by an integer $w$, with reindexing of rows, adds $w$ to $\sum_iP_i/3$, which is integral at three. Choose $w$ to make this quantity one modulo three. A further translation by a multiple of three sets $P_0\equiv0\pmod9$. Thus $P_i\equiv i+3p_i$ with $p_0=0$ and $p_1+p_2=0$ modulo three. Consequently $P_i\equiv(1+3p_1)i\pmod9$. Repeat for $Q_j$, then multiply both coordinates by an odd integer congruent to $1-3p_1$ modulo nine. Independent translations merely permute the indexed groups and diagonals. The common odd multiplier preserves all binary assumptions.

Define
$$
d=\rho/3\bmod3,\quad e=(\sigma-1)/3\bmod3,\qquad
y=(s-P_i)/3\bmod3,\quad z=(t-Q_j)/3\bmod3.
$$
Use $0,1,-1$ for $d$, and $0,1,2$ for array indices and for $u,e$. The four values of $y$ sum to zero modulo three, as do those of $z$. The full list of unordered possibilities for $z$ follows from the difference of the multiplicities of $1,2$ being a multiple of three. In program order the lists are
$$
(0,0,0,0),\quad (1,1,2,2),\quad (0,0,1,2),\quad
(0,1,1,1),\quad(0,2,2,2).
$$

Orient $A$ from column $j$ to $j+1$, with indices read cyclically. There are two edges between any two cells of the row, because the three degrees are four and loops are excluded. Thus each cell has two outgoing and two incoming points. Give each occurrence of a first coordinate in a row multiset a separate slot. In each cell use any bijection of points with slots matching the first coordinates. The induced graph of $A$ on the four slots has degree three everywhere, from the three occurrences of each slot. It has no loops since $\Delta t$ is nonzero and $\rho\ne0$.

If $d\ne0$, each edge increases $y$ by $d$ modulo three. No residue occurs on more than two slots, since all edges at such slots have a different residue at the other endpoint. The centered lists left are $(d,d,-d,-d)$ and $(-d,0,0,d)$. In the first case the two $d$ slots are always outgoing. In the second case the two zero slots of total degree six meet all six edges. Hence $-d$ always moves to zero, and zero to $d$. Each cell has one incoming and one outgoing zero slot.

Suppose $d=0$ and put $\ell=v_3(\rho)$. A connected slot graph makes all first coordinates congruent modulo $3^\ell$, hence $y=0$ throughout. At the finer scale $(s-P_i)/3^\ell$ the previous argument applies with increment $\rho/3^\ell\bmod3$. A disconnected graph consists of two disjoint pairs each joined by three parallel edges. A pair has constant orientation since every directed gap divided by $3^\ell$ has the same nonzero residue modulo three. Each pair has a common $y$, and the two $y$ values sum to zero. These facts give the following exhaustive table. Positions $0,1$ are outgoing and $2,3$ incoming.

| Type | Condition | Ordered $y$ | Roles |
| --- | --- | --- | --- |
| M | $d\ne0$ | $(d,d,-d,-d)$ | Fixed outgoing and incoming slots |
| S | $d\ne0$ | $(-d,0,0,d)$ | Fixed outer slots |
| H | $d=0$ | $(0,0,0,0)$ | Fixed outgoing and incoming slots |
| K | $d=0$ | $(0,0,0,0)$ | Fixed outer slots |
| D | $d=0$ | $(1,-1,1,-1)$ | Two fixed directed pairs |

In S and K positions $0,1$ move to $2,3$ respectively in the next cell. In D the same order holds and each of the two actual first-coordinate differences is constant along the row.

## Row tests

Let $s_{j,k},t_{j,k},z_{j,k}$ denote the values at position $k$ in column $j$ of one row. Define
$$
A_j=(t_{j,2}+t_{j,3}-t_{j,0}-t_{j,1})/4
$$
and $a_j$ by the same expression in $s$. The average of the two edge equations from $j$ to $j+1$ gives
$$
Q_{j+1}-Q_j+A_{j+1}+A_j=(a_{j+1}+a_j)/\rho.
$$
Thus
$$
A_j=a_j/\rho+R_j,\qquad R_j=Q_{j+2}-Q_{j+1}.
$$
Indeed $R_j+R_{j+1}=Q_j-Q_{j+1}$, and the homogeneous system $b_j+b_{j+1}=0$ has only the zero solution on a three-cycle.

For M or H the $a_j$ are constant, and $R_j$ modulo nine is $1+3u,-2-6u,1+3u$ for $j=0,1,2$. Since $4\equiv1\pmod3$, we obtain the following residue independent of $j$.
$$
z_{j,2}+z_{j,3}-z_{j,0}-z_{j,1}+{\bf1}_{j=1}\pmod3.
$$

For S or K write the four first coordinates as $L,U_j^-,U_j^+,F$, with $U_j^-+U_j^+=W$ constant. Subtract the second outgoing edge equation from the first in the form $\Delta t=\Delta s/\rho$. The first-coordinate numerator is
$$
W-L-F+U_{j+1}^+-U_j^+=W-L-F+2(a_{j+1}-a_j).
$$
The second-coordinate side is
$$
2(A_{j+1}-A_j)-2(t_{j+1,3}-Q_{j+1}+t_{j,0}-Q_j).
$$
Combining yields
$$
t_{j+1,3}-Q_{j+1}+t_{j,0}-Q_j
=R_{j+1}-R_j-(W-L-F)/(2\rho).
$$
Now $R_{j+1}-R_j=\sum_k Q_k-3Q_{j+2}$. Subtracting the identities for two indices cancels the constant and allows division by three. Hence
$$
z_{j,0}+z_{j+1,3}+j\pmod3
$$
is independent of $j$.

For D the second-coordinate difference for each fixed directed pair is constant. Substituting the formulas for $Q_j$ shows that for each $k=0,1$,
$$
z_{j+1,k+2}-z_{j,k}-{\bf1}_{j=2}\pmod3
$$
is independent of $j$. The indicator accounts for wrapping from column two to zero.

## Two tests across the array

For each modulus $M=9,27$, compute the following necessary conditions.

1. For each group $g$ the set of residues of $x$ modulo $M$ of odd multiplicity is identical in its three cells. A pair contributes an even number and a triple contributes once to each cell.
2. The $B$ projection $t-\sigma s$ is constant along an edge. Its residue modulo three determines $j-i$, so a given projected residue modulo $M$ belongs to just one diagonal. For each such residue, let $q_i$ count occurrences in row $i$ on that diagonal. Necessarily
$$
q_0+q_1+q_2\ \text{is even},\qquad
2\max_i q_i\le q_0+q_1+q_2.
$$
Indeed all occurrences must be paired with occurrences in a different row. Call this condition on three counts the pairing test. The corresponding $A$ projection is $s-\rho t$, with the test across columns in a row.

At modulus nine, take each of $d=1,-1,0$, every ordered choice of three column lists for $z$, and each $u=0,1,2$. For one row, try each applicable row type and every assignment of its three $z$ lists to the four local positions in each cell. Apply the row test, then retain only the row type and the three cell multisets of $(y,z)$, without repeats of this information. All later tests allow arbitrary slot assignments compatible with these multisets. Group the rows by their three odd-multiplicity sets in group order, using $x\equiv i+(1+3u)j+3(y+z)\pmod9$. Combine three rows exactly when their keys agree. For each combination test all three $e$ using $\sigma\equiv1+3e\pmod9$. This gives the following counts.

| $d$ | Common odd-multiplicity sets | Profiles after the diagonal test, including $e$ |
| --- | ---: | ---: |
| $1$ | 312 | 8 |
| $-1$ | 380 | 12 |
| $0$ | 156 | 2 |

## A third ternary digit

For each profile represent $y,z$ by $0,1,2$ and order the four points of each cell by $3y+z$. Lift the data to residues modulo 27 as
$$
s=i+3y+9v,\quad t=(1+3u)j+3z+9w,\qquad
\rho\equiv3d+9h,\quad\sigma\equiv1+3e+9f,
$$
where $v,w,h,f$ range over $0,1,2$. The slope digits $h,f$ are global. For a first-coordinate lift choose the four digits in column zero of a row, then choose all permutations to the other two columns preserving $y$. The same procedure in a column, starting at row zero and preserving $z$, gives the second-coordinate lifts. Keep each distinct digit array once for that line.

There are two harmless normalizations. Set $v=0$ at the first point of cell $(0,0)$ by translating $s$ by a multiple of nine. Sort $v$ within each set of identical $(y,z)$ in every cell. At the first point this keeps a zero, because the digits are nonnegative. Now translate $t$ by a multiple of nine to set $w=0$ at the resulting first point of $(0,0)$. The ordering of tied labels has no prescribed meaning. Neither translation changes any two-digit data.

For each $h$ test the $A$ projection of each lifted row. Only $t$ modulo nine is needed because $3\mid\rho$ in the local ring at three. For a D row use the more specific requirement below, which implies the projection test. For each $y=1,2$ choose one of the two occurrences in each cell as outgoing, the other as incoming. All outgoing $s$ residues modulo 27 must be the same, and all incoming ones must be the same. The three gaps from outgoing in column $j$ to incoming in $j+1$ must have constant $\Delta t$ modulo nine, and $\Delta s=\rho\Delta t$ must hold modulo 27. These are necessary because the actual first-coordinate slots of a directed pair are fixed.

Combine three surviving first-coordinate rows. For each column separately group its possible second-coordinate lifts by the three odd-multiplicity sets modulo 27. Take a lift of each column with the same key, then try all $f$ in the diagonal test modulo 27. The program represents the odd-multiplicity sets by toggling one bit per residue. For group $g$ the index within its block is $(x-g)/3$ modulo $M/3$. The three blocks together use at most 27 bits.

## A binary obstruction

Let $\alpha,\gamma$ denote the common first-coordinate valuations in $A,B$, respectively. Take
$$
m=\min(\alpha,\gamma,\beta)
$$
and color a point by digit $m$ of $s$ in base two, using its residue modulo $2^{m+1}$. On each of the three kinds of pairs the colors are opposite exactly when the corresponding valuation is $m$. On a triple the colors coincide. Hence there are seven possible nonempty sets of pair types with opposite colors. This argument also covers the possibility that no equal-sum pair occurs. If $\beta$ is then uniquely minimal, the opposite-color requirement on those pairs is vacuous.

For each projected residue of a matching modulo 27, separate its three counts into vectors $q,r$, one per color. In the same-color case both vectors must pass the pairing test. In the opposite-color case, writing $|q|=\sum_i q_i$, we require
$$
|q|=|r|,\qquad q_i+r_i\le |q|\quad\text{for every }i.
$$
Indeed each edge uses one of each color and at most one point of a given cell. For an $x$ residue modulo 27 define $q,r$ on its three cells analogously. If equal-sum pairs have the same color, each vector must have constant parity across the cells. If such pairs have opposite colors, $q_i-r_i$ must be independent of $i$, because a pair cancels and a triple contributes the same signed unit in each cell.

The row coloring enumeration uses the fact that the color belongs to a first-coordinate slot. In an ordinary row choose the four colors of column zero, and try every permutation of slots into columns one and two preserving $s$ modulo 27. Keep all resulting 12-bit masks passing the colored $A$ test. In a D row repeat the directed-pair test now requiring the three $\Delta t$ residues to agree modulo 27. For each directed pair color all three source occurrences alike and all three target occurrences alike, with the prescribed relation between the two colors. This also handles coinciding source and target residues modulo 27, since the two slots remain separate.

For each choice of relation on $A$, combine the masks of the three rows, taking the first point to have color zero. Complementing all colors preserves every tested relation, so this restriction loses no possibility. Try both relations on $B$ and on the equal-sum pairs subject to the nonempty-set condition. Apply the colored diagonal and equal-sum tests above.

| Enumerated objects | Count |
| --- | ---: |
| Profiles with $h$ and three first-coordinate row lifts | 15,822 |
| With three second-coordinate column lifts giving common parity sets | 50,919 |
| With a digit $f$ satisfying the diagonal pairing test | 222 |
| Admitting any of the seven color relations | 0 |

Each count includes all the choices on preceding lines. The tests retain every realization, since they follow from the actual slots, projections and the indicated binary digit. They do not require that a matching found at one modulus be fixed when testing another. The zero in the final line therefore proves the theorem.

## Reproduction

Run `node diagonal.cjs` in this directory. The program uses integer operations on small numbers, needs no libraries or data files and was tested with Node.js 24.12.0. The [transcript](diagonal.txt) gives the four lift counts for every profile. The three column digits are zero-based indices into the five displayed column lists, and the three letters are the row types. Profiles can share these labels while differing in the cell multisets.

The argument is specific to full crossings. It makes no assertion about matchings with within-cell edges.

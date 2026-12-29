# Excluding two nonparallel matchings with a common preserved axis

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162)

[Paper](Common-axis.pdf) / [TeX](Common-axis.tex) / [Unequal binary levels](Rows.md) / [Equal binary levels](Levels.md) / [Exact calculation](mixed_rows.py) / [Output](mixed_rows.txt)

## Statement

Take a three by three array of four labelled points per cell, with integral coordinates $(s,t)$ reducing to the cell indices $(i,j)$ modulo three. In each cell the first-coordinate multiset depends only on its row and the second-coordinate multiset only on its column. Partition the labels in each group of constant $i+j$ modulo three into pairs in one cell and triangles with one label in each cell of the group. Require $s+t$ to be constant in each piece. Repetitions of points are allowed.

**Theorem.** Suppose two perfect matchings have nonparallel integral steps, with each displacement an odd multiple of its corresponding step. Assume both coordinates and the coordinate sum of each step are nonzero. Then the matchings cannot both preserve the rows. They cannot both preserve the columns either.

The argument assumes that the matchings have a common preserved axis. The result does not classify all arrays at arity thirty-six.

## Reduction to two rows

Suppose both matchings preserve the rows. The proof for unequal first-coordinate binary levels excludes that case. The proof for equal binary levels, including its calculation modulo nine, gives the following facts. We use the slopes $\lambda,\mu$ in the $(s,t)$ plane and set
$$
 r=\mu/\lambda,\qquad d=1/\lambda.
$$
Both are rational and $r\ne1$. Modulo three we have $r\equiv1$ and $d\equiv0$. All rational reductions below use denominators prime to three.

Every row has the same list $T$ of twelve second coordinates. The Laurent polynomial $P$ of the sums $s+t$ in characteristic two is common and nonzero. Its image modulo $X^9-1$ is zero. At least two rows are mixed, meaning that both matchings use both distinct absolute first-coordinate gaps. In each such row the four first coordinates per cell are $C\pm u,C\pm v$, all distinct, where $C$ is its first-coordinate mean and reduces to the row index. The matchings form three alternating quadrilaterals.

Put $U=\lambda u,\ V=\lambda v$ and
$$
 m=(U+V)/2,\qquad n=(U-V)/2.
$$
In a mixed row $m,n,m+n,m-n$ are nonzero and integral at three. The centres $F_z$ of the second-coordinate lists of the three quadrilaterals are indexed by their residues $z=0,1,2$. Choose signs of the widths so that the exceptional matching of the two signs occurs in just one quadrilateral, indexed by $h$. The coordinate formulas in the equal-level proof give the following four points for each $z$, where $x,y$ range independently over $-1,1$.
$$
 s-C=d(xm+yn),\qquad
 t=F_z+
 \begin{cases}
 xm+yrn,&z=h,\\
 xrm+yn,&z\ne h .
 \end{cases}                                                     \tag{1}
$$
Indeed the two ordinary offsets for the second coordinates over $C+u,C+v$ are $rm+n,rm-n$ respectively. In the exceptional quadrilateral they are $m+rn,m-rn$. Exchanging either sign in (1) permits negating the corresponding width throughout a row.

Each mixed row must contain an exact collision between two sums $s+t$. Otherwise the common $P$ would have twelve terms and every row would have the same full list of sums. Subtracting the mean of $T$ would make all three first-coordinate means equal, impossible. Within a quadrilateral a collision is possible only between opposite vertices. In fact changing just one sign changes a sum by a nonzero multiple of $1+d$ or $r+d$, both nonzero by the hypotheses.

## Normalization

At most one mixed row can have $m,n$ both divisible by three. In such a row the three quadrilaterals are internal to cells by (1). Each cell has a nonzero sum polynomial modulo two, since up to a monomial it is a product of two binomials with nonzero increments. Its centre of reflection is $C+d_j$, where $d_j$ is the second-coordinate mean of column $j$. The polynomial is common to the three cells of its group by cancellation of pairs. A nonzero finite Laurent polynomial has at most one centre of reflection, the midpoint of its extreme exponents. Two such rows would have equal sums of the three centres, forcing equal $C$.

Choose a first mixed row with at least one unit width and a second, distinct mixed row. By exchanging the matchings on both rows if necessary, make $m$ a unit in the first. In (1) this exchange replaces
$$
 (r,d,m,n,x,y)\quad\text{by}\quad (1/r,d/r,rn,rm,y,x).
$$
It preserves the exceptional index. Subtract the first exceptional centre from all second coordinates. This permutes column residues and translates all sums by the same amount. The translation is integral at three. If necessary negate both coordinates throughout the array so that the second exceptional index is zero or one. These normalizations preserve equality of the two lists $T$, parity cancellation modulo nine, and all collisions. In using reflection arguments for rational exponents, one may clear a common denominator. Finally change width signs separately so each width reduces to zero or one modulo three. The first row now has exceptional index zero, widths of residues $(1,j)$ with $j=0,1$, and centres $0,F_1,F_2$. The second has exceptional index $h=0,1$, four possible width residue pairs and three centres with prescribed residues.

## Finite reduction of the permutations

A bijection witnessing equality of $T$ assigns to each of the twelve positions of the second row an index in the first row. Keep repeated positions distinct. Each residue occurs four times, so for fixed residue choices there are $(4!)^3$ possible bijections. There are $2\cdot4\cdot2=16$ residue and exceptional-index choices, giving 221,184 labelled possibilities before using modulus nine.

For each common pair $r\in\{1,4,7\},d\in\{0,3,6\}$ modulo nine, enumerate all first and second models in (1) modulo nine with the specified residues. Keep a row only if the twelve sums minus $C$ have even multiplicity at each residue modulo nine and there is a collision modulo nine between different quadrilaterals or between opposite vertices. Match the two lists of second coordinates exactly modulo nine, allowing every bijection of the labels over each value. Retain the union of the resulting pairs $(h,p)$, where $p$ is the bijection. The exact test below depends only on $(h,p)$, so one may forget the modular witnesses. The calculation gives 34,239 bijections for $h=0$ and 26,304 for $h=1$.

## Seven linear equations

Write the first list in (1) as linear forms in $(F_1,F_2,m,n)$ with coefficients in $\mathbb Z[r]$. Now arrange these forms on the second row according to $p$. List its quadrilaterals in cyclic order beginning at $h$, numbering them $j=0,1,2$. In each write $a_j,b_j,c_j,e_j$ for the assigned forms in sign order $--,-+,+-,++$. Put
$$
 X_j=c_j-a_j,\qquad Y_j=b_j-a_j,\qquad G_j=a_j+e_j .
$$
The required equations are
$$
 \begin{aligned}
 a_j+e_j-b_j-c_j&=0\qquad (0\le j\le2),\\
 X_1-X_2=Y_1-Y_2&=0,\\
 X_1-rX_0=Y_0-rY_1&=0 .
 \end{aligned}                                                   \tag{2}
$$
Here $X_0,Y_1$ are twice the second row's widths $m',n'$, and $G_j$ is twice the centre of its quadrilateral $j$. We use these equations only as necessary conditions.

A full-rank system forces all four parameters to vanish. In lower rank, each of the following implications from (2) also rules out the permutation.

1. A width or the sum or difference of the two widths vanishes in either row. This is excluded by distinctness of the four first coordinates.
2. Both $F_1+F_2=0$ and $G_1+G_2=2G_0$ hold. In each row the ordinary centres then reflect about the exceptional centre. By (1) the list of sums is symmetric about $C$ plus the exceptional centre. The latter centre equals the common mean of $T$. The common nonzero parity polynomial would have two different centres.
3. The exceptional indices agree, the three centres agree in order, $m'=\pm m$ and $n'=\pm n$. The two rows then agree up to a nonzero translation of the first coordinates. The common finite nonzero polynomial $P$ cannot be invariant under this translation.

## Certifying all rational ratios

Every square minor in (2) has degree at most four in $r$, also after adjoining any of the linear tests above. To see this, only the two width columns can supply a factor of $r$ in the original position forms. Each of the last two equations of (2) may add at most one further factor of $r$. Expand a determinant by permutations. Each product uses each column and row at most once.

At the auxiliary value $r=17$, select independent rows and pivot columns by integer elimination, giving a nonzero minor $D$ of size $k$. An empty minor has determinant one. If $k=4$, any ratio for which $D$ is nonzero gives full rank. Otherwise the program finds one fixed list of test forms from cases 1 to 3 which lies in the span of the selected rows at five distinct integer values where $D$ is nonzero. The same list is used at all five values, including the same signs in case 3. These evaluations are algebraic tests and need not themselves satisfy the residue constraints. For each tested form all minors of size $k+1$ of the selected rows augmented by that form vanish at the five points. By the degree bound they vanish identically. Consequently, for every rational $r$ with $D(r)\ne0$, the selected rows imply the specified obstruction.

It remains to check the roots of $D$. The code interpolates its integer coefficients from its values at $0,1,-1,2,-2$ and verifies all five evaluations. Strip powers of the variable since $r\ne0$. For a root $r=u/v$ in lowest terms with $v>0$, $u$ divides the nonzero constant coefficient and $v$ divides the leading coefficient. Keep only roots with $u,v$ prime to three, $u\equiv v$ modulo three and $u\ne v$. At each such root the program repeats exact elimination on all seven equations and checks the same list of possible obstructions. The program scales the original position forms by $v$ and additionally clears $v$ in each of the last two equations. Thus all arithmetic is integral. No size bound on a numerator or denominator is assumed.

The table counts each pair $(h,p)$ once in the first column and each triple $(h,p,r)$ with an admissible rational root of the selected minor once in the second. A root of the selected minor can still give full rank when all rows are included. When obstructions overlap the first applicable one is recorded.
$$
 \begin{array}{l|rr}
 \text{Reason for exclusion}&D\ne0&D=0\\ \hline
 \text{Full rank}&47926&672\\
 \text{Degenerate widths}&12066&35012\\
 \text{Two reflected rows}&99&96\\
 \text{Identical rows up to translation}&452&44\\ \hline
 \text{Total}&60543&35824
 \end{array}
$$
No mixed pair survives. This contradicts the existence of two mixed rows. Swapping $s,t$ and interchanging the two cell indices proves the assertion for columns because all hypotheses are preserved.

## Reproduction and scope

Run **python -B levels.py**, **python -B lift.py** and **python -B mixed_rows.py** in this directory with Python 3.11 or later and assertions enabled. Only the standard library is needed. Compare the three outputs with **levels.txt**, **lift.txt** and **mixed_rows.txt**, respectively. The first program treats the rational reflection case and the second establishes the modulus-nine input by lifting to modulus 27. The third tests all surviving position correspondences. In its code the auxiliary integer values $17$ to $25$ provide at least five points where $D$ is nonzero, since $D$ has degree at most four and is nonzero at $17$.

For the surrounding weighted-block problem see [Jamar Johnson](https://doi.org/10.5281/zenodo.25138893). For the two inputs see Yang-Guang Yang, [the unequal-level obstruction](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-162/Rows.md) and [the equal-level reduction](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-162/Levels.md), supplied with this entry. The theorem covers the stated common-axis case only. No claim of priority is made.

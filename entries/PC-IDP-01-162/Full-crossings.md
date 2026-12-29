# Exclusion of complementary full crossings in the nine-cell array

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](README.md) / [Paper](Full-crossings.pdf) / [TeX](Full-crossings.tex) / [Sources](references.md)

## Statement and prerequisites

Put four labeled integer points $(s,t)$ in every cell of a $3$ by $3$ array. Row $i$ fixes the multiset of first coordinates, which are all congruent to $i$ modulo three. Column $j$ fixes the multiset of second coordinates, which are all congruent to $j$ modulo three. Within each group $i+j=g$ modulo three partition the points into pieces with constant $x=s+t$. Each piece is a pair within one cell or a triple with one point in each of the three cells. For a fixed nonnegative integer $\beta$, assume that each pair has first-coordinate gap of binary valuation $\beta$ and the first coordinates in each triple agree modulo $2^{\beta+1}$.

**Theorem.** There cannot be two perfect matchings of the following form.


**Row matching.** Every first-matching edge moves to a different column in the same row. Its differences satisfy $\Delta s=\rho\Delta t$ for a fixed nonzero rational $\rho$. The binary valuation of $\Delta s$ is constant over this matching.

**Column matching.** Every second-matching edge moves to a different row in the same column. Its differences satisfy $\Delta t=\sigma\Delta s$ for a fixed nonzero rational $\sigma$.

The binary hypothesis on the first matching holds when all its displacements are odd multiples of a single integral step. No matching of row or column labels across different cells is prescribed. The theorem sharpens the exclusion under extra sign assumptions in [the incidence argument](Incidence.md). Internal edges or other changes of cell residues in the general [crossing problem](proof.md) require separate arguments.

The first part of the proof uses [the line classification and residue calculation](Profiles.md), included with this article. That calculation gives $v_3(\rho)=v_3(\sigma)=1$ and 60 possible lists of local data. It uses only the three-adic conditions and parity of multiplicities. We carry every such list one digit further, then use the binary conditions in a short argument.

## Lifting the marginal coordinates

Use row and column indices in $\{0,1,2\}$, read cyclically. Retain the notation $P_i,Q_j$ for the marginal means and normalize them modulo nine to $i,(1+3u)j$, respectively. Every translation used in this normalization preserves the binary hypotheses. The final integer multiplier in the normalization can be chosen odd by adding nine if necessary. Put
$$
 d=\rho/3\bmod3,\qquad c=\sigma/3\bmod3,\qquad
 y=(s-P_i)/3\bmod3,\qquad z=(t-Q_j)/3\bmod3 ,
$$
using $-1,0,1$ as representatives. Both $d$ and $c$ are nonzero.

For the modular calculation alone use $s$ and $t'=t/(1+3u)$ modulo 27, so their residues modulo nine are $i+3y$ and $j+3z$. The row equation becomes
$$
                  \Delta s=3d(1+3h)\Delta t'\pmod{27}
$$
for a common digit $h\in\{0,1,2\}$, since $\rho(1+3u)$ reduces to $3d$ modulo nine. There is a similar digit for columns with $c$ in place of $d$, since $\sigma/(1+3u)$ reduces to $3c$ modulo nine. When checking sums we always return to $s+(1+3u)t'$.

In each cell the paired multiset of $(y,z)$ is recovered from the first calculation. Explicitly, for each list undo the shift of the mark for odd multiplicities given in [the first finite check](Profiles.md). For each cell try all 24 permutations between its row and column lists and retain those with the specified column data and unshifted mark. The program checks that the resulting multiset of pairs is unique in each case. All orders realizing that multiset are allowed in the next step.

### One row

Give a row its four first-coordinate slots in order $y=(d,d,-d,-d)$ for type M or $y=(-d,0,0,d)$ for type S. Distinct slots are used even for repeated values. Write
$$
 s_p\equiv i+3y_p+9(w_p+h y_p+a_i)\pmod{27},\qquad w_0=0 .
$$
The three free digits $w_1,w_2,w_3$ and the common offset $a_i$ allow every lift of the four slots. For each cell take every assignment $z_{j,p}$ of the transverse residues to slots that gives its required multiset.

Orient edges to the next column. For M each column sends slots zero and one to slots two and three of the next column in either order. For S choose one middle slot $m_j\in\{1,2\}$ as outgoing in each cell. Then the two edges from $j$ to $n=j+1\bmod3$ are
$$
                        0\to3-m_n,\qquad m_j\to3 .
$$
These are all possibilities by the line classification. On each edge from $p$ to $q$ the equation is
$$
 w_q-w_p\equiv
 d(z_{n,q}-z_{j,p})+\frac{d(n-j)-y_q+y_p}{3}\pmod3 . \tag{1}
$$
Indeed $y_q-y_p\equiv d(n-j)\pmod3$, so the quotient is integral and the terms involving $h$ cancel after division by nine. Thus the check of all six edges is independent of the common digit. For each successful assignment retain the multiset
$$
              \{(y_p,z_{j,p},3y_p+9w_p):0\le p<4\}
$$
in every cell of the row. Identical triples of cell multisets give identical data for all subsequent tests, so they may be merged. The procedure includes disconnected incidence graphs because the three digits $w_1,w_2,w_3$ are tested independently.

### Combining rows and columns

Choose the common digit $h$ and combine one retained record from each row. Allow all $a_1,a_2$ and fix $a_0=0$ by translating $s$ by a multiple of nine. This translation shifts the sums equally and preserves every hypothesis. The following two tests involve only the lifted first coordinates and the known column types.

For a column of type M, write $A_i$ for the contrast of $s$ between incoming and outgoing positions, meaning their difference of sums divided by four. The sign is $-cz$ since the outgoing positions have $z=c$. Require
$$
                    A_i-P_{i+2}+P_{i+1}
                   \quad\text{independent of }i\pmod{27}. \tag{2}
$$
This follows from the fixed signs and the column version of the exact mean identity in [the preceding calculation](Profiles.md).

For a column of type S, let $L_i,F_i$ be the first coordinates at the unique positions $z=-c,c$ in cell $(i,j)$. Require
$$
           (L_i-P_i)+(F_{i+1}-P_{i+1})+3P_{i+2}
                     \quad\text{independent of }i\pmod{27}. \tag{3}
$$
This is the column version of the exact outer-slot identity before its division by three. The test is independent of the $9a_i$ shifts, which cancel in the first two terms and disappear modulo 27 in the third. Thus in the program it precedes the choice of shifts. In both tests $P_i$ is now the actual lifted mean, computed using $4^{-1}=7$ modulo 27.

Obtain an independent list of transverse arrays for $t'$ by exchanging rows with columns, $y$ with $z$, and $d$ with $c$. Relations (2) and (3) are homogeneous in the single marginal coordinate they test, so scaling $t$ by $(1+3u)^{-1}$ in this step is valid. Fixing the column-zero shift uses a translation of $t$ by a multiple of nine.

Finally combine one array of each kind. In each cell try every permutation pairing their positions with identical $(y,z)$ labels. Compute the set of residues of $s+(1+3u)t'$ of odd multiplicity modulo 27, separately for every permutation. Within each group the three collections of possible sets must have a common member by the pair and triple partition. This remains necessary when the common member is the empty set.

## The small surviving array

The computation is given in [lifting.py](lifting.py). The table lists all first-stage data having nonempty lists on both sides after (2) and (3). For each, $d=c=1$ and $u=0$. The final column counts pairs passing the odd-multiplicity test.

| Row types | Column types | First lists | Second lists | Pairs |
| --- | --- | ---: | ---: | ---: |
| MSS | SSM | 6 | 6 | 0 |
| SSM | MSS | 6 | 6 | 0 |
| SSS | SSS | 9 | 9 | 3 |

The last three pairs reduce to one by multiplying both coordinates by $1+9b$ modulo 27, with $b\in\{0,1,2\}$. Again take an odd integer representative for the multiplier. In every row the four slots of the first coordinate are now $i$ plus the offsets
$$
                L=-3,\quad U=0,\quad V=-9,\quad F=-6 \pmod{27}.
$$
The second coordinate in column $j$ has the same offsets added to $j$. In the following table a word lists the second-coordinate slots in first-coordinate order $L,U,V,F$. Both words are permitted where there are two. The program obtains the words by all permutations preserving the respective digit pairs, so allowing every displayed choice can only enlarge the possibilities.

| $i$ | $j=0$ | $j=1$ | $j=2$ |
| --- | --- | --- | --- |
| $0$ | VULF | UVFL | LUVF or LVUF |
| $1$ | FLUV | LUVF or LVUF | UVFL |
| $2$ | LUVF or LVUF | FLUV | LFVU |

### The binary contradiction

Let $s_{i,L},s_{i,U},s_{i,V},s_{i,F}$ denote the actual first-coordinate values in row $i$. The four residues are distinct, so these slots are unambiguous across the row. Every first-matching edge from $L$ ends at $U$ or $V$ in the next column by type S.


**First move.** On the move from $(0,0)$ to $(0,1)$ the choices give $(\Delta s,\Delta t)$ congruent to $(3,1)$ or $(-6,4)$ modulo 27. Hence $\rho$ is $3$ or $12$ modulo 27.

**Second move.** On the move from $(0,1)$ to $(0,2)$ the second-coordinate difference is one modulo nine in both cases. As $\rho$ is divisible by three, it must be $3$ or $-6$ modulo 27. The two tests force $\rho\equiv3\pmod{27}$. In particular the first of these moves goes from $L$ to $U$.

**Third move.** From $(1,0)$ to $(1,1)$ the second-coordinate difference from $L$ is seven modulo nine in both cases. Thus the first-coordinate difference is $21$ modulo 27, so this edge goes from $L$ to $V$.

In cell $(1,0)$ the sums in slot order are $19,25,19,13$ modulo 27. In the same group cell $(2,2)$ has sums $25,25,13,25$. No triple can contain a point of sum $19$ modulo 27. Hence $L,V$ in $(1,0)$ form a designated pair. Their first-coordinate difference has binary valuation $\beta$. By the move from $(1,0)$ just proved, this is the common first-matching valuation. The move from $(0,0)$ therefore gives
$$
                     v_2(s_{0,L}-s_{0,U})=\beta . \tag{4}
$$

In group two, the sum residue $23$ occurs exactly once in each cell, at $L$ under either word. Those three positions must form a triple. Thus $s_{0,L}\equiv s_{1,L}\pmod{2^{\beta+1}}$. In group zero, sum residue zero occurs exactly once in each cell. It occurs at $U$ in $(0,0)$ and at $L$ in $(1,2)$, so $s_{0,U}\equiv s_{1,L}\pmod{2^{\beta+1}}$. These congruences contradict (4), proving the theorem.

## Reproduction

Use Python 3.11 or later with assertions enabled. In the same directory run **python -B profiles.py** and then **python -B lifting.py**. Compare with [the first output](profiles.txt) and [the lift output](lifting.txt). The latter script imports the former and constructs its data directly. The transcripts are never used as input. All arithmetic in the finite tests is integral, with no numerical tolerances or external dependencies. The final binary argument uses only the explicitly displayed words.

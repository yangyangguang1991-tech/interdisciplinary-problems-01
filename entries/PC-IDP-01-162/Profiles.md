# Two ternary digits of complementary crossing directions

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](README.md) / [Paper](Profiles.pdf) / [TeX](Profiles.tex) / [Sources](references.md)

## Result

Use a $3$ by $3$ array with four labeled integer points $(s,t)$ in each cell $(i,j)$. The coordinates reduce to $i,j$ respectively modulo three. The first-coordinate multiset in a cell depends only on its row $i$, and the second-coordinate multiset only on its column $j$. At fixed $i+j$ modulo three the points split into equal-sum pairs within cells and equal-sum triples meeting all three cells once each, with sum meaning $s+t$.

Suppose a first perfect matching moves between columns within each row and a second moves between rows within each column. **Every** edge changes cells. The edge differences satisfy
$$
  \Delta s=\rho\,\Delta t \quad\text{in the first matching},\qquad
  \Delta t=\sigma\,\Delta s \quad\text{in the second matching}
$$
for nonzero rational $\rho,\sigma$. The valuations $v_3(\rho),v_3(\sigma)$ are positive by reduction of the endpoints.

**Theorem.** Both valuations equal one. In at least one row the four first coordinates occupy three residues modulo nine with multiplicities $2,1,1$. The same conclusion holds for the second coordinates in at least one column.

We use neither binary valuations nor common odd-multiple restrictions. The lists are unordered and the point labels need no compatibility across different cells. In the terminology of [the incidence tests](Incidence.md) we have $\rho=1/\lambda$ and $\sigma=\mu$. The proof uses a finite check, with [source](profiles.py) and [transcript](profiles.txt) in this directory.

## Means and signs

Let $P_i,Q_j$ denote the respective means of the two marginal lists. These are integral at three. Residue computations with denominator prime to three use modular division. We may arrange
$$
                 P_i\equiv i,\qquad Q_j\equiv (1+3u)j\pmod9,\quad u\in\{0,1,2\}.
                 \tag{1}
$$
In fact $\sum_i P_i$ is divisible by three. Translating all first coordinates by an integer $w$ and reindexing rows by their new residues adds $w$ to $(\sum_i P_i)/3$. Arrange for this quantity to be one modulo three. Another translation by a multiple of three sets $P_0$ to zero modulo nine. Then $P_i\equiv i+3p_i$ with $p_0=0$ and $p_1+p_2=0$ modulo three, so $P_i\equiv(1+3p_1)i$ modulo nine. Treat the second coordinates independently and then multiply both by a common integer congruent to $1-3p_1$ modulo nine. This gives (1) and preserves all hypotheses and slopes.

Define the residues
$$
  d=\rho/3\bmod 3,\qquad c=\sigma/3\bmod 3,\qquad
  y_s=(s-P_i)/3\bmod 3,\quad y_t=(t-Q_j)/3\bmod 3
$$
using representatives $0,1,-1$. Orient the first matching from column $j$ to $j+1$ and the second from row $i$ to $i+1$, with indices modulo three. There are two edges between each pair of cells on a line. Indeed the three degrees are four and there are no loops. In particular every cell has two outgoing and two incoming positions in each matching.

## The possible lists on a line

Fix a row. In every cell choose a bijection of its four first coordinates with the common four slots, keeping repetitions as separate slots. The matching induces a graph on the four slots, each of degree three from the three appearances of that slot. Every edge has nonzero first-coordinate difference, so this graph has no loops.

First let $d\ne0$. In the oriented graph each edge increases $y_s$ by $d$. Any one label value occurs on at most two slots, since it meets each of the six edges at most once. With sum zero the residue multiset is therefore either two copies of each of $1,-1$, or $0,0,1,-1$. In the former case the two slots labeled $d$ are always sources and the two labeled $-d$ always targets. Call this type M. In the latter case every edge must meet one zero slot, since their combined degree is six. Thus the slot labeled $-d$ always moves to a zero slot, and a zero slot always moves to the slot labeled $d$. Each cell uses one zero slot for each sign. Call this type S.

Now let $d=0$, so that $\ell=v_3(\rho)\ge2$. All endpoints have the same $y_s$ as their partners. If the graph is disconnected, it consists of two pairs of slots joined by three parallel edges each. Each such pair has a fixed orientation. The first-coordinate difference divided by $3^\ell$ always reduces to $\rho/3^\ell$ modulo three, which excludes the opposite orientation. The multiset of $y_s$ is either all zero or two copies each of $1,-1$. In the nonzero case denote the type by D, with one source and one target for each residue. In the all-zero case use type H, meaning fixed source and target slots.

If the graph is connected, all first coordinates are equal modulo $3^\ell$. At the finer scale $(s-P_i)/3^\ell$ modulo three the argument for $d\ne0$ applies with increment $\rho/3^\ell$. Thus at the visible scale the $y_s$ values are all zero, but at the finer scale the line has structure M or S. Call these types H or K respectively. No finer numerical data are used.

Here is the complete row table in local position order. The first two positions are sources and the last two targets. For S and K the outer positions are the two fixed slots and the middle positions can exchange slots between cells.

| Type | Condition | List of $y_s$ | Constraint used |
| --- | --- | --- | --- |
| M | $d\ne0$ | $(d,d,-d,-d)$ | Fixed signs |
| S | $d\ne0$ | $(-d,0,0,d)$ | Outer slots |
| H | $d=0$ | $(0,0,0,0)$ | Fixed signs |
| K | $d=0$ | $(0,0,0,0)$ | Outer slots |
| D | $d=0$ | $(1,-1,1,-1)$ | Two fixed pairs |

The column table is identical with $c$ in place of $d$ and $y_t$ in place of $y_s$.

## Three necessary equations

For each cell in a row, let $t_{j,k}$ be its second coordinate at row position $k=0,1,2,3$, and write $z_{j,k}=(t_{j,k}-Q_j)/3\bmod3$. Define
$$
 A_j=(t_{j,2}+t_{j,3}-t_{j,0}-t_{j,1})/4
$$
and let $a_j$ be the analogous contrast of the first coordinates. Taking means on the two edges from $j$ to $j+1$ gives
$$
 Q_{j+1}-Q_j+A_{j+1}+A_j=(a_{j+1}+a_j)/\rho .
$$
Put $R_j=Q_{j+2}-Q_{j+1}$. As $R_j+R_{j+1}=Q_j-Q_{j+1}$, the three equations on this odd cycle have the unique solution
$$
                         A_j=a_j/\rho+R_j. \tag{2}
$$

**Fixed signs, M and H.** The $a_j$ are constant. By (1) the three $R_j$ equal $1+3u,-2-6u,1+3u$ modulo nine. Thus
$$
 Z_0=Z_1+1=Z_2,\qquad Z_j=z_{j,2}+z_{j,3}-z_{j,0}-z_{j,1}
 \quad\text{in }\mathbb F_3, \tag{3}
$$
since $Z_j$ is $A_j/3$ modulo three.

**Outer slots, S and K.** Write the first coordinates in order as $L,U_j^-,U_j^+,F$ with $U_j^-+U_j^+=W$ constant. The edges run from position zero to two and from one to three. Subtract the second displacement equation from the first to obtain
$$
 t_{j+1,2}-t_{j+1,3}+t_{j,1}-t_{j,0}
    =(W-L-F+U_{j+1}^+-U_j^+)/\rho .
$$
Here $U_{j+1}^+-U_j^+=2(a_{j+1}-a_j)$. Subtract $2(A_{j+1}-A_j)$ on both sides, using (2), to find
$$
 (t_{j+1,3}-Q_{j+1})+(t_{j,0}-Q_j)
    =R_{j+1}-R_j-(W-L-F)/(2\rho).
$$
Since $R_{j+1}-R_j=\sum_k Q_k-3Q_{j+2}$, division by three and reduction yield
$$
                  z_{j,0}+z_{j+1,3}+j
                    \quad\text{independent of }j\text{ in }\mathbb F_3. \tag{4}
$$

**Two fixed pairs, D.** For $k=0,1$ the first-coordinate difference of the edge from $k$ to $2+k$ is constant along the line. Thus so is its second-coordinate difference. Under (1) this implies
$$
                 z_{j+1,2+k}-z_{j,k}-{\bf1}_{j=2}
                 \quad\text{independent of }j\text{ in }\mathbb F_3. \tag{5}
$$
The indicator comes from subtracting three when wrapping from two to zero. The column versions of (3) through (5) use the first coordinate, with $i$ replacing $j$. The common multiplier of $j$ in (1) is immaterial for these three tests.

## The first finite check

Each cell can use any of the 24 bijections from row positions to column positions. For each bijection retain the following three data.

**First coordinate data.** The row data are $Z_j$ in (3), the pair $(z_{j,0},z_{j,3})$ in (4), or the ordered list of all four $z_{j,k}$ in (5).
**Second coordinate data.** The column data are the analogous quantities in column order, using the inverse bijection.
**Odd multiplicities.** In the list of four residues $y_s+y_t$ keep the values of odd multiplicity. This set is empty or has two elements. Use the mark $-1$ for the empty set, and otherwise record the omitted element as $0,1,2$.

Equal triples of data are identified before combining cells. In a group $i+j=g$ modulo three the odd-multiplicity set for $(s+t-g)/3$ modulo three must be identical in all three cells. The pairs contribute even counts and each triple contributes equally. Thus nonempty marks must be shifted by
$$
                      {\bf1}_{i+j\ge3}+uj \pmod3
$$
by (1), with indices and $g$ represented by $0,1,2$. Empty marks stay empty.

For each vector of three row types, each vector of three column types and each $u$, take the product of the cell choices along each row, keeping exactly the triples satisfying the relevant row test. Group them by the three shifted marks in group order. Combine one member from each row only when all three keys agree. Retain those combinations passing all column tests. This nested enumeration covers every realization, since every reduction above is necessary and the data being identified determine all tests in this stage.

The counts of resulting lists of cell data, including the type vectors and $u$, are as follows.

| $d$ outside, $c$ across | $1$ | $-1$ | $0$ |
| --- | ---: | ---: | ---: |
| $1$ | 30 | 4 | 0 |
| $-1$ | 4 | 22 | 1 |
| $0$ | 0 | 1 | 0 |

In all 60 cases with $dc\ne0$ at least one row and one column have type S, as tested in the program. These counts concern data only. No existence statement follows for any of the 60 cases.

## The second finite check

Exchange the coordinates and matchings if necessary. It remains to eliminate $d=-1$, $c=0$. The sole list has $u=0$, all rows of type S and all columns of type D. In column position order the following array gives the first-coordinate residues $y_s$.

| $i$ | $j=0$ | $j=1$ | $j=2$ |
| --- | --- | --- | --- |
| $0$ | $(1,-1,0,0)$ | $(1,-1,0,0)$ | $(0,0,-1,1)$ |
| $1$ | $(0,-1,1,0)$ | $(-1,0,0,1)$ | $(0,-1,1,0)$ |
| $2$ | $(-1,1,0,0)$ | $(0,0,1,-1)$ | $(0,0,1,-1)$ |

In row $i$ take the four first-coordinate slots in residue order $(1,0,0,-1)$. Write their coordinates as
$$
 s_{i,r}\equiv b_{i,r}+9w_{i,r}\pmod{27},\qquad
 b_{i,r}=i+3(1,0,0,-1)_r,\qquad w_{i,r}\in\mathbb F_3.
$$
The outer slots are determined by the array. Label the two middle slots by order of appearance at $j=0$. At $j=1,2$ choose either order in each row. This gives $2^6$ assignments. Let $s(i,j,k)$ denote the first coordinate thus assigned to column position $k$ in a cell.

For each column $j$ and $k=0,1$ the difference
$$
                  s(i+1,j,2+k)-s(i,j,k)
$$
must be independent of $i$, since the two column slots of the second coordinate are fixed and the slope is nonzero. Equate each difference for $i=1,2$ to its value for $i=0$ modulo 27. After subtracting the known parts and dividing by nine we obtain twelve linear equations in the twelve $w_{i,r}$ over $\mathbb F_3$. Exactly 32 assignments are consistent.

Take $\rho\equiv-3+9h\bmod27$ for each $h=0,1,2$. In each cell choose either zero position as the outgoing middle slot, leaving the other as incoming. This determines both first-matching edges to the next cell. The position with residue $1$ goes to its incoming zero, while the outgoing zero goes to its position with residue $-1$. The second coordinate at column position $k$ is
$$
                       t(i,j,k)\equiv j+3(1,-1,1,-1)_k\pmod9 .
$$
For each directed edge from a slot $a$ to a slot $b$, impose
$$
      w_b-w_a\equiv
      \frac{(-3+9h)\Delta t-(b_b-b_a)}9\pmod3 ,
$$
where $b_a,b_b$ denote the known parts of the first coordinates. Only $\Delta t$ modulo nine is needed. Divisibility of the numerator by nine is checked before division.

There are 96 branches before the first row. None survives its eight choices of outgoing middle positions. For clarity, the code extends consistent branches by one row at a time, stopping at the first incompatible equation on each branch. It uses elimination modulo three, storing rows with leading coefficient one. A zero left side with nonzero right side is exactly the obstruction to appending a row after reduction. This excludes the remaining zero digit and proves the theorem.

## Reproduction and scope

Run **python -B profiles.py** with Python 3.11 or later and assertions enabled. The program needs no external data or libraries. Compare the printed counts and the array with [profiles.txt](profiles.txt). The finite checks include no bound on integer coordinates or on step lengths. The theorem applies only to two complementary directions with every edge leaving its cell. It does not classify all crossings or lift the 60 remaining lists to actual arrays.

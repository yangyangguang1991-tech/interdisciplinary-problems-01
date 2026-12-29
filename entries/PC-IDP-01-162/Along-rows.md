# A direct obstruction to two full crossing matchings along one axis

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](README.md) / [Paper](Along-rows.pdf) / [TeX](Along-rows.tex) / [Sources](references.md)

## Statement

Place four labeled integer points $(s,t)$ in each cell $(i,j)$ of a three by three array, with coordinates reducing to $i,j$ modulo three. The first-coordinate multiset depends only on the row and the second-coordinate multiset only on the column. Within each group $i+j$ modulo three the points split into pairs in single cells and triples meeting the three cells once each. The sum $s+t$ is constant on every piece. Repetitions are allowed.

**Theorem.** Two perfect matchings cannot both move along rows with every edge changing column under the following assumptions. Their slopes $\lambda,\mu$ in the convention $\Delta t=\lambda\Delta s$ are finite, nonzero and distinct. In each matching the binary valuation of $\Delta s$ is constant, possibly different between matchings.

The column version follows by transposing. There are no binary assumptions on the pairs or triples. We prove this special case of the [common-axis obstruction](Common-axis.md) without a computer search. The proof uses the row factorization and sign-cycle framework of [the unequal-level argument](Rows.md) and [the equal-level argument](Levels.md). We give all the reductions needed here. Full crossing simplifies the cycle alternatives. An analysis of parity modulo nine and an identity for the difference of two column variances then replace the search through position correspondences.

## Common projections

In each row the twelve second coordinates form the same multiset $T$. The Laurent polynomial $P$ of the twelve sums $s+t$ with coefficients reduced modulo two is also common to all rows. Pairs cancel in each cell and the triples give the same terms across the three cells of a group.

Both slopes have negative valuation at three because the first differences are divisible by three and the second differences are units at three. In particular neither slope is $-1$. Each matching uses odd multiples of a fixed integral step. Indeed in a primitive integral direction the integral displacement multipliers have a common binary valuation, so one can absorb this power of two into the step.

To see that $P\ne0$, form the integer Laurent polynomial $\sum X^sY^t$ of a row. Each matching gives a factor $1+X^aY^b$ for its step $(a,b)$ by pairing terms. The two factors are relatively prime. In a lattice basis starting with the primitive direction of one step, its factor is univariate and the other factor has two monomial units as coefficients in the transverse variable. Unique factorization gives divisibility by the product. Set $Y=X$ and reduce modulo two. The two binomials survive by the nonzero step sums and the remaining factor has odd mass $12/4=3$. Hence $P$ is nonzero.

In particular two rows cannot be translates in the first coordinate alone, since their common nonzero finite parity support would then be invariant under a nonzero translation. Also such a support has at most one reflection center, the midpoint of its extremes. Whenever rational exponents are used below in polynomial calculations, clear a common denominator first.

## Distinct binary levels

Suppose the first-coordinate levels are $a<b$, using $\lambda$ at the lower level. In a row the two children modulo $2^{a+1}$ of each class modulo $2^a$ have equal populations by the first matching and even populations by the second. All populations are multiples of three, since each of the four slots appears three times. Thus there is one parent of twelve with two children of six. Within either child, pairing at level $b$ gives two first-coordinate slots of multiplicity three whose difference has valuation $b$.

Write the children as $A\pm u/2$ and $B\pm v/2$ with $0<u\le v$. Along the second matching the two lists of points in these children have the forms
$$
 (A,R)+\{\pm(u,\mu u)/2\},\qquad (B,S)+\{\pm(v,\mu v)/2\}
$$
where $R,S$ are triples of second-coordinate midpoints. The first matching equates the two lists of $t-\lambda s$. This is a common list of six labels paired at gaps $|(\mu-\lambda)u|$ and $|(\mu-\lambda)v|$. If the gaps differ, the alternating cycles cannot have length two, hence there is a single cycle of length six. Its closure gives a relation with signed multiplicities of absolute value one or three for each gap. This forces $v=3u$, impossible since both $\mu u$ and $\mu v$ are units at three.

Consequently $u=v$. Cancelling the common two-term polynomial of the projected lists gives $S=R+\lambda(B-A)$. Thus the row is the sum of a triple with constant first coordinate and two centered segments of vectors $(u,\mu u)$ and $(w,\lambda w)$, where $w=B-A\ne0$. Write $C=(A+B)/2$, the first-coordinate mean. If $\bar T$ denotes the reduction of the generating polynomial of $T$ modulo two, then
$$
 \frac{P}{\bar T}
 =X^C\frac{[(1+\mu)u][(1+\lambda)w]}{[\mu u][\lambda w]},
 \qquad [z]=X^{z/2}+X^{-z/2}.
$$
The triple has odd mass, so both projected products are nonzero. Dividing this ratio by its image under $X\mapsto X^{-1}$ recovers $X^{2C}$. This would make $C$ common to all rows, contradicting the different row residues since four is invertible at three.

## Equal binary levels and mixed rows

Let the common level be $a$. The children of each occupied parent modulo $2^a$ have equal sizes divisible by three. A parent of six would have a single first coordinate on each side and the two second-coordinate lists would be translates by both slopes times the same nonzero gap, impossible by their means. Thus the parent has size twelve. The two changes of coordinate means between the children satisfy both slope equations and so vanish. Write the first coordinates in the two children as $C\pm u,C\pm v$, each repeated three times, allowing coincident slots. The mean $C$ and widths are integers, since two first coordinates in the same child agree in parity. Both $u+v$ and $u-v$ have binary valuation $a$. If $uv\ne0$, their half-sum and half-difference $u,v$ have distinct binary valuations with minimum $a$, by adding and subtracting odd multiples of $2^a$.

Call the row mixed if both matchings use two distinct absolute gaps in the first coordinate. At most one row is not mixed. To see this, temporarily call a matching using a single gap the first. Choose $u\ne0$ and sign $v$ so it matches $C\pm u$ to $C\pm v$ in sign order. If $v=0$, its partners give the two labeled parts of the repeated list. Let $A,B$ be the generating polynomials of the second coordinates over $C-u,C+u$. The second matching equates the projections $t-\mu(s-C)$, giving
$$
 A(X^{\mu u}-X^q)=B(X^{-q}-X^{-\mu u}),
 \qquad q=\lambda(u-v)+\mu v .
$$
The first bracket is nonzero, and cancellation gives $B=AX^{\lambda(u-v)+\mu(u+v)}$. Thus
$$
 T=A(1+X^{\lambda(u-v)})(1+X^{\mu(u+v)}).
$$
For the sums, replace the two slopes by their successors and multiply by $X^{C-u}$. The odd mass of $A$ keeps both products nonzero modulo two. As before, dividing $P/\bar T$ by its inverted image gives $X^{2C}$. Two such rows are impossible.

We now have at least two mixed rows. In each, $uv\ne0$ and there are four distinct first coordinates. Both $u+v$ and $u-v$ have the same ternary valuation $\ell=-v_3(\lambda)=-v_3(\mu)>0$, by full crossing for both colors. Exactly one of $u,v$ has valuation $\ell$ and the other has greater valuation. Indeed the sum and difference of two units modulo three have exactly one zero among them. Name the widths so $v_3(u)=\ell$.

## Alternating cycles

Put $\gamma=\lambda-\mu$, $A=\gamma u$, $B=\gamma v$ and $\alpha=A\bmod3$. The number $B$ vanishes modulo three. On the first child label the points by $x=\pm1$ for $s=C+ux$ and by $z=t-\lambda(s-C)$ modulo three. There is exactly one point for each $x,z$ since each slot occurs in each column. The other child is labeled similarly with $y=\pm1$ for $C+vy$. At any fixed $z$ the first matching sends $x$ to $y=f(z)x$. The second uses a sign function $g$ at residue $t-\mu(s-C)$. Both functions are nonconstant by mixing. Since $B\equiv0$, one step out and back gives
$$
          y=f(z)x,\qquad x'=g(z)y,\qquad z'=z-\alpha x'. \tag{1}
$$
On a cycle, summing the second-coordinate changes gives $u\sum x=v\sum y$. An odd cycle is impossible by the different binary valuations. On an even cycle each sign sum is zero or has absolute value two, since each sign occurs only three times in the full list on its side. Thus both sums vanish, using $|u|\ne|v|$.

If $\alpha=0$ there can be no fixed point, so $g=-f$ and there are three alternating quadrilaterals. This occurs when $\mu/\lambda\equiv1\pmod3$. Otherwise $\mu/\lambda\equiv-1$ and $\alpha\ne0$ in every mixed row.

## Excluding the opposite ratio

Assume $\alpha\ne0$. If $fg$ is everywhere positive, (1) has odd cycles. If $fg$ is negative at two residues, choose the starting sign to move from one to the other. This gives a two-cycle, so balance of $y$ makes $f$ equal at the two residues. Nonconstancy of both functions then forces $fg$ negative at the third residue too. Applying the same argument to each pair makes $f$ constant, a contradiction. Hence $fg$ is negative at a single residue, which we take as zero by shifting the residue origin. At the two other residues $f=g$ must take opposite signs. Reversing $v$ negates both functions. Reversing both widths preserves the functions and interchanges $\alpha$ and $-\alpha$. We may therefore set $f(0)=f(\alpha)=1$.

From $(1,0)$ the six steps of (1) give
$$
 x=(1,-1,-1,-1,1,1),\qquad y=(1,-1,1,-1,-1,1).
$$
Let $Z_j$ be the actual common $t-\lambda(s-C)$ on the first edge of step $j$, now indexed cyclically from zero to five. Then
$$
 Z_{j+1}=Z_j+B y_j-A x_{j+1}.
$$
Subtract $Z_0$ from all second coordinates. In each successive pair the following table gives their coefficients on $(\lambda u,\mu u,\lambda v,\mu v)$ by adding $\lambda u x_j,\lambda v y_j$ to $Z_j-Z_0$.

| Step | First child | Second child |
| --- | --- | --- |
| 0 | $(1,0,0,0)$ | $(0,0,1,0)$ |
| 1 | $(0,-1,1,-1)$ | $(1,-1,0,-1)$ |
| 2 | $(1,-2,0,0)$ | $(2,-2,1,0)$ |
| 3 | $(2,-3,1,-1)$ | $(3,-3,0,-1)$ |
| 4 | $(3,-2,0,0)$ | $(2,-2,-1,0)$ |
| 5 | $(2,-1,-1,1)$ | $(1,-1,0,1)$ |

Number entries from 1 to 12 in row order. As $\lambda/\gamma\equiv-1\bmod3$, the columns of residues $Z_0,Z_0+\alpha,Z_0-\alpha$ contain respectively $(2,5,8,11)$, $(4,7,9,12)$ and $(1,3,6,10)$. Their actual means satisfy
$$
 4(m_0-Z_0,m_1-Z_0,m_2-Z_0)=(6A,7A+B,5A+B).
$$
Thus $A=2(m_1-m_2)$ and $B=2(m_1+m_2-2m_0)$. The three means are common to all rows up to ordering. Another choice of distinguished $m_0$ would replace $u$ by a signed half of $u+v$ or $u-v$, of binary valuation $a-1$. This is impossible. Hence $v$ and $|u|$ are fixed. Equal signed widths give the same $Z_0$ and identical rows up to a pure first-coordinate shift. Thus the two mixed rows must differ by changing $u$ to $-u$.

The variance of the twelve entries changes under this reversal unless $\mu=-\lambda$. Indeed the first variance minus the reversed variance equals $(\mu^2-\lambda^2)uv$. To verify, let $p,q$ denote the two coefficient lists of $u,v$ obtained from the table. Their means are $9\gamma/6,\gamma/6$. The average of $pq$ is $(\mu^2-\lambda^2+\gamma^2)/4$, and the desired difference is four times their covariance times $uv$.

### A short test modulo nine for the reflection case

Take $\mu=-\lambda$. The permutation
$$
                 (9,8,7,6,5,4,3,2,1,12,11,10)
$$
of table positions sends the original second-coordinate entries to the reversed ones up to a common shift, negating the first-coordinate offsets from their means. This follows by substitution in the table. The common mean of $T$ removes the shift. Consequently the two parity lists of $t\pm(s-C)$ must be translates by a unit at three, the difference of the two first-coordinate means up to sign.

Subtract $Z_0$ and divide both lists by the unit $\lambda u$. Put $R=v/(3u)\bmod3$ and $e=1/(3\lambda)\bmod3$. Within each first residue $j=0,1,2$ the next digits, obtained by subtracting $j$ and dividing by three, are as follows for the plus sign. The minus sign replaces $e$ by $-e$.

| $j$ | Four digits modulo three |
| --- | --- |
| 0 | $R,1-e,2+R,1-2R+e$ |
| 1 | $e,2R-e,1+R,1-R$ |
| 2 | $R,1+2R-e,1+e,-R$ |

When $e=0$ the lists are identical modulo nine. Invariance under a unit shift forces their parity support to be empty, since such a shift is transitive and the support size is even. But in residue zero the digits $R,2+R,1+R$ are distinct, so adding the fourth cannot make every count even.

Otherwise exchange the two lists if needed so $e=1$. For $R=0$ both have empty parity in first residue zero, and both are nonempty in each of residues one and two. Their unique empty residue cannot be preserved by a unit shift. For $R=1$ the plus list has nonempty parity in all three residues, whereas the minus list is empty in residue one. For $R=-1$ the minus list has nonempty parity in all three residues, whereas the plus list is empty in residue two. This excludes the opposite ratio.

## Quadrilaterals and column means

We have $r=\mu/\lambda\equiv1\bmod3$ and $\alpha=0$. In each mixed row change the signs of the widths so that $U=\lambda u$ reduces to $-1$ and $f$ is positive at two residues and negative only at $h$. Write $V=\lambda v\equiv0\bmod3$, and put
$$
 H=(1+r)/2,\qquad J=(r-1)/2.
$$
The quadrilateral indexed by $z=t-\lambda(s-C)\bmod3$ has second-coordinate mean $F_z\equiv z\bmod3$. In first-coordinate order $C+u,C-u,C+v,C-v$ its second coordinates are
$$
 F_z+A_z,\quad F_z-A_z,\quad F_z+B_z,\quad F_z-B_z,
 \qquad A_z=HU+f(z)JV,\quad B_z=HV+f(z)JU . \tag{2}
$$
Indeed the matching out of $C+u$ has second differences $f(z)V-U$ and $r(-f(z)V-U)$ for the two slopes, and the opposite edges close the parallelogram. Use subscripts $o,h$ for the ordinary and exceptional values and set $b=A_h-A_o=-2JV$, divisible by nine at three.

Let $d_j$ be the common mean of second coordinates in column $j$, $S=\sum_j d_j$, $D_j=4d_j-S$, $K_j=3d_j-S$. Then $S=\sum_z F_z$ by summation. In column $j$ the two outer entries are $F_{j+1}+A_{j+1}$ and $F_{j-1}-A_{j-1}$, the inner entries $F_j\pm B_j$, since $A_z\equiv-1$ and $B_z\equiv0$ modulo three. Therefore
$$
                      F_j=D_j-A_{j+1}+A_{j-1}.                 \tag{3}
$$

By translating second coordinates and reindexing columns we may arrange $d_0\equiv0,d_1\equiv1,d_2\equiv2\bmod9$ after a common odd scaling prime to three. Indeed translation by $w$ adds $w$ to $S/3$. Make $S/3\equiv1\bmod3$, then translate by a multiple of three to set $d_0\equiv0\bmod9$. Now $d_j\equiv (1+3k)j\bmod9$ for a common $k$. Scale both coordinates by an odd representative of $1-3k\bmod9$. The signs and exceptional index in (2) are taken in this normalization.

## Why the exceptional column is fixed

All calculations in this section are modulo nine or modulo three. Relative to $d_j$, the inner pair is centered at $K_j$ modulo nine and the outer pair at $-K_j$ by (3). After dividing centered coordinates by three, the inner and outer centers reduce to $w_j=j-1$ and $-w_j$. Their half-gaps reduce respectively to
$$
            B_j/3,\qquad z-{\bf1}_{j=1},
            \qquad z=(A_o-2)/3\bmod3.
$$
For the latter formula the half-gap before division is congruent to $A_o+2(d_{j+1}-d_{j-1})$ modulo nine. For the sums after subtracting $C+d_j$, the inner half-gap is unchanged since $9\mid v$ and the outer half-gap gains the digit $e=u/3\bmod3$.

Let $b_j$ now denote the indicator that $B_j/3$ is nonzero modulo three. For $j=0,2$, the common second-coordinate list determines both $b_j$ and the indicator of $z\ne0$. Indeed the digit list is $w_j\pm B_j/3,-w_j\pm z$. When neither gap is active there are two copies of each nonzero digit. With just one active there is a triple at the other center and one zero. With both active there are two zeros and one copy of each nonzero digit. In particular $b_0,b_2$ are common to the mixed rows.

Consider the odd-multiplicity residues of $s+t-C$ modulo nine. In any column they are either absent or consist of two residues $j+3k$. Write $q={\bf1}_{z+e\ne0}$. At $j=0,2$ they are absent precisely when $b_j=q=0$. Otherwise the omitted residue among the three possible ones is
$$
                         p_j=j+3w_j(b_j-q)\pmod9.                \tag{4}
$$
This follows by the four digit patterns above. In column one both centers vanish, so if the parity set is nonempty the omitted residue is $p_1=1$.

Two mixed rows have parity sets differing by a unit shift modulo nine, since adding their different $C$ gives the common polynomial $P$ in this quotient. We show that these sets are empty.


**Three columns.** If all three columns are nonempty, the sum of the three omitted residues is $3+3(b_2-b_0)$, common to the two rows by (4). A unit shift changes that sum by a nonzero multiple of three modulo nine.

**One column.** If only one column is nonempty, necessarily $q=0$. Then $b_0,b_2$ determine the nonempty column, and no unit shift preserves it.

**Two columns.** If exactly two columns are nonempty, their empty columns must differ. Whenever the empty column is zero or two, $q=0$ and exactly one of $b_0,b_2$ vanishes. Thus the other row must have column one empty and $q=1$. If $b_0=0$, the first row has omitted residues $1,5$ in columns one and two. The other has $2,3$ in columns two and zero. A shift taking the first pair of columns to the second must send $1$ to $2$ and $5$ to $3$, impossible. If $b_2=0$, the first row has omitted residues $-3,1$ in columns zero and one and the other has $-1,0$ in columns two and zero. Again the required shifts differ.

Hence the sets are empty. It follows that $b_0=b_2=q=0$. The outer half-gap of the sum in column one is then nonzero modulo three, so its inner half-gap must also be nonzero to cancel parity. Thus $b_1=1$. Since the two ordinary values of $B_j$ agree, the sole exceptional index is $h=1$ in every mixed row.

## Recovering the row without matching permutations

We return to exact rational values. Equation (3) gives
$$
                  F_0=D_0-b,\qquad F_1=D_1,\qquad F_2=D_2+b .
$$
If $K_1=0$, then $F_0+F_2=2F_1$. The two ordinary quadrilaterals are reflections of each other about $(C,F_1)$ and the exceptional one is centrally symmetric there. The common nonzero $P$ would have different reflection centers $C+D_1$ for the two mixed rows, impossible. Hence $K_1\ne0$.

Write $W_j$ for the variance of the four second coordinates in column $j$, with equal weights. Put $E_0=(D_1-D_2)/2$ and $E_2=(D_0-D_1)/2$. The inner pair and outer pair are centered at opposite distances from $d_j$, giving
$$
 \begin{aligned}
 W_0&=(K_0-b)^2+\tfrac12\{B_o^2+(A_o+E_0)^2\},\\
 W_2&=(K_2+b)^2+\tfrac12\{B_o^2+(A_o+E_2)^2\}.
 \end{aligned}
$$
Using $K_0+K_2=-K_1$ and $E_2-E_0=-2K_1$ yields
$$
      W_2-W_0=K_2^2-K_0^2-K_1(2A_h+E_2+E_0).
$$
Thus $A_h$ is fixed. In column one the outer pair is $D_2+A_h,D_0-A_h$, since its entries are $F_2+A_o,F_0-A_o$. Removing them leaves the two entries $D_1\pm B_h$. Only the sign of $B_h$ could still differ between rows.

To rule out opposite signs write
$$
   D=(H^2+J^2)/r,\qquad E=2HJ/r.
$$
Then $D^2-E^2=1$ and $E\ne0$ since $r\ne1,-1$. Inverting (2) gives
$$
             A_o=DA_h+EB_h,\qquad B_o=EA_h+DB_h .
$$
Remove the known entry $D_1+A_h$ from column zero. The remaining triple is
$$
                   D_2-A_h+2b,\quad D_0-b\pm B_o .                \tag{5}
$$
Suppose $B_h$ reverses sign between the rows. Write $\alpha_0=(1-D)A_h$, $\tau=EB_h$, $\eta=EA_h$, $\xi=DB_h$ using the first row. Then $b=\alpha_0-\tau$ and $B_o=\eta+\xi$. The reversal negates $\tau,\xi$, with $\tau\ne0$ since $b_1=1$. The first entry of (5) changes, so on each side it must be an entry of the other side's pair. Thus with $Z=D_2-A_h-D_0+3\alpha_0$ and signs $\epsilon,\delta$,
$$
                  Z-\tau=\epsilon(\eta-\xi),\qquad
                  Z+\tau=\delta(\eta+\xi).
$$
Equal signs give $\tau=\pm\xi$, contradicting $D^2-E^2=1$. Opposite signs give $\tau=\pm\eta$, impossible since $B_h$ is divisible by three and $A_h$ is a unit at three.

We have recovered both $A_h,B_h$. The matrix in (2) for the exceptional index has determinant $H^2-J^2=r\ne0$, so $U,V$ and hence $u,v$ are fixed. Equation (3) determines the centers, and (2) recovers the entire row apart from the translation by $C$ in the first coordinate. The common nonzero parity polynomial forbids two such rows. This contradicts the existence of at least two mixed rows and proves the theorem.

## Scope

The argument uses full crossing both to exclude the unequal widths at different binary levels and to separate the ternary orders of the widths in a mixed row. Allowing internal edges requires more analysis, as in [the general common-axis theorem](Common-axis.md). The proof here uses exact equalities, elementary congruences and the displayed sign cycles only. No enumeration of position bijections or rational slope candidates is needed.

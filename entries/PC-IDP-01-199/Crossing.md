# Connectivity comparisons when a separator splits both queries

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-199](README.md) / [Paper](Crossing.pdf) / [TeX](Crossing.tex) / [Sources](references.md)

## Setting

Use the finite random-cluster model and the four cleared margins $L_x,L_y,H_x,H_y$ of Theorem 2 of the [partial 2-tree manuscript](Width-two.md). This result uses its three-terminal Theorem 1 and the case of Theorem 2 where the queries lie on opposite sides. The additional arm lemma is in [Arms.md](Arms.md).

## Two adjacent triangles

Take distinct sites $4,5$ and on each of their two sides perform either of the following constructions. Use a fresh site $a$ and a fresh site $c$ for the two ends on that side. A triple $(a,i,j)$ denotes an arbitrary partial 2-tree with a 2-tree completion containing $ij$ as an edge. It has mark $a$ and boundary sites $i,j$. Distinct pieces have disjoint edges and meet only at the displayed common sites.


**Parallel arms.** In the parallel construction use $(a,4,5)$ and $(c,4,5)$.

**Angled arms.** In the angled construction take a fresh site $r$ and use $(a,4,r)$ and $(c,5,r)$. The two contacts 4 and 5 may be exchanged.

Label the two marks on the first side $0,2$ and those on the second $1,3$. Allow an additional edge $45$. We may also substitute two-terminal networks with fresh interiors for edges, including $45$.

**Theorem.** For the queries $01$ and $23$, all four cleared margins have nonnegative coefficients in the activities at each fixed $0<q<1$. The arms have no size bound.

Each side contains one end of each query. When both constructions are parallel, regroup the arms by query at the same contact pair. This gives the opposite-side case of Theorem 2. Otherwise put the angled side first and use the label 6 for its fresh site. Orient it as $(0,4,6),(2,5,6)$. The three possibilities for the other side are
$$
 \begin{array}{l|cc}
 \text{Triangle}&(1,4,5)&(3,4,5)\\
 \text{Aligned}&(1,4,7)&(3,5,7)\\
 \text{Reversed}&(1,5,7)&(3,4,7).
 \end{array}
$$
These are the central arrangements where the two branching nodes in the construction tree are an edge and its incident triangle, or two triangles incident with the same edge. A link on any outer side of a triangle can be included in its arm, since the arm admits that side as a completion edge. In the first arrangement the additional edge $45$ can likewise be placed in the third arm. In the two remaining arrangements its degree in a margin is zero, one or two.

## Four-arm coefficient

Put $b=1/q=1+t$. Fix one activity monomial in each arm. By the arm lemma each corresponding two-copy reduced mass table is a nonnegative combination of 38 tables. For each ordered choice of a single state in every arm, perform the indicated mergers of the eight global sites. Use states $0,1,2,3,4$ in the order $A,B_1,B_2,B_3,C$, with $B_i$ joining the pair opposite local site $i$. Count the number $r$ of successful mergers. An unused site in the triangle case remains isolated. When the additional edge is chosen, include its merger once. Write $X,Y,I$ for the indicators of queries $01,23$ and of their exact crossing.

Let primes denote the second copy. The two scores to sum for the first marginal are
$$
\begin{aligned}
 c_*&=(X-X')(Y-Y'),\qquad e_*=XI'+X'I,\\
 S_L&=b^{r+r'}(c_*-e_*),\\
 S_H&=b^{r+r'}\{2b(I+I')-t(c_*+e_*)\}.
\end{aligned}
$$
Multiply by the product of the four input slots indexed by the two ordered states of each arm. The ordinary mass divided by $q^n$ has factor $b^{n-k}$. In each arm the reduced exponent subtracts the rank on its three sites. These remaining exponents count interior vertices less the number of components missing the contacts, hence add across the arms. The remaining global rank is exactly $r$ in the first copy and $r'$ in the second. Thus these sums for degree zero in $45$ equal the desired coefficients multiplied by $2q^{-2n}$ and $2bq^{-2n}$ respectively. When the edge has degree one, impose its absence in the first copy and presence in the second. By the symmetry of the scores this uses precisely half the ordered pairs, giving the corresponding positive factors $q^{-2n}$ and $bq^{-2n}$. Interchanging the queries permutes $0,2$ and $1,3$ simultaneously and exchanges contacts $4,5$. The class of input tables is preserved under exchange of the two boundary labels. This gives the signs for the other marginal as well.

## The degree-two case

If edge $45$ has degree two, contract it in both copies. In each angled side the two arms now meet at the pair formed by the contracted site $s$ and their local site $r$. In each arm use its mark and $s$ as a local query. The opposite-side case of Theorem 2 applies separately on the two sides. They now meet only at $s$.

For completeness let $x_i,y_i,w_i,c_i,p_i$ denote the local probabilities, joint probability, covariance and crossing probability on side $i$. The laws are independent since identifying the two copies of $s$ removes one component in every configuration. The exterior probabilities are $x=x_1x_2$, $y=y_1y_2$, $w=w_1w_2$. A crossing requires that the two local marks be together on each side and that at least one local pair avoid $s$. Thus $p=p_1w_2+w_1p_2+p_1p_2$. With $\ell_i=c_i-x_ip_i$ and $u_i=2p_i-h(c_i+x_ip_i)$, direct expansion gives
$$
\begin{aligned}
 c-xp&=\ell_1w_2+x_1(y_1+p_1)\ell_2
        +x_1x_2\{(y_1-w_1)p_2+p_1(y_2-w_2)\},\\
 2p-h(c+xp)&=w_2u_1+w_1u_2+(2-hx_1x_2)p_1p_2+hc_1c_2\\
  &\quad+hx_1p_1w_2(1-x_2)+hx_2p_2w_1(1-x_1).
\end{aligned}
$$
Here $c_i=\ell_i+x_ip_i$, each $y_i-w_i$ is an event probability, and $2-hx_1x_2=1+q+h(1-x_1)+hx_1(1-x_2)$. Clearing by the squared global partition sum $Z_1^2Z_2^2/q^2$ gives the four signs, exchanging the two queries as needed.

## Exact finite check

The program [crossing.py](crossing.py) checks the coefficients in the variable $t=b-1$. Run it with Python 3.11 or later using only the standard library. Its reference output is in [crossing.txt](crossing.txt). It uses no graph data or files from another entry.

Each score is linear separately in each of the four input tables. The program first sums scores by raw input slots. It then adds the $AC$ column to each of the three distinct $B_i B_j$ columns, one axis at a time, so that the $AC$ coordinate now represents the defect $D$. The fourteen unit choices in these coordinates include the corresponding zero-defect corrections. The other 24 choices use the arm lemma multiplied by $b$ to avoid denominators. The routine **evaluate** applies this expansion and is checked against the explicit list **rays** on each coordinate vector. Thus one test covers $38^4=2085136$ choices. When all current entries have nonnegative coefficients the remaining applications of these nonnegative transformations are unnecessary. This rule also applies to a line on the last axis. The lower comparisons stop after three expansions and the upper comparisons after four. Such a stopping rule cannot discard a negative contribution in another input line.

To verify integer packing, every slot before or after the defect transformation has nonnegative integer coefficients of degree at most two and value at one at most eight on the listed generators. For example the largest possible $AC$ after scaling by $b$ is $b(1+b+t)=2b^2$ at the polynomial level. Intermediate unit choices on a transformed axis contribute either one or zero in each original slot. At most $5^8$ ordered assignments occur, the total rank exponent is at most 14, and the absolute coefficient sum of the bracket in either score is at most 11. The norm of any checked polynomial is therefore at most
$$
                 5^8\cdot 2^{14}\cdot 11\cdot 8^4 < 2^{49},
$$
and the degree is at most $14+1+4\cdot2=23$. At $t=2^{64}$ a nonnegative integer of at most 24 digits with every high bit clear certifies nonnegative coefficients. Indeed the lowest negative coefficient would have no borrow from earlier digits and would set that digit's high bit. An entirely negative evaluation fails the test directly. This proves the required signs at every $t>0$. Two-terminal substitution follows by multiplying the cleared coefficients by the corresponding products of nonnegative separated and joined weights as in the partial 2-tree manuscript.

The argument does not cover two branching nodes separated by a longer chain of triangles in the construction tree. It also does not assert that an arbitrary pair of networks on either side of a common pair can be assembled from these four arms.

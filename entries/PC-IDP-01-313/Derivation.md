# A coefficient census by endpoint partition

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-313](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-313)

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

## Polynomial orientation

Put $P=(Z_{10}Z_{01}-Z_{00}Z_{11})/(1-q)$. At $q=1$ all four $Z$ equal $\prod_e(1+v_e)$, so $P$ is a polynomial in all variables. Each single row has degree at most seven in $q$ and is multiaffine in the activities. Thus $P$ has degree at most thirteen in $q$ and at most two in each activity. The covariance is $-ab(1-q)P/T^2$. For $0\le q<1$ its sign is the opposite of that of $P$.

## Computing the four rows

For each subset of the fifteen base edges merge the corresponding vertex labels. Let $k$ be the number of distinct final labels minus one. Let $a_0,b_0$ be the indicators that the two endpoints of the respective probes have different labels. Let $i_0$ indicate that both indicators are one and the two unordered sets of endpoint labels agree. The exponents in rows $00,10,01,11$ are
$$
 k,\quad k-a_0,\quad k-b_0,\quad k-a_0-b_0+i_0.
$$
Indeed in the last case exactly one merge is redundant when $i_0=1$. Store these exponents together with the five counts of absent edges. There are respectively $900,860,956,895$ distinct keys after collecting identical terms. A record of multiplicity $m$, absence vector $u$ and exponent $k'$ contributes
$$
 m q^{k'}\prod_{j=1}^5 z_j^{n_j-u_j},\qquad n=(6,3,2,1,3)
$$
for group activities $z_j$. Equivalently multiply the row by $\prod_j X_j^{n_j}$ with $X_j=1/z_j$ to obtain the monomial $m q^{k'}X^u$.

## Exact counts

Let $R_{ij}$ be the four reciprocal rows described above. Form $D=R_{10}R_{01}-R_{00}R_{11}$ by adding exponent vectors and multiplying integer multiplicities. For each fixed $u$, take cumulative coefficient sums in $q$ from degree zero upward to divide by $1-q$. The final sum vanishes since all rows coincide at one. Omitting zero coefficients gives the following table for $\widehat P=(\prod_j X_j^{2n_j})P$.
$$
\begin{array}{c|rrrrrrrrrr}
 q\text{ degree}&0&1&2&3&4&5&6&7&8&9\\
 \text{positive}&1327&2417&2572&2096&1453&905&447&143&29&4\\
 \text{negative}&22&2&0&0&0&0&0&0&0&0
\end{array}
$$
All higher coefficients are zero. Thus there are $11393$ positive and $24$ negative terms. In $2\partial_q\widehat P+\sum_{i\in S}X_i^2\partial_i\widehat P$, differentiation in $q$ lowers degree and differentiation in a reciprocal preserves it. All multipliers in these operations are nonnegative. Hence only degrees zero and one can have negative terms, leaving two rows per subset $S$. This reduces the number of sign tests but does not prove those rows positive.

[Sources and related work](references.md)

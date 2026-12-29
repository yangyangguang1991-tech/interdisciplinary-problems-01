# A rank-ten dual example

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-306](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-306)

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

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

## Connected spanning counts

Subdivide every base edge in group $j$ into a path of length $l_j$, with $l=(26,10,909,39,265)$. Leave both probes intact and set all activities to one. Two absent edges in a path would isolate a nonempty internal segment, impossible in a connected spanning graph. Thus a path either transmits with all edges present, or has one break with $l_j$ choices and no transmission. Each disconnected piece of a broken path contains an original endpoint. Consequently after contracting transmitting paths, connectivity on the original vertices is necessary and sufficient.

For each of the four states keep exactly records with exponent zero and multiply their multiplicity by $\prod_j l_j^{u_j}$. Summing gives
$$
\begin{array}{c|r}
00&2745995003438988821\\
10&48532505376895461077\\
01&350363554127435316515\\
11&6192298626368348601635
\end{array}
$$
The product of the first and fourth entries minus that of the middle entries is $13251640757344108385839389535680>0$. The length sum $6\cdot26+3\cdot10+2\cdot909+39+3\cdot265=2838$ gives $2840$ edges with the probes and $8+2838-15=2831$ vertices.

## Duality

The graphic matroid $M$ of this connected graph has rank $2831-1=2830$. Its dual has rank $2840-2830=10$. A set $I$ is independent in the dual if and only if it is contained in the complement of a graphic basis, equivalently if the complement of $I$ contains a spanning tree. This is precisely connectedness of that complement as a spanning subgraph. Complementation is a bijection of the two uniform sample spaces. Both probe indicators are replaced by one minus themselves, so their covariance stays positive. No conditioning on independent-set cardinality is imposed.

[Sources and related work](references.md)

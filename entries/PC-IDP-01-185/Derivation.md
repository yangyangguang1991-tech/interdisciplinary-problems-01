# Replacing terminal networks

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-185](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-185)

The proposed substitution accepts restricted branches and networks satisfying the three-terminal interface tests.

## Terminal identities for unrooted forests

Take all acyclic edge sets of a finite undirected multigraph with mass $\prod_{e\in F}w_e$, $w_e\ge0$. Empty forests and isolated vertices count. For terminals numbered zero through three write $Z$ for total mass, $P,R$ for the respective masses of $0\sim1$ and $2\sim3$, and $J$ for their intersection mass. Let $Y$ be the combined mass of the two exact crossing partitions $\{02,13\}$ and $\{03,12\}$, where each pair denotes one block. Put $\Gamma=ZJ-PR$. Adding two marked edges of activities $s,t$ on the respective pairs gives

$$
Z' = Z+s(Z-P)+t(Z-R)+st(Z-P-R+J-Y).
$$

Indeed each pair must initially be disconnected and precisely the two crossing partitions would then close a cycle. Consequently the Rayleigh difference is $ZY-\Gamma$ and the inclusion covariance is $-st(ZY-\Gamma)/(Z')^2$. Negative correlation asks for $\Gamma\le ZY$. The lower bounds $\Gamma\ge PY,RY$ concern a different direction. Write $\succeq0$ for coefficientwise nonnegativity.

## A direct coefficient test

For a square-free monomial on edge set $S$ the coefficient of a product of two mass polynomials is the sum over $T\subseteq S$ of the first event indicator on $T$ times the second on $S\setminus T$, setting cyclic sets to zero. For a general monomial place doubled edges in both colors first. This proves the finite test by multiplication. The procedure enumerates all colorings, including mixed terms omitted by tests on one deterministic partition. No arbitrary-size conclusion follows without a structural reduction.

Consider disjoint interior networks, each attached to the remaining graph only at its three specified contacts. Keep the marked vertices outside those interiors. For each fixed outside forest and each forest in a network, form the bipartite multigraph of their components with one edge for each shared contact. Components of the glued graph correspond to components of this multigraph, including isolated nodes. If the two forests have altogether $c$ components before identification and share $a$ vertices, the cycle rank of the union is $a-c+c'$ where $c'$ is the new component count, exactly that of the incidence graph. Hence acyclicity and all terminal connection events depend only on the contact partition. Each mass is linear in the five contact masses with coefficients in the outside variables. A product of two masses therefore gives a quadratic in that vector.

## Eliminating the mixed interface terms
For one branch write the host quadratic as $\sum_{i\le j}q_{ij}z_i z_j$ in the five terminal masses $z=(D,X_1,X_2,X_3,C)$, with each mixed term occurring once. Put $N=DC-\sum_{i<j}X_iX_j$, where the indices of singles run from one to three. The triangle substitution $z=(1,x_1,x_2,x_3,\sum_{i<j}x_ix_j)$ certifies coefficient signs for $q_{00},q_{0i},q_{ii},q_{i4},q_{44},q_{ij}+q_{04}$ by reading its constant, linear, square, cubic, quartic and mixed quadratic terms respectively. A three-arm star gives $q_{04}+\sum_i q_{0i}$ from the product of all arms. Collect terms as

$$
 \begin{aligned}
 Q={}&q_{00}D^2+q_{44}C^2+\sum_i(q_{ii}X_i^2+q_{i4}X_i C+q_{0i}(DX_i-N))\\
 &+\sum_{i<j}(q_{ij}+q_{04})X_iX_j+(q_{04}+\sum_i q_{0i})N .
 \end{aligned}
$$

This proves substitution whenever $N,DX_i-N$ have nonnegative coefficients and both host tests hold. For several disjoint branches first test every combination of triangles and stars. Undo one substitution at a time. An internal mark would introduce more states and is excluded.

To read the cubic coefficient $q_{i4}$, choose $x_i^2 x_j$ for $j\ne i$. For $q_{44}$ use $x_i^2x_j^2$. If the three star arms are $a,b,c$, the unnormalized vector is $(1+a+b+c,ab,ac,bc,abc)$. Its $abc$ coefficient in the quadratic is $q_{04}+q_{01}+q_{02}+q_{03}$. This verifies both coefficient extractions. For multiple branches the induction works over the polynomial ring of every unprocessed batch of arms, so coefficientwise signs survive each substitution. Both branch tests are hypotheses. In particular $DX_i-N$ is not assumed to be universally nonnegative for arbitrary networks.

[Source notes and prior work](references.md)

## The gluing step

Take disjoint interiors and disjoint edge variables, with all marks on the host or its boundary. Let two forest restrictions meet in $t$ terminals with partitions $\pi,\sigma$. Their union is acyclic precisely when $(t-|\pi|)+(t-|\sigma|)=t-|\pi\vee\sigma|$. Indeed the components missing the boundary remain unchanged and all touching components of the union are counted by the join. Substitution into the forest edge count gives the equality. Marked connectivity is read from the join. Each exterior event mass is consequently linear in the branch masses. A product of two such masses is a homogeneous quadratic, so a comparison of these products requires the two stated branch hypotheses.

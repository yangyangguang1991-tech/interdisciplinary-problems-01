# A common bag of size four

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-202](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-202)

## Statement

A tree decomposition with bags of size at most four and all four marks in one bag permits reduction along interfaces of size at most three.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Scope of the argument

Contract adjacent equal bags first. For distinct bags of size at most four the intersection has size at most three. Root at the bag containing all four marks. The running intersection property confines a detached subtree's contacts to that separator.

## The local tables for recursion with a marked root
This calculation uses $b=1/q=1+t$, $0<q<1$. The five terminal types are separation, the three possibilities in which just terminal $i$ is alone, and full connection. Write $\rho=(0,1,1,1,2)$ for their ranks. Sum $b^{r(A)-\rho_s}z^A$ over sets of type $s$, with $r(A)=|V|-k(A)$, to obtain $W=(A,B_1,B_2,B_3,C)$. The square table has entries $M_{ij}=W_iW_j$, indexing types from zero. For a symmetric table put

$$
 D=M_{04}-\sum_{1\le i<j\le3}M_{ij},\qquad
 F_i=M_{0i}+\sum_{1\le j\le3,\ j\ne i}M_{ij}+bM_{i4}-tD .
$$


### Construction covered by the first certificate.

Begin with triangles and three-arm stars, allowing missing edges and independent two-terminal substitutions. Join two inputs on the same triple, or use four distinct triples on a set of four to six vertices with each vertex in at least two triples. Interiors are disjoint and meet the local vertex set only at their specified terminals. Choose three local vertices for output. The final step uses the four triples and tests four marks on the local vertex set. In the exceptional pattern $014,015,234,235$ tested at $01,23$, up to relabeling, the first certificate requires at least two of the four inputs to be initial networks. Later strengthened tests must be distinguished from this certificate.

For a triangle with opposite weights $v_i$ the vector is $(1,v_1,v_2,v_3,\sum_{i<j}v_iv_j+v_1v_2v_3)$. For a star it is $(1+b\sum v_i,bv_2v_3,bv_1v_3,bv_1v_2,bv_1v_2v_3)$. Hence $D$ is respectively $v_1v_2v_3$ and $bv_1v_2v_3$. The triangle has $B_iC$ containing $D$ and the star has $AB_i$ containing $bD$, proving coefficient positivity of all $F_i$ in $t$ and the activities. A two-terminal substitution has reduced sums $S,T$ for separation and connection in rank convention. A virtual activity power $j$ in the quadratic table becomes $S^{2-j}T^j$, preserving positivity.

### The covering step.

Let $E_{ij}$ have ones at $ij,ji$ and zeros elsewhere, counting a diagonal once. Write $J=E_{04}$. For the fourteen unordered pairs other than $04$, set $U_{ij}=E_{ij}+J$ if $1\le i<j\le3$, and $U_{ij}=E_{ij}$ otherwise. Then

$$
 M=D J+\sum_{i\le j,\ (i,j)\ne(0,4)} M_{ij}U_{ij}.
$$

For each point $i=1,2,3$ use singleton columns $0i,i4$ and use pair columns $ij$ for the three pairs of distinct points. A column covers the points in its name. Consider the nonnegative fractional covers of unit demands. On the positive support of a vertex the tight rows must have full column rank, since a nonzero kernel direction would allow perturbation both ways. Hence at most three columns occur. Two require distinct private points and both have weight one. Three require all three constraints tight. If one is a singleton, the other two must cover the remaining two rows with independent columns and positive weights. On those rows they must be distinct unit columns, each of weight one, leaving the first row solely to its singleton. Otherwise the three pair weights are all one half. Conversely these supports have full tight rank. Thus there are eight singleton choices, six choices of a pair with a complementary singleton, three choices of two pairs and one half-integral triangle.

Write each such vertex as $1_P/a$, with $a=2$ for the triangle and one otherwise. Set $e=1$ if some selected column contains label four and zero otherwise. The corresponding table is

$$
 V_P=a b^eJ+t\sum_{ij\in P}b^{e-{\bf1}_{4\in\{i,j\}}}U_{ij}.
$$

Assume all entries and all four tests are coefficientwise nonnegative. Fix the activity monomial. For $d_k=[t^k]D>0$, use the coefficients of degree $k+1$ in $M_{0i},bM_{i4},M_{ij}$ as capacities. The $F_i$ inequalities give coverage of $d_k$ at each point. After division by $d_k$ the capacities are a convex combination of vertices plus a nonnegative vector, by the polyhedral decomposition theorem since the recession cone is the orthant. For vertex weight $\theta$ take $(d_k\theta/a)t^k b^{1-e}V_P$ in $bM$. Its $J$ term accounts for $bd_k\theta t^k$. The $i4$ columns spend capacity in $bM_{i4}$ directly, the other columns spend the allocated amount multiplied by $b$. Unused amounts, degree zero, diagonals and levels without demand go to the corresponding $U$. Hence $bM$ is a nonnegative polynomial combination of the thirty-two tables. For initial networks it suffices to use the fourteen $U$ and

$$
                    J+\sum_iU_{i4},\qquad J+b\sum_iU_{0i}.
$$

Subtract $D$ times the first for a triangle and the second for a star. The two explicit vectors above show that all remaining capacities are nonnegative and the remaining defect is zero.

### Local evaluation and integer bounds.

In one color let $r_0$ be the rank on the local vertex set generated by joining the input partitions. Each input contributes its number of internal vertices minus the number of components disjoint from its terminals. This equals its rank less its terminal rank. Thus for output type $i$ the remaining factor is $b^{r_0-\rho_i}$. Do this in both colors. The resulting procedure is linear in each input table. For sorted output types $i\le j$ set

$$
 d_{ij}={\bf1}_{(i,j)=(0,4)}-{\bf1}_{1\le i<j\le3},\qquad
 f_{ij}={\bf1}_{i<j,\ 1\in\{i,j\}} b^{{\bf1}_{j=4}}-t d_{ij}.
$$

Weight the ordered color choices by $b^{r_0+r'_0-\rho_i-\rho_j}$ times $d_{ij}$ or $f_{ij}$. The symmetric sum counts twice the desired test. For a root use instead

$$
 b^{r_0+r'_0-2}\big((X-X')(U-U')-XI'-X'I\big).
$$

Every nonzero parenthesis requires total rank at least two. This computes twice the cleared lower comparison for the first marginal. Interchange the ordered pairs for the second.

For reproducibility enumerate the four-element subsets of the list of all triples, reject vertices of incidence below two and minimize under all permutations. On four, five and six vertices the numbers of shapes are $1,3,2$. Under the stabilizer take the orbits of output triples, triples with one distinguished point, or ordered pairs of disjoint unordered pairs. Include the two parallel-input tests on three vertices. The counts in these three columns are respectively $(1,1,0),(1,1,1),(12,27,27),(7,12,18)$. For each input $E_{ij}$ with $i<j$ include both orders. Apply the linear combinations above independently along each axis. The recorded counts for the integer enumeration in `proof40.py` are

$$
 \begin{array}{c|rr}
 \text{Test}&\text{assignments}&\text{nonzero outputs}\\ \hline
 D&20972544&13238208\\
 F_1&41944064&27520080\\
 \text{ordinary root}&47185920&33070008\\
 \text{restricted root}&1572864&402950
 \end{array}
$$

The reported coefficients are nonnegative. To check the signed integer encoding, the sum of absolute coefficients of the entries of each input is at most $32$ by the displayed formulas. Each local rank is at most five and the remaining score has coefficient norm at most eight. Hence $32^4 2^{10}8=2^{33}<2^{39}$ bounds each result in coefficient norm. Evaluation at $2^{40}$ can therefore be inverted by taking a centered residue, subtracting it and dividing by $2^{40}$ repeatedly. No carry can hide a negative digit.

Induct on construction depth. An input with $m_i$ construction links supplies $b^{m_i}$ times its tests. The cover uses one further $b$ per input, with this factor harmless for restricted initial tables. Multilinearity gives $b^{\sum_i(m_i+1)}$ at the parent. Only after closing the triple tests apply the root calculation once. This proves the stated implication of the finite tests for arbitrary depth in the specified class. The root multiplier includes the separate rank normalization $b^{2|V|-2}$. The argument does not permit placing a measured vertex inside an arbitrary child.

## Converting the decomposition to admissible triples
After contracting equal adjacent bags, assign each edge to a containing bag and root at the marked bag. A vertex occurring in a descendant subtree and outside it must occur throughout the path between its occurrences, hence belongs to the parent intersection. This gives an interface of size at most three. Within each bag pad to four vertices if necessary with isolated dummy vertices. Extend every smaller interface to a triple using unused bag vertices as isolated terminals of that input. Merge all inputs on the same triple by the parallel rule, including individual edges assigned to that bag. The four triples on a four-vertex set give exactly the permitted local pattern. Isolated padding changes neither connectivity nor rank. Induction to the marked bag now uses only the four-vertex root.

## Application

Root the decomposition at the marked bag. Distinct neighboring bags of size at most four meet in at most three vertices after identical bags are contracted. By the connectedness condition on bags containing each vertex, a leaf subtree can meet the rest only at this intersection. Eliminating leaves inductively gives the claimed interface size.

## Derivation for the stated claim

Assign each graph edge to one bag containing both ends, taking the highest such bag. The bags containing both endpoints form a connected subtree, so this choice is unique. Root at the bag with all four distinct marks. Contract identical adjacent bags. At a subtree boundary every vertex represented on both sides occurs in the intersection by connectedness, and an edge spanning two exclusive interiors cannot have any bag. For a fixed child state the only information needed is its partition on this intersection and its count of components missing the intersection. Upon joining, add the latter counts and count the classes of the equivalence relation generated by the partitions and local edges. There are at most five states of a boundary of size three. This proves elimination. To apply a particular finite certificate one must also verify its admissible local patterns and multiplicities.


[Sources and related work](references.md)

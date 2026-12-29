# Parallel matchings in a nine-cell array

Yang-Guang Yang | [ORCID](https://orcid.org/0000-0001-9236-7544)

[Typeset paper](Parallel.pdf) / [Source](Parallel.tex)

## Statement

Consider 36 labeled points with integral coordinates $(s,t)$, four in each cell $(i,j)$ for $i,j\in\mathbb Z/3\mathbb Z$. Coordinates are divisible by $3^\alpha$, where $\alpha\ge0$ is an integer. After division their residues are $i,j$, respectively. The multiset of $s$ in a cell depends only on $i$ and the multiset of $t$ only on $j$. Write $x=s+t$. Each group of cells with fixed $i+j$ has a partition into the following pieces, each at constant $x$.

A pair lies in one cell and its two $s$ values are distinct. A triangle has one point in each of the three cells of the group. No restriction on the valuations of those pair differences or on the triangle coordinates is needed below. All multiplicities count labels.

Suppose that two perfect matchings of the labels have displacements parallel to a common primitive integral vector $(U,V)$. Each displacement in matching $a$ is an odd multiple of $c_a(U,V)$ for a fixed nonzero integer $c_a$. Write $v_2$ for the exponent of two in a nonzero integer and assume $v_2(c_1)\ne v_2(c_2)$ and $U+V\ne0$.

**Theorem.** Necessarily $U\equiv V\ne0\pmod3$. More precisely, the two matchings cannot both preserve rows, both preserve columns or both preserve groups, even if preservation is imposed only on the actual displacements. Crossings between cells are allowed.

## Two counting facts

**Binary levels.** In any nonempty subset closed under both matchings, choose a linear coordinate for which the two matchings have fixed distinct difference valuations $a<b$. Such a coordinate is available from either nonzero projection of the common vector. For each residue class modulo $2^a$ the two classes above it modulo $2^{a+1}$ have equal size by the first matching. The second matching preserves each, so both sizes are even. The subset has size divisible by four. At size four the chosen coordinate has four distinct values. Indeed there are two children of size two and each is paired internally at level $b$.

For a subset of size twelve, at least four distinct coordinate values have odd multiplicity. For each parent the common child size is even and the sum of the common sizes over parents is six. Some parent therefore has child sizes congruent to two modulo four. In either such child take the classes modulo $2^b$. Each has even size by the second matching and at least one has size two modulo four. Its two children modulo $2^{b+1}$ then have odd size. They supply two different values of odd multiplicity in each of the original two children.

**Group means.** Denote the means of the row and column multisets by $a_i,b_j$. The mean of $x$ in a group $i+j=r$ is
$$
 \mu=\frac13\sum_{i=0}^2(a_i+b_{r-i}).
$$
It is independent of $r$. If a group consists entirely of triangles, each of its cells has the same list of four $x$ values and hence has mean $\mu$. Then $4\mu/3^\alpha$ is an integer congruent to $4r$ modulo three. At most one group can consist entirely of triangles. If both matchings preserve a group, the count for twelve labels applied to $x$ forces at least four values of odd multiplicity. Each such value needs a triangle, since pairs contribute even multiplicities. Thus the group consists entirely of triangles. This rules out preservation of all groups, or even of any two.

## Fibers in a row

Assume both matchings preserve rows. First suppose $U=0$. Every set at fixed $s$ is then closed and has size divisible by four. Its size is three times the multiplicity of $s$ in one cell of its row. This forces each cell to have a single $s$ value, precluding pairs and thus contradicting the group means.

If $3$ does not divide $U$, row preservation forces each displacement multiplier in the primitive direction to be divisible by $3^{\alpha+1}$. Then every edge preserves the group, already excluded. We may therefore take $3\mid U$ with $U\ne0$ and $3\nmid V$. Reverse the vector if necessary so $V>0$. In a row partition the labels into fibers of the integer $Vs-Ut$. Each fiber is closed under both matchings, hence has size at least four. Each $s$ occurring in the row occurs in all three columns. At that $s$, distinct columns have distinct $t$ and so belong to different fibers. Consequently there are exactly three fibers, each of size four. Apply the four-label fact to the coordinate $s$. It follows that each $s$ value occurs once per fiber and once per cell. In particular no assumption of distinct points is needed.

Choose a base value $s_i$ in row $i$. Write its four distinct row values as $s_{ik}$ and the three fiber values of $t$ at $s_i$ as $b_{il}$. In each fiber the values of $t$ are
$$
 b_{il}+a_{ik},\qquad a_{ik}=\frac{V}{U}(s_{ik}-s_i).
$$
Each $a_{ik}$ is an integer, being a difference of actual coordinates in a fiber. They are distinct. The $b_{il}$ are distinct as well.

## Comparison of two rows

Use Laurent polynomials over the field with two elements and set
$$
 A_i(z)=\sum_k z^{a_{ik}},\qquad B_i(z)=\sum_l z^{b_{il}}.
$$
They are nonzero by distinctness within each list. The product $A_i B_i$ is independent of $i$ because it counts all $t$ coordinates in the row modulo two, and the column multisets agree from row to row. In the row polynomial for $x$, every pair cancels and every triangle contributes once to every row. Thus the row polynomial for $x$ is also independent of $i$. Replacing its argument by $z^V$ clears the denominator in $s_{ik}=s_i+(U/V)a_{ik}$. We obtain the common polynomial
$$
 z^{Vs_i}A_i(z^{U+V})B_i(z^V).
$$
All factors are nonzero since $U+V$ and $V$ are nonzero. Divide the identities for rows $i$ and $j$ and eliminate the ratio of the $B$ factors using the first common polynomial at $z^V$. With $F=A_i/A_j$ this gives
$$
 z^{V(s_i-s_j)} F(z^{U+V})=F(z^V).                              \tag{1}
$$

For a nonzero rational function let $d(F)$ count all its zeros and poles away from zero and infinity in an algebraic closure, with multiplicities. For every nonzero integer $n$,
$$
 d(F(z^n))=|n|d(F).
$$
Indeed the preimages of a nonzero finite point are the roots of a degree $|n|$ binomial with nonzero constant term, after inversion for $n<0$. Count repeated roots even in characteristic two. Distinct points have disjoint preimages, so a zero cannot cancel a pole. The monomial in (1) contributes nothing to this count. Since $U\ne0$ and $U=-2V$ is impossible modulo three, $|U+V|\ne|V|$. Hence $d(F)=0$ and $F=z^r$ for some integer $r$, the only nonzero scalar in the ground field being one.

Taking least exponents gives $r=\min_k a_{ik}-\min_k a_{jk}$. Equation (1) yields $V(s_i-s_j)+Ur=0$. It follows that
$$
 s_i+(U/V)\min_k a_{ik}=s_j+(U/V)\min_k a_{jk}.
$$
Both sides are actual first coordinates in their respective rows. For different rows this contradicts the residue condition. This excludes row preservation. Exchanging the coordinates proves the column case, since two distinct first coordinates of a pair at constant sum give two distinct second coordinates.

Finally, every displacement multiplier along the primitive vector is divisible by $3^\alpha$ because at least one coordinate of that vector is a unit modulo three. Divisibility of $U$, $V$ or $U+V$ by three would preserve rows, columns or groups, respectively. The only remaining residue direction is $U\equiv V\ne0$. This completes the proof of the theorem.

## Why the two levels matter

Here is an example for equal levels under the displayed array assumptions. Take nonnegative integers $\beta,\gamma$ and put $D=3^{\alpha+1}2^\beta$ and $B=3^{\alpha+1}2^\gamma$. For each column choose an integer $J_j$ with $2^{\gamma+1}J_j\equiv j\pmod3$. Use representatives $i=0,1,2$. The four points in cell $(i,j)$ are indexed by $u,w\in\{0,1\}$ and have
$$
 s=3^\alpha i+uD,\qquad
 t=3^\alpha 2^{\gamma+1}J_j-uD+wB .
$$
The marginal lists and residues have the required form. For fixed $w$ the two values of $u$ form a pair at constant $x$, even with prescribed difference valuation $\beta$. One matching changes $w$ within each cell, fixing $u$. A second sends each label with $w=0$ in column $j$ to the label with $w=1$ in column $j+1$ modulo three, keeping $i,u$. It is a bijection between the two halves of the labels. Each displacement fixes $s$. The second-coordinate differences in the second matching are $3^\alpha 2^\gamma(2(J_{j+1}-J_j)+3)$, of valuation $\gamma$ as for the first matching. Thus two edge-disjoint matchings at a common level can preserve rows.

## Scope

The residual model and the binary group argument are developed in Yang-Guang Yang, [PC-IDP-01-162](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162). For the motivating weighted-block problem see [Jamar Johnson's paper](https://doi.org/10.5281/zenodo.25138893). The fiber argument requires the exact marginal and grouping hypotheses above. It leaves the indicated diagonal direction and pairs of nonparallel directions outside its conclusion. The example concerns the weakened array hypotheses only.

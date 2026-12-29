# Eliminating repeated star centers

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-192](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-192)

## Statement

Partition inversion and Newton interpolation reduce the unbounded star multiplicity in the specified internal class to finite tests.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Scope of the argument

If the dependence on star multiplicity were polynomial its Newton expansion would use coefficients $\Delta^j f(0)$ multiplying $\binom nj$. Nonnegativity of these coefficients suffices on every nonnegative integer. Testing initial values alone is insufficient without control of the degree and differences.

## Eliminating arbitrary multiplicities of isolated star centers
Fix one activity monomial in the two-sample calculation. Use the lower or upper score for one specified marginal and write $b=1/q=1+t$. The induced graph off the marks has at most five nonisolated vertices. An unused edge may be deleted and a doubled edge contracted in both samples, preserving that restriction. A loop gives the common factor $1+z$. Parallel edges give activity $\prod(1+z_e)-1$. Removing an unmarked isolated vertex gives factor $q$, removing a leaf of activity $d$ gives $q+d$, and suppressing a degree-two vertex gives $q+d+e$ and activity $de/(q+d+e)$ since only opening both edges joins the neighbors. With two powers of $b$ restored per removed vertex, a virtual power $j$ in the quadratic calculation gives $b^j(de)^j(1+bd+be)^{2-j}$ for $0\le j\le2$. The other two multipliers are $1$ and $(1+bd)^2$.

Read the induced partitions on the original labels after contraction. A collapsed pair is certain and the crossing is impossible. If both tests become the same event, $c=x(1-x)$ and $p=1-x$, so the lower slack vanishes and the upper slack equals $2(1-x)(1-hx)$. The decomposition $1-hx=1-x+qx$ handles this case directly. With one cross-identification, the crossing means that just the two noncommon marks are joined.

### Inversion.

Each remaining edge has one of two colors. Let $k$ count distinct marks and $m$ other vertices. Write $\alpha,\beta$ for the mark partitions in refinement order. Multiply the score by $b^{2k-|\alpha|-|\beta|}$ to form $W(\alpha,\beta)$. Solve by descending substitution

$$
 W(\alpha,\beta)=\sum_{\pi\ge\alpha,\ \rho\ge\beta}V_{\pi\rho}.
$$

Partitions from separate pieces meeting only at the marks combine by least common coarsening. Thus both restrictions can be checked in each piece separately. With $d$ internal vertices and $j$ components missing every mark over the two colors, use the piece factor

$$
 G_{\pi\rho}=\sum_{\rm colors} b^{d-j}
                 {\bf1}_{\alpha\le\pi}{\bf1}_{\beta\le\rho}.
$$

First remove components missing the marks in the union. Contracting the marks then gives union rank $d$, while the two ranks sum to $2d-j\ge d$. The exponent is nonnegative. Counting the mark blocks and hidden components separately gives the normalized total

$$
                b^{m-2}\sum_{\pi,\rho}V_{\pi\rho}\prod G_{\pi\rho}.
$$

For $m<2$ use direct scores before inversion. Nonzero lower terms require rank at least two, and the upper crossing term has its extra $b$. The small enumeration covers $8(1+1)+64(1+5)=400$ graphs and $35964$ colorings.

### Interpolation.

Write $S\preceq\pi$ when the set fits inside a block of $\pi$. For a direct edge add the two indicators of this condition on its endpoint set. For a star use

$$
 \lambda_S={\bf1}_{S\preceq\pi}+{\bf1}_{S\preceq\rho}
      +b\sum_{\emptyset\ne R\subsetneq S}
            {\bf1}_{R\preceq\pi}{\bf1}_{S\setminus R\preceq\rho}.
$$

Only a monochromatic star leaves the center hidden in the other color. At coordinates with $V_{\pi\rho}\ne0$ enumerate the at most fifteen partitions in each coordinate. For fixed $S$ the distinct nodes are an ordered sublist of

$$
           0,\ 1+t,\ 2+2t,\ 4+3t,\ 4+4t,\ 5+4t,\ 6+5t,\ 7+6t.
$$

Their successive differences have nonnegative coefficients. For this sublist $\lambda_0,\ldots,\lambda_{l-1}$ set $N_i(z)=\prod_{j<i}(z-\lambda_j)$. On those nodes $N_l=0$. Each $N_i$ evaluates coefficientwise nonnegatively by a zero factor or the ordering. Starting at $N_0=1$, the identity $zN_i=N_{i+1}+\lambda_i N_i$ produces every power in the first $l$ terms on the nodes. This handles each multiplicity separately after the activity monomial has been fixed.

### Core coverage.

For internal degree $a_i$, enumerate mark neighbor sets of size at least $\max(0,3-a_i)$. Use internal simple graphs without isolates after separating the stars. At five internal vertices there are $20462$ and $225271$ recorded representatives with three and four marks before restoring the six ordered queries. For each coloring of internal edges collapse its components in each color, join their incident marks and count a hidden component when none is incident. Combine identical partition and hidden-count records with full multiplicities. This computes $G$ exactly.

For a family of vectors take each coordinate minimum in a product with positive test coefficient and its maximum with negative test coefficient. Sum these lower bounds at every degree. A nonnegative lower bound certifies the family. Otherwise split and repeat, down to singleton arithmetic when needed. Positive rescalings by powers of two preserve signs. Lower and upper coverage respectively is $20550,6850$ for three marks with at most four internal vertices and $253885500,52541476$ for four marks there. With five internal vertices the counts are $736632,245544$ and $16726371750,3461514186$. For example $225271\cdot6\cdot12375=16726371750$. These are represented tests including those certified together. Application of this reduction requires the full signed tables, not merely the coverage totals.

## A nonnegative recursion at nonuniform nodes
For ordered nodes $\lambda_0,\ldots,\lambda_{l-1}$ as in the star calculation write $z^m=\sum_{i<l}a_{m,i}N_i(z)$ on the nodes. Start with $a_{0,0}=1$ and other entries zero. The recurrence is $a_{m+1,i}=\lambda_i a_{m,i}+a_{m,i-1}$, with the last term zero at $i=0$. The discarded $N_l$ vanishes on every node. Because each node has nonnegative coefficients, so do all $a_{m,i}$. Multiplying the expansions for separate neighborhoods produces a nonnegative combination of at most the product of their node counts in basis tests. The recurrence is valid even when two multiplicities differ, and entails no division by a node difference.

## Application

The unbounded quantities are exponents of the star factors. Expand their powers on the finite list of factor values in a Newton basis. The nodes need not be equally spaced, so ordinary forward differences in the multiplicities do not justify the reduction. Each neighborhood requires its own expansion before multiplying the nonnegative coefficient combinations.

## Derivation for the stated claim

For nodes $a_0,\ldots,a_j$ the divided difference of $x^n$ is zero for $n<j$ and otherwise is $\sum_{e_0+\cdots+e_j=n-j}\prod a_i^{e_i}$. Indeed the generating series in $n$ starts as $(1-a_0z)^{-1}$ for $j=0$. Subtracting the two series on consecutive shorter lists and dividing by $a_j-a_0$ gives $z^j/\prod_i(1-a_i z)$, a polynomial identity coefficient by coefficient even with coincident nodes. Hence nonnegative nodes have nonnegative coefficients for this interpolation in the Newton basis. Applying it separately to each neighborhood and distributing products preserves the sign after the finite basis tests. The signs of the Newton basis evaluations themselves cannot be inferred from the signs of the nodes.


[Sources and related work](references.md)

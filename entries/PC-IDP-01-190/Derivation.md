# Five nonisolated internal vertices

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-190](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-190)

## Statement

Connectivity covariance is proposed to be nonnegative when deleting four terminals leaves at most five vertices of positive degree.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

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

## Counting the allowed internal vertices after reductions
An unmarked vertex with only marked neighbors is isolated in the induced remainder, even if its full degree is four. Each such center contributes just one star factor after selecting a square-free monomial. A genuine nonisolated internal vertex, by contrast, lies in the finite core. Deleting edges cannot add such vertices, and contracting a marked edge only turns some internal incidences into incidences at a mark. Thus the bound of five survives the deletion and contraction tests. At five core vertices the lower and upper counts for four marks are $225271\cdot6\cdot12375$ and $225271\cdot6\cdot2561$. The finite nonnegative lower scores yield $c\ge xp$ and, on exchanging tests, $c\ge up$. Both imply $c\ge0$ for the specified class.

## Application

After deleting four marks from a graph on at most nine vertices at most five vertices remain. Adding new vertices adjacent only to the marks makes them isolated in the induced remainder. Hence the stated internal-vertex limit is unchanged by any number of these stars, regardless of their individual activities.

## Derivation for the stated claim

Delete the four labelled vertices before counting degrees. For every remaining nonisolated vertex choose an incident edge of the remainder. Both ends are among the at most five vertices so chosen, and the entire induced nontrivial core lies in their simple complete graph after parallel reduction. Each omitted vertex has neighbors only among the marks. With no neighbors it contributes a constant, with one it contributes the same factor for each partition, and with two the two-terminal replacement below applies. Valencies three and four give exactly the star neighborhoods in the interpolation. No bound on the number of these vertices follows or is needed. The sign conclusion uses all of the stated finite input tests.


[Sources and related work](references.md)

# Fitting matrices on strong graph products

For walk-regular graphs with at least one edge per graph the minimum of Li's expression on the real multilinear adjacency span with unit diagonal is $\prod_j n_j c_j^2$, with $c_j=\min_u\mathbb E\sqrt{\lvert1+uZ_j\rvert}$ and uniform eigenvalue $Z_j$ counted with multiplicity.

The conditional one-variable minimum tensors by homogeneity. This optimizes an upper bound and supplies no lower bound on capacity.

## Setting

Which spectral or coloring constraints survive products and extensions? The spectral study and the local coloring problem use different graph operations.

## Spectral reduction

Let $A_j$ be adjacency matrices of walk-regular graphs on $n_j$ vertices and $F=\sum_S a_S\bigotimes_j A_j^{{\bf1}_{j\in S}}$ with real coefficients and $a_\varnothing=1$. Each spectral projection is a polynomial in adjacency and has constant diagonal. Hence $\lvert F\rvert^{1/2}$ also has constant diagonal. For independent uniform eigenvalues $Z_j$ including multiplicity and the corresponding multilinear polynomial $f$,

$$
U(F)=\max_i(\lvert F\rvert^{1/2})_{ii}\operatorname{Tr}\lvert F\rvert^{1/2}
 =(\prod_j n_j)(\mathbb E\sqrt{\lvert f(Z)\rvert})^2.
$$

Conditioning on all but one variable reduces to $\mathbb E\sqrt{\lvert a+bZ_j\rvert}\ge\sqrt{\lvert a\rvert}c_j$, trivially true for $a=0$ and otherwise by division. Iterate. Product polynomials attain equality because each one-variable objective is continuous and coercive. This proves the restricted optimum for the expression in Yinan Li's Proposition 9. For the McLaughlin graph the spectrum $112,2,-28$ has multiplicities $1,252,22$. Substituting $I-A/2$ gives $(\sqrt{55}+22\sqrt{15})^2/275$. The diagonal phase action preserves the functional. Local minimality in the full Hermitian space is stronger than evaluation on this span.

## A local rectangle problem

In the Davies array let $R_{ic}$ be the columns in row $i$ colored $c$. Assign color $c$ in a new row to columns $S_c$, a partition of all columns. The minimum cost for this partition under the local constraint is

$$
\sum_{i,c}\max(0,\#(R_{ic}\cap S_c)-1).
$$

At most one match may remain per old row and color. Every excess match can be changed to any color different from its new-row color without creating another match. With bit zero at the first column, candidate masks of cost 18 for the array and its transpose are

$$
\begin{gathered}
 (10488325,348240,656640,5243040,50372618),\\
 (5245445,696400,327690,10506240,50333088).
 \end{gathered}
$$

For a lower bound tabulate minimum costs by color and subset size. Discard any subset for which the other four minimum costs with complementary total size already put the sum above 17. Search the remaining disjoint masks. This reduction preserves every partition of cost at most 17. The extension test imposes constraints only on rectangles using the new row.

## Local minimality on the McLaughlin graph

Fix $d\ge1$. Put $F_0=I-A/2$, $T=F_0^{\otimes d}$, $N=275^d$ and $B=(133+4\sqrt{33})/5$. A fitting matrix $F$ is Hermitian with unit diagonal and vanishes at distinct nonadjacent pairs in the strong power. Complex edge weights are allowed. Put $\rho(F)=\min_D\|DFD^*-T\|_F$ over diagonal unitaries, using the Frobenius norm. We prove that for constants $a_d,\epsilon_d>0$,

$$
\rho(F)\le\epsilon_d\quad\Longrightarrow\quad
 U(F)\ge B^d+a_d\sqrt{\rho(F)}.
$$

The orbit is locally isolated also among fitting matrices of rank at most $23^d$.

**Neighborhood compression.** 
The strongly regular parameters are $(275,112,30,56)$. Spectral substitution gives the range projection of $F_0$ as $P=(2I-A)/30+(14/3)J/275$ with $J$ all ones. Put $Q=I-P$. On the 112 neighbors of vertex $i$ the induced graph is 30-regular. The corresponding principal submatrix of $P$ has eigenvalue $266/275$ on constants. Its rank on their complement is at most 21, since restriction followed by centering kills the two independent vectors $\mathbf1,Pe_i$ in the 23-dimensional range. The trace and trace of the square on this complement are

$$
\frac{2\cdot111+30}{30}=\frac{42}5,\qquad
 \frac{4\cdot111+120+112\cdot30-30^2}{900}=\frac{84}{25}.
$$

Here the local adjacency trace and squared trace moment before removing constants are zero and $112\cdot30$. Equality in Cauchy--Schwarz forces 21 nonzero eigenvalues, each $2/5$. Thus $v^*Pv\le(2/5)\|v\|^2+(39/7700)|\mathbf1^*v|^2$ on that neighborhood. For a real symmetric or skew-symmetric edge matrix $K$, sum over columns and split into orthogonal blocks. With $s=K\mathbf1$ we get

$$
\|QKQ\|_F^2=\|K\|_F^2-2\|PK\|_F^2+\|PKP\|_F^2
 \ge \tfrac15\|K\|_F^2-\tfrac{78}{7700}\|s\|^2+\|PKP\|_F^2 .
$$

**One factor.** 
For a real symmetric edge matrix $H$ with $QHQ=0$, $s=H\mathbf1$ is perpendicular to constants by $\operatorname{Tr}(QH)=0$, since $Q$ is constant and nonzero on edges. Set

$$
x=Qs/114,\quad X=\operatorname{diag}(x),\quad K=H-XA-AX,\quad
 y=K\mathbf1=s-114x .
$$

Then $Ax=2x$, $Ay=-28y$ and $QKQ=-4QXQ$. The row and column of $PKP$ along $\mathbf1/\sqrt{275}$ give $\|PKP\|_F^2\ge2\|y\|^2/275$ since $Py=y\perp\mathbf1$. With $Y=\operatorname{diag}(y)$,

$$
\langle K,YA+AY\rangle=2\|y\|^2,\qquad
 \|YA+AY\|_F^2=2(112-28)\|y\|^2.
$$

Thus $\|y\|^2\le42\|K\|_F^2$. The compression bound yields
$(2/25)\|K\|_F^2\le16\|QXQ\|_F^2\le16\|x\|^2$.
Also $P_{ii}=23/275$, so $\|QXQ\|_F^2\ge(229/275)\|x\|^2$ by subtracting at most $2\|PX\|_F^2$.
Expand $\langle K,QXQ\rangle$. Diagonal terms vanish. Terms involving $AX,XA,XJ,JX$ vanish by $x\perp y$, those with $AXJ,JXA$ by $Ax=2x\perp y$, and $JXJ=0$. Thus

$$
4\|QXQ\|_F^2=|\langle K,AXA\rangle|/900.
$$

The diagonal, adjacent and other entries of $A^2$ are $112,30,56$, giving

$$
\|AXA\|_F^2=\sum_{ij}x_i x_j((A^2)_{ij})^2
 =[112^2-56^2+2(30^2-56^2)]\|x\|^2=4936\|x\|^2 .
$$

Since $4(229/275)>10\sqrt{2\cdot4936}/900$, we have $x=0$ and $K=H=0$.

For real skew-symmetric $H$ with the same support and compression, solve $(112I-A)z=H\mathbf1$ on the complement of constants. With $Z=\operatorname{diag}(z)$, $K=H-(ZA-AZ)$ satisfies $K\mathbf1=0$ and $QKQ=0$ since $AQ=2Q$. Hence $K=0$ by the compression bound. Conversely all such commutators are killed. Taking real and imaginary parts extends both results to complex symmetric and skew-symmetric matrices.

**Tensor factors.** 
Let $S$ be the complex space supported on the diagonal and edges. For $H\in S$ with $QHQ=0$ subtract $(DF_0+F_0D)/2$ using the diagonal part $D$ of $H$. This removes the diagonal without changing the compression. Splitting under transpose and applying the one-factor result gives the kernel

$$
\mathbb CF_0\oplus L\oplus R,\quad
 L=\{DF_0:\operatorname{Tr}D=0\},\quad R=\{F_0D:\operatorname{Tr}D=0\}
$$

with $D$ diagonal. Left multiplication by $Q$ on $L$ is injective. Indeed $QDF_0=0$ implies $QDP=0$, and transposition gives $PDQ=0$. Hence $D$ commutes with $P$, which is nonzero on every edge of a connected graph. Thus $D$ is scalar and trace zero forces zero. Right multiplication by $Q$ is likewise injective on $R$. These tests also prove directness.

Set $P_d=P^{\otimes d}$ and $Q_d=I-P_d$. The support space is $S^{\otimes d}$ by definition of strong product. For $Q_dHQ_d=0$, let $Q^{(i)}$ act by $Q$ only in coordinate $i$. Then $Q^{(i)}HQ^{(j)}=0$ for all $i,j$ since $Q^{(i)}P_d=0$. Taking $i=j$ and splitting each factor into kernel and complement puts $H$ in $(\mathbb CF_0\oplus L\oplus R)^{\otimes d}$. For $i\ne j$ the test retains only terms with $L$ at $i$ and $R$ at $j$, and is injective on their sum. All mixed components vanish. The remaining pure left and pure right products give exactly $DT+TE$ with arbitrary diagonal $D,E$, since separate diagonal factors span all diagonals. Conversely every such matrix has zero compression. Zero diagonal gives $E=-D$, and Hermitian symmetry gives $[D+\overline D,T]=0$. Connectivity forces the real part of $D$ to be constant. The remaining kernel is precisely $i[Z,T]$ with real diagonal $Z$.

**Spectral growth.** 
Compactness gives a minimizing phase. Conjugate by it and put $H=F-T$, $h=\|H\|_F$. Differentiating $\|F-e^{itZ}Te^{-itZ}\|_F^2$ at zero gives real Frobenius orthogonality to every $i[Z,T]$. Compactness of the unit sphere in this orthogonal complement within the allowed zero-diagonal Hermitian space gives $\|Q_dHQ_d\|_F\ge c_d h$ for some $c_d>0$.

The $r=23^d$ nonzero eigenvalues of $T$ have modulus at least $m=15^d$. For $h<m/4$ retain the $r$ eigenvalues of $F$ of modulus above $m/2$ to form $G$ and put $E=F-G$. Weyl's inequality gives $\|E\|_{\rm op}\le h$ and $\|G-T\|_{\rm op}\le2h$. On the range of $P_d$ the block $P_dGP_d$ is invertible with inverse norm at most $2/m$. Its rank exhausts that of $G$. The zero Schur complement gives

$$
Q_dGQ_d=Q_dGP_d(P_dGP_d)^{-1}P_dGQ_d,\qquad
 \|Q_dGQ_d\|_F\le8\sqrt N h^2/m .
$$

Thus $\|E\|_F\ge c_d h/2$ for sufficiently small $h$, proving rank isolation. Also $\operatorname{Tr}|E|^{1/2}\ge\sqrt{\|E\|_F}$. The square root is Lipschitz away from zero. Weyl's inequality and disjoint spectral supports give

$$
\operatorname{Tr}|F|^{1/2}\ge\operatorname{Tr}|T|^{1/2}-O_d(h)+\sqrt{c_d h/2}.
$$

Finally $U(F)\ge(\operatorname{Tr}|F|^{1/2})^2/N$ by averaging, with equality at $T$ by constant diagonal. Here $\operatorname{Tr}|T|^{1/2}=(\sqrt{55}+22\sqrt{15})^d$. Shrinking the neighborhood proves the claim. No uniform constants or global optimality are asserted.

## Details of the grid certificate

The array in the finite test is byte-identical to Jason Davies's cited grid at the fixed revision. The test records its SHA-256 digest. There are $\binom{26}{2}$ choices of two rows and as many choices of two columns. Testing equality of the four entries gives zero monochromatic rectangles among the $105625$ choices.

To detail the lower certificate, fix a color $c$. Let $T_j$ be the set of old rows in which column $j$ has that color. For a selected set of columns $S$ the penalty is

$$
 L_c(S)=\sum_{j\in S}|T_j|-\left|\bigcup_{j\in S} T_j\right|.
$$

This counts precisely the excess hits, row by row. Adding column $j$ increases the penalty by the number of its rows already hit. Thus a depth-first traversal in increasing column order visits every subset of penalty at most 17 once and may prune a larger partial cost. For either orientation the minima at sizes zero through eight, capped at 18, are

$$
\begin{array}{c|rrrrrrrrr}
 c &0&1&2&3&4&5&6&7&8\\\hline
 0,1&0&0&0&0&2&4&5&9&14\\
 2,4&0&0&0&0&0&4&5&10&15\\
 3  &0&0&0&0&0&3&5&9&14
\end{array}
$$

No larger set has penalty below 18. For sizes summing to 26, the sum of these minima is at least 15. This can also be seen without enumerating size vectors. Each row minimum for sizes through eight is at least $5s/2-10$ at size $s$, and larger sizes already exceed the budget. Therefore a feasible choice below 18 differs from each of its final size minima by at most two. Storing a subset when its cost is within two of the running minimum retains all necessary subsets, since running minima only decrease.

For each of the 35 surviving size and cost profiles in either orientation, order the five lists by length. Recursively add a mask from the next list only when disjoint from the union already chosen. At depth five disjointness gives a partition because the sizes sum to 26. The search reaches no such leaf. The displayed cost-18 witnesses therefore attain the exact local optimum. The reproducible implementation and the two tables appear in test 02 of the study. The proof allows the old rows to acquire rectangles among themselves. It cannot settle feasibility of a larger rectangle-free square.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

Conditioning on all other eigenvalues leaves an affine function $a+bZ$. For $a\ne0$, the expected square root of its absolute value is at least $\sqrt{\lvert a\rvert}\,c$ by scaling. For $a=0$ the lower bound is zero. Iteration uses product spectral multiplicities.

## Passing from the fitted matrix to the exact minimum
On the diagonal every nonempty adjacency monomial vanishes because the factors are loopless. If two product vertices are distinct and nonadjacent, some coordinate is neither equal nor adjacent, so each monomial vanishes there as well. Thus the whole coefficient space with constant coefficient one is admissible. For a distinct eigenvalue $\lambda$ of $A$ the projector is $\prod_{\mu\ne\lambda}(A-\mu I)/(\lambda-\mu)$, with $\mu$ running over the other distinct eigenvalues. Its diagonal is constant by walk regularity and equals its rank divided by the order. Tensoring these projectors proves the trace formula even at repeated product eigenvalues. Finally a nonzero eigenvalue with positive mass forces the objective in the corresponding single variable to tend to infinity as $|u|\to\infty$. Continuity gives actual minimizers and hence equality in the successive conditional bounds.

## Application

For fixed other eigenvalues the expression under the square root is $|a+bZ_j|$. If $a\ne0$ its square-root mean is at least $\sqrt{|a|}c_j$ by taking $u=b/a$. The same lower bound is zero at $a=0$. Iterating leaves the constant coefficient one. Products of univariate minimizers attain the bound, and squaring introduces $c_j^2$ for each factor.

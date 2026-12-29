# Independent strong elements at zero cluster weight

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-381](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-381)

## The two determinants

Let $M$ be a finite matroid on an ordinary set $E$ of size $m$ and two labelled probes $e,f$. For $0<q<1$ and positive $w_i$, put $h=1-q$, $\nu(A)=|A|-r(A)$ and $z(A)=q^{\nu(A)}\prod_{i\in A}w_i$. Normalize on $A\subseteq E$ by $Z=\sum z(A)$. Write $X,Y$ for the indicators that $A$ spans $e,f$, respectively, and $I$ for the event that $e,f$ are parallel nonloops in $M/A$. Put

$$
 P=Z^2\mathbb E I,\qquad N=Z^2\operatorname{Cov}(X,Y),\qquad D=P-hN.
$$

The four masses for the two probe bits divided by $Z$ are the expectations of

$$
 1,\quad w_e(1-hX),\quad w_f(1-hY),\quad
 w_ew_f\big((1-hX)(1-hY)-hI\big).
$$

Indeed when neither is spanned the two increments of rank add unless the two become parallel, in which case only one rank is gained. If either is spanned the nullity changes add. The determinant of the undivided masses, in the order $00,10,01,11$ with convention $00\cdot11-10\cdot01$, is $-hw_ew_fD$. The determinant after dividing each mass by $Z$ is $-hw_ew_fD/Z^2$. Dividing the original determinant by the square of the undivided total gives the covariance of **inclusion**. The covariance of **closure** before insertion is $N/Z^2$.

## Passing to the appropriate minor

Split $E$ into weak and strong coordinates. Write $x_i=w_i$ on weak coordinates and $x_i=1/w_i$ on strong ones. Multiply each numerator by the product of $x_i^2$ over the strong coordinates. A monomial corresponds to two samples, with exponent on coordinate $i$ equal to the number of samples containing $i$ if weak and the number missing it if strong. On setting all variables outside $J$ to zero, delete the omitted weak elements and contract the omitted strong set $T$. All surviving terms acquire the common factor $q^{2\nu(T)}$, by $\nu(T\cup A)=\nu(T)+\nu_{M/T}(A)$. The closure and parallelism tests commute with this contraction.

For $P,D$ consider supports $J$ whose minor has a circuit containing both probes. For $N$ require in addition that its ordinary set spans each probe. Call these the admissible supports for the indicated numerator. On an inadmissible restriction the respective polynomial vanishes identically. Indeed if no common circuit exists the probes are in different direct components, so the law factors, and a parallel pair after contraction would lift to a common circuit. A missing span makes one indicator identically zero. Here we use the elementary circuit description of matroid components. To lift a circuit from a contraction, extend an independent set obtained by removing one of its elements by a basis of the contracted set. The fundamental circuit of the removed element contains all the surviving circuit members by minimality in the contraction. Thus the support of every nonzero term contains an inclusion-minimal admissible support.

## No strong element retained

Work after removing the discarded factors. For a minimal $P,D$ support with only weak coordinates, a common circuit uses every ordinary element, since deleting any unused one would preserve it. The restriction is this circuit. Its ordinary set $W$ is independent, it spans neither probe and the only crossing sample is $W$. Hence $N=0$ and the coefficient of $\prod_{i\in W}x_i$ in both $D$ and $P$ is one, including the empty product.

For a minimal $N$ support, choose a common circuit with ordinary part $W_0$. Extend $W_0$ to an ordinary basis $B$. Each probe is outside $\operatorname{cl}(W_0)$ but in $\operatorname{cl}(B)$. After contracting $W_0$ the two become parallel nonloops, so their fundamental supports on $B\setminus W_0$ coincide and are nonempty. To see the equality, removing any one basis element in that contraction tests the span of two parallel elements in the same way. Thus the ordinary supports $U,V$ of the two fundamental circuits on $B$ intersect. Their union already spans both probes and puts them in one component, since their fundamental circuits meet. Minimality forces the whole ordinary set to equal $U\cup V$, and hence to be independent.

Conversely, for an independent ordinary set covered by two such overlapping supports, deleting any member destroys at least one span. Independence makes the ordinary law a product with probabilities $p_i=w_i/(1+w_i)$. Consequently

$$
 N=\prod_{i\in U\cup V} w_i(1+w_i)
 \left(1-\prod_{i\in U\cap V}p_i\right).
$$

The exponent-one coefficient on the whole union is one. Disjoint supports instead give zero covariance.

## Minimal supports retaining strong coordinates

Write $W$ for the surviving weak set, $H$ for the surviving strong set and $b=|H|\ge1$. For either admissibility test, contraction of any $x\in H$ destroys all common circuits. In the closure case contraction preserves the two full spans. No common circuit contains $x$, since contracting a member of a circuit preserves the circuit with that member removed. Take a common circuit $W_0\cup\{e,f\}$ with $W_0\subseteq W$.

Every $x\in H$ is in the closure of this circuit, since otherwise contracting it preserves the restriction. It lies outside $\operatorname{cl}(W_0)$. A loop cannot be essential, and a nonloop in this flat could replace a member of the independent set $W_0$ in a basis of the flat. Contracting that basis would then give a parallel nonloop pair even after first contracting $x$. This is impossible. Therefore $W_0+x$ spans the circuit and all of $H$. The restriction to $W_0,H,e,f$ already meets both tests. Minimality gives $W=W_0$ and **every** $W+x$ is a basis of rank $|W|+1$.

Let the fundamental support of $x$ on $W+e$ be $\{e\}\cup U_x$. For $i\in W$, contract $W\setminus\{i\}$. In rank two the three elements $e,f,i$ are distinct nonloop directions. The image of $x$ is outside the direction of $i$. It must be parallel to $e$ or $f$, since a third direction relative to $e,f$ would give a circuit through $x,e,f$ that lifts to a forbidden one. It is parallel to $f$ precisely when $i\in U_x$, by testing the exchange of $i$ for $x$ in $W+e$. In the basis $W+x$ the ordinary parts of the fundamental supports of $e,f,y$ for another $y\in H$ are therefore

$$
 U_x,\qquad W\setminus U_x,\qquad U_x\mathbin{\triangle}U_y.
$$

Indeed the coordinate $i$ is exchangeable exactly when the new element and $x$ are in different directions in the quotient just described. Each support also contains $x$ before contraction. In $M/x$, if $U_x$ and $U_y$ were incomparable, the fundamental circuit of $y$ would meet both those of $e,f$, joining them in one component. Hence the supports form a chain. Equal supports give parallel elements by the same exchange test.

### Rank of an arbitrary subset

Order $W$ by the successive differences of this chain, so all $U_x$ are prefixes. Take a path with rim edges $W$, one new hub, the probe $e$ to the first path vertex, $f$ to the last, and a spoke $x$ to position $|U_x|$. Repeated spokes are allowed. Include $e,f$ as spokes at prefixes $\varnothing,W$. The exchange test also applies to these extreme positions. In particular the support of any second spoke on the basis made of $W$ and a first spoke consists of the first spoke and the intervening rim interval.

For any selected rim set $B\subseteq W$ and selected spokes $A$, let $l$ be the number of distinct selected prefixes after discarding $B$ from each. In the contraction by $B$ two selected spokes become parallel if the interval between them lies in $B$, by the preceding support formula. Take one from each remaining position in order. The first is a nonloop. Each later spoke has a coordinate in its fundamental support on $(W\setminus B)+e$ that does not occur in any earlier support, namely a newly included rim edge. It is outside the span of all earlier spokes, since they lie in the basis hyperplane obtained by omitting that coordinate. Hence

$$
 r(B\cup A)=|B|+l.
$$

The graph gives the same count by contracting the selected rim edges and counting distinct spoke endpoints. This proves equality of rank functions, including subsets with arbitrarily many spokes.

### The two coefficients

Write $k$ for the number of distinct positions occupied by **strong** spokes, so $r(H)=k$. This rank can be smaller than the rank of the whole minor. In the graph the only crossing sample is the whole rim with no spokes. Indeed both endpoints must coalesce without touching the hub. Conversely this sample is a crossing. Every omitted rim edge or contracted spoke therefore destroys all crossings, proving the converse minimality assertion for these fans. In the exponent-one coefficient of $P$ the complementary sample consists of all $b$ spokes. Its nullity is $b-k$, giving $[x_J]P=q^{b-k}$ in the reduced normalization.

Here is a direct computation of $D$ that avoids a limiting independence assumption. The insertion determinant equals the negative of $h w_e w_fD$. Work with the normalized ordinary weights after inversion and leave probe weights formal. Track the state zero or one according as the current path vertex is disconnected from or connected to the hub in the partial graph. In row-vector convention the matrices for an ordinary spoke of weight $v$ and a rim step of weight $w$, respectively, are

$$
 B(v)=\begin{pmatrix}1&v\\0&1+qv\end{pmatrix},\qquad
 L(w)=\begin{pmatrix}1+w&0\\1&w\end{pmatrix}.
$$

An open spoke adds nullity exactly when the state is one. A rim step always enters a fresh vertex. This explains every entry, including the two choices giving state zero from zero on a rim step. Before any ordinary step the two rows for the first probe are $(1,0),(0,w_e)$. The last probe supplies the columns $(1,1)^{\mathsf T},(w_f,qw_f)^{\mathsf T}$. Thus multiplying determinants **before** inversion gives

$$
 D=\prod_{i\in W}w_i(1+w_i)\prod_{x\in H}(1+qw_x).
$$

After inversion each ordinary spoke factor becomes $x_i(x_i+q)$. The coefficient for the full square-free support in $D$ is exactly $q^b$, and that in $N$ is $q^{b-k}(1+q+\cdots+q^{k-1})$. Restoring discarded factors multiplies all three answers by $q^{2\nu(T)}$. In particular repeated spokes affect the two individual coefficients but cancel out of their ratio.

## A bound uniform over the relative sizes of the variables

After inversion each minimal admissible support $J$ has a positive square-free coefficient at least $q^{2m}$, since $2\nu(T)+b\le 2m$. All remaining monomials are divisible by at least one such square-free monomial with a positive extra degree. Choose one divisor for each remaining term. The sum of absolute coefficients of each numerator is at most $3\cdot4^m$, by the ordered-pair expansions of $P$ and of the two products in $N$ and the bounds $q,h\le1$. At $0<x_i\le\epsilon\le1$ the absolute remainder assigned to a divisor $x_J$ is therefore at most $3\cdot4^m\epsilon x_J$. Summing over $J$ bounds the error relative to the sum of leading terms by $3\cdot4^m\epsilon/q^{2m}$. The argument applies when the polynomial is nonzero. With no admissible supports it vanishes identically.

## A uniform closure estimate

Assume the entire strong set is independent. Then $\nu(T)=0$ and the retained strong elements remain independent in every restricted minor, so $b=k$ in each mixed case. In the weak case the leading coefficient of $N$ is one. In the mixed case it is $1+q+\cdots+q^{k-1}\ge1$. Thus $3\cdot4^m\epsilon$ bounds the relative error for $N$ uniformly. Taking $\epsilon\le1/(6\cdot4^m)$ leaves at least half of each leading sum. At $q=0$ give independent sets their activity products and all other sets mass zero. The asserted closure comparison extends by polynomial continuity since $Z\ge1$. The same strictness criterion persists for positive finite activities. This argument does not give a uniform positive lower bound for the leading coefficient of $D$.

[Manuscript](proof.md) / [References](references.md)

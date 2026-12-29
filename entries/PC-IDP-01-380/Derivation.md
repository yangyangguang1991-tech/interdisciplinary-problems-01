# A supermodular comparison at a corner

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-380](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-380)

Under the mixed-activity and free-rank hypotheses in this study, the joint law of the span indicators dominates the product law of the same marginals on supermodular tests.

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

## Derivation

For arbitrary finite lists of probes remove all of them when sampling the ordinary set. For each probe $g$ separately the two-probe inclusion sign applies with each ordinary element $i$ treated as the other probe. The conditioning step in the proof below shows that the marginal vectors are ordered. It is enough to treat a single probe at a time for this ordering. No assertion of a joint coupling of all the conditional span vectors is needed. For an extreme corner the threshold $q^{2m}/(6\cdot4^m)$ only increases as $m$ decreases. Thus the corner proof also supplies the sign in all these smaller instances.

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

## The rank estimate by counting complementary samples

Use $R$ for the rank of the minor including its probes. Write $\bar A=E\setminus A$, $J=\sum_A I(A)$, $g(A)=X(A)(Y(A)-Y(\bar A))$, $W(A)=q^{m-r(A)-r(\bar A)}$. We prove the estimate for the coefficient with every ordinary exponent one. For a general exponent pattern contract its doubled set $B$ and delete its absent elements. The identity

$$
\nu(B\cup A)=\nu(B)+\nu_{M/B}(A),\qquad \nu(A)=|A|-r(A),
$$

shows that both coefficients acquire precisely $q^{2\nu(B)}$. Neither rank nor dual rank increases.

The probes have a common circuit exactly when $J>0$. Remove the probes from such a circuit and contract the remainder to see one direction. For the converse lift the parallel pair from the contraction, using a basis of the contracted set. If $J=0$, the components of the probes differ. Exchanging the two colors on the component of $f$ preserves $W$ and negates $g$, so this coefficient of $N$ vanishes too.

**A cancellation preserving the weight.** 
For each red set $A$ take the largest flat $H$ of the ordinary restriction internally spanned by both colors, as constructed above. It includes all ordinary loops. Fix $H$ and its coloring. In $M/H$ the permissible colorings of the remaining ordinary elements are exactly those admitting no nonempty ordinary flat internally spanned by both colors. Indeed such a flat lifts to a larger one, and a larger one descends because each color already spans $H$ internally. For both colors the original rank is $r(H)$ plus the contracted rank, and probe tests can be read in the contraction. If the probes now have no common circuit, the component exchange still works. A doubly spanned nonempty flat would have a doubly spanned nonempty component, and swapping a whole component preserves this criterion. Thus cancellation occurs separately at each value of $r(A)+r(\bar A)$. Call the colorings for which the probes survive in a common circuit retained, and denote their number by $L$.

**Blocking classes.** 
In a matroid with a common circuit, a nonloop ordinary element is blocking if contracting it destroys every common circuit. We show that there are at most the rank many parallel classes of such elements. Fix a circuit $W_0\cup\{e,f\}$. A blocking element $x$ lies in no common circuit, since contracting an element of a circuit leaves the remainder a circuit. It is in the closure of the fixed circuit, since otherwise that circuit persists. It is outside $\operatorname{cl}W_0$. Indeed, if inside, replace a member of its fundamental circuit in $W_0$ by $x$. The new set is a basis of the same flat and adjoining $e$ or $f$ separately increases its rank by one. After contracting $x$ and the other members of that basis, $e,f$ are parallel nonloops, a contradiction. Restrict to the fixed circuit and all blockers. Each $W_0+x$ is now a basis.

With respect to the basis $W_0+e$, let the fundamental support of $x$ be $\{e\}\cup U_x$ where the dependent element itself is omitted. After contracting $W_0-i$ for $i\in W_0$, the elements $e,f,i$ are distinct directions in rank two. Here $x$ is not parallel to $i$. It must be parallel to $e$ or $f$, since otherwise the circuit $\{e,f,x\}$ would lift to a common circuit through $x$. The basis exchange test says that it is parallel to $f$ exactly for $i\in U_x$. In the basis $W_0+x$, another blocker $y$ therefore has fundamental support $\{x\}\cup(U_x\triangle U_y)$, by testing replacement at each coordinate. After contraction of $x$ the supports of $e,f$ on $W_0$ are $U_x$ and its complement. If $U_x,U_y$ are incomparable the support of $y$ meets both, putting the probes in the same component, a contradiction. Thus the sets are nested and equal sets correspond exactly to parallel elements. There are at most $|W_0|+1$ classes, including the rank-one case.

**Encoding the surviving colorings.** 
Set $k=r(H)$. In the ordinary restriction after contraction the remaining coloring is monochromatic on each difference in a complete flag of flats. To construct such a flag choose a color failing to span the whole nonempty set. Extend its closure to a hyperplane. The complement is monochromatic and within the hyperplane the same prohibition on a doubly spanned flat holds. Repeat, ending at the empty flat since there are no loops. There are at most $R-k$ layers. A representative of each layer recovers it by adjoining that representative to the preceding flat and closing.

Read representatives from the bottom upwards. Start with $S$ empty. If the representative can be contracted in $M/(H\cup S)$ without losing all common circuits, add it to $S$. Otherwise record the index of its blocking parallel class in a fixed order. It is a nonloop since the preceding layers do not span it. There is a hyperplane $T$ of the full matroid containing $H\cup S$ and avoiding both probes. In the final contraction reduce a common circuit to a parallel pair by contracting its ordinary members, extend one probe to a basis and take the closure of the basis with that probe removed. Lift this flat through all contractions.

For fixed $T,H$ and fixed internal colors, set $d=|T\setminus H|$. Record each accepted element by its identity among those $d$ elements, and record one color per layer. During reconstruction the preceding $S$ determines the blocking classes. Any representative of the recorded class gives the same next flat, since the elements are already parallel modulo $H\cup S$ and earlier layers contain $S$. The two kinds of symbols use disjoint alphabets of total size at most $d+R-k$. The flag length is determined by the ordinary rank. Hence there are at most $2^{R-k}(d+R-k)^{R-k}$ records.

For fixed $T,k,d$, at most $\binom{d+k}{k}$ choices of $H$ are possible. Scan $T$ in fixed order, skipping elements already in the closure of the accepted set. Accept a member of $H$ and reject anything else until $k$ acceptances, then pad with rejections to length $d+k$. The accepted basis recovers $H$ by ordinary closure, including when $k=0$. There are at most $2^{|T|-d}$ internal colorings. Dividing the count for this $T$ by $2^{|T|}$ gives the bound

$$
\sum_{k=0}^{R-1}\sum_{d\ge0}2^{-d}\binom{d+k}{k}2^{R-k}(d+R-k)^{R-k}
 \le12\cdot7^R R! .
$$

Indeed for $s=R-k$ use $(d+s)^s\le2^ss!\exp((d+s)/2)$ and sum the negative binomial series. The fixed-$k$ term is at most $(4\sqrt{\mathrm e})^s s!(1-\sqrt{\mathrm e}/2)^{-k-1}\le7^s s!6^{k+1}$. Now $\sum_{s=1}^R s!\le2R!$ by induction. For each $T$ fix a basis. Every red subset of $T$ containing it gives $I=1$, accounting for $2^{|T|-R+1}$ sets disjoint across hyperplanes by closure. Therefore $L\le6\cdot14^R R!J$.

**A smaller count for graphic matroids.** 
Contract $H$ and collapse parallel ordinary edges temporarily to single edges. Each such class must be monochromatic, or it would itself be doubly spanned. Consider the connected graph component of the probes on $n\le R+1$ vertices. A common cycle with the probes removed gives two vertex-disjoint paths from the ends of $e$ to the ends of $f$, allowing either pairing and paths of length zero. Choose such a pair minimizing total length with fixed tie breaking. If they occupy $s$ vertices they have $s-2$ edges and are induced in the ordinary graph by minimality. Each external vertex has at most three neighbors on each path, or it supplies a shortcut. Number both paths from zero in the same direction from $e$ to $f$. If cross edges have indices $(i,j),(k,l)$ with $i<k,j>l$, then $k-i+j-l\le2$. Otherwise exchange tails using the two edges, shortening the pair. Thus for each value of the index sum there are at most two cross edges. At most $6(n-s)+(s-2)+2(s-1)\le6R$ ordinary edges touch the paths.

Color the path edges red and all other touching edges blue. The new red set witnesses $I=1$. A nonempty doubly spanned ordinary flat would supply a vertex block of size at least two connected internally in both colors. Red isolates each path from all other vertices, and within each path there are no blue edges. A block missing both paths would already have violated the original prohibition. Thus expanding parallel classes and restoring $H$ leaves the maximal flat unchanged. It can be recovered from the output, so the same pair of paths can be found again. Recording at most $6R$ erased colors suffices and $L\le64^R J$.

**The term at independence.** 
At unit weight $0\le\sum_A g(A)$ by Harris's inequality for the increasing events $X,Y$ and the decreasing event $Y(\bar A)$. Write $\mathcal U,\mathcal V$ for the events of failing to span $e,f$ respectively, and $\overline{\mathcal V}=\{A:\bar A\in\mathcal V\}$. Expanding the complements yields

$$
\sum_A g(A)=|\mathcal U\cap\mathcal V|-|\mathcal U\cap\overline{\mathcal V}|
 \le |\mathcal U\cap\mathcal V|-|\mathcal U\mathbin{\square}\mathcal V|.
$$

Here we use Reimer's counting inequality for disjoint occurrence, as stated by van den Berg and Jonasson. If the tests are nonloops in distinct components of $M/A$, the absent ordinary elements in each probe's component provide disjoint witnesses. Indeed restoring all of $A$ and all elements outside that component still fails to span the probe, so every smaller choice works. Thus only sets $A$ contained in some hyperplane avoiding the probes need be counted, by the same circuit reduction as above. Assign each such set to the first eligible hyperplane in a fixed order. Within $2^T$ the assigned class is upward closed. Adjoining a fixed basis of $T$ preserves the assignment and gives $I=1$, with at most $2^{R-1}$ preimages. We have proved $\sum_A g(A)\le2^{R-1}J$.

**Perturbing the constant term.** 
Let $w_0=\min_A W(A)$. By subadditivity $r(E)\le r(A)+r(\bar A)\le2r(E)$, so $W(A)/w_0\le q^{-R}$. Separate the constant $w_0$ and use exact cancellation on the remainder before bounding it by $w_0(q^{-R}-1)L$. Since $\sum_A W(A)I(A)\ge w_0J$, this proves the absolute coefficient ratio bound $2^{R-1}+(q^{-R}-1)K$ with $K=6\cdot14^R R!$ or $64^R$ in the graphic case, and simultaneous vanishing when $J=0$.

For $R\ge1$ and $h\le1/(2\sqrt{RK})$, Bernoulli's inequality gives $q^R\ge1-Rh\ge1/2$. Thus $h(q^{-R}-1)K\le2Rh^2K\le1/2$ and $h2^{R-1}\le1/4$ because $K\ge4^R$. This proves $D\ge P/4$ coefficientwise. For the full set $G$ including probes, the dual rank formula yields

$$
Z_{+,M}(w)=q^{-R}\prod_{i\in G}(q w_i)\,
                  Z_{+,M^*}((qw_i)^{-1}:i\in G).
$$

Complementation swaps both rows and columns in the probe determinant and maps ordinary exponents $j$ to $2-j$ up to positive factors. Hence the sign conclusion also follows using the applicable bound for the dual. The graphic count requires that the matroid to which it is applied be graphic.

## Mixed activities and two-separations

For $m\ge1$ ordinary elements put

$$
c_0=q^5/4,\quad \lambda=\frac{c_0^{m+1}q^{4m}}{6\cdot8^m},\quad
 \delta_0=1,\quad \delta_{j+1}=\lambda\delta_j^{5m}.
$$

Call $i$ free when $\min(w_i,w_i^{-1})>\delta_{m+1}$. Suppose the free set has rank at most three, or rank at most $d\ge4$ with $1-q\le1/(2\sqrt{6d\,14^d d!})$. We prove the inclusion sign under these hypotheses. The same estimates will explain the conditions needed for closure tests.

**Essential operations.** 
Choose a subset of the free elements to be interior parameters. Label other ordinary elements weak or strong, with designated operation deletion or contraction respectively. When there is a common circuit, say these operations are essential if each separately eliminates every common circuit. In that case every crossing sample, meaning a set with $I=1$, contains all weak elements and no strong element. An omitted weak element could be deleted, and a chosen strong one could be contracted first, preserving a crossing.

Use $u,v$ for the two span probabilities, $p$ for the crossing probability, $C$ for the covariance of spans and $R=1-hC/p$ when $p>0$. Work in the connected component containing both probes. Other direct factors cancel and have no essential elements. In a two-separation $L,B$ with $r(L)+r(B)=r(L\cup B)+1$ and both sizes at least two, add one virtual element to each side. On the left, contract a maximal subset of $B$ independent over $L$. It has size $r(B)-1$. Keep just one further element completing it to a basis of $B$. This realizes the left piece as a minor with the retained element as virtual probe. The ranks on $L$ are unchanged and the span indicator of the virtual element at $A\subseteq L$ is $\ell(A,B)=r(A)+r(B)-r(A\cup B)$. For $B'\subseteq B$ we have

$$
\ell(A,B')=\ell(A,B)\ell(L,B').
$$

Every term is zero or one. Monotonicity handles zero factors. When both factors are one, enlarging $B'$ to $B$ in the presence of $L$ increases rank by $r(B)-r(B')$. Submodularity puts the increase in the presence of $A$ between this same value and the increase with no left set. This proves the formula, using the ordinary two-sum construction of Choe and Wagner.

If probes are on opposite sides denote the left exterior and interface indicators by $X,V$ and the right interface and exterior by $S,Y$. Their respective probabilities are $u_L,v_L,u_B,v_B$. The rank formula gives product density $(1-hVS)/K$ where $K=1-hv_Lu_B$. Applying it after adjoining each probe gives new indicators $X+I_L S$, $Y+I_B V$ and crossing $I_L I_B$. Thus

$$
p=p_Lp_B/K,\qquad R=R_L R_B/K,\qquad
 u=u_L+u_B p_L R_L/K .
$$

For example the joint moment times $K$ is
$u_Lv_B-h\mathbb E(XV)\mathbb E(SY)+p_L\mathbb E(SY)+p_B\mathbb E(XV)$.
Subtracting the new marginal product gives the ratio formula. Each local crossing is possible and any crossing surviving a designated operation on one side could be combined with a crossing on the other. Thus essentiality passes to both pieces.

With probes together on the left, replace the right by one ordinary virtual element of weight $\alpha/(1-\alpha)$ where $\alpha$ is its interface span probability under the right law. The virtual element is neither loop nor coloop, so $0<\alpha<1$. The two effective masses have ratio $\alpha/(1-\alpha)$ before the extra factor $q$ when the left already spans it. This gives the same test probabilities. Left operations commute with the minor construction. If the right has an essential weak element mark the replacement weak, since deleting the right realizes deletion of this virtual element. For an essential strong element use contraction of the whole right. These types cannot coexist since then no crossing sample would remain in the replacement. If all right elements are interior, mark the virtual element interior. The new interior rank does not increase, because its representative belongs to the original interior set and the realization uses only deletions and contractions.

**Lower bound before approaching a corner.** 
With every designated operation essential we claim $R\ge c_0^m$ for arbitrary positive interior parameters under the stated rank and cluster-weight assumptions. Use induction on the augmented ground set. For two or three elements the connected cases are parallel elements with $R=1-hu$ or a three-element circuit with $R=1$. With no ordinary element the parallel test has $u=0$. In an opposite-side split the ordinary counts add to $m$ and $K\le1$. On the same side the new count decreases strictly. Removing any direct component away from the tests can only strengthen the resulting estimate.

In a connected piece of size at least four without a two-separation, parallel and series pairs are impossible. Deleting one element leaves a connected matroid. Otherwise split the deletion into two direct parts with one of size at least two. Putting the removed element into the other part makes a separation of order at most two, a contradiction. By duality the same holds after contraction. Therefore there are no essential external elements here. The partition between the ordinary set and the two probes cannot be a two-separation, so the ordinary rank is the full rank. For rank bounded by $d$ under the small-$h$ condition, the preceding coefficient theorem gives $R\ge1/4$.

For rank at most three add independent coloops if needed. Their factors cancel. Write $x_i=qw_i$ and

$$
W(q,x)=\sum_A q^{3-r(A)}x_A,\qquad S(x)=W(0,x),
$$

now including the two probe variables. For a simple rank-three matroid Zhao and Zhou's Proposition 3.2 and their spanning-set theorem give

$$
\Delta W=h^2\Delta S+qh\mathcal R(q,x),\qquad
 \Delta W=W_eW_f-WW_{ef},
$$

with $\Delta S\ge0$ on positive weights and $\mathcal R$ coefficientwise nonnegative in $q,x$. Evaluate at zero probe weights. The four polynomials $W,W_e,W_f,W_{ef}$ have $q$ degrees at most $3,2,2,1$ since the probes are not parallel. Therefore $\deg_q\mathcal R\le2$. Use $P_W,D_W$ for the crossing and difference numerators with ordinary $W$ masses. Changing variables in the probe determinant gives $q^2\Delta W=hD_W$. Divide out $h$ and let $q$ tend to one at fixed $x$. This gives $\mathcal R(1,x)=P_W(1,x)$, so

$$
D_W\ge q^3\mathcal R(q,x)\ge q^5P_W(1,x)\ge q^5P_W(q,x).
$$

The last step uses nonnegative exponents in the ordinary masses. The common normalization cancels in the ratio. This completes the induction.

**Bounding the tail of the polynomial.** 
Among the $m+1$ disjoint intervals $(\delta_{j+1},\delta_j]$ at least one contains no value $\min(w_i,w_i^{-1})$. Put $a=\delta_j$ and $\epsilon=\delta_{j+1}$. Use elements above $a$ as interior, a subset of the free set. Remaining weights are either weak with $x_i=w_i\le\epsilon$ or strong with $x_i=1/w_i\le\epsilon$. Divide $D,P$ by the square of the product of all strong weights, obtaining $\widehat D,\widehat P$ as polynomials in the exterior $x_i$. For an exterior subset $J$, setting all other exterior variables to zero deletes the discarded weak elements and contracts the discarded strong set $T$, multiplying the two-sample expressions by $q^{2(|T|-r(T))}$.

Assume there is a common circuit. Call $J$ admissible when the restricted minor retains a common circuit. On inadmissible restrictions both polynomials vanish identically by direct-sum cancellation. Thus every nonzero monomial support contains a minimal admissible set. On such a set the retained operations are essential, so both restricted polynomials contain $x_J=\prod_{i\in J}x_i$ as a factor. To obtain exactly this monomial in $\widehat P$, pair any crossing with a configuration choosing just the retained strong elements. Including discarded factors the total nullity is at most $2m$ and the interior weight product at least $a^{2m}$. Hence $[x_J]\widehat P\ge q^{2m}a^{2m}$. After division by $x_J$ and passage to zero in the remaining variables, the essential bound gives

$$
[x_J]\widehat D\ge c_0^m q^{2m}a^{2m}
 \ge L_0,\qquad L_0=c_0^{m+1}q^{4m}a^{3m}/2^m.
$$

Expanding ordered pairs of samples bounds the sum of absolute coefficients by $3\cdot4^m a^{-2m}$. Every other monomial can be assigned to a minimal admissible subset of its support and is at most $\epsilon x_J$ on evaluation. Since $3\cdot4^m a^{-2m}\epsilon=L_0/2$, we obtain $\widehat D\ge(L_0/2)\sum_J x_J>0$. If no common circuit exists then the inclusion covariance is zero. This proves the mixed-activity sign with strictness for positive probes in the common-circuit case.

**Supermodular comparison.** 
Here is the conditioning step used in the approach of Steve and Remy Altes. Apply the sign theorem also in every minor obtained by fixing ordinary elements and with one ordinary element moved into the probe list. These instances satisfy the same rank hypotheses. Indeed the threshold decreases with the ordinary count, because both the prefactor decreases and the exponent and number of iterations increase. With fewer ordinary elements the free set is a subset of the surviving original free set. Contractions only decrease its rank. With no ordinary elements the comparison is direct.

For any future span probe $g$, write $x$ for its span probability. Inserting it gives opening odds $w_g(1-hx)$. Nonpositive inclusion covariance with the element being conditioned implies its opening probability cannot increase under conditioning that element present instead of absent. By the odds formula the span probability before inserting $g$ cannot decrease. For several span probes apply this argument separately with other probes absent. Thus the two conditional marginal vectors $p_0,p_1$ are ordered. By induction on the number of ordinary variables the conditional expectations of every supermodular test dominate its independent-coordinate extensions at $p_0,p_1$. The independent extension is the multilinear expectation at product Bernoulli marginals. Each mixed second derivative is the expectation of a nonnegative mixed difference, and all pure second derivatives vanish. It is convex on the segment from $p_0$ to $p_1$, so averaging the two conditional inequalities proves the result at the unconditional marginals. This proof gives a closure comparison. The binary rank-four example tests the sign of actual inclusion.

[Manuscript](proof.md) / [References](references.md)

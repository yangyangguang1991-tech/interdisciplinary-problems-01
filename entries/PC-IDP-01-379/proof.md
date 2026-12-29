# Tree and cut supports for graphs

In the all-weak case the proposed initial closure supports are minimal trees whose two probe paths share an edge. In the all-strong connected case they are minimal cuts separating both pairs.

The graph interpretation uses paths for closure and the two complementary exponent conventions. A minimal edge set need not have least cardinality.

## Setting

How do rank, dual rank and extreme activities control closure and inclusion covariance? We give a direct determinant expansion and examine the hypotheses of rank-dependent estimates.

## An exact determinant

Take a finite matroid with ordinary set $E$ of size $m$ and two probes $e,f$. Give $A\subseteq E$ weight $z(A)=q^{\#A-r(A)}\prod_{i\in A}w_i$ with $0<q<1$ and $w_i>0$. Let $Z$ be its total mass, $h=1-q$, $X,Y$ the indicators of spanning $e,f$ and $I$ the indicator of a parallel nonloop pair in the contraction by $A$. Put $P=Z^2\mathbb E I$, $N=Z^2\operatorname{Cov}(X,Y)$ and $D=P-hN$. On inserting the probes, apart from their own weights, the four factors for neither, first, second and both are

$$
1,\quad 1-hX,\quad 1-hY,\quad (1-hX)(1-hY)-hI .
$$

Indeed the only extra nullity beyond the individual increments comes from a parallel nonloop pair. Taking the two-by-two determinant yields inclusion covariance $-hw_e w_fD/Z_+^2$ for the new normalizer $Z_+$. If the probes lie in different direct components the determinant vanishes by independence.

For a monomial in a two-sample numerator, delete absent coordinates and contract doubled coordinates. The latter operation factors out a common positive weight because both samples contain those elements. In the remaining ground set the samples are complementary. The coefficient of $N$ is

$$
\sum_{A\subseteq E} q^{m-r(A)-r(E\setminus A)}
 X(A)\bigl(Y(A)-Y(E\setminus A)\bigr).
$$

Replace the indicator product by $I(A)$ for $P$. For a red-blue partition, repeated intersection of the ordinary closures of red and blue elements within the current flat gives a descending chain of flats. Every flat internally spanned in both colors survives by monotonicity. The terminal fixed point is itself internally spanned, proving uniqueness of the maximal such flat.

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

## Two explicit tests

For the binary example represent columns by the four low bits of $1,2,4,8,3,5,9,14$, and test the first and last. With $q=t^2$ and all weights $1/t$, a set of size $s$ and rank $r$ contributes $t^{s-2r}$. Sum over all 256 sets by the two probe bits. Multiplying the joint-minus-product determinant by an appropriate power of $t$ gives the sign of

$$
(1-t)(1+t)^2(16-16t-68t^2-48t^3-11t^4-t^5).
$$

The last factor has negative derivative on the positive axis, is positive at zero and negative at one. The rational bracket in the result is checked by integer substitution. The ordinary columns include the independent set $2,4,8,3$.

For the graph test use ordinary edges $04,02,56,46,36,14,26,16$ and formal edges $e=05,f=13,i=34$. Write $I_{ab}(A)$ for the parallel nonloop indicator of probes $a,b$ after contracting $A$. For each ordinary subset add $I_{ei}(A)I_{fi}(E\setminus A)$ to the left count and $I_{ef}(A)+I_{ef}(A\cup\{i\})$ to the right. For a graphic matroid this compares the unordered endpoint-component pairs, excluding loops. The totals are 9 and 6. This is a counterexample to that coefficient test only.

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

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the argument

In a minimal weak graph support an unnecessary cycle edge can be removed while keeping a chosen spanning tree. To justify the particular closure witness, the tree must retain the shared probe-path edge. For the strong case the complementary object is a cut.

## Minimal terms at mixed corners
Partition the ordinary set into strong elements $S$ and weak elements. Put $x_i=1/w_i$ on $S$, $x_i=w_i$ elsewhere and $\widehat B=B/w_S^2$ for $B=N,P,D$. Here $w_A=\prod_{i\in A}w_i$. For $J\subseteq E$ form the minor by contracting $A_0=S\setminus J$ and deleting the weak elements outside $J$. Call $J$ admissible for $P,D$ if the minor has a circuit containing both probes. For $N$ also require both probes to be spanned by $J$. Minimality below always means inclusion minimality for the specified polynomial.

### Support reduction.

Setting the variables outside $J$ to zero forces both samples to contain $A_0$ and neither to use a deleted element. Nullity adds as $\nu(A_0\cup A)=\nu(A_0)+\nu_{M/A_0}(A)$, where $\nu(A)=|A|-r(A)$. Thus one extracts $q^{2\nu(A_0)}$ and evaluates the corresponding polynomial of the minor in the remaining coordinates. If the probes have no common circuit they lie in different components and all three polynomials vanish. If a probe is unspanned its closure indicator is identically zero. Hence every nonzero monomial has support containing a minimal admissible set. We compute the coefficient of $x_J$ for each such set, omitting the extracted factor. Since inversion exchanges exponents zero and two, the required coefficient in the minor is the ordinary square-free coefficient.

### Only weak elements retained.

For $P,D$ a common circuit must use all of $J$ by minimality. Every proper subset is independent. Neither probe is spanned, and the only crossing sample is $J$, with complementary sample empty. Thus the coefficients are one. This includes the empty set for parallel nonloops. For $N$, extend the ordinary part of a common circuit to a basis of $J$. That basis preserves spanning and the circuit, so $J$ is already independent. The two fundamental circuits have ordinary supports whose union is $J$ by minimality and whose intersection is nonempty by connectedness of the probes in the fundamental graph. In the joint event both supports are selected, giving coefficient one in $Z^2\mathbb E(XY)$. In the product event at least one element is selected twice. Thus the coefficient of $N$ is one.

### A strong element retained.

Work in the reduced minor. Put $W=J\setminus S$, $B_0=J\cap S$, $b=|B_0|>0$. Contracting $s\in B_0$ preserves spanning whenever present, so must destroy all common circuits. In particular $s$ is not a loop and is on no common circuit, since contracting a member of a circuit leaves a circuit on the other members. Fix any common circuit $K\cup\{e,f\}$. Then $K\subseteq W$. Each $s$ lies in the closure of this circuit, since otherwise contraction preserves the circuit. In fact $s$ is outside the closure of $K$. If it were in that closure, choose $i\in K$ in its fundamental circuit. Exchanging $i$ for $s$ works in both $K+e$ and $K+f$. In the restriction to $K\cup\{e,f,s\}$ after contracting $s$, both $(K-i)+e$ and $(K-i)+f$ are bases. The fundamental circuit of $f$ in the first contains $e$, a contradiction. Thus $K+s$ spans the circuit. Retaining $K$ and every strong element preserves both spanning and the common circuit. Minimality gives $K=W$. This holds for every common circuit. Consequently $W+e$, $W+f$ and every $W+s$ are bases, with a unique common circuit.

### Why the supports form a chain.

In the basis $W+e$ let the fundamental support of $s$ be $\{e\}\cup U_s$. Write $U_e=\varnothing$, $U_f=W$. Contract $W-i$ for $i\in W$. The elements $i,e,f$ form a rank-two triangle. Each $s$ is a nonloop outside the parallel class of $i$ since $W+s$ is a basis. If it is parallel to neither $e$ nor $f$, the triangle $e,f,s$ lifts to a circuit through both probes and $s$, impossible. By basis exchange the class is that of $f$ exactly for $i\in U_s$. Thus in the basis $W+s$ the fundamental support of any other spoke $t$, including a probe, is

$$
                 \{s\}\cup(U_s\mathbin{\triangle}U_t).
$$

Indeed exchanging $i$ for $t$ is legal exactly when the two classes differ in the rank-two contraction. If $U_s,U_t$ are incomparable, contract $s$. In the basis $W$ the supports of $e,f,t$ are $U_s,W\setminus U_s,U_s\mathbin{\triangle}U_t$. The third meets both of the others. The fundamental graph connects $e$ to $f$, contradicting essentiality of $s$. This proves nesting without a representability hypothesis.

### Ranks and the graph.

Order $W$ by successive set differences so that the supports $U_s$ are prefixes. Draw the edges of $W$ as a path and draw every spoke from a separate hub to its prefix endpoint. The test spokes $e,f$ have endpoints at the start and finish. To check arbitrary ranks, contract $W'\subseteq W$. This removes exactly $W'$ from every fundamental support in the contracted basis. The parallel classes of spokes are indexed by distinct prefixes $U_s\setminus W'$. One representative of each selected class is independent. In increasing prefix order the first support uses $e$ in the fixed basis (the basis element itself has support $\{e\}$), and each subsequent support uses a new coordinate. An element requiring a new basis coordinate is outside the span of the preceding elements, all of which are spanned by the old coordinates. Thus the rank is $|W'|$ plus the number of represented classes. This verifies equality with the graphic rank on every subset. In particular $k=r(B_0)$ counts distinct occupied positions.

### The three coefficients.

A crossing requires the full path and no ordinary spoke. Otherwise the path endpoints either remain separated away from the hub or are connected to the hub. The complementary sample consists of all $b$ ordinary spokes and has nullity $b-k$. Thus the coefficient of $P$ is $q^{b-k}$. For $p=\mathbb E I>0$ put $R=D/P=1-h\operatorname{Cov}(X,Y)/p$. For the two-port composition use the formula of the two-separation calculation, also in [the two-port report by Liu](https://zenodo.org/records/25149280/files/report_two_port.md). If the adjoining interface probabilities are $v,s$, then $R'=R_LR_R/(1-hvs)$. The right marginal becomes the right outer marginal plus $v p_R R_R/(1-hvs)$, with $p_R$ the right crossing probability. A single path step has zero marginals, $R_R=1$, and crossing probability tending to zero as its weak variable tends to zero. It resets the limiting right marginal to zero. The parallel spokes at one position form one block with equal tests of success probability $a$, crossing probability $1-a$ and ratio $1-ha$. As the reciprocal variables tend to zero, $a$ tends to one. Between consecutive occupied positions there is a path step, so all denominators tend to one. Thus $R\to q^k$, including the case of just one position on an empty path.

Every mixed minimal set for one of the three tests is minimal for all three. Indeed spanning follows from any strong element, and deleting any weak element destroys the unique common circuit. Contracting a strong element destroys all common circuits, and further minors preserve separation of the probes. All monomials in the reduced inverted polynomials therefore contain $x_J$. After division by $x_J$, the denominator in $D/P$ has a positive constant term. Taking the limit gives the coefficients of $D$ and $N$ respectively as

$$
                   q^b,\qquad q^{b-k}\sum_{i=0}^{k-1}q^i .
$$


### Dominating the remainder.

Restore $q^{2\nu(A_0)}$ in every minimal coefficient. Each resulting leading coefficient is at least $q^{2m}$, as $2\nu(A_0)+b\le2m$. Write $L_B$ for the sum of the minimal terms of $\widehat B$. For $0<x_i\le\epsilon\le1$, every nonminimal variable product is bounded by $\epsilon q^{-2m}L_B$ by removing a contained minimal product. The two-sample expansion bounds the sum of absolute coefficients by $3\cdot4^m$. Therefore

$$
       |\widehat B-L_B|\le 3\cdot4^m\epsilon q^{-2m} L_B .
$$

If there are no minimal sets the support reduction gives the zero polynomial. This proof uses the intersection and circuit structure of the specific minor, even when the original matroid has no graphic representation.

## Minimal supports in the two graphic limits
For weak edges, independence makes the support a forest. Each fundamental support is a path and their intersection contains an edge, so their union is connected. No edge lies outside it. Conversely a tree exhausted by these paths loses at least one span upon any deletion. For strong edges the retained minor has no weak path edges. It consists of parallel nonloops between two contracted components. Thus removing the retained set separates both pairs and adding back any edge joins both. Conversely a minimal simultaneous cut in a connected graph must have this form, since adding any one removed edge must reconnect at least one pair. A cut for just one pair need not be such a witness.

## Application

On a tree the two closure tests require all edges of the two unique paths. A shared edge gives a common random factor, whereas disjoint paths use independent edges. Removing unused edges leaves the union of the paths. In the inverted convention omitted cut edges instead carry the small variables.

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

[Fan enumeration](fan_check.py) / [Output](fan_check.txt)

Run from this directory with Python 3.11 or newer. Keep assertions enabled.

```text
python -B fan_check.py
```

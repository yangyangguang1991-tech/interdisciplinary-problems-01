# Strict closure correlation below one

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-401](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-401)

In the proposed interval strict positivity is equivalent to a common circuit together with ordinary span of both tests.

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

Both full spans and a common circuit are necessary by the direct-component and missing-span tests. Conversely remove the two probes from a common circuit and extend the remaining independent set $A$ to an ordinary basis $B$. In the contraction by $A$ the probes are parallel nonloops spanned by $B\setminus A$. They have the same nonempty fundamental support there. Pick $i$ from it. In the original matroid $i$ belongs to a fundamental circuit with each probe, since deleting $i$ from $B$ destroys each span.

Condition on $i$. For each probe separately, the rank estimate below applied after deletion of the other probe gives strictly negative inclusion covariance with $i$. Indeed the common circuit gives a crossing of positive weight and $D\ge P/4$ in the rank case, with strict inclusion transferred by complementation in the dual case. Insertion odds are strictly decreasing in the conditional span probability. Thus both differences of span probabilities, present minus absent, are strictly positive. The conditional covariances are nonnegative by the closure comparison in the two minors. The covariance of the conditional means is the product of those two positive differences and the positive variance of the bit $i$. Total covariance is strictly positive.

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

**Supermodular comparison.** 
Here is the conditioning step used in the approach of Steve and Remy Altes. Apply the sign theorem also in every minor obtained by fixing ordinary elements and with one ordinary element moved into the probe list. These instances satisfy the same rank hypotheses. Indeed the threshold decreases with the ordinary count, because both the prefactor decreases and the exponent and number of iterations increase. With fewer ordinary elements the free set is a subset of the surviving original free set. Contractions only decrease its rank. With no ordinary elements the comparison is direct.

For any future span probe $g$, write $x$ for its span probability. Inserting it gives opening odds $w_g(1-hx)$. Nonpositive inclusion covariance with the element being conditioned implies its opening probability cannot increase under conditioning that element present instead of absent. By the odds formula the span probability before inserting $g$ cannot decrease. For several span probes apply this argument separately with other probes absent. Thus the two conditional marginal vectors $p_0,p_1$ are ordered. By induction on the number of ordinary variables the conditional expectations of every supermodular test dominate its independent-coordinate extensions at $p_0,p_1$. The independent extension is the multilinear expectation at product Bernoulli marginals. Each mixed second derivative is the expectation of a nonnegative mixed difference, and all pure second derivatives vanish. It is convex on the segment from $p_0$ to $p_1$, so averaging the two conditional inequalities proves the result at the unconditional marginals. This proof gives a closure comparison. The binary rank-four example tests the sign of actual inclusion.

[Manuscript](proof.md) / [References](references.md)

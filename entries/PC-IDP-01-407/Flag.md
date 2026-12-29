# A sharper count and a larger interval

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-407](README.md) / [Main argument](proof.md) / [Sources](references.md)

## A sharper count for the flag argument

Keep the notation of the complementary-sample argument. In particular $R$ is the rank including both probes, $J$ counts the red sets for which the probes become parallel nonloops, and $L$ counts the retained colourings. The signed numerator is $N$ and the comparison is $D=P-(1-q)N$. All statements concern coefficients in the ordinary activity variables.

**Proposition.** For $R\ge1$ one may take
$$
 K_R=2\cdot8^R R!\quad\hbox{in general},\qquad
 K_R=64^R\quad\hbox{for a graphic matroid}.
$$
Either valid choice gives
$$
 0\le 1-q\le\frac1{\sqrt{R K_R}}
 \quad\Longrightarrow\quad
 D\succeq\frac38 P ,
$$
where the symbol compares every coefficient. In the graphic case the argument uses the path count proved in the main text. In particular on a graph with $n\ge2$ vertices the sufficient range includes $1-q\le1/(8^{n-1}\sqrt{n-1})$. The comparison of inclusion signs can also be made on the dual. A graphic estimate on the dual needs a graphic representation of the dual.

**Distinct choices in a flag.** We recall the part of the encoding that is used here. Fix the maximal doubly spanned ordinary flat $H$ of rank $k$ and its internal colouring. Put $s=R-k$. For a retained colouring the probe pair has a common circuit in the contraction by $H$, so $s\ge1$. The quotient colouring is described by a complete ordinary flag with a representative and a colour for each layer. Its representatives form an independent sequence modulo $H$. Contract only representatives whose contraction preserves a common circuit. Write $S$ for those accepted so far. In place of every other representative record its blocking parallel class in the current contraction. Finally choose a hyperplane $T$ containing $H$ and the accepted representatives but avoiding the probes. Put $d=|T\setminus H|$.

After $j$ layers let $a$ representatives have been accepted and $b=j-a$ recorded as blockers. In the current contraction each old blocker remains a nonloop, and the old blockers are pairwise nonparallel. Indeed they form an independent set after contracting the accepted representatives by independence of the full flag modulo $H$. They remain blocking, since further contraction cannot join two matroid components previously separated by contracting that blocker. Equivalently one can commute the contractions and use the direct sum of the separated components. If the decoder chose a different member of a parallel class, it has the same closure at the moment of choice and after every subsequent contraction. The decoder therefore knows these $b$ excluded classes.

At most $d-a$ identities remain available for an acceptance. The blocking-class bound in rank $s-a$ leaves at most $s-a-b$ new classes, since a fresh representative is independent of the previous layers. Hence there are at most $d+s-j$ choices before recording the colour. The flag length is fixed by the ordinary rank and is at most $s$. The number of records, padding the product of upper bounds by factors at least one, is at most
$$
 2^s(d+s)(d+s-1)\cdots(d+1)=2^s s!\binom{d+s}{s}.
$$
The decoder still recovers each successive flat by closing the preceding flat with the recorded representative.

For fixed $T,k,d$, the basis scan from the main text gives at most $\binom{d+k}{k}$ possible flats and at most $2^{|T|-d}$ internal colourings per flat. Each hyperplane supplies at least $2^{|T|-R+1}$ crossing red sets, disjoint across hyperplanes since they span their assigned hyperplane. If $J=0$ then $L=0$. Otherwise this gives
$$
 \frac LJ\le 2^{R-1}
 \sum_{k=0}^{R-1}2^{R-k}(R-k)!
 \sum_{d\ge0}2^{-d}\binom{d+k}{k}\binom{d+R-k}{R-k}.
$$
The product of binomial coefficients is at most $\binom Rk\binom{d+R}R$, since
$(d+k)!(d+R-k)!\le d!(d+R)!$ by comparing $k$ consecutive factors. The sum of $2^{-d}\binom{d+R}R$ is $2^{R+1}$ by the negative binomial series. Consequently
$$
 \frac LJ\le 8^R R!\sum_{k=0}^{R-1}\frac{2^{-k}}{k!}
 \le \sqrt{\mathrm e}\,8^R R!<2\cdot8^R R! .
$$

**Centering the weights.** Work first at an all-singleton monomial, so the two colours are complementary. Normalize the weights $W(A)$ by their minimum and put $\delta=q^{-R}-1$. The normalized weights $w(A)$ lie in $[1,1+\delta]$ and agree on complementary sets. With $g(A)=X(A)(Y(A)-Y(\bar A))$ we have
$$
 g(A)+g(\bar A)=(X(A)-X(\bar A))(Y(A)-Y(\bar A)).
$$
Its absolute value is at most one. The cancellation outside the retained family works separately for each possible weight. The retained family is closed under complementation because the maximal doubly spanned flat and the quotient circuit condition are symmetric in the two colours. Thus
$$
 \left|\sum_A \bigl(w(A)-1-\delta/2\bigr)g(A)\right|
 \le \delta L/4.
$$
This also holds for the empty ordinary set because its signed summand is zero. The independence estimate in the main text gives $0\le\sum_A g(A)\le2^{R-1}J$. The normalized crossing sum is at least $J$. For $J>0$ the absolute ratio of the signed coefficient to the crossing coefficient is therefore bounded by
$$
 (1+\delta/2)2^{R-1}+\delta K_R/4 .
$$
For $J=0$ both coefficients vanish by the component exchange.

Write $h=1-q$. In the stated interval $Rh\le1/4$ and $h2^{R-1}\le1/4$. Indeed both choices of $K_R$ are at least $16R$ and $4^{R+1}/R$, directly at $R=1$ and then by induction. Bernoulli's inequality gives $\delta\le Rh/(1-Rh)\le4Rh/3\le1/3$. Multiplying the last ratio bound by $h$ gives at most
$$
 \frac7{24}+\frac{Rh^2K_R}{3}\le\frac58.
$$
All other monomials reduce by deletion and contraction, preserving the graphic class when applicable. Positive factors cancel and rank does not increase. The bound on $h$ only weakens as the rank drops. A minor of rank zero has no crossing or signed contribution. This proves the proposition, including $q=1$ by continuity.

**Finite check.** Run **python -B flags_bound.py** with assertions enabled, using Python 3.11 or later. Compare **flags_bound.txt**. The program checks the retained count, the unweighted signed bound, the centred remainder and the coefficient comparison for binary vector configurations. These examples do not supply the argument for general matroids.

## Passage to the free-rank condition

If the free set has rank at most $d\ge4$, it suffices in the mixed-activity argument to take
$$
 1-q\le 1/\sqrt{2d\,8^d d!}.
$$
Indeed in a terminal piece of size at least four with no two-separation all ordinary elements are interior. The two probes can increase rank only if at least one is a coloop or if the pair is a cocircuit. Connectivity and absence of series pairs preclude both alternatives. Thus rank is at most $d$. The new bound gives $D\ge3P/8$ there, stronger than the $P/4$ needed for the induction. The virtual minor steps do not increase the interior rank. All other estimates and the corner thresholds can be kept unchanged. The same check applies when conditioning a coordinate or moving one ordinary element to the probe list, since the free set can only shrink under the thresholds for smaller instances. The rank-three argument at arbitrary cluster weights uses its own input.

## A stronger comparison on both sides of duality

**Proposition.** The same interval gives $D\succeq3P/5$ coefficientwise. This also holds for the primal polynomials if the interval is imposed on the dual rank, using the graphic alternative only when the matroid on the side being estimated is graphic.

**Proof.** Work at the all-singleton coefficient in the corresponding minor and use $D,P,N$ temporarily for these coefficients. A minor of rank zero has $D=P=0$. At rank one, if a common circuit exists, both probes are parallel nonloops, so $X=Y$ and $g(A)=X(A)(1-X(\bar A))\le I(\bar A)$. Complementary weights agree, hence $N\le P$ and $D\ge qP\ge3P/4$. If no common circuit exists both coefficients vanish.

For $R\ge2$ and either valid constant, both $R/\sqrt{RK_R}$ and $2^{R-1}/\sqrt{RK_R}$ decrease with $R$. The larger initial value at $R=2$ is $2/\sqrt{512}<9/100$. Consequently
$$
 Rh\le9/100,\qquad h2^{R-1}\le9/100,\qquad
 q\ge191/200,\qquad \delta\le9/91.
$$
Using $\delta\le Rh/(1-Rh)$ and $Rh^2K_R\le1$, the centred estimate gives, for $P>0$,
$$
 \frac{h|N|}{P}
 \le \left(1+\frac9{182}\right)\frac9{100}+\frac{25}{91}
 =\frac{6719}{18200}<\frac{37}{100}.
$$
Thus $D\ge63P/100$ in this case.

To transfer the bound, let $m$ be the number of ordinary elements, $r$ the primal rank, $\sigma=m+2-2r$ and $t_A=r(A\cup\{e,f\})-r(A)$. Stars denote dual quantities. Complementing a full subset of size $j$ multiplies the dual term at inverted activities $1/(q w)$ by the global factor $q^{m+2-r}\prod w$. This follows from $r^*(B)=|B|-r+r(E_{\rm full}\setminus B)$ for the full ground set $E_{\rm full}$. The two probe indicators are both complemented, so their covariance is unchanged. The duality formula for the full probe determinant gives $D=q^\sigma D^*$ for the all-singleton coefficient. Indeed the squared global factor contributes $q^{2(m+2-r)}$ and the inverted ordinary and probe activities contribute $q^{-m-2}$. Here $h>0$ is understood, since $q=1$ is immediate. For the crossing term use
$$
 I(A)=I^*(\bar A),\qquad
 W(A)=q^{\sigma+t_A+t_{\bar A}-2}W^*(\bar A).
$$
The first identity holds because the two-element minors are dual to each other and a parallel nonloop pair is self-dual. The second is the dual rank formula applied to each colour. On $I(A)=1$ we have $t_A=1$ and $t_{\bar A}\ge0$, so $P\le q^{\sigma-1}P^*$. When the dual rank is at least two this proves
$$
 D\ge q^\sigma\frac{63}{100}P^*
 \ge\frac{191}{200}\frac{63}{100}P>\frac35P
$$
for $P>0$. If the dual rank is one and the probes share a circuit, both probes are nonloops of the dual rank-one component. In the primal that component is a single circuit with both probes in it. Neither can be spanned by ordinary elements alone, so $N=0$ and $D=P$. Dual rank zero means that every primal element is a coloop. Separated probes give zero. Finally reduce any ordinary exponent pattern by contracting doubled elements and deleting absent elements. The same positive scalar multiplies both coefficients, and the selected rank or dual rank cannot increase. This proves the proposition.

The [integer check](flags_dual.py) includes the transformed crossing term and the stronger estimate. Run **python -B flags_dual.py** and compare [the expected output](flags_dual.txt). The counting input is [Reimer’s inequality, Proposition 1.3](https://arxiv.org/pdf/1105.3862v2#page=5).

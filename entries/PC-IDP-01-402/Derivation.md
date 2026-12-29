# Local rank conditions at two-sums

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-402](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-402)

The proposed comparison persists along arbitrary finite two-sums when every block including its virtual element satisfies the all-weight edge sign.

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

For opposite-side probes the two local crossings are nonnegative probabilities. If one is zero, a component decomposition gives zero covariance. Otherwise divide the formula below by the positive factor $K$ and use $R_L,R_B\ge0$. For same-side probes, summing out the other side gives exactly one effective weight, so the local hypothesis for all positive weights suffices. At zero or infinite effective weight take a limit of the four normalized masses. Eliminate a leaf block in a finite tree of two-sums and repeat. Each virtual element is part of its block when checking the hypotheses. This proof propagates the sign only from blocks satisfying that hypothesis.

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

[Manuscript](proof.md) / [References](references.md)

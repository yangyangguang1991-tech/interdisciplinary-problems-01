# The two upper comparisons have different quantifiers

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-232](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-232)

With $h=1-q$, $c$ the covariance of connection tests having marginals $r,s$ and $p$ the exact crossing probability, the general target here is
$$
 hc\le p(2-h\max(r,s)).
$$
The stricter $hc\le p$ is false without parameter or graph restrictions. This follows from the edge counterexample of Heng Guo listed in [the sources](references.md). To see the implication, delete his disjoint probes of positive activities $a,b$ and let $X,Y$ test their endpoint connections in the deleted law. Let $I$ denote exact crossing, let $Z_0$ be the deleted partition sum and $T$ the full one. The separate insertion factors without activities are $(1-hX)/q,(1-hY)/q$. For the joint insertion subtract $hI/q^2$ from their product since the second merger is redundant exactly then. The determinant of the two-by-two edge table therefore gives
$$
 \operatorname{Cov}({\bf1}_e,{\bf1}_f)=
 \frac{ab Z_0^2 h}{q^2 T^2}(hc-p).
$$
Positive edge covariance implies $hc>p$. It leaves the displayed general target undecided.

## An interval for the two-root construction

Take two otherwise disjoint three-terminal networks, each with two roots and a mark, and identify corresponding roots. Test connection of the roots and connection of the two marks. Put $r,s$ for the respective marginals, $J$ for joint success. For side $i$ let $r_i$ be its root probability, $a_i,b_i$ its two conditional mark attachments given root separation, $u_i=a_i+b_i$ and $m_i$ the wired hit probability. Use the degree parameters $d_i$ of the calculation below separately on the two sides. If $d_i\ge5$ and $h/q\le16/(\mathrm e^2(d_i+11)^2)$ on both sides, the general upper comparison holds whenever $r\ge s$. The other order has the separate argument in [the entry manuscript](proof.md).

Indeed put $T_0=a_1b_2+b_1a_2$, $U_0=u_1u_2$, $W=m_1m_2$. Given root separation the two sides are independent, so $p=(1-r)T_0$ and $s=J+(1-r)(U_0-T_0)$. Wiring the common roots multiplies the two hit probabilities since the two wired graphs meet only at the wired vertex. In the unwired law the hit events on both sides occur with probability $(1-r)U_0+J$. Reweighting the already-connected root states by $q$ thus gives $(1-hr)W=(1-r)U_0+qJ$. Elimination gives
$$
 c=J-rs=(1-r)\{rT_0+(1-hr)(W-U_0)/q\}.
$$
Apply the coefficient-four inequality below to each side. With $H=hU_0+2qT_0$ the identity
$$
 H^2-(hu_1^2+4qa_1b_1)(hu_2^2+4qa_2b_2)
 =4q(a_1b_2-b_1a_2)^2
$$
implies $hW\le H$ by nonnegativity. Substituting gives $hc\le(1-r)T_0(2-hr)$, including $T_0=0$. This requires no crossing denominator. Arbitrary recursive interfaces need not split into two such sides.

## A larger range for the coefficient four

The following argument uses the incident-edge and target-wiring comparisons credited to OpenAI in [the entry manuscript](proof.md). It applies to genuine three-terminal networks, with finite nonnegative activities, two distinct roots and one distinct mark. For a partition $E=X\sqcup Y$ write $r$ for graphic rank and put
$$
 j_0=r(X)+|Y|-r(Y),\qquad
 j=j_0+r(X)+r(Y)-r(E),\qquad d=2j+1 .
$$
Either part can be empty. Write $h=1-q$, $0<q<1$. Let $a,b$ be the two attachment probabilities conditional on root separation, $u=a+b$, and $m$ the hit probability after wiring the roots. For $j\ge2$ we have
$$
 \frac hq\le\frac{16}{\mathrm e^2(d+11)^2}
 \quad\Longrightarrow\quad
 h(m^2-u^2)\le 4qab .
$$
Here $\mathrm e=\exp(1)$. The key point is that a one-sided linear bound on the increment suffices for the smaller attachment. This bypasses an endpoint derivative estimate. 

### The five masses

For $0<t\le1$ use cluster parameter $t$ and scale just the activities on $Y$ by $t/q$. Divide the partition sum by $t^{|V|-r(X)}$. The exponent for an open set $H$ becomes
$$
 L(H)=r(X)+|H\cap Y|-r(H)\in[0,j_0].
$$
The bounds follow from $r(H)\le r(X)+|H\cap Y|$ and $r(H)\ge r(H\cap Y)$. Write $N,A,B,C,D$ for the resulting polynomials for separation of all three vertices, mark attached just to the first or second root, roots joined alone, and full connection, respectively. Put
$$
 U=A+B,\quad S=N+U,\quad Z=S+C+D,\quad T=S+t(C+D),\quad E_0=DN-CU .
$$
At any $t$, the conditional hit probability is $U/S$ and the wired hit probability is $(U+tD)/T$. Their difference is $tE_0/(ST)$. Unwired hit minus wired hit is $(1-t)E_0/(ZT)$, nonnegative by target wiring. Also the wired hit probability dominates each single unwired connection probability. Indeed a probe of activity $v$ for the first connection of probability $x$ has opening odds $v(1-(1-t)x)/t$. Increasing a root edge activity decreases these odds weakly by the incident-edge inequality, since the derivative of opening probability in the log activity is the covariance. Sending the root edge activity to infinity wires the roots. Multiplication by $ZT$ of the difference between the wired hit and $(A+D)/Z$ gives $BT-(1-t)E_0$. Thus
$$
 0\le(1-t)E_0\le BT,\ AT
$$
by exchanging the roots. Values at one follow by continuity. Zero activities can be deleted.

At $t=q$ the case $AB=0$ gives $m=u$. Otherwise interchange roots so $B(q)\le A(q)$ and put
$$
 y=B(q)/U(q),\quad R=m/u-1=qE_0(q)/(T(q)U(q)),\quad \eta=h/q.
$$
Then $0<y\le1/2$, $R\ge0$, and crucially $\eta R\le y$. It suffices to show $\eta R(2+R)\le4y(1-y)$.

### Small attachments

Suppose $dy<1$. Take $s=\sqrt{dy}$, $t=q(1-s/d)$ and $f=(1-s/d)^{d-1}$. Since $DN$ has degree at most $d-1$ with nonnegative coefficients, $DN(t)\ge f DN(q)$, where products with argument denote evaluation of the whole product. Also $CU(t)\le CU(q)$. Consequently
$$
 fE_0(q)\le E_0(t)+(1-f)C(q)U(q).
$$
Use $(1-t)E_0(t)\le B(t)T(t)\le B(q)T(q)$, $1-t\ge qs/d$ and $qC(q)\le T(q)$. Multiplying by $q/(T(q)U(q))$ yields $fR\le s+1-f$. Since $-\log(1-x)\le x/(1-x)$, we have $f^{-1}\le\exp(s)$. Convexity on $[0,1]$ now gives
$$
 R\le \exp(s)(1+s)-1\le (2\mathrm e-1)s,\qquad R^2\le20dy .
$$
The elementary estimates $8/3<\mathrm e<68/25$ follow by summing its series through order five and bounding the remaining sum by $7/(6\cdot720)$. Thus
$$
 \eta R(2+R)
 \le y\left(2+\frac{320d}{\mathrm e^2(d+11)^2}\right)
 \le y\left(2+\frac{80}{77}\right)
 < 4y(1-1/d)\le4y(1-y),
$$
using $(d+11)^2\ge44d$, $\mathrm e^2>7$ and $d\ge5$.

### The independent endpoint

For $dy\ge1$ let $\mu$ be the product law at $t=1$. Write $H=H_X\sqcup H_Y$ and $w(H)=t^{L(H)}$. Its two lower bounds
$$
 g(H_X)=w(H_X\cup Y),\qquad f(H_Y)=w(H_Y)
$$
are respectively increasing and decreasing in their own edge sets. This follows by adding an edge to $X$ or $Y$ in the exponent formula. The full connection event is increasing and separation of all three vertices is decreasing. Functions with matching monotonicity under a product measure have nonnegative covariance, by conditioning on the last bit and inducting on the remaining bits. Hence $D(t)\ge D(1)\mathbb E_\mu g$ and $N(t)\ge N(1)\mathbb E_\mu f$.

The two bounds use independent coordinates. With $\ell(A,B)=r(A)+r(B)-r(A\cup B)$, submodularity gives
$$
 L(H_X\cup Y)+L(H_Y)-L(H)
 =j_0+\ell(H_X,Y)-\ell(H_X,H_Y)\le j .
$$
Indeed the dimension of the intersection of the two edge spans increases under set inclusion. Therefore $gf\ge t^jw$ and
$$
 \frac{D(t)N(t)}{T(t)}\ge t^j\frac{D(1)N(1)}{Z(1)}
$$
since $T(t)\le Z(t)=Z(1)\mathbb E_\mu w$. Conversely $T(q)\ge q^{j+1}Z(1)$ by its degree. For $0<t\le q$, use $E_0(q)\le D(1)N(1)$ and $DN(t)=CU(t)+E_0(t)$ to obtain
$$
 R\le(qt)^{-j}\frac{D(t)N(t)}{T(t)U(q)}
 \le(qt)^{-j}\left(\frac1t+\frac{y}{1-t}\right).
$$

Take $t=j/(j+1)$, which is at most $q$ since $\eta<9/(4(d+11)^2)<1/j$. Then $t^{-j}\le\mathrm e$ and
$$
 q^{-j}\le\exp\left(\frac{9d}{8(d+11)^2}\right)
 \le\frac1{1-9/(8(d+22))}\le 1+\frac2{d+20}.
$$
Using $1/\mathrm e<3/8$ and $j\ge2$ gives
$$
 \frac{1+R}{\mathrm e}\le
 \frac38+\left(1+\frac2{d+20}\right)
 \left(\frac32+\frac{d+1}{2}y\right)
 \le 2+\frac{d+3}{2}y .
$$
For $a_0=2$, $b_0=(d+3)/2$ the ratio $(a_0+b_0 y)^2/(y(1-y))$ equals $a_0^2/y+(a_0+b_0)^2/(1-y)-b_0^2$, a convex function. At $1/2$ it is $(d+11)^2/4$. At $1/d$ it is at most $(14/5)^2(5/4)d\le(d+11)^2/4$. The endpoint bound thus holds on the whole interval. Multiplication by $\mathrm e^2\eta$ proves the claim, since $R(2+R)\le(1+R)^2$. The estimate depends on the graph parameter $j$ and does not decide the unrestricted inequality.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `crossings/`, run `python -B partition.py` and `python -B quadratic.py` for rank identities and numerical estimates. In `separation/`, run `python -B check.py` for the four-vertex comparison. These finite checks concern the companion study. The continuous estimates above follow from the displayed inequalities independently of any grid.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

## Scope of the finite comparison

The [two signed tests](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261) cover ordinary cycle rank at most six or at most sixteen ordinary edges. The companion study contains the proof. Its rank-checks appendix contains the programs. These tests give both signed margins for a finite root in the indicated classes. They do not imply the stronger one-sided upper inequality at every recursive root.

## A precise distinction under attachment

Let $x,u$ denote the marginals and $c_0$ their covariance. The [local calculation](Attachments.md) gives the exact multiplicative factor $A_0(A_0+A_1)$ on the cleared difference $p-(1-q)c_0$ for a two-terminal attachment on either tested pair. Thus any strict failure of the stronger upper comparison persists. For the weaker upper comparison the cleared margin at the attached pair has the same positive factor, while the other margin receives an extra nonnegative term. If both weaker bounds hold on the host, they hold after either attachment. In particular the stronger counterexamples do not suffice to refute the weaker comparison.

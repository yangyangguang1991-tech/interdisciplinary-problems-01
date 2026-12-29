# Seven connectivity deductions and their hypotheses

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-274](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-274)

This note uses finite multigraphs with independent edge variables $z_e$, cluster weight $0<q<1$, $h=1-q$, and configuration weight $q^{k(A)}\prod_{e\in A}z_e$. All vertices, including isolates, enter the component count $k$. The partition sum is $Z$. An inequality of coefficients means nonnegativity for each monomial of the cleared polynomial at a fixed $q$. At a numerical evaluation every ordinary activity is nonnegative.

Two formal probes specify connection indicators $X,Y$ of the corresponding endpoint pairs in the ordinary graph. Write $x,y$ for their means and $c$ for their covariance. The crossing event is that the endpoints of the first pair occupy distinct components and the second pair occupies those same two components, in either order. Write $p$ for its probability, $\delta=p-hc$, and $R=\delta/p$ only when $p>0$.

## External inputs and scope

We use the finite-graph statements in the fixed source for [adjacent probes](https://raw.githubusercontent.com/openai/math/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex#L274-L282) and [wiring a target set](https://raw.githubusercontent.com/openai/math/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex#L488-L500). These implications belong to the cited OpenAI manuscript. The local Tree-bounds.md in entries 228 and 263 supplies a derivation from the pressure expansion. Its Sections 2 and 3 imply the incident sign. Section 4 obtains the wiring result by induction using that sign. Its reasoning is separate from the four-terminal question on [Left to Solve](https://lefttosolve.com/physics/p/random-cluster-connectivity-positive-correlation).

In particular, joining the vertices of a nonempty target set cannot increase the probability of hitting it. To see the reduction, first take a single target $s$ and add a distinct probe from $a$ to $s$ with activity $w>0$. Its opening odds are $w(1-hx)/q$, where $x$ is the original hit probability. Differentiation of its opening probability with respect to the logarithm of an activity incident to $s$ gives the covariance with that edge, hence a nonpositive derivative. Thus $x$ is nondecreasing in each incident activity. Use limits for deletion and contraction. For a larger target choose an incident edge $e$ at $s$ and wire the other targets to $s$ by sending new star activities to infinity. The incident sign says that the opening probability of $e$ can only decrease. Conditional on either state of $e$, the desired hitting comparison follows by induction on the original edge count, since deletion and contraction commute with identification of the target images. In the wired graph the conditional hit probability for an open edge is at least that for a closed edge by the single-target result, with equality for loops. Mixing the two conditional comparisons proves the claim. Targets containing $a$ and targets without incident edges give the initial cases.

## 187. Forest limits

A sequence $q_j\downarrow0$ suffices. Replace $z_e$ by $q_j w_e$ on a fixed graph with $n$ vertices. Every configuration contributes
$$
 q_j^{n+\nu(A)} \prod_{e\in A} w_e,\qquad
 \nu(A)=|A|-n+k(A)\ge0.
$$
A spanning forest in each component proves the inequality and characterizes equality by acyclicity. After dividing each mass by $q_j^n$, the constant term in $q_j$ is the corresponding forest mass. Finite sums and products commute with this limit and the empty forest keeps the limiting denominator positive. Thus one may divide each product of two sums by $q_j^{2n}$ and pass to the limit coefficient by coefficient. A numerical comparison on this sequence yields a numerical comparison in the limit. Strictness may be lost.

In particular any established pair of margins $c-dp\ge0$ and $2p-h(c+dp)\ge0$ for $d=x,y$ gives $p\max(x,y)\le c\le p(2-\max(x,y))$ for weighted forests on the same class. The second inequality leaves a gap to $c\le p$ for general disjoint probes. For overlapping probes there is an unrestricted **numerical** conclusion $p\max(x,y)\le c\le p$ by applying the proof under 263 below and taking the limit. For the coefficient version on covered hosts use the three marked inequalities displayed under 263 before passing to the limit. The general transfer requires an input on the desired graph class. Positivity at one fixed $q$ is insufficient.

## 228. Numerical signs on all physical three-site networks

Label roots $1,2$ and mark $3$. Use $b=q^{-1}=1+t$. Scale ordinary masses by $b^n$ and write them as $A,bX,bY,bZ_0,b^2C$ for all separated, only site 1 isolated, only site 2 isolated, only site 3 isolated and all joined. Put
$$
 S=X+Y,\quad U=A+bS,\quad V=U+Z_0+bC,\quad W=bV-tU,
 \qquad G=AC-Z_0S.
$$
The unwired and wired hit probabilities differ by
$$
 \frac{bS+b^2C}{W}-\frac{b(S+C)}V
 =\frac{bt\{U(S+C)-VS\}}{WV}=\frac{btG}{WV}.
$$
Thus $G\ge0$ and permutations give all three signs. For additional probes $12,13$, the four scaled coefficients in the order neither, first alone, second alone, both are
$$
 W,\quad bV,\quad b[A+b(X+Z_0)+Y+bC],\quad b^2(A+X+Y+Z_0+C).
$$
These follow by multiplying by $b$ for each component lost. The product of the two single-probe coefficients minus the product of the other two is $b^2t(XV-tG)$. The covariance of probe inclusion has the opposite sign at positive probe activities. The adjacent sign gives $\ell=XV-tG\ge0$, and reflection gives $k=YV-tG\ge0$. This settles the stated numerical implication for every finite physical network in the displayed range. It does not give a coefficient statement on an unrestricted host. The endpoint $q=1$ requires continuity because the cancellation uses $t>0$.

## 263. Overlapping probes

For probes $ov,iv$ at three distinct sites let $d$ be the probability all three are joined. Wiring $o,v$ changes the hit probability from $i$ to this pair from $y+p$ to $(y+p-hd)/(1-hx)$ by the two possible states of $ov$. The wiring comparison gives $d\ge x(y+p)$, hence $c=d-xy\ge xp$. Reverse $o,i$ for $c\ge yp$. In the partition function normalized by $Z$, two extra probe activities have linear coefficients $(1-hx)/q,(1-hy)/q$ and mixed coefficient
$$
 q^{-2}\{1-h(x+y)+h^2d-hp\}.
$$
The correction $-hp$ covers the case in which only the first insertion reduces the component count although both tested pairs were initially separated. Subtracting this mixed coefficient from the product of the linear coefficients gives $h(p-hc)/q^2$. The incident sign gives $p-hc\ge0$, including when $p=0$. For coinciding pairs $p=1-x$ and $c=x(1-x)$. For a loop probe $p=c=0$.

For a coefficient calculation write $N,A,B,C,D$ for actual masses in order all separate, only $ov$, only $iv$, only $oi$, all joined. Then
$$
\begin{aligned}
 Z^2(c-xp)&=DN-A(B+C),\\
 Z^2(c-yp)&=DN-B(A+C),\\
 Z^2(p-hc)&=C[N+B+C+q(A+D)]-h[DN-A(B+C)] .
\end{aligned}
$$
These are precisely two defects and an attachment margin of the marked comparison in Marked.md, equation (6). The stated cover and network replacement conditions of that theorem still apply. The final identity is stronger than the general upper margin. This also establishes the overlap transfer in 187 on the same hosts.

## 218. A one-sided module test with a weaker fourth condition

Use the reduced notation of 228 on each of two sides which meet only at the two roots. Each side has its own mark. Set $Q=X^2+Y^2$, $D=G-XY$, $f=\ell+k-bQ$ and $P=f-G$. Write $T=X_1Y_2+Y_1X_2$. Denote root and mark connection probabilities by $r,s$. Let $R_0,J$ be the scaled root and joint masses. In the exact expansion in proof.md put
$$
 E_r=b(Q_1G_2+Q_2G_1),\qquad
 E_s=b(Q_1D_2+Q_2D_1)+T(R_0-J)/b.
$$
The hypotheses used here are the three signs $G,D+XZ_0,D+YZ_0\ge0$ and the two signs $\ell,k\ge0$ on both sides, and $P_1\ge0$ on the first. By 228 only the last of these requires additional information at a numerical evaluation. For the coefficient conclusions impose all six signs coefficientwise in side one, holding the physical side two fixed. The marked comparison, equation (6), provides these first-side signs under its cover assumptions. Indeed its six slacks are $b^2$ times the three defects, $b\ell,bk,bP$, using $b(1+h)=1+2t$.

For $d=r,s$ the two cleared margins, up to the positive scales in proof.md, are
$$
\begin{aligned}
 &(1+4t)G_1G_2+f_1G_2+f_2G_1+E_d,\\
 &2(\ell_1 k_2+k_1\ell_2)+t(P_1G_2+f_2G_1+E_d).
\end{aligned}
$$
The coefficients in side one of $E_r,E_s$ are nonnegative. For $E_s$ use
$$
 Q_2D_1+TZ_{0,1}S_2=
 Y_2^2(D_1+X_1Z_{0,1})+X_2^2(D_1+Y_1Z_{0,1})+
 Z_{0,1}S_1 X_2Y_2
$$
and exchange the sides. The expansion of $(R_0-J)/b$ contains $b(Z_{0,1}S_2+Z_{0,2}S_1)$ with nonnegative remainder. The lower expression becomes
$$
 G_1G_2+(S_1V_1-bQ_1)G_2+(S_2V_2-bQ_2)G_1+E_d.
$$
Both parentheses have nonnegative coefficients. For the upper root margin the bracket is $(P_1+bQ_1)G_2+(\ell_2+k_2)G_1$. These prove the first three coefficient assertions.

A sufficient fourth condition, weaker than $f_2\ge0$, is
$$
 t f_2+2\min(\ell_2,k_2)\ge0.
$$
Indeed the exterior cross term is coefficientwise at least $2\min(\ell_2,k_2)(\ell_1+k_1)$ and $\ell_1+k_1=P_1+G_1+bQ_1$. This compensates the potentially negative coefficient of $G_1$. No assertion that this weaker test holds on every physical side two is needed.

For the unrestricted numerical mark comparison only $f_2<0$ remains. Since
$$
 f_2=S_2(A_2+Z_{0,2}+bC_2)+2X_2Y_2-2tD_2,
$$
we have $D_2>0$, $f_2\ge-2tD_2$, and $0\le d_2=\ell_2+k_2<bQ_2$. In the bracket group $d_2D_1+bTZ_{0,1}S_2\ge0$ by the displayed identity multiplied by $d_2/Q_2$ and its nonnegative remainder. The possibly adverse terms left over obey
$$
 bQ_1D_2+f_2X_1Y_1\ge D_2\{b(X_1-Y_1)^2+2X_1Y_1\}\ge0.
$$
The square applies only to numerical evaluations. This removes the separate numerical assumptions $D_1,F_{1,i}\ge0$ of the earlier test, retaining $P_1\ge0$. The latter remains a substantive restriction. On a chain of such modules the numerical four-margin test passes by the opposite-probe identity below.

## 274. Essential operations and uniform product bounds

Work with positive ordinary activities. A weak edge is designated when its deletion destroys every cycle containing both formal probes. A strong edge has this property under contraction. Let $W,H,F$ be the disjoint sets of designated weak, designated strong and free edges. Suppose $p>0$. Assume the free graph has at most sixteen edges, cycle rank at most six, or vertex cover number at most three. The inputs here are the corresponding signed finite theorem in support/proof.md and the cover theorem in support/Cover.md. More generally it suffices that a minor-closed class containing the free graph has the four numerical margins for each possible free core with two probes.

Then the structural induction of Marginal.md gives $|R|\le1-h\max(x,y)$. Moreover, whenever either probe pair is connected by some ordinary path,
$$
 \frac{1-|R|}{h}\ \ge\ \prod_{e\in F\cup H}\frac{z_e}{1+z_e}.                 \tag{A}
$$
There is no factor depending on the total edge count. Reachability concerns a path in the full ordinary graph, including weak edges. Positive crossing provides two crosswise paths, so reachability of either test implies reachability of both.

**The substitution estimate.** If a remote network joins its two interface vertices in its underlying graph, let $T$ and $S$ be the masses of the connected and separated interface states. Its effective activity is $qT/S$. Write $k_*$ for the component count with every remote edge present. The all-open term belongs to $T$, whereas each separated term has at least $k_*+1$ components. For remote edge set $B$ this gives
$$
 T\ge q^{k_*}\prod_{e\in B} z_e,\qquad
 S\le q^{k_*+1}\left[\prod_{e\in B}(1+z_e)-\prod_{e\in B}z_e\right].
$$
Consequently
$$
 \frac{qT}{S+qT}\ge\prod_{e\in B}\frac{z_e}{1+z_e}.                        \tag{B}
$$
This estimate avoids spending a factor $q$ each time the remote graph is replaced. It applies with arbitrary internal disconnections away from the interface.

**Induction.** The existence of a common cycle is equivalent to a crossing of positive weight, by cutting the two probe edges out of a simple cycle or by joining the two disjoint crossing paths with the probes. Restrict to the block containing both probes. Other blocks attach at cut vertices and factor from the law. No discarded edge can be designated, and dropping its factor only enlarges the right-hand side of (A). In a simple three-vertex-connected block all ordinary edges are free. Deleting one leaves a doubly connected graph, since after any vertex removal the remaining graph was doubly connected before the edge deletion. Contracting one has the same property by removing the two original endpoints to test the merged vertex and using connectivity after a single vertex removal elsewhere. Simplicity prevents either probe becoming a loop. Thus the free-core hypothesis supplies the ratio bound. When there are no weak edges, simultaneous opening of all ordinary edges implies the reachable event, with probability at least the product on the right of (A). This follows by conditioning one edge at a time since each conditional probability is at least $z_e/(1+z_e)$. A block with at most three augmented edges and two probes is a parallel pair, a parallel triple or a triangle. In a reachable case there is no weak edge and the free core is small enough for the base comparison.

Otherwise split the block at an interface of two vertices into sides of at least two edges, each with an interface path. A parallel pair may form a side. At a separating pair every remaining component meets both vertices by double connectivity. If the probes lie on opposite sides, complete each side with a formal interface probe. A local cycle splices with a cycle on the other side so essentiality is inherited. The free graphs are subgraphs. Write $u,v$ for the two interface probabilities, $x_1$ for the first exterior probability, and $K=1-huv$. Summing the two interface states gives $Kp'=p_1p_2$, $K^2\delta'=\delta_1\delta_2$, $x'=x_1+v\delta_1/K$. In particular $R'=R_1R_2/K$ and $|R_i|\le K$ by the interface margins. The exterior margins follow from
$$
\begin{aligned}
 K^2[p'(1-hx')\pm\delta']={}&p_1(1-hx_1)p_2(1-hv)\pm\delta_1\delta_2\\
 &+ hvp_1p_2\{(1-u)(1-hx_1)-\delta_1\}.
\end{aligned}
$$
The first line is nonnegative by the local margins. The braces are the expectation of $(1-U)(1-hX_1)-I_1$ with $U$ the first interface indicator and $I_1$ the first crossing indicator. This is nonnegative because crossing forces $U=X_1=0$. Exchange sides for the second exterior mean. A reachable global test has an ordinary local path or borrows the other side's interface path, so at least one local comparison is reachable. Since $|R'|\le\min_i |R_i|$, its bound (A) suffices after inserting any missing factors at most one.

With both probes on one side replace the remote network by its effective link. The partition multiplier is $S/q^2$ because a remote connection removes one fewer component on gluing if the host already joins the interface. The same multiplier applies to the four terminal masses, leaving the probabilities unchanged. Reachability is preserved by the existence of a remote interface path. Any remote weak edge forces the link to be weak, since a common cycle avoiding the link would survive its deletion. A remote strong edge must join the two interface vertices directly, since contracting any other edge preserves an interface path between distinct vertices. Contracting the link is then essential. These designations cannot coexist because a common cycle using the effective link survives its contraction. Retained designations stay essential by lifting a hypothetical surviving cycle through an interface path whenever the cycle uses the link. If the interface is already identified the link is a loop and is unused. An undesignated link comes from an all-free remote network by contracting all but one edge on an interface path and deleting the rest. Thus the free graph stays a minor. Both splits decrease the augmented edge count. For a weak link discarding all remote nonweak factors can only increase the lower bound. For a nonweak link every remote edge is nonweak, so (B) transfers the inductive product with no loss. This proves (A).

**Remaining finite input.** The separate budget of at most nine endpoints of free edges is not implied by the three stated bases. For example remove a disjoint pair of edges from $K_9$ and reinsert them as the two probes. Every ordinary edge is free. There are 34 ordinary edges, cycle rank 26 and vertex cover number 7. The augmented graph is simple and three-connected. This example shows why a nine-endpoint branch needs an additional comparison. It gives no counterexample to the actual inequalities. For nine endpoints the same proof applies conditionally if the numerical margins are proved on the missing cores. The through-six cycle-rank calculation alone cannot justify that step.

## 276. Exterior coefficient support

Adopt the hypotheses of 274 and keep free activities fixed positive. Put $I=W\cup H$, $u_e=z_e$ on $W$, $u_e=1/z_e$ on $H$, and $u_S=\prod_{e\in S}u_e$. Divide all masses by $\prod_{e\in H}z_e$. Write the resulting partition sum as $Z_*=\sum_{S\subseteq I}a_Su_S$ with $a_S>0$. A crossing has every weak edge open and every strong edge closed. Otherwise a common cycle survives the specified deletion or contraction. Hence $Z_*p=u_I a_I p_I$ with conditional crossing probability $p_I>0$. In particular $Z_*^2p/u_I$ has positive constant $a_\varnothing a_Ip_I$. This statement uses no finite core bound.

On any face $u_e=0$ the imposed opposite edge state leaves no common cycle of the probes. Then their connectivity indicators are independent. Indeed, in the augmented graph the two probes are in distinct blocks, or one of them is a loop or a bridge. Any ordinary path between the ends of a probe is confined to its block since adjoining the probe closes a cycle. The random-cluster weights on the ordinary parts of different blocks factor up to a constant by gluing at cut vertices. Loops and bridges as probes give constant tests. Thus $Z_*^2c$ vanishes on every such face and is divisible by $u_I$. Its quotient is multiaffine since each original degree was at most two.

Define $d_S$ by the coefficient of $u_S$ in $Z_*^2c/u_I$ being $a_S a_I p_I d_S$. Then
$$
 \frac cp=\sum_{S\subseteq I}\frac{a_Su_S}{Z_*}d_S.
$$
These $d_S$ coincide with $(c_I+B_S)/p_I$ in the entry by expanding the conditional covariance formula. The expression is a convex combination. Sending the coordinates of $S$ to infinity and the others to zero isolates $d_S$ since the weight of every other pattern relative to $S$ tends to zero.

Write $P_F=\prod_{e\in F}\frac{z_e}{1+z_e}$. Delete $H\cap S$ first by sending their $u_e$ to infinity with all other coordinates fixed. A crossing survives, every remaining designation stays essential, and the free graph is unchanged. If this deletion leaves either pair reachable, apply (A) and then take the other corner limits. Remaining strong activities tend to infinity. The result is
$$
 P_F\le d_S\le 2/h-P_F .
$$
If neither pair is reachable, both indicators vanish identically on the deletion graph, so $d_S=0$. This proves the strict coefficient criterion including $S=\varnothing$. The order avoids contracting weak edges when invoking the free-graph comparison. For a counterexample to automatic positivity of the covariance constant, take probes $01,23$ and just two weak ordinary edges $02,13$. A crossing occurs at simultaneous opening while both tested pairs are unreachable.

## 280. Uniform slack

Under 274 fix $q$ and all free activities as in 276. If deleting all strong edges leaves at least one ordinary test path, then deleting any subset of them also leaves a path. Every coefficient ratio in 276 is in $[P_F,2/h-P_F]$. Taking convex combinations gives
$$
 1-|R|\ \ge\ h P_F
$$
for every choice of positive weak and strong activities. Conversely if neither pair is reachable after deleting the strong edges, fix the weak activities at one and send all strong activities to zero. Crossing still has positive probability on that face while both indicators vanish. Thus $R$ tends to one. This proves the uniform criterion and removes the earlier factor $q^m$. The estimate stays uniform as $q$ decreases to zero for fixed positive free activities. A limit as $q$ increases to one has no such guarantee.

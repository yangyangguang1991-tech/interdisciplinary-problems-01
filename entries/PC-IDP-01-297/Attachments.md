# Terminal attachment formulas

Yang-Guang Yang / [PC-IDP-01-297](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-297)

## The four margins

Take a finite multigraph $G=(V,E)$, with all isolated vertices counted. For $0<q<1$ let $h=1-q$. The probability of an edge set $A$ is proportional to $q^{k(A)}\prod_{e\in A} z_e$, where $k(A)$ counts components of $(V,A)$ and the activities $z_e$ are nonnegative. Write $Z$ for the partition sum. Two queries ask if $a,b$ are connected and if $c,d$ are connected. Query edges are formal markers and do not count toward $m=|E|$. Ordinary edges on the same endpoints are allowed. Write $X,U$ for the indicators, $x,u$ for their expectations and $w$ for the probability of both. Put $c_0=w-xu$.

The indicator $I$ is one if $a,b$ are in distinct components and $c,d$ occupy these two components in either order. Other components are immaterial. This definition handles repeated sites. Write $p$ for its mean. For $y=x,u$ put

$$
 L_y=c_0-yp,\qquad H_y=2p-h(c_0+yp).
$$

## Attaching arbitrary networks at the tested pairs

**Extension.** Whenever the four cleared margins have nonnegative activity coefficients, this property persists if one adds an arbitrary two-terminal network between the ends of either query. Only the terminals may meet the old graph. Further such attachments are allowed, with fresh interiors. The final paragraph treats the sign of the stronger comparison separately.

First add one edge between the distinct ends of the first query, with activity $z$ and $t=z/q$. Use the unnormalized masses $B,F,S,I_0,N$ of five disjoint events, respectively both tests, only the first, only the second, a crossing, and neither a success nor a crossing. In particular $B=Zw$, $I_0=Zp$, $F=Z(x-w)$ and $S=Z(u-w)$. Write $P_y=Z^2L_y$ and $Q_y=Z^2H_y$. Primes use the enlarged graph, including its own partition sum and its own marginal probabilities.

In the open contribution configurations with the first test already true receive multiplier $qt$, and all others receive $t$. The second test becomes true precisely when it was already true or there was an exact crossing. Thus the vector of masses changes by
$$
  t(qB+S+I_0,\ qF+N,\ 0,\ 0,\ 0).
$$
It follows that $Z'=Z+tA$, $Z'x'=Zx+tA$, $Z'u'=Zu+tK$ and $Z'p'=I_0$, where $A=Z-hZx$ and $K=Zu+I_0-hB$. The joint mass becomes $B+tK$. Consequently
$$
\begin{aligned}
 (Z')^2 c'_0&=Z^2c_0+t\{A(B-Zu)+Z(1-x)K\}\\
             &=(1+qt)Z^2c_0+tZ(1-x)I_0 .
\end{aligned}
$$
The quadratic terms cancel because every open configuration satisfies the first test. For the second lower margin use $Z(1-x)-K+qZu=N+qS$. Substituting gives
$$
\begin{aligned}
 P'_{x'}&=(1+qt)P_x, & Q'_{x'}&=(1+qt)Q_x,\\
 P'_{u'}&=(1+qt)P_u+tI_0(N+qS), &
 Q'_{u'}&=(1+qt)Q_u+htI_0(N+qS).
\end{aligned}
$$
For the upper identities one can also use $Q_y+hP_y=2I_0(Z-hZy)$. Every mass is an activity polynomial with nonnegative coefficients. Interchanging the queries covers the other edge. Coincident ends give a loop and simply multiply the cleared margins by $(1+z)^2$.

For a two-terminal network let $A_0$ be its sum over separated states with weight $q^{k-2}$ times the activity monomial, and $A_1$ its sum over joined states with weight $q^{k-1}$ times that monomial. In each case these powers count exactly the components disjoint from the terminals. Gluing a separated state keeps the old terminal partition. Gluing a joined state merges the two old components if distinct. Hence the new masses are $A_0$ times the single-edge masses at $z=A_1/A_0$. The empty state makes $A_0$ nonzero. Clearing the two denominators replaces $1+qt$ by $A_0^2+A_0A_1$ and the extra factor $t$ by $A_0A_1/q$. Both replacements preserve coefficient signs. This also proves the assertion under iteration. For terminals identified in the host the attachment meets it at one vertex and contributes a common partition factor.

**Replacing ordinary edges.** The same two masses give a further extension. Take any ordinary edge of the original graph and replace it by a network whose interior is disjoint from the host and contains no tested vertices. The network may contain arbitrarily many cycles. Write the old cleared margin as $\sum_{i=0}^2 f_i z^i$ in that edge activity. The new cleared margin is exactly
$$
                  A_0^2 f_0+A_0A_1 f_1+A_1^2 f_2 .
$$
Indeed the terminal partition seen by the host depends only on whether the two ends are joined. Multiplying the effective substitution by $A_0^2$ therefore gives the displayed polynomial. Nonnegative activity coefficients are preserved. This applies independently at every ordinary edge and in combination with the two attachments above. In particular any sufficient size bound can be imposed before these replacements.

**A preserved sign.** For $J_0=p-hc_0$, subtract $h$ times the covariance formula from $Z'I_0$ and use $A-hZ(1-x)=qZ$. This gives
$$
             (Z')^2J'_0=(1+qt)Z^2J_0.
$$
With a whole network attached at the first query, the multiplier is $A_0(A_0+A_1)>0$. In particular a strict violation of the stronger upper bound $hc_0\le p$ persists under either attachment. When $p>0$, set $R=J_0/p$. For a single-edge attachment, $R'=(1+qt)ZR/Z'$ and $1-hx'=(1+qt)Z(1-hx)/Z'$. Thus $R/(1-hx)$ is invariant under attachments at the first query, with the symmetric statement for the second.

**Exact check.** The four margin identities and the identity for the preserved sign are homogeneous quadratics in five masses, of degree at most two in $t$ and at most three in $q$. The accompanying program evaluates twice each unit vector and the sum of every two different unit vectors. Diagonal evaluations determine the five square coefficients and pair evaluations then determine all ten mixed coefficients. Three distinct values of $t$ and four of $q$ give polynomial interpolation in both parameters.

Run the following in this entry directory with Python 3.12 and assertions enabled.

~~~sh
python -B attachment.py
~~~

The [interpolation program](attachment.py) verifies five identities on a determining grid. Compare the [expected output](attachment.txt). This calculation is independent of the graph enumerations.

The formulas also occur in Yang-Guang Yang, [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261). See the [specific application](Additional-results.md) and [references](references.md).

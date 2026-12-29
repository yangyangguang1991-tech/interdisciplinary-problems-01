# A stronger restriction at an interior minimum

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-297](README.md) / [Argument](proof.md) / [Sources](references.md)

Use the least-edge negative instance and its common minimizing vector in the [preliminary derivation](Additional-results.md). For an individual ordinary edge, keep $c_0,c_1$ for the conditional covariances with that edge closed and open. Denote the number of ordinary edges by $m$, the minimum covariance by $-\delta<0$, the actual probability that edge $e$ opens by $s_e$, and the probability of connection across its endpoints in the deleted graph by $u_e$. Put $h=1-q$. Define
$$
 B_0(t)=\frac{h t(1-t)^2}{(1-ht)^2},
 \qquad B_1(t)=\frac{h t(1-t)^2}{2-ht}.
$$
Then every edge satisfies
$$
 \max\left\{\frac{c_0+\delta}{s_e^2},
             \frac{c_1+\delta}{(1-s_e)^2}\right\}
 \le B_0(u_e).
$$
If the deleted graph passes both signed margins for the two comparisons of the edge endpoints with each original query, $B_1$ may replace $B_0$ for that edge. This applies simultaneously to every edge if $m=17$, by the [sixteen-edge theorem](support/proof.md).

To prove this interchange the two queries if needed so that $\Delta x=x_1-x_0>0$ and $\Delta y=y_1-y_0<0$. In the deleted law abbreviate $u=u_e$ and put
$$
 C_X=\operatorname{Cov}_0(X,U),\qquad C_Y=\operatorname{Cov}_0(Y,U),
$$
where $U$ is connection across the endpoints of $e$. By minimality and the common-endpoint cases both covariances are nonnegative. Also $p_X\le1-u$, and $C_Y\le u(1-u)$ by conditioning on the indicator $U$. The insertion identities give
$$
 \Delta x=\frac{p_X-h C_X}{1-hu}\le\frac{1-u}{1-hu},
 \qquad -\Delta y=\frac{h C_Y-p_Y}{1-hu}\le\frac{hu(1-u)}{1-hu}.
$$
Their product bounds $D_e$, which equals both fractions on the left of the claim by the minimum calculation. Under the additional signed margins one has
$$
 C_X\ge u p_X,\qquad h C_Y\le (2-hu)p_Y.
$$
Consequently $\Delta x\le p_X\le1-u$ and $-\Delta y\le h C_Y/(2-hu)$. Multiplication gives the second bound. This uses an upper margin with factor $2-hu$, without assuming $h C_Y\le p_Y$.

In particular let
$$
 t_0=\frac{2}{3-h+\sqrt{(3-h)^2-4h}},
 \qquad t_1=\frac{2}{3+\sqrt{9-4h}},
 \qquad b_i=B_i(t_i).
$$
The signs of the two derivatives inside $(0,1)$ are those of $1-(3-h)t+ht^2$ and $1-3t+ht^2$, respectively. Each polynomial has just one zero in that interval, giving the indicated maximum. Hence for $i=0$ in general and $i=1$ under the additional margins,
$$
 \sqrt{\delta/b_i}\le s_e\le1-\sqrt{\delta/b_i},
 \qquad \delta\le b_i/4 .
$$
These restrictions hold at one common vector of activities. For instance $b_1\le4h/[27(2-h)]$ follows already from $t(1-t)^2\le4/27$.

## A two-vertex split at the first possible edge count

If $m=17$, the graph augmented by the two formal probes must be simple and three-vertex-connected. Simplicity follows from the absence of ordinary terminal edges. The ordinary graph has no cut vertex by the least-edge argument. Suppose there is a separating pair. Split into two edge sets meeting only at its vertices, with at least two edges and an interface path on each side. This is possible because each component away from the separating pair touches both vertices. If both probes are on one side, the other side has no interior query site and compresses to a single ordinary edge, contrary to minimality.

Otherwise one probe lies on each side, so each side has at least one ordinary edge and at most sixteen. Use its own probe and the interface pair as local queries. By the [sixteen-edge theorem](support/proof.md) the local quantities $D_i=p_i-hc_i$ satisfy $|D_1|\le p_1(1-hu)$ and $|D_2|\le p_2(1-hv)$ for interface means $u,v$. The gluing identities in the main argument give $Kp'=p_1p_2$ and $K^2(p'-hc')=D_1D_2$ with $K=1-huv>0$. Since both $1-hu$ and $1-hv$ are at most $K\le1$,
$$
 K^2(p'-hc')\le p_1p_2 K=K^2p'.
$$
Thus $c'\ge0$, again impossible. The argument includes zero crossing without division. At this edge count the ordinary cycle rank must exceed six, so connectedness gives $n\le11$. Under the [five-internal-vertex computation](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-190/proof.md), at least six nonterminal vertices must be nonisolated after deleting the four terminals, giving $n\ge10$ as well. These are necessary conditions and do not assert that any such graph violates the sign.

# Equality from the lower estimate

**PC-IDP-01-210** / Yang-Guang Yang

## Equality in the first lower comparison

Work on a finite graph with $q>0$ and mass $q^{k(A)}\prod_{e\in A}v_e$. Delete edges of zero activity and use the positive support graph for all path statements. Let $X$ test $s,t$ and $Y$ test $u,v$. Put $x=\Pr(X)$, $y=\Pr(Y)$, $c=\mathrm{Cov}(X,Y)$ and let $p$ count the event that both unordered pairs of endpoint components agree and consist of two distinct components. Write $Z$ for the partition sum. Suppose $c>0$ and the cleared slack $Z^2(c-xp)$ has nonnegative coefficients. We show that $c=xp$ if and only if every $u,v$ path contains both $s,t$.

**Necessity.** There are disjoint paths $P,Q$ from the first endpoint set to the second, allowing zero lengths. Otherwise the set form of Menger's theorem yields a separator of at most one vertex, possibly an endpoint. With one shared mark use it as separator if the other marks cannot be linked avoiding it. Splitting at this separator separates the tests. The component counts add up to a fixed correction and the laws factor, giving $c=0$. Relabel within the pairs so $P$ joins $s,u$ and $Q$ joins $t,v$.

Suppose a simple $u,v$ path misses $s$ or $t$. Stop at its first visit to $Q$ and begin its retained segment at the last preceding visit to $P$. This connector has positive length, has interior disjoint from both paths and joins them at vertices $i,j$. Keep just the two paths and this connector, setting all other activities to zero. The union is a tree, with any unused vertices isolated. Its edges are independent with probabilities $v_e/(q+v_e)$. Let $a$ be the product of edge probabilities on the segments from $s$ to $i$ and $t$ to $j$, let $d$ be the corresponding product from $u,v$, and let $w$ be the connector product. Empty products are one. Since the path misses one of $s,t$, at least one segment for $a$ has positive length. Thus $0<a<1$, $d>0$, $0<w<1$. The tree gives
$$
 x=aw,\qquad y=dw,\qquad c=adw(1-w),\qquad p=ad(1-w).
$$
In fact the common connector must work for joint success, and its failure with all four outer segments working gives exactly the crossing. Hence $c-xp=adw(1-w)(1-a)>0$ there. Restoring the omitted activities preserves positivity of the cleared slack by coefficient nonnegativity. Division by $Z^2>0$ contradicts equality.

**Sufficiency.** A $u,v$ path exists since $c>0$. Order $s,t$ as they occur from $u$ on such a simple path. If $u\ne s$, in the graph with $s$ removed the component of $u$ contains neither $v$ nor $t$. Indeed the retained suffix from $t$ to $v$ avoids $s$ and a path avoiding $s$ cannot join $u,v$. This component attaches to the rest only through $s$. The corresponding component of $v$ off $t$ attaches only through $t$. These components are disjoint, since an intersection would give a $u,v$ walk avoiding $s$ by joining the two outer components off their attachment vertices. If an outer mark is its attachment vertex use a trivial outer piece. Splitting off the two pieces gives independent laws there and on the core containing $s,t$, because $k$ adds with one subtracted per vertex identification. No simple core connection can use an outer excursion. Let $d_0$ be the joint probability of the two outer links. Then $y=xd_0$, $XY=Y$, and a crossing requires both outer links and failure of the core connection. Hence $p=(1-x)d_0$ and $c=y(1-x)=xp$.

The proof uses only the slack for $x$. If the second lower inequality also holds then equality and $c>0$ imply $x\ge y$. No assertion at zero covariance is required.

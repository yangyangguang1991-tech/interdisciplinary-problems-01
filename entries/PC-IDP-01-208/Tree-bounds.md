# Tree bounds for three-terminal random-cluster inequalities

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-263](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-263)

## Abstract

For two connection tests sharing an endpoint, the upper slack admits a lower bound by positive tree weights in the graph with that endpoint removed. This gives a strictness test, two scalar inequalities for terminal masses and a sufficient test for the quadratic inequality with constant four. The test can be applied to any selected collection of trees. We include the finite pressure argument and identify precisely which assertions use three terminals.

## 1. Events and the tree sum

In a finite undirected graph take cluster weight $0<q<1$, put $h=1-q$, and give an open set $F$ weight $q^{k(F)}\prod_{e\in F}v_e$, counting isolated vertices. Activities are finite and nonnegative. Drop loops and replace a parallel bundle by one edge of activity $\prod(1+v_e)-1$ by separating the empty choice from the nonempty choices. This preserves the law of the vertex partition.

Use distinct vertices $o,i,j$. Write $x,y$ for the probabilities of $o\sim i$ and $o\sim j$, $c$ for their covariance and $p$ for the probability that $i,j$ are together and $o$ is separate. Delete $o$ to get $H$. For $r\in V(H)$ let $s_r$ be the reciprocal of the product of $1+v_e$ over links from $o$ to $r$. Write $\gamma_r$ for the corresponding reciprocal over edges of $H$ incident to $r$. An empty product is one. Define

$$
 B_o(i,j)=\sum_{\{i,j\}\subseteq T\subseteq V(H)}
 \left(\prod_{r\in T}s_r\gamma_r\right)
 \sum_{\tau\text{ spanning tree of }H[T]}
 \prod_{e\in\tau} v_e(q+v_e).
$$

**Theorem.** For these events,

$$
 p\max(x,y)\le c,\qquad p-hc\ge q^2 B_o(i,j).
$$

The second left side is positive exactly when there is an $i,j$ path off $o$ in the graph of positive activities. For $p>0$ this gives $q^2 B_o(i,j)/p\le1-hc/p\le1-h\max(x,y)$. Every subcollection of the trees still gives a valid lower estimate.

**Attribution.** We use the site pressure expansion, the incident-edge inequality and the unwired-target comparison of [OpenAI, Site pressure and boundary gluing](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex). Sections 2 and 4 give the argument for these inputs in the notation needed here. The source credits Dong for the negative partition sign, via Jackson and Sokal, and Scott and Sokal for the related connected-expansion and convergence principles. The quantitative step is to retain tree terms in the mixed derivative. The tree criterion in Section 5 is sufficient and leaves the unrestricted quadratic problem undecided.

## 2. A pressure identity and its signs

Use independent percolation on $H$ with odds $v_e$. With one variable $z_r$ per site, put

$$
 F_H(z)=\mathbb E\prod_{K}\left(1-h\prod_{r\in K} z_r\right),
$$

where $K$ runs over open components including singletons. On summing the links to $o$ a component contributes $q$ for no link and the product of its link factors minus one for at least one link. There is also the component containing $o$. Thus the partition sum is $q\prod_e(1+v_e)F_H(s)$, with the product now over the full graph. We give details for the expansion

$$
 -\log F_H(z)=\sum_{m\ne0} d_m z^m,\qquad d_m\ge0 .
$$

**Site coefficients.** First put $y_r=\gamma_r z_r$. To select a union $T$ of components in the product for $F_H$, close every edge leaving $T$. Sum all outside states. The denominator from edges touching $T$ counts each such edge once. In $\prod_{r\in T}\gamma_r$ an internal edge is counted twice. Hence the coefficient of $\prod_{r\in T}y_r$ is

$$
 \prod_{e\in E(H[T])}(1+v_e)
 \sum_{A\subseteq E(H[T])}v_A(-h)^{k(T,A)},\qquad
 v_A=\prod_{e\in A}v_e .
$$

Repeated-site coefficients of $F_H$ vanish.

**Connected terms.** For a derivative with multiplicities $m_r$, use $m_r$ labeled copies of each type $r$. Between different adjacent types allow every possible ordinary edge, of the corresponding weight. Choose two sets $A,D'$ of these edges. Between copies of the same type allow auxiliary edges, chosen in a set $L$. Give the structure weight

$$
 v_A v_{D'}(-h)^{k(A)}(-1)^{|L|}.
$$

The sum gives exactly the derivative of $F_H$ at zero in the $y$ variables. Repeated types cancel by toggling one auxiliary edge. With all types distinct, summation over $D'$ gives the product in the site coefficient. The weight factors over connected components of $A\cup D'\cup L$. Consequently the derivative of $\log F_H$ is the sum restricted to connected structures. Indeed the unrestricted sum is the sum over partitions of the labeled copies of the products of connected sums on the blocks. This is the derivative identity for the exponential of the connected series with zero constant term, since ordering the blocks cancels the factorial in the exponential.

Fix the ordinary union $D=A\cup D'$. Each edge outside $A$ in $D$ must occur in $D'$. An edge in $A$ contributes the extra factor $1+v_e$ on summing its two possible memberships in $D'$. Thus the ordinary sum is $v_D$ times the product over components $K$ of $D$ of

$$
 Q(K)=\sum_{A\subseteq E(K)}(-h)^{k(K,A)}\prod_{e\in A}(1+v_e).
$$

For a connected graph this is strictly negative. A single vertex without edges gives $-h$. A loop contributes the positive factor $2+v_e$. For a bridge, pairing the two choices gives the contraction factor $1+v_e-h=q+v_e>0$. Deletion and contraction of a nonbridge nonloop give two connected graphs, whose negative sums enter with respective multipliers one and $1+v_e$. In particular for a tree $\tau$ the value is $-h\prod_{e\in\tau}(q+v_e)$.

If an auxiliary edge can occur inside an ordinary component the connected sum cancels. Otherwise contract the $l$ ordinary components. On the resulting auxiliary multigraph the sum of $(-1)^{|L|}$ over connected spanning choices is zero or has sign $(-1)^{l-1}$. Disconnected graphs give zero, loops cancel and a single edgeless vertex gives one. For any other edge the sum is the deletion sum minus the contraction sum, proving the sign by induction. The ordinary product has sign $(-1)^l$ when nonzero. Each group therefore contributes a nonpositive derivative of $\log F_H$. Rescaling and dividing by multiplicity factorials proves the sign asserted above.

**Convergence.** The diagonal series has positive radius because $F_H(0)=1$. If its finite radius $R$ were at most one, each component factor would be at least $q$ on the real interval from zero to $R$. The negative logarithm would continue analytically through $R$. By monotone convergence the sums for every derivative at $R$ would equal the finite derivatives of this continuation. Taylor expansion at $R$ for a small positive increment would then sum the original series beyond $R$, by the binomial theorem and nonnegativity. This contradicts the radius. A diagonal argument at any radius strictly between one and the radius of convergence now bounds the multivariate sum absolutely, justifying derivatives on the unit cube.

## 3. Extracting an explicit lower bound

Introduce two additional probe links from $o$ to $i,j$ with activities $u,w$. Keep them distinct even if links already exist. In the site formula replace $s_i,s_j$ by $s_i/(1+u),s_j/(1+w)$. Write $Z(u,w)$ for the partition sum. Then

$$
 -\left.\partial_u\partial_w\log Z(u,w)\right|_{u=w=0}
 =\sum_m m_i m_j d_m s^m\ge h B_o(i,j).
$$

Indeed keep only square-free terms supported on $T$ containing $i,j$ and only ordinary unions $D$ that are trees on $T$. Their multiplicity factorials are one, no auxiliary edges are possible, and the tree value of $Q$ gives exactly the summands on the right after rescaling. All omitted groups are nonnegative. The same derivative is nonnegative at positive probe activities with the minus sign shown. Multiplication by $uw$ converts the mixed derivative of the log partition sum to the covariance of the two opening indicators. The nonpositive covariance conclusion also holds for parallel probes, since then the same calculation has $m_i^2$ in the sum. Loops give zero.

For a direct evaluation at zero divide $Z(u,w)$ by $Z(0,0)$. The linear coefficients are $(1-hx)/q,(1-hy)/q$. The mixed coefficient is

$$
 q^{-2}\big(1-h(x+y)+h^2(xy+c)-hp\big).
$$

Indeed if $o$ reaches neither endpoint, both insertions reduce component count unless the other endpoints are already joined, in which case the factor is $q^{-1}$ instead of $q^{-2}$. In the other cases each insertion pays for its own new connection. The negative mixed log derivative is therefore $h(p-hc)/q^2$. This proves the tree bound.

A positive path off $o$ contributes its own vertex set and path tree, giving strictness. In its absence, the components off $o$ containing $i,j$ are different. Split the graph at $o$ into two sides containing these components respectively. The component count adds with one subtracted, so the laws factor and $c=0$. A crossing would itself give the excluded path, hence $p=0$.

## 4. Target identification and the lower comparison

For any nonempty vertex set $S$ and any vertex $a$, identifying all of $S$ cannot raise the probability that $a$ reaches $S$. Here is a proof from the incident-edge sign above.

First, in a graph with a single target $s$, the probability of a connection from $a$ to $s$ is nondecreasing in the activity of an edge incident to $s$. If $a=s$ the probability is one. Otherwise insert a separate probe $as$ of positive activity $w$. Its opening odds are $w(1-hx_0)/q$, where $x_0$ is the connection probability without the probe. Differentiation of its opening probability in the logarithm of the other activity gives a nonpositive covariance. Hence $x_0$ is nondecreasing. Limits at zero and infinity give deletion and contraction by keeping the constant and leading coefficients of the partition sum, respectively.

Now induct on the edge count for the set $S$, removing loops and zero activities. The cases $a\in S$ or no incident edge are immediate. Take an edge $e$ incident to $s\in S$. Add links from $s$ to all other targets and send their activities to infinity. Each shares $s$ with $e$, so the probability $\alpha$ that $e$ opens before wiring is at least the corresponding probability $\beta$ after wiring. Let $u_k,w_k$ be the hit probabilities conditional on state $k$ of $e$ before and after identification. Deletion and contraction commute with identification of the target images, so induction gives $u_k\ge w_k$. In the wired graph the target is a single vertex. The preceding argument gives $w_1\ge w_0$, with equality if the edge became a loop. Thus

$$
 \alpha u_1+(1-\alpha)u_0\ge
 \alpha w_1+(1-\alpha)w_0\ge\beta w_1+(1-\beta)w_0.
$$

Use $a=j$ and $S=\{o,i\}$. The original hit probability is $y+p$. Wiring multiplies masses where $o,i$ are separate by $1/q$ and leaves other masses unchanged. The wired hit probability is $(y+p-h(xy+c))/(1-hx)$. Comparing with $y+p$ gives $c\ge xp$. Interchanging $i,j$ gives $c\ge yp$.

## 5. The two mass inequalities and a quadratic test

Use $o,i$ as roots and $j$ as mark. Conditional on root separation let $a,b$ be the probabilities that the mark reaches $o,i$ respectively. Write $u=a+b$ and let $m$ be the probability of reaching the wired root. Put $R=m-u$. With $D=xy+c$ the all-connected probability, $y=(1-x)a+D$ and $p=(1-x)b$. Direct substitution gives

$$
 R=\frac{q(D-xu)}{1-hx},\qquad m-y=\frac{p-hc}{1-hx}
            =(1-x)(b-hR/q).
$$

The original hit probability is $y+p=(1-x)u+D$. Hence $y+p-m=D-xu-R=h(1-x)R/q$. Since the empty state has positive mass, $1-x>0$. Target identification therefore gives $R\ge0$.

For comparison with terminal tables write $\beta=1/q$, $t=\beta-1$. In the order all separate, only $ij$ together, only $oj$ together, only $oi$ together, all together, use the five masses $A,\beta X,\beta Y,\beta Z,\beta^2 C$. Any common positive scaling is allowed. Put

$$
 S=X+Y,\quad U=A+\beta S,\quad V=U+Z+\beta C,\quad
 W=U+\beta Z+\beta^2 C,\quad G=AC-ZS.
$$

Here $W$ is total mass, $1-x=U/W$, $1-hx=V/W$, $b=\beta X/U$ and $m=\beta(S+C)/V$. Hence $R=\beta G/(UV)$ and $p-hc=\beta(XV-tG)/W^2$. We obtain

$$
 G\ge0,\qquad XV-tG\ge q^3 W^2 B_o(i,j),\qquad
 YV-tG\ge q^3 W^2 B_i(o,j).
$$

In particular these signs follow for the actual terminal table. The proof does not assume positive coefficients in all activities for the three displayed differences.

**A sufficient test using trees.** Order the roots so $b\le a$. If $b=0$ then $p=0$ and the comparisons imply $R=0$. For $b>0$, if

$$
 q^2 B_o(i,j)\ge \frac{1-\sqrt h}{1+\sqrt h}(1-hx)p ,
$$

then $h(m^2-u^2)\le4qab$. Indeed set $z=hR/(qb)$. The formula for $m-y$ gives $1-z=(p-hc)/((1-hx)p)$, so $0\le z\le2\sqrt h/(1+\sqrt h)$. At this upper endpoint $4z+(q/h)z^2=4$. Therefore

$$
 \frac{h(m^2-u^2)}{qab}
 =z\left(2+2b/a+(q/h)(b/a)z\right)\le4 .
$$

For a nondegenerate example at $q=1/2$, use just the two edges $oj,ij$ of unit activity. The edges open independently with probability $2/3$, so $x=4/9$, $p=2/9$ and $a=b=2/5$. In $H$ the only tree is $ij$, giving $B_o(i,j)=3/16$. The ratio $q^2B_o(i,j)/((1-hx)p)=243/896$ exceeds $3-2\sqrt2$, as required. The wired probability is $6/7$, strictly larger than $u=4/5$. The criterion does not require any universal bound on the number of vertices.

**Reproduction.** The accompanying program `tree_check.py` enumerates the terminal partition law and the tree sum separately using exact rational arithmetic. It counts how often the sufficient test succeeds in a finite collection. Failure of the test alone would give no violation of the quadratic inequality.

## 6. Equality and a quantitative lower comparison

Keep the notation of Section 1. Let $v$ be the probability of the event that only $o,j$ are joined among the three terminals. Then
$$
 c>xp\quad\Longleftrightarrow\quad p>0\ \text{and}\ v>0.
$$
Equivalently there is a positive path from $j$ to each of $i,o$ avoiding the other endpoint. These paths need not be disjoint. If $p=0$, Section 3 gives $c=0$. If $v=0$, there is no positive path from $o$ to $j$ off $i$. Split at $i$ as in Section 3. The events $o\sim i$ and $i\sim j$ are independent. Writing $z=\Pr(i\sim j)$ gives $y=xz$, $p=(1-x)z$ and $c=x(1-x)z=xp$.

We prove the converse with an explicit bound. For a graph $K$ with hub $a$ and endpoints $d,e$ distinct from $a$, let $\delta_K(a;d,e)$ denote the quantity $p-hc$ of Section 1 for that triple. Allow $d=e$ by defining it as
$$
 (1-u)(1-hu),\qquad u=\Pr_K(a\sim d).
$$
This agrees with the event definition, since then $p=1-u$ and $c=u(1-u)$. Wiring $a,d$ increases the probability of hitting $a$ from $e$ by $\delta_K(a;d,e)/(1-hu)$, by the identity for $m-y$ or directly on the diagonal. In the distinct case the tree sum gives a lower bound for $\delta_K$. On the diagonal the displayed expression is strictly positive.

Take a simple positive path from $o$ to $j$ avoiding $i$. Write $or$ for its first edge and $\lambda$ for that edge's activity. Delete this edge to form $K$ and then identify $o,i$ in $K$ to form $K'$ with fused vertex $a$. Put
$$
 x_0=\Pr_K(o\sim i),\qquad u=\Pr_K(o\sim r),\qquad u'=\Pr_{K'}(a\sim r).
$$
Then
$$
 \boxed{\displaystyle
 c-xp\ \ge\
 \frac{(1-hx) q\lambda\,\delta_K(o;i,r)\,\delta_{K'}(a;r,j)}
 {(1-hx_0)[q+\lambda(1-hu)][q+\lambda(1-hu')](1-hu')}.}
$$

Indeed, $u'-u=\delta_K(o;i,r)/(1-hx_0)$. In the comparison of Section 4 applied to $or$, the two opening probabilities are $\alpha=g(u)$ and $\beta=g(u')$, where $g(s)=\lambda(1-hs)/(q+\lambda(1-hs))$. Subtraction gives
$$
 \alpha-\beta=\frac{q\lambda h(u'-u)}
 {[q+\lambda(1-hu)][q+\lambda(1-hu')]}.
$$
The conditional wired gain $w_1-w_0$ is $\delta_{K'}(a;r,j)/(1-hu')$, since opening $or$ identifies $a,r$ in $K'$. The original hit probability minus the wired one equals $h(c-xp)/(1-hx)$ by Section 4. Its lower bound $(\alpha-\beta)(w_1-w_0)$ proves the formula.

If $p>0$, a positive path from $i$ to $j$ avoiding $o$ together with the tail from $j$ back to $r$ connects $i,r$ off $o$ in $K$. That tail also avoids $i$, so it gives the required $r,j$ connection off $a$ in $K'$ when $r\ne j$. Section 3 makes both factors strictly positive, using the diagonal formula if $r=j$. This proves the equivalence. Swapping $i,j$ gives the equality test for the second lower comparison as well.

**Reproduction of the lower comparison.** The same program also computes the two conditional laws for each eligible first edge. It checks the displayed lower bound, including the diagonal convention, and verifies that some bound is strictly positive exactly in the strict cases. For the unit pair in Section 5 the loss in hit probability is $8/9-6/7=2/63$.

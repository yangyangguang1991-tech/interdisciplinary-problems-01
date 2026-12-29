# Fitted flow tails for a four-arc middle layer and a highest-tail comparison for larger layers

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-466](README.md) / [Paper](Layer.pdf) / [TeX](Layer.tex) / [Sources](references.md)

## Results

Take a directed network with layers $\{s\},X,Y,\{t\}$. Each arc goes from one layer to the next and has capacity one if retained, zero otherwise. The arcs are retained independently, with arbitrary individual probabilities in $[0,1]$. There are $n$ arcs, including any with probability zero or one. For a random variable $K$ write
$$
 S_j(K)=\Pr(K\ge j),\quad
 T_{n,j}(p)=S_j(\operatorname{Bin}(n,p)),\qquad
 G_{n,j}(T_{n,j}(p))=T_{n,j+1}(p),\quad 1\le j\le n.
$$
The comparison at index $j$ with budget $n$ is $S_{j+1}(K)\le G_{n,j}(S_j(K))$. Here $K$ is the maximum number of arc-disjoint paths from $s$ to $t$.

**Theorem 1.** Suppose each of $X,Y$ has two vertices and there is at most one arc between any given $x\in X$ and $y\in Y$. With arbitrary parallel terminal arcs the comparisons hold at every index with budget $n$.

**Corollary.** The same result holds with arbitrarily many rows and columns if the simple bipartite middle graph is a forest or has just one cycle, of length four. In particular it holds for every simple middle layer of at most four arcs.

**Theorem 2.** Allow arbitrary finite $X,Y$ and parallel middle arcs. Let $h\ge2$ be the number of middle arcs. Suppose each $x\in X$ has exactly as many arcs from $s$ as middle arcs out of $x$. The comparison at index $h-1$ holds with budget $n$. The reversed assertion holds at the sink. In fact this highest-tail comparison holds with budget
$$
 \sum_{y\in Y}\max\{\deg_{\rm in}(y),\deg_{\rm out}(y)\}.
$$
This assertion concerns the last potentially nonzero upper tail. Its smaller budget is not asserted at earlier indices.

These results address [Gladkov, Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). The survival log-concavity comparison of [Cao and Xiao](https://doi.org/10.5281/zenodo.25332540) has a different conclusion. The proof below extends the four-arc extremum argument from [the twelve-edge comparison](Strict-flow.md). It also gives the specific first-tail and switching arguments needed here. The global conjecture remains outside these results. No priority claim is made.

## Tangents and switches

For $1\le k<n$ differentiation gives
$$
 G'_{n,k}(T_{n,k}(p))=\frac{(n-k)p}{k(1-p)} .
$$
Thus the graph is convex. At $x=T_{n,k}(p)$, $0<p<1$, let $L$ denote its tangent line and put $a=T_{n-1,k}(p)$, $b=T_{n-1,k-1}(p)$. Then $a<x<b$ and
$$
 L(a)=T_{n-1,k+1}(p),\qquad L(b)=a .
$$
Indeed the line through these two points has the indicated slope by the ratio of two binomial masses, and conditioning on the last trial places $(x,G_{n,k}(x))$ on it. Since $a$ and, for $k\ge2$, $b$ range over $(0,1)$, the tangent inequality gives $G_{n-1,k}\le G_{n,k}$ and, for $k\ge2$, $G_{n-1,k-1}\le G_{n,k}$. These comparisons allow padding by failures and addition of a sure success. Convexity and the values at $a,x,b$ give
$$
 G_{n-1,k}\le L\quad\text{on }[a,x],\qquad
 G_{n-1,k-1}\le L\quad\text{on }[x,b]\quad(k\ge2).
$$

Consider the tails $U=S_k$, $V=S_{k+1}$ varying with a switch probability. Assume the switch increases the value pointwise by zero or one, and the on-value is always at least one. If the off-value and the on-value minus one have the comparisons at indices $k$ and $k-1$, respectively, with budget $n-1$, the mixture has the comparison at $k$ with budget $n$. Omit the second assumption when $k=1$. Indeed the endpoint comparisons hold by padding. At a positive interior maximum of $V-G_{n,k}(U)$ one has $0<x=U<1$. The affine function $V-L(U)$ is stationary, hence constant and positive. The off-endpoint therefore has $U_0<a$ and the on-endpoint has $U_1>b$ by the tangent intervals, except that $U_1=b=1$ at $k=1$. This gives $V_1>L(U_1)\ge a>U_0$, which contradicts the unit increment.

For two switches assume $K_{11}\ge1$ and $K_{11}\le K_{00}+1$ in every state of the other bits. Assume the laws with either switch off, for all parameters of its partner, have the comparison at $k$ with budget $n-1$. Assume $K_{11}-1$ has the comparison at $k-1$ with budget $n-1$ for $k\ge2$. The individual switches must each have increments zero or one. Then the result holds with budget $n$. The boundary follows from padding and the preceding one-switch argument. At an interior positive maximum put $W=V-G'_{n,k}(x)U$. Its two partial derivatives vanish and its mixed partial is nonnegative. Indeed $U$ has positive partial derivatives, since a zero would make $U$ constant along a coordinate line and some endpoint at least as good. In the direction $(U_2,-U_1)$ the second derivative of the objective is $-2U_1U_2 W_{12}$, with subscripts here denoting derivatives. Separate affinity now gives $W_{00},W_{11}\ge W$ at the maximizing parameters by expansion about that point. Thus $V_{ij}>L(U_{ij})$ at both diagonal corners. The same tangent intervals give $V_{11}>a>U_{00}$, impossible.

## Highest-tail comparison

First, sums of independent capped Bernoulli counts have every comparison with the total number of trials as budget. In each disjoint group cap its number of successes at an arbitrary nonnegative integer. Prove the claim by induction on the total number of trials. An inactive group can be discarded and its budget restored by padding. In an active group condition on one trial. The on-value minus one merely lowers the cap by one in the remaining group. Apply the one-switch argument, with the last index automatic by support. The cases of zero or one trial are immediate.

For independent variables satisfying a comparison at index $k$ with common budget $N$, their minimum also satisfies it. We need only $k<N$. Define $W(T_{N,k+1}(p))=T_{N,k}(p)$. At $x=T_{N,k+1}(p)$,
$$
 \frac{xW'(x)}{W(x)}
 =\frac{k}{N-k}\frac{1}{z}\frac{T_{N,k+1}(p)}{T_{N,k}(p)},\qquad z=\frac{p}{1-p}.
$$
The final ratio including $1/z$ is an average of $(N-j)/(j+1)$ over $k\le j\le N$ with weights proportional to $\binom Nj z^j$. It decreases with $z$, since differentiation in $\log z$ gives the covariance of a decreasing function with $j$, nonpositive by averaging over two independent copies. Therefore $-\log W(e^{-t})$ is convex on $t\ge0$ with value zero at zero, so it is superadditive by applying convexity to each summand as a fraction of their sum. This gives $W(xy)\le W(x)W(y)$. Multiply the two comparisons in inverse form and use independence. Endpoints follow by continuity.

To prove Theorem 2, pair each middle arc with a separate source arc at its tail. For a vertex $y$ let $r_y$ be its middle indegree, $C_y$ the number of intact designated pairs entering it, $D_y$ its working sink capacity, and $M_y=\min(C_y,D_y)$. These variables $M_y$ are independent. One has $K\ge\sum_y M_y$, with equality of the events at threshold $h$. Indeed carrying $h$ units requires every middle arc, every source arc and at least $r_y$ working sink arcs at each $y$. Conversely the designated paths then suffice.

Omit groups with $r_y=0$. For $r_y\ge2$ the two counts satisfy the comparison at $r_y-1$ with common budget $N_y=\max(r_y,\deg_{\rm out}(y))$, since the designated pair indicators are independent Bernoulli variables and we may pad. Their minimum has the same comparison. Choose a binomial with $N_y$ trials to match $S_{r_y}(M_y)$, then cap it at $r_y$. This new count has the same highest tail and a preceding tail no larger than the original. For $r_y=1$ match the first tail, with preceding tail identically one. Take all the new counts independent. For their sum the probability of reaching $h$ is unchanged and the probability of reaching $h-1$ cannot increase. The latter event allows either all groups full or just one short by one. The capped-count comparison proves Theorem 2, since $G$ is increasing and unused budgets can be restored.

## First tails on directed acyclic networks

Here is the needed argument from [the first-tail comparison](First-tail.md), including fixed arcs. Let the fixed arcs alone carry no flow and let $m$ independent unit arcs be uncertain. If $Q=\Pr(K=0)>0$, $R=\Pr(K=1)$, the assertion is
$$
 -\log Q\le h_m(R/Q),\qquad
 h_m(w)=m\log(1+w/m),\quad h_0(0)=0.
$$
For $m\ge1$ rearrangement gives exactly the first comparison. The case $Q=0$ is automatic. Positive fixed capacities may be made unlimited, since this preserves existence of one path and can only decrease $R$.

Allow several labels, each starting at a specified set of vertices. A label succeeds if it reaches the sink, possibly by a path of length zero. A feasible pair uses distinct labels and shares no uncertain arc. Write $q$ for no success, $u_i$ for success of label $i$ alone, and $v$ for multiple successes with no feasible pair, all as probabilities. We show for $q>0$ that
$$
 -\log q\le \sum_i \log(1+u_i/q)+h_m(v/q).
$$
Two identical labels at the source give the assertion, since feasible pairs are exactly two disjoint paths when fixed capacities are unlimited. The case $m=0$ is immediate. Discard unreachable bits and pad by zeros. Select a reachable uncertain arc with earliest tail in a topological order. The nonempty set $I$ of labels reaching its tail uses only fixed arcs. Delete the arc in both branches, with the additional starts described below in the on-branch. For arc probability $p\in(0,1)$, let $p_0=1-p,p_1=p$, $q=\sum p_i q_i$, $w_i=p_iq_i/q$. Here branch subscripts are used only for branch quantities. Then
$$
 -\log q=\sum_i w_i(-\log q_i)+\sum_i w_i\log(q_i/q).
$$
Apply induction to the first sum. A branch of zero weight is omitted, with the products involving $q_i\log q_i$ interpreted by continuity.

If $I$ contains only label $a$, add the arc head to its starts in the on-branch. Feasibility and successes are exact under this operation, since a replacement path can be prefixed by the fixed route and the deleted arc. Thus $u_j,v$ are ordinary mixtures, while $q_i+u_{a,i}=q+u_a$ in both branches. The terms for $a$ together with the second sum give $\log(1+u_a/q)$. Apply concavity to the other terms and pad $h_{m-1}$ by a zero.

If $|I|\ge2$, instead add a new label starting at the head in the on-branch. Its sole success has probability $q_0-q_1$. On this event all labels in $I$ succeed originally, yet every successful path needs the deleted arc. Any feasible original pair gives a feasible pair in the new instance by replacing a path using the arc by its suffix. Multiple successes persist in the original network, and an old sole success in the new instance remains sole. Hence
$$
 u_j\ge\sum_i p_i u_{j,i},\qquad
 v\ge\sum_i p_i v_i+p(q_0-q_1).
$$
The new label term and the second sum give $\log(q_0/q)=\log(1+p(q_0-q_1)/q)$. Use concavity for the other terms and
$h_{m-1}(w)+\log(1+z)\le h_m(w+z)$ by averaging the logarithms. In either case if $q_1=0$, omitting its contribution in the concavity bounds only decreases the arguments used, and all functions are increasing. Deterministic parameters follow by continuity. This proves the first comparison.

## Reduction for the four-arc layer

For Theorem 1 the first comparison is now proved. Since five units are impossible, it remains to prove the comparisons at $k=2,3$. We induct simultaneously on the physical arc count, counting each parallel copy once. Each deletion preserves the network class. If $k+1$ units are impossible the assertion is immediate.

With only three middle arcs there is a row with just one outgoing middle arc. Replace its source bundle and that arc by a single switch from the source to the head of the arc. This switch works if the arc is present and at least one of the source links is present. This preserves the flow law, since the row can supply at most one unit. Pair this switch with any sink arc from its new head. Turning both on raises the value by exactly one over both off, since every source cut gains one. With the first switch off the third tail vanishes. With the second off the induction hypothesis applies by undoing the replacement and deleting that sink arc. A changed first-switch probability is realizable by keeping one original source link sure and varying the middle arc. The double-on value minus one equals the double-off value, whose first comparison follows from acyclicity and padding. The two-switch lemma at budget $n$ proves the claim.

With all four middle arcs present as possible edges, assume all terminal bundles are nonempty and both terminals have degree at least three, since otherwise three units are impossible. Thus $n\ge10$. At $k=3$ every terminal bundle must have size at least two. Interchanging the two terminal sides and reversing all arcs preserves every comparison.

### Boundary reductions

First take $k=2$.

A sure source link settles the comparison. Choose a length-three path starting with that link and designate the remaining two consecutive arcs as switches. There is a sink arc at each column whenever three units are possible. The switches cannot both leave a cut, so $K_{11}\le K_{00}+1$ by a minimum cut at $00$. Turning either off permits induction after deletion, with the other probability arbitrary. On double success send one unit down the path. The residual maximum equals $K_{11}-1$ by subtracting the path flow from an optimum and conversely adding a residual flow to the path. Remove the reverse arcs entering the source or leaving the sink, since a simple terminal path never uses them. The only remaining fixed arc from this operation goes from the selected column back to the selected row. The residual is acyclic because there is no second middle arc for that vertex pair. It has no fixed path when the other original arcs are treated as bits, even if some probabilities equal one. Hence the first comparison holds for the residual with budget $n-1$ by padding. Apply the two-switch lemma.

For $k=3$, suppose a row always has at least two working supply links. Replace its two middle arcs by arcs from the source directly to the corresponding columns, with unchanged probabilities. This preserves the flow in every state, since two links suffice for both middle arcs. Pair one direct arc with a sink arc from its head. Turning either off allows the comparison at $k=3$ with budget $n-1$. For the direct arc the fourth tail vanishes. For the sink arc undo the replacement and invoke induction on the original graph with that arc removed. This argument allows any probability on the partner arc. Turning both on increases every cut capacity by exactly one over both off. The double-on value minus one is therefore the double-off value.

For this last value the graph consists of one ordinary row with two middle arcs, one direct arc to a column and arbitrary sink bundles. Its second comparison holds at its own arc budget. Indeed if three units are possible pair the direct arc with a sink link from its column. With the direct arc off three units are impossible. With the sink link off use induction on the number of sink links in this particular graph class. When both are on the value minus one again equals the double-off value, for which the first comparison follows by acyclicity and padding. This proves the second comparison by the two-switch argument, starting with no sink links. Padding to $n-1$ and applying the two-switch argument to the original pair proves the reduction at $k=3$.

### An interior extremum

For either index maximize
$$
 V-G_{n,k}(U),\qquad U=\Pr(K\ge k),\quad V=\Pr(K\ge k+1),
$$
over all arc probabilities. Suppose the maximum is positive. Choose a maximizer having as many deterministic middle arcs as possible. Necessarily $0<U<1$, since $V\le U$. No parameter is zero, by induction and budget monotonicity. At $k=2$ no terminal parameter is one by the sure terminal link reduction.

At $k=3$ each bundle has probability $b$ strictly between zero and one of supplying at least two active links, by positivity and the preceding boundary reduction. We may arrange that all probabilities within it equal the same interior $p$ matching $b$. Indeed this minimizes the probability $a$ of at least one link. At fixed $a<1$ let $u_i$ be the failure probabilities of the $d$ links. Then
$$
 a-b=(1-a)\sum_i(1/u_i-1)
 \ge d(1-a)\big((1-a)^{-1/d}-1\big)
$$
by the arithmetic and geometric mean inequality. Thus at fixed $a$ equal parameters maximize $b$. In the equal family $a,b$ both increase strictly from zero to one, proving the assertion, which is automatic if the old $a=1$. Reducing $a$ at fixed $b$ preserves the fourth tail, which requires two units from each bundle, and cannot increase the third tail. Each replacement therefore preserves maximality and leaves the middle arcs unchanged.

Let $\pi$ be the matching binomial parameter and put
$$
 A=U,\quad B=G_{n,k}(U),\quad z=\frac{\pi}{1-\pi},\quad
 \eta=G'_{n,k}(U)=(n-k)z/k,\qquad W=V-\eta U .
$$
In differentiating $W$ keep $\eta$ fixed. In the free coordinates at the maximizer, $W$ is stationary and its Hessian is nonpositive on the kernel of the differential of $U$. Indeed, the second derivative of the objective in any direction differs from that of $W$ only by $-G''_{n,k}(U)$ times the square of the directional derivative of $U$.

### A sure middle arc in every row and column

A row consists of a bundle of $d$ parallel source arcs to a vertex $x$ and the two middle arcs out of $x$. At $k=3$ the supply probabilities within each row already coincide by our choice. At $k=2$ take two of them, $p,q$. Symmetry and separate affinity give $W=C+D(p+q)+Epq$. Stationarity at unequal $p,q$ would force $D=E=0$. The same $U$ occurs on the boundary of their square by continuity and monotonicity, following the segments from $(0,0)$ to $(1,0)$ to $(1,1)$. This would preserve $V$ as well and contradict the source boundary exclusion.

Write $p$ for the common parameter, $a=\Pr(\operatorname{Bin}(d,p)\ge1)$ and $b=\Pr(\operatorname{Bin}(d,p)\ge2)$. Write $q,r$ for the two middle probabilities in the row. For constants independent of these parameters,
$$
 W=C+a(Dq+Er+Fqr)+bJqr.                                      \tag{1}
$$
Indeed, a row with no supply has no effect. With at least one unit the effect is separately affine in $q,r$ and is zero relative to $C$ when both are zero. The difference between one unit and two or more units requires both middle arcs to work. This argument also gives the representation with $a,b$ computed for unequal source parameters.

Suppose $q,r$ are both interior. If $d=1$, then $b=0$. The three stationarity equations in $a,q,r$ give $D=E=F=0$, by subtracting the last two equations multiplied by $q,r$ from the first multiplied by $a$. Thus $W$ is constant in $q,r$, and the boundary argument on this square contradicts the choice of maximizer.

If $d\ge2$, write $a=1-(1-p)^d$, $b=a-dp(1-p)^{d-1}$ and regard $b$ as a function of $a$. Then
$$
 \lambda=\frac{db}{da}=\frac{(d-1)p}{1-p},\qquad
 \frac{d^2b}{da^2}=\frac{d-1}{d(1-p)^{d+1}}.
$$
First $J\ge0$. In fact the coefficient of $a$ in (1) equals $-\lambda Jqr$ by stationarity. Perturb two source parameters to $p+h,p-h$. By conditioning on the other $d-2$ trials, the changes in $a,b$ are
$$
 (1-p)^{d-2}h^2,\qquad -(1-p)^{d-3}(1-(d-1)p)h^2 .
$$
The first variation of $U$ is zero by symmetry. The second derivative test gives $-(1-p)^{d-3}Jqr\le0$. If $J=0$, the same three equations as in the singleton case again force constancy.

For $J>0$, restrict to equal source probabilities and use the three local coordinates $a,q,r$. Put $L=(a\lambda-b)Jqr>0$. Stationarity gives
$$
 aDq=aEr=-(aF+bJ)qr,\qquad aF=(a\lambda-2b)J.
$$
Taking the Hessian of (1) on increments $(a u,q v,r w)$ therefore gives the matrix
$$
 L\begin{pmatrix}m&1&1\\1&0&1\\1&1&0\end{pmatrix},
 \qquad
 m=\frac{a^2 b''(a)}{a\lambda-b}>2 .
$$
Indeed $b''$ is positive and strictly increasing, so
$$
 0<a\lambda-b=\int_0^a t b''(t)\,dt<\tfrac12 a^2 b''(a).
$$
On $v=w$ this form divided by $L$ is $(m-2)u^2+2(u+v)^2$, positive definite. This plane meets the kernel of the differential of $U$ in a nonzero vector, a contradiction. Thus every row has a sure middle arc. Reversal gives the same result for every column.

The sure arcs include a perfect matching. Indeed a matching of size two exists if both rows have one neighbor each in different columns or if at least one row has two neighbors and the other has at least one. Label the rows and columns so that the two cross arcs $12,21$ are sure. Write $q,r$ for the probabilities of the two diagonal arcs $11,22$.

## The last two tails at the extremum

At $k=3$ form two independent groups indexed by $i=1,2$. In group $i$ take the minimum $M_i$ of the number of active source links in row $i$, the number of active sink links in column $i$, and one plus the indicator of diagonal arc $ii$. These counts all have the first comparison with common budget $N_i$, the larger of the two terminal bundle sizes in that group. The last count has the comparison trivially because $N_i\ge2$ and the count is always positive. Thus the minimum has it as well. Each $M_i$ is at most two. We have
$$
 \{M_1+M_2=4\}=\{K=4\},\qquad
 \{M_1+M_2\ge3\}\subseteq\{K\ge3\}.
$$
For the first equality all four middle arcs and two active links per terminal bundle are necessary and sufficient. For a sum of three omit the diagonal arc in the deficient group. The three remaining middle arcs work, and the loads at both ends are one in the deficient group and two in the other. The two comparisons for $M_i$ allow replacement by independent binomials of budgets $N_i$ capped at two, matching their top tails and decreasing their first tails weakly. As in Theorem 2 the sum then has unchanged fourth tail and weakly smaller third tail. The capped-count bound and $N_1+N_2\le n$ preclude a positive maximum.

## An auxiliary comparison for the second and third tails

Now take $k=2$. A separate calculation gives $V^2\le U^3$ whenever the cross arcs are sure. This estimate alone does not imply the required binomial comparison. For example, $G_{3,2}(3p^2-2p^3)=p^3$, strictly less than $(3p^2-2p^3)^{3/2}$ for $0<p<1$. The analytic proof of the required bound follows in the next sections and does not use this ten-variable calculation. For the four bundles, in order row one, row two, column one, column two, let $a_i$ be the probability of at least one working link and $b_i$ the probability of at least two. We may assume all $a_i,b_i$ positive and $q,r<1$ by continuity. Bundles of size one may for this inequality alone be supplemented by a link of probability tending to zero. Define
$$
 \begin{aligned}
 (x,y,z,w)&=((1-a_i)/a_i)_{i=1}^4,&
 (\alpha,\beta,\gamma,\delta)&=(b_i/a_i)_{i=1}^4,\\
 P&=\prod_i a_i,&
 R&=1+q(\alpha y+\gamma w)+r(\beta x+\delta z).
 \end{aligned}
$$
Then $U=PR$, $V=PF_0$, where
$$
 \begin{aligned}
 F_0={}&q(1-r)\alpha\gamma+r(1-q)\beta\delta\\
       &+qr(\alpha+\beta-\alpha\beta)(\gamma+\delta-\gamma\delta).
 \end{aligned}
$$
Indeed two units can be sent if all four bundles are active. If two bundles are missing, at most one middle arc can be used. If just row two is missing, row one needs two working links and arc $11$ must work, giving $Pq\alpha y$. The three other cases give the remaining terms in $PR$. To send three units all bundles must be active. If just diagonal $11$ works, row one and column one each need a second link. If both diagonals work, three units are possible exactly when some row and some column each have a second link. Omit the middle arc incident to the other row and the other column. Independence now gives the formula.

Each $b_i\le a_i^2$. Indeed, condition on the first working link in a fixed order. The probability of another working link afterwards is at most $a_i$ by independence. Write
$$
 \begin{aligned}
 A&=1/\alpha=1+x+i,& B&=1/\beta=1+y+j,\\
 C&=1/\gamma=1+z+k_0,& D&=1/\delta=1+w+l .
 \end{aligned}
$$
The four extra variables $i,j,k_0,l$ are nonnegative. Introduce nonnegative odds $u=q/(1-q)$, $v=r/(1-r)$ and let
$$
 \begin{aligned}
 L&=(1+u)(1+v)ABCD,\\
 H&=L+u(1+v)(BCDy+ABDw)\\
  &\qquad+v(1+u)(ACDx+ABCz),\\
 F&=uBD+vAC+uv(A+B-1)(C+D-1).
 \end{aligned}
$$
Thus $H=LR$, $F=LF_0$. The desired inequality is
$$
 H^3\ \ge\ F^2 L (1+x)(1+y)(1+z)(1+w).
$$
Both sides are polynomials in ten nonnegative variables. Direct integer expansion gives 351,104 monomials on the left and 139,749 on the right. Every coefficient on the left is at least the corresponding coefficient on the right, counting omitted monomials as zero. For reproducibility, **matching** in [the program](layer.py) computes these products by adding exponent vectors and accumulating integer products in the resulting slots. The ten coordinates are stored in successive four-bit fields starting with the low field for $x$, in order $x,y,z,w,i,j,k_0,l,u,v$. Every individual degree is at most six, since each variable has degree at most two in each of $H,F$, and degree at most one in the other factors. Thus no field overflows. The check visits all right-hand terms, and the left has nonnegative coefficients throughout. This proves the auxiliary estimate.

## Removing leaves of the middle graph

To prove the corollary, forget the orientations for purposes of computing middle degrees. Delete isolated middle vertices and their unusable terminal arcs, restoring the budget by padding. If the remaining graph has minimum degree at least two and is nonempty, the hypothesis forces it to be a single four-cycle. Indeed a finite tree with edges has a leaf, as does any nontrivial tree attached to the unique cycle. Theorem 1 applies to the cycle. An empty middle graph has zero flow.

Otherwise induct on the total number of arcs. By reversal take a leaf row $x$ with only the arc $xy$. If the supply bundle of $x$ or the sink bundle of $y$ is empty, delete $xy$ and pad. Otherwise replace the supply bundle and $xy$ by a direct switch from $s$ to $y$ as in the three-arc reduction. Pair this switch with one sink link at $y$. With either switch off, undo the replacement, deleting $xy$ or the specified sink link respectively. Any probability of the direct switch is realizable by making one supply link sure and choosing the probability of $xy$. Thus the required comparisons with budget $n-1$ follow by induction. Both switches on add one across every cut. The double-on value minus one has exactly the law obtained by deleting both $xy$ and the specified sink link, so induction and padding give its required lower-index comparison. All deletions preserve the corollary's hypothesis. The two-switch argument proves every index below $n$, and support handles $n$. This proves the corollary.

## The second comparison at a maximizer

Return to the positive maximum and the notation $A=U$, $B=G_{n,2}(U)$ and $\eta=G'_{n,2}(U)$ of the extremum argument. The following local variables replace those of the auxiliary polynomial comparison.

Label the source bundles so their sizes are $d_1\ge d_2\ge1$. In the remainder after removing the source let $c_i$ be the maximum flow from the $i$th row vertex alone and $c$ the maximum with both row vertices supplying freely. For working bundle counts $L_1,L_2$,
$$
 K=\min(L_1+L_2,L_2+c_1,L_1+c_2,c).
$$
Indeed, for each subset of the two vertices, require that subset on the source side of a cut in the remainder. The minimum residual cut costs are respectively $0,c_1,c_2,c$. Adding the supply capacities of all vertices outside the prescribed subset gives an upper bound on the minimum full cut, since the minimizing residual cut might contain more vertices. For the exact subset on the source side of a minimum full cut this bound is attained.

Write $a_i=\Pr(L_i\ge1)$, $b_i=\Pr(L_i\ge2)$ and define $E_i=\{c\ge3,c_i\ge2\}$. Set
$$
 \begin{aligned}
 P&=b_1\Pr(c_1\ge2),& Q&=b_2\Pr(c_2\ge2),\\
 R&=a_1a_2\Pr(c\ge2,c_1\ge1,c_2\ge1),\\
 X&=b_1a_2\Pr(E_1),& Y&=b_2a_1\Pr(E_2),\\
 Z&=b_1b_2\Pr(E_1\cap E_2).
 \end{aligned}
$$
A row alone can deliver two units only if each sink bundle has a working link. The opposite row has a sure middle arc by the Hessian argument for arbitrary bundle sizes. Consequently $c_i\ge2$ forces $c_{3-i}\ge1$. This observation ensures that if both supplies are positive and two units can be delivered, one unit can be sent from each row. Since $c_i\le2$, the cut formula and inclusion-exclusion now give
$$
 U=R+(1-a_2)P+(1-a_1)Q,\qquad V=X+Y-Z.                         \tag{2}
$$
These identities hold under all variations of the source probabilities with the middle arcs fixed as above. We also have
$$
 X\le a_2P,\quad Y\le a_1Q,\quad
 Z\le\min\{(b_2/a_2)X,(b_1/a_1)Y\},\quad
 Z\ge XY/(a_1a_2)\ge XY .                                    \tag{3}
$$
For the lower bound, $E_1,E_2$ are increasing events in independent Bernoulli variables. Their covariance is nonnegative by induction on the number of variables. Conditional covariances are nonnegative by induction, while the covariance of the two conditional means on the last bit is its variance times the product of two nonnegative differences.

### Consequences of source stationarity

Put
$$
 H=U-V/\eta,\qquad H_*=A-B/\eta .
$$
For a bundle of size $d\ge2$, holding the rest fixed, write $W=C+D a+E b$. Since $\lambda=db/da=(d-1)p/(1-p)$, stationarity gives $D=-\lambda E$. Perturbing two equal parameters to $p+h,p-h$ changes $a$ by $(1-p)^{d-2}h^2$ and $b$ by $-(1-p)^{d-3}(1-(d-1)p)h^2$, by conditioning on the other $d-2$ trials. Thus the change in $W$ is $-(1-p)^{d-3}Eh^2$. As before this forces $E\ge0$. Put $\rho=b/(\lambda a)$. Then $\rho\le1/2$, since for $k\ge2$ one has $2\binom dk\le(d-1)\binom d{k-1}$ and one may compare the odds expansions of $2b$ and $\lambda a$. Hence $W=C-(\lambda a-b)E\le C$. For a singleton $W$ is constant by stationarity.

Zeroing the first bundle gives $C=-\eta Q$ and zeroing the second gives $C=-\eta P$. Therefore
$$
 0<\max(P,Q)\le H<H_*<1,
$$
where strict positivity follows from (2), (3) and $V>B$. Write $v=V/(\eta H)=U/H-1$. For the first bundle $D a_1=Y-\eta R+\eta a_1 Q$ by (2). Substituting $W=C+(1-\rho_1)D a_1$ gives
$$
 H=Q+(1-\rho_1)(R-Y/\eta-a_1Q).                               \tag{4}
$$
The exchanged identity holds when the second bundle has size at least two.

### A singleton or two bundles of size two

In this section suppose that one terminal side has bundle sizes $(d,1)$ with $d\ge2$ or $(2,2)$. Use reversal, if necessary, to make that side the source.

If the second bundle is a singleton then $Q=Y=Z=0$, $H=P$, $V=X\le a_2P$. By (4), $H=(1-\rho_1)R$, so
$$
 v=1/(1-\rho_1)-a_2,\qquad \eta v\le a_2,\qquad (1+\eta)v\le2.
$$

Otherwise let $p_i$ denote the two common parameters and $t_i=1-p_i$. Then $a_i=1-t_i^2$ and $1/(1-\rho_i)=1+t_i$. Equation (4) gives $Y/\eta=R-(1+t_1)H+t_1(1+t_1)Q$. Adding its exchanged version and using $(X+Y)/\eta=U-H+Z/\eta$ yields
$$
 R=H+t_1(H-Q)+t_2(H-P)+Z/\eta .
$$
Consequently
$$
 vH=(2-p_1-p_2)H-p_1t_1Q-p_2t_2P+Z/\eta .                   \tag{5}
$$
Add $V=X+Y-Z$ and use (3), $a_i-p_it_i=p_i$ and $P,Q\le H$. For either bundle pattern we conclude
$$
 (1+\eta)v\le 2+(1/\eta-1)Z/H.                               \tag{6}
$$

### Comparing with the binomial tails

Suppose first $0<\eta\le1$. For two bundles of size two put $s=p_1+p_2<2$. The upper bounds on $Z$ in (3) imply
$$
 V\ge(2/p_1+2/p_2-3)Z\ge(8/s-3)Z .
$$
Thus (5) gives $v\le2-s+vs/(8-3s)$, or $v\le2-3s/4$. It follows that
$$
 Z/(\eta H)\le vs/(8-3s)\le s/4\le(2-v)/3 .
$$
For the singleton pattern the same final inequality holds since $Z=0$ and $v\le2$. By (6),
$$
 (1+\eta)v\le 2+(1-\eta)(2-v)/3,\qquad
 v\le\frac{4-\eta}{2+\eta}.
$$
Yet $v>B/(\eta H_*)$, and $6B-\eta(4-\eta)A\ge0$ implies $B/(\eta H_*)\ge(4-\eta)/(2+\eta)$.

Suppose next $\eta\ge1$. Since $X,Y\le H$, (3) gives
$$
 Z\ge XY\ge H(X+Y-H)=H(V+Z-H).
$$
Thus $Z/H\ge(V-H)/(1-H)$. Equation (6) yields
$$
 \frac{(1+\eta)V}{\eta H}+
 \left(1-\frac1\eta\right)\frac{V-H}{1-H}\le2.
$$
The left side strictly decreases when $V$ is lowered to $B$ and $H$ increased to $H_*$, since $V\le1$. But its value at $B,H_*$ is at least two if
$$
 (1+\eta)B-2H_*B+(1+\eta)H_*^2-2\eta H_*\ge0.
$$

## The two binomial inequalities for every budget $n\ge10$

Write $t=\eta$, $D=(1+2t/(n-2))^n=\sum_j c_j t^j$, with zero coefficients outside $[0,n]$. Put
$$
 A_0=DA=D-1-c_1t,\qquad B_0=DB=A_0-c_2t^2,\qquad H_0=DH_*=A_0-B_0/t .
$$
First consider $6B_0-t(4-t)A_0$. Its coefficients below degree four vanish. At degree $j\ge4$ the coefficient is $6c_j-4c_{j-1}+c_{j-2}$. For $j\ge9$ it is nonnegative by $4c_{j-1}\le c_{j-2}$. For $4\le j\le8$ divide by $c_{j-2}$ and multiply by $j(j-1)(n-2)^2$. This gives
$$
 j(j-1)(n-2)^2-8j(n-j+2)(n-2)+24(n-j+2)(n-j+1).
$$
Its coefficients in ascending powers of $n-10$ are respectively
$$
 (64,40,4),\ (48,32,4),\ (336,72,6),\ (928,160,10),\ (1824,296,16).
$$

For the second sign consider
$$
 N=t^2\big[(1+t)B_0D-2H_0B_0+(1+t)H_0^2-2tH_0D\big].
$$
Substitution and collection give $N=(1+t)D^2+D\sum_{i=0}^5 d_i t^i+E(t)$ with $\deg E\le5$ and
$$
 \begin{aligned}
 d_0&=-2,&d_1&=-2(3n-2)/(n-2),\\
 d_2&=-(5n^2-12)/(n-2)^2,&d_3&=-(3n^2+4)/(n-2)^2,\\
 d_4&=2n/(n-2)^2,&d_5&=-c_2 .
 \end{aligned}
$$
Below degree six all coefficients of $N$ vanish. At degrees $j=6,\ldots,10$, the coefficients equal the corresponding positive factors below times the polynomials in the last column, specified by their coefficients in ascending powers of $n-10$. Put $b=n-2$ in this table.
$$
 \begin{array}{c|c|l}
 j &\text{factor}&\text{coefficients}\\ \hline
 6&2n(n-1)/(9b^4)&300,77,5\\
 7&2n(n-1)/(45b^5)&5928,3048,473,23\\
 8&4n(n-1)/(15b^6)&262,1929,661,77,3\\
 9&4n(n-1)(n-3)/(945b^6)&2790,11391,2468,137\\
10&2n(n-1)(n-3)(n-4)/(4725b^8)&1053840,912084,232847,23736,853
 \end{array}
$$
One can obtain these rows from
$$
 [t^j]N=\sum_{i=0}^{j}(c_i+c_{i-1})c_{j-i}+\sum_{i=0}^5 d_i c_{j-i}
 \qquad (j\ge6).
$$

For $j\ge11$ we use only a few terms of the two convolutions from $(1+t)D^2$. For $0\le i\le3$ take in $D^2$ both orders of $(i,j-i)$, and in $tD^2$ both orders of $(i-1,j-i)$ for $i\ge1$. Their total at each $i$ is $2(c_i+c_{i-1})c_{j-i}$, enough to offset $d_i c_{j-i}$ by the displayed formulas. The term with $d_4$ needs no offset. For $d_5$ take both orders of $(5,j-5)$ from $D^2$, both orders of $(4,j-5)$ from $tD^2$, and one order of $(5,j-6)$ from $tD^2$. All these ordered terms are distinct within each convolution even at $j=11$. Since $c_{j-6}\ge3c_{j-5}$, their sum is at least
$$
 (2c_4+5c_5)c_{j-5}\ge c_2 c_{j-5}.
$$
Indeed $c_4/c_2=(n-3)/(3(n-2))\ge7/24$ and $c_5/c_4=2(n-4)/(5(n-2))\ge3/10$. This proves both signs and excludes the positive maximum in the indicated cases.

## The second comparison for all remaining bundle sizes

Suppose that on each side both bundles have size at least two and at least one has size at least three. The boundary cases having been excluded, each pair of sizes has sum at least five, so $n\ge14$. By reversing the network if necessary, choose the terminal with the smaller product of its two activation probabilities as the source. The two sure cross arcs give two paths whenever every bundle is active. By independence
$$
                         a_1a_2\le\sqrt U .
$$
Keep the notation of (2) to (4). Put
$$
 g_i=1-\frac{\rho_i}{1-\rho_i},\qquad
 h_1=Q/H,\quad h_2=P/H,\quad \delta=Z/(\eta H).
$$
All four $g_i,h_i$ belong to $[0,1]$. Set
$$
 G=\sum_{i=1}^2[g_i+(a_i-g_i)h_i],\qquad
 E=\sum_{i=1}^2 g_i(1-h_i).
$$
The first identity in (4) gives
$$
 Y/\eta=R-(2-g_1)H+(2-g_1-a_1)Q .
$$
Add the exchanged identity and substitute $(X+Y)/\eta=U-H+Z/\eta$ from (2). This gives $R/H=1+\sum_i(1-g_i)(1-h_i)+\delta$. Therefore
$$
 v=2-G+\delta,\qquad (1+\eta)v\le2-E+(1-\eta)\delta,             \tag{7}
$$
where the second assertion uses $\eta v\le\sum_i a_i h_i-\eta\delta$ from (3). For $\eta\ge1$ this gives (6) directly. The proof there using $Z\ge XY$ and $X,Y\le H$ works unchanged for arbitrary sizes. Hence assume $0<\eta<1$.

### Two bounds for a single bundle

For size $d\ge2$ and common parameter $p$, abbreviate $a,b,g,\rho$ by dropping the index. We claim
$$
                 g\ge\frac{a}{3-a},\qquad
                 \frac ab-1\ge \frac{2(1-a)}a .                 \tag{8}
$$
Put $w=-\log(1-a)$. Then $p/(1-p)=e^{w/d}-1$ and $b=a-d(1-a)(e^{w/d}-1)$. Thus
$$
 \rho=\frac{1}{d-1}\left(\frac{1}{e^{w/d}-1}-\frac{d}{e^w-1}\right)
 \le\frac1w-\frac{1}{e^w-1}.
$$
Indeed $1/(e^x-1)-1/x$ is increasing for $x>0$ by $2\sinh(x/2)>x$. The rational lower bound
$$
                 w\ge \frac{a(6-3a)}{6-6a+a^2}
$$
follows by subtracting the right side and differentiating, which gives $a^4/((1-a)(6-6a+a^2)^2)$. Hence $\rho\le (3-2a)/(6-3a)$, proving the first inequality. For the second, $d(e^{w/d}-1)\ge w\ge 2a/(2-a)$, the last inequality following by differentiation. This gives $b\le a^2/(2-a)$.

Write $x=a_1,y=a_2$, $p_0=xy$ and $D=2(1-x)/x+2(1-y)/y$. By (3) and (8),
$$
 v\ge(a_1/b_1+a_2/b_2-1)\delta\ge(1+D)\delta,\qquad
                   D\delta\le 2-G .                            \tag{9}
$$
Here $D>0$ since the individual terminal parameters are interior.

### Using the activation probabilities at both terminals

We will show
$$
           (3+D)G+\frac{2D}{1-\eta}E\ge6.                       \tag{10}
$$
To see the relevance of the chosen orientation, write $z=2\eta/(n-2)$ and $l=nz$. Then $U=1-(1+l)/(1+z)^n\le1-(1+l)e^{-l}$. This last expression is at most $l^2/(2(1+l/3)^2)$ by comparing derivatives, since $(1+l/3)^3\le e^l$. Thus
$$
 p_0\le\sqrt U\le \frac{l}{\sqrt2(1+l/3)}
 \le\frac{165\eta}{100+77\eta},
$$
using $l\le7\eta/3$, $7/(3\sqrt2)<165/100$ and $7/9>77/100$. Consequently $C=165-177p_0>0$ and $\eta/(1-\eta)\ge100p_0/C$.

The left side of (10) is affine separately in $h_i$. Its contribution at $h_i=1$ is $(3+D)a_i$, and at $h_i=0$ it is at least
$$
 \left(3+D\left(3+\frac{200p_0}{C}\right)\right)\frac{a_i}{3-a_i},
$$
by (8). When both are one, $(3+D)(x+y)=2(x+y)^2/(xy)-(x+y)\ge6$. For the remaining cases put $d_0=2(x+y)-4p_0=p_0D$ and
$$
 A(z)=z(3p_0+d_0)C,\qquad B(z)=z[3p_0 C+d_0(3C+200p_0)].
$$
Clearing the positive denominators reduces (10), up to interchange, to nonnegativity on the unit square of
$$
 \begin{aligned}
 P_1&=B(x)+(A(y)-6p_0 C)(3-x),\\
 P_2&=B(x)(3-y)+B(y)(3-x)-6p_0 C(3-x)(3-y).
 \end{aligned}
$$
Here is a short integer certificate. Substitute $(x,y)=(u,uv)$ and $(uv,u)$ in turn and divide by $u^2$. This covers the square by taking $u=\max(x,y)$, with the origin immediate. For either resulting polynomial $\sum c_{ij}u^iv^j$ form
$$
 m_{ab}=\sum_{i\le a,\ j\le b}c_{ij}
            \binom{17-i}{a-i}\binom{17-j}{b-j},\qquad 0\le a,b\le17 .
$$
All degrees are at most four in each variable. The minimum among these 324 integers is 36 for $P_1$ and 144 for $P_2$ in each orientation. This check is given in [the coefficient program](stationarity.py). Multiplying each monomial by $(u+1-u)^{17-i}(v+1-v)^{17-j}$ shows that the numbers are the coefficients in the nonnegative basis $u^a(1-u)^{17-a}v^b(1-v)^{17-b}$. This proves (10).

### Excluding the extremum

By (9) and (10),
$$
             3\delta\le G+2E/(1-\eta).
$$
Use $G=2-v+\delta$ and substitute into (7). We get
$$
 (1+\eta)v\le 2+\tfrac12(1-\eta)(2-v),\qquad
 v\le\frac{2(3-\eta)}{3+\eta}.
$$
But $v>B/(\eta H_*)$ in the original notation. The binomial bound $B/(\eta H_*)\ge 2(3-\eta)/(3+\eta)$ is equivalent to
$$
 (9-\eta)B-2\eta(3-\eta) A\ge0 .
$$
Multiply by $(1+2\eta/(n-2))^n$ and use the earlier coefficients $c_j$. Through degree three the coefficients vanish. In degree $j\ge4$ they are $9c_j-7c_{j-1}+2c_{j-2}$. For $j\ge8$ use $7c_{j-1}\le2c_{j-2}$. For $4\le j\le7$ multiply by $j(j-1)(n-2)^2/c_{j-2}$ to get
$$
 36(n-j+2)(n-j+1)-14j(n-j+2)(n-2)+2j(j-1)(n-2)^2 .
$$
The coefficient lists in ascending powers of $n-14$ are $(144,60,4)$, $(480,106,6)$, $(1800,276,12)$ and $(4104,570,22)$ respectively. This proves the contradiction and completes the second comparison. Run **python -B stationarity.py** with assertions enabled and compare [the exact output](stationarity.txt).

## Passage to Poisson tails

At any fixed index where the binomial comparison holds, increase its budget to $N$ by padding. For a fixed tail strictly between zero and one, the matching binomial parameter multiplied by $N$ converges to the corresponding Poisson mean. This follows by testing parameters $\lambda/N$ at two values of $\lambda$ bracketing the unique matching mean and using convergence of each of the finitely many masses below the threshold. The next tail therefore satisfies the Poisson comparison as well. Tail values zero and one use matching means zero and infinity. In particular all fitted Poisson means in Theorem 1 are nonincreasing.

## Reproduction

The small polynomial rows can be checked by expansion or by the accompanying standard-library program. After clearing $(n-2)^j$ and rational constant denominators at each degree $j\le10$, the coefficient identities for $N$ have degree at most $j$ in $n$. This follows directly from $c_i=\binom ni 2^i/(n-2)^i$ in the original expression, canceling the formal shifts by $t^2$. The program compares at eleven successive integers, sufficient for polynomial identity. It also checks small instances by direct enumeration of working arcs and cuts. The checks on graphs are examples. The arguments above cover arbitrary terminal multiplicities in the stated cases.

Run **python -B layer.py** with Python 3.11 or later and assertions enabled and compare [the output](layer.txt).

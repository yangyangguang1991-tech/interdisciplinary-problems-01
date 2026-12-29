# A necessary condition at every edge of a least counterexample

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-297](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-297)

Fix $0<q<1$. Suppose the sign of connectivity covariance fails for some graph with four distinct terminals. Among such graphs choose one with as few ordinary edges as possible. Loops and zero activities can be discarded, and a parallel class can be replaced by activity $\prod_e(1+v_e)-1$ by summing its nonempty subsets. Contractions may merge terminals. A collapsed pair gives a constant test and identical pairs have nonnegative covariance. For two pairs sharing one endpoint, use the target comparison of OpenAI cited in [the manuscript](proof.md). Indeed for tests $ab,ac$ with means $x,y$, joint probability $J$ and probability $p$ of the partition $a|bc$, wiring $a,b$ changes the chance of hitting this target from $y+p$ to $(y+p-(1-q)J)/(1-(1-q)x)$. The latter is at most the former, giving $J-xy\ge xp\ge0$.

For each edge parametrize its activity by $v_e=t_e/(1-t_e)$ and divide all masses by $\prod_e(1+v_e)$. The normalizer on the closed cube of parameters is the expectation of $q^{k(A)}$ under independent probabilities $t_e$. It is at least $q^{|V|}$. The covariance is continuous and has a global negative minimum $-\delta$. Every boundary point forces a deletion or a contraction, so minimality and the coincident-terminal cases make that minimum interior. Here and below the minimization varies only activities on this one graph.

Fix all but one activity at this minimum. Let $s$ be the actual random-cluster opening probability of the remaining edge $e$. In the deleted law let $u$ denote connection probability of its endpoints. Then $s/(1-s)=v_e(1-(1-q)u)/q$, so $s$ ranges over the full unit interval by continuity. Write $x_i,y_i,c_i$ for the two conditional connection probabilities and covariance given status $i$ of the edge, with $i=1$ including the forced connection. They do not depend on $s$. Deletion and contraction give $c_0,c_1\ge0$.

Put $D_e=-(x_1-x_0)(y_1-y_0)$. Conditional covariance gives
$$
 c(s)=(1-s)c_0+sc_1-D_e s(1-s).
$$
For arbitrary fixed other activities this expression takes a negative value exactly when
$$
 D_e>(\sqrt{c_0}+\sqrt{c_1})^2.
$$
Indeed the first two terms divided by $s(1-s)$ are $c_0/s+c_1/(1-s)$, whose infimum is the displayed square by Cauchy-Schwarz, including the one-sided limits when a conditional covariance vanishes. At the global minimum let $s_e$ be the actual opening probability. Since the derivative vanishes there, comparison with $D_e(s-s_e)^2-\delta$ gives
$$
 c_0+\delta=D_e s_e^2,\qquad c_1+\delta=D_e(1-s_e)^2 .
$$
Thus at one common activity vector every edge changes the two means in strictly opposite directions, and
$$
 D_e=(\sqrt{c_0+\delta}+\sqrt{c_1+\delta})^2,\qquad
 \sqrt\delta\le s_e\le1-\sqrt\delta .
$$
The last bound uses $D_e\le1$.

There is a further restriction on the negative change. Write $h=1-q$, $U$ for connection across the deleted edge, $p_X$ for an exact crossing between its endpoints and the first pair, and $X$ for the first connection test. Forcing the edge open reweights the deleted configurations by $(1-hU)/(1-hu)$ and gains precisely the crossing states. Hence
$$
 x_1-x_0=\frac{p_X-h\operatorname{Cov}_0(X,U)}{1-hu}.
$$
The analogous identity holds for $Y$. Exactly one of the two deleted comparisons $h\operatorname{Cov}_0(X,U)\le p_X$, $h\operatorname{Cov}_0(Y,U)\le p_Y$ must therefore fail at **each** edge. The failure is strict. If the first comparison fails then $p_X>0$, since without a crossing the separator argument in the manuscript gives zero covariance. In particular the failed comparison cannot involve identical or incident endpoint pairs, by the incident-edge inequality applied to a probe on the pair and the variable edge. For identical pairs the change is $1-u\ge0$ directly.

These restrictions concern simultaneous failures at an interior optimum. A single failure of the stronger deleted comparison, such as one inferred from positive edge covariance, does not exhibit negative connectivity covariance.

### Additional structure of the least graph

There is no edge joining two terminals at the minimum. For an edge running between the two tested pairs, both changes are nonnegative by the incident-edge comparison applied to auxiliary probes as above. If an edge joins the first tested pair, then $x_0=u$, $x_1=1$ and $c_1=0$. If $p_Y$ denotes the exact crossing of the tested pairs in the deleted law, the change formula gives
$$
 D_e=\frac{(1-u)(hc_0-p_Y)}{1-hu}\le h c_0\le c_0 .
$$
This contradicts the strict square-root test. Interchanging the pairs treats the remaining case.

Discard isolated unmarked vertices. Both tests must be reachable or one indicator vanishes. Disconnected components have independent configurations by factorization of the weights. Thus either the tests are in independent components, which precludes a negative covariance, or both lie in the same one, so minimality permits no other edges. The graph is connected and has no cut vertex. Indeed, split at a cut vertex into two pieces each containing an edge, meeting only at that vertex. The component count of the union is the sum of the component counts minus one, so the pieces are independent. In each piece project each terminal on the opposite side to the cut vertex. Each global test is the product of its two projected indicators, including a constant one when both endpoints project to the same point. Write $x_i,y_i,J_i$ for the projected means and joint probability in piece $i$. Minimality and the coincident cases give $J_i\ge x_i y_i$ in each. Hence $J_1J_2\ge(x_1x_2)(y_1y_2)$, contradicting the hypothesis.

Every internal vertex has degree at least three. A degree-one vertex is excluded by the cut-vertex argument on this graph with at least four vertices. At an unmarked degree-two vertex with incident activities $a,b$, the two neighbors are distinct by simplicity. The cases with zero or one incident edge open have combined relative mass $q+a+b$ with the vertex removed. Both open have the effect of a direct edge of activity $ab/(q+a+b)$ after factoring out this common multiplier. This preserves every tested event and reduces the edge count, again contradicting minimality.

The deletion and contraction calculation uses actual graph minors at one common minimizing vector. In [the cited five-port note](references.md), Liuning Peng gives an obstruction using abstract boundary laws. That obstruction shows why imposing separate minor signs on a proposed boundary law is insufficient. It supplies no graph realizing the simultaneous conditions derived here.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `crossings/`, run `python -B crossing.py` and `python -B partition.py` for finite checks of path and rank arguments. In `block-routes/`, run `python -B check.py` for the insertion identities. These checks concern the indicated finite examples.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

## Scope of the finite comparison

The [two signed tests](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261) cover ordinary cycle rank at most six or at most sixteen ordinary edges. The companion study contains the proof. Its rank-checks appendix contains the programs. In particular a negative-covariance example cannot reduce to a graph with sixteen ordinary edges or to cycle rank six or lower. The finite result does not constrain the sign on every larger graph.

## A reduction at a least counterexample

The [two-terminal identities](Attachments.md) show that a negative covariance is impossible after an attachment at a tested pair unless the host already had negative covariance. For a network replacing one ordinary edge, evaluating the other activities at their fixed values and using $z=A_1/A_0$ gives exactly the same terminal law on a one-edge replacement. Here $A_0$ is positive for finite nonnegative activities by the empty configuration. Thus a counterexample of least edge count contains no subnetwork of two or more edges meeting the rest at just two distinct vertices and having no query sites in its interior. The same conclusion holds for the numerical upper and lower comparisons. This reduction does not constrain the edge count of a graph without such a separation.

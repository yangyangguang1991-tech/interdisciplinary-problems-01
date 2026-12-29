# Reducing the sign question to independent terminals

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-199](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-199)

Fix $0<q<1$ and finite nonnegative activities. Write $h=1-q$. Let $X,Y$ indicate connection within the two disjoint terminal pairs and write $c=\operatorname{Cov}(X,Y)$. For this sign question alone it suffices to consider simple graphs in which **no two of the four terminals are adjacent**. This reduction does not assert an upper comparison. It uses the numerical target-wiring and incident-edge results of OpenAI described in [the entry manuscript](proof.md).

### A conditioning identity

Remove an edge $e$ temporarily and use $\Pr_0$ for this law. Write $U$ for connection of its endpoints and $u=\Pr_0(U)$. Conditional on inserting $e$ open, the density on old configurations is $(1-hU)/(1-hu)$. A pair test $X$ after insertion becomes $X+I$, where $I$ indicates that its two distinct endpoint components agree as an unordered pair with those of $e$. In particular $UI=0$. Therefore the change in its mean between forcing $e$ open and closed is
$$
 \Delta x=\frac{\Pr_0(I)-h\operatorname{Cov}_0(X,U)}{1-hu}.
$$
Write $c_i$ for the two conditional covariances, $i=0,1$, with insertion included when open. The conditional open law on the remaining edges agrees with contraction. If $t$ is the actual opening probability, conditional covariance gives
$$
 c=(1-t)c_0+tc_1+t(1-t)\Delta x\,\Delta y.
$$
Indeed the product of the two conditional means has covariance $t(1-t)\Delta x\,\Delta y$. With edge activity $v$ the odds of $t$ are $v(1-hu)/q$.

### Crossing edges between tested pairs

If $e$ shares exactly one endpoint with each tested pair then $\Delta x,\Delta y\ge0$. To see the first sign, add an auxiliary edge of activity $a>0$ on the first tested pair. Its odds are $a(1-h\Pr(X))/q$ in terms of the graph before that auxiliary edge was added. The derivative of its opening probability in $\log v$ is its covariance with the indicator of $e$, nonpositive by the incident-edge comparison. Thus $\Pr(X)$ increases weakly from deletion to contraction. The second test works identically.

After contraction the two tests have a common endpoint. For tests $ab,ac$ put $x=\Pr(a\sim b)$, $y=\Pr(a\sim c)$, let $J$ be the probability that all three meet, and let $p$ be the probability that just $b,c$ meet. The hit probability from $c$ to the target $\{a,b\}$ is $y+p$. Wiring gives $(y+p-hJ)/(1-hx)$ by the same density calculation. The target comparison therefore gives $J-xy\ge xp\ge0$. A collapsed test is constant. Thus $c_1\ge0$ and the sign of $c_0$ suffices.

### Edges within one tested pair

If $e$ joins the first pair then $X=U$ in the deletion law, $\Delta x=1-u$, and $c_1=0$. Let $p_0$ count the exact crossings in the deletion law. Substitution yields
$$
 c=(1-t)\left[
 \left(1-\frac{th(1-u)}{1-hu}\right)c_0+
 \frac{t(1-u)}{1-hu}p_0\right].
$$
The multiplier of $c_0$ inside the brackets is at least $q/(1-hu)>0$. This handles both choices of tested pair, including the possibility that the other test decreases on wiring.

Delete the terminal edges one at a time and restore them in reverse order. Every restoration preserves the sign. The reverse implication for the universal question holds by inclusion of graph classes. Loops may be discarded and parallel edges replaced by an edge of activity $\prod_e(1+v_e)-1$, by summing the nonempty subsets on that pair. The resulting smaller class can still have arbitrary interior size and degrees.

### An exact pendant-path construction

For any positive integer $L$ one can test the same universal sign by using only four distinct terminal leaves at pairwise distance at least $2L+1$. Attach an otherwise disjoint path of length $L$ to each old terminal and move the mark to the other endpoint. Choose a fixed $0<\rho<1$ and use activity $q\rho/(1-\rho)$ along each added path. For a fixed old configuration, the number of components increases by $4L$ minus the number of open new edges. Thus the old law is unchanged and all new edge indicators are independent Bernoulli variables of mean $\rho$, independent of the old law. Each new connection requires its old connection and both corresponding pendant paths open. The marginal factors are $\rho^{2L}$ and the joint factor is $\rho^{4L}$, so the new covariance is exactly $\rho^{4L}c$. The minimum distance bound applies to every connected pair of distinct leaves, and disconnected leaves have infinite distance. This equivalence does not rely on the incident-edge or target comparisons. The construction increases the graph size.

The construction uses new leaves with no marked interior edge. The separate internal-mark subdivision result by Liuning Peng in [the sources](references.md) concerns marks placed along existing edges. Its hypotheses are different.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `crossings/`, run `python -B crossing.py` and `python -B partition.py` for finite checks of path and rank arguments. In `block-routes/`, run `python -B check.py` for the insertion identities. These checks concern the indicated finite examples.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

## Scope of the finite comparison

The [two signed tests](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-261) cover ordinary cycle rank at most six or at most sixteen ordinary edges. The companion study contains the proof. Its rank-checks appendix contains the programs. Thus any example with negative covariance requires at least seventeen ordinary edges after simplification and ordinary cycle rank at least seven. The signed upper margin gives a factor of two before the marginal correction. The stronger upper estimate in the interpolation argument has a different constant.

## A threshold for an attachment

For one fixed host with $c_0<0$, put $B_*=qc_0+(1-x)p$. The covariance identity in the [local proof](Attachments.md) gives the sign of $c_0+t B_*$ after attaching a network at the first pair, where $t=A_1/(qA_0)\ge0$. If $B_*\le0$ the sign stays negative at every finite effective activity. If $B_*>0$ it is negative precisely when $t<-c_0/B_*$. Conversely $c_0\ge0$ implies that every such attachment preserves the sign, without any incident-edge input. Thus a counterexample of least edge count cannot contain an attached network with a nonempty edge set meeting the rest only at the first tested pair, and likewise for the second. In the deletion statement the tested vertices are retained.

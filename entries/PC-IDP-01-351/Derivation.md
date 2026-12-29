# Cut approximation of a random-cluster transition

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-351](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-351)

## Statement

For fixed $0<q<1$ the proposed mean-activity threshold is $q$ on complete and balanced bipartite benchmarks under vanishing maximum activity and cut discrepancy $o(n)$.

## Mean field and perturbations

For a symmetric nonnegative matrix $W$ with zero diagonal use the edge law proportional to $q^{k(A)}\prod_{ij\in A}w_{ij}$ with $0<q<1$. Compare with a constant complete or balanced complete bipartite benchmark $B$ of asymptotic row sum $c$. Write $\Delta=\max_{S,T}\lvert\sum_{i\in S,j\in T}(W-B)_{ij}\rvert$. The proposed transfer assumes $\Delta=o(n)$ and $\max w_{ij}=o(1)$.

For $0<x<1$,

$$
\frac{\log(1-(1-q)x)-\log(1-x)}{x}
 =\int_{1-q}^{1}\frac{ds}{1-sx}.
$$

This increases strictly from $q$ to infinity. Thus the giant equation has the stated unique positive root above the threshold. Take $\theta=0$ below or at threshold and put $\rho=q/(1-(1-q)\theta)$, $a=c/\rho$. Then $1-\rho\theta=(1-\theta)/(1-(1-q)\theta)=e^{-a\rho\theta}$. When $\theta>0$ the number $1-\rho\theta$ is the smaller extinction root by strict convexity. Otherwise $a\le1$. The total finite-progeny probability of a Poisson branching process of mean $a$ is this root. Its mass at $k$ follows by Lagrange inversion of $T(z)=z\exp(a(T(z)-1))$. Multiplying the total by $q/\rho$ gives exactly $1-\theta$.

## Two cut bounds

Put $D=W-B$. Any signed bilinear sum $\sum D_{ij}s_i t_j$, with signs equal to plus or minus one, is bounded by $4\Delta$ in modulus by splitting both index sets by sign. Choosing the same independent sign for the row and column of each block and taking the expectation proves the same-block estimate. For the row estimate set $v_{iA}=\sum_{j\in A}D_{ij}$ and $Y_i=\sum_A\epsilon_A v_{iA}$ for independent uniform signs. Then $\mathbb EY_i^2=\lVert v_i\rVert^2$ and $\mathbb EY_i^4\le3\lVert v_i\rVert^4$ by expansion. Interpolation between the first and fourth moments gives $\mathbb E\lvert Y_i\rvert\ge\lVert v_i\rVert/\sqrt3$. For each realization use its row signs to see $\sum_i\lvert Y_i\rvert\le4\Delta$. Averaging proves the result. Neither inequality forces a uniform bound on every individual row.

Finally $Z(\alpha)=\sum_A q^{k(A)}\alpha^{\#A}\prod_{e\in A}w_e$ has logarithmic derivative $\alpha Z'(\alpha)/Z(\alpha)=\mathbb E_\alpha\#A$ and second derivative with respect to $\log\alpha$ of $\log Z$ equal to the variance. Integrate from zero using $Z(0)=q^n$. Passing to limits requires control at zero, available when the sum of weights is $O(n)$ by the one-edge upper bound $\alpha w_e/q$. The transfer below uses the specified conditioning and concentration estimates.

## Conditioning, transfer and the giant component

Here $m$ is the number in each class and $n=m$ or $2m$. In one class the reference has activity $c/m$ on distinct vertices. In two classes it has this activity only across the two equal parts. Assume $c>0$, $\max w_{ij}=o(1)$ and $\Delta=o(n)$ as above. All limits are for fixed $q\in(0,1)$. We give details because control of bounded components alone would allow several large components.

**The independent parent graph.** 
Use the component-coloring idea from the complete-graph work of Bollobas, Grimmett and Janson. Take $M$ nearest to $m/\rho$ in each class, with independent opening probability $c/(m+c)$ on eligible edges. The expected offspring converges to $a=c/\rho$. Breadth-first search stopped upon finding more than a fixed $K$ vertices has $M-O(K)$ candidates per step and probability $O(K^2/M)$ of extra edges among discovered vertices. The binomial-to-Poisson limit for the finitely many steps gives the rooted tree law, alternating classes in the bipartite case. Its finite size probabilities are $b_k=e^{-ak}(ak)^{k-1}/k!$ and the surviving fraction is $\eta=\rho\theta$ by the generating function above.

The count of vertices of any selected rooted types of size at most $K$ changes by at most $2K$ on changing one edge. This includes a change of internal type without a merger. In the exposure martingale a difference $Y$ is bounded by $2K$ and has conditional variance at most $4K^2p(1-p)$ for edge probability $p$. Total conditional variance is $O_K(M)$. For $|t|2K\le1$, Taylor expansion and centering bound each conditional exponential moment by $\exp(2t^2\mathbb E(Y^2\mid\text{past}))$. Iterating and taking small fixed $t$ of either sign gives exponentially small probabilities for fixed proportional deviations. The same argument works for independent bounded component colors.

For sufficiently large fixed $K$, the mass in components larger than $K$ is consequently within a prescribed tolerance of $\eta M$ per class except with exponentially small probability. This proves the needed upper bound, including the subcritical and critical cases. If $a>1$, start at probability $a'/M$ for $1<a'<a$ very close to $a$ and sprinkle independent edges to reach the desired probability. The second probability is at least $\beta/M$ for some $\beta>0$. Candidate components larger than $K$ after the first exposure contain at least $\gamma M$ vertices of each class with fixed $\gamma>0$. Their mass per class can be made arbitrarily close to $\eta M$ by continuity of survival, choosing $a'$ and then $K$.

Split the candidates into two groups with at least $\epsilon M$ vertices each. There are at least $\epsilon^2M^2$ eligible cross pairs in one class. For two classes write the group sizes divided by $M$ as $(l,r),(l',r')$. Then $lr'+rl'$ has a strictly positive minimum on the compact domain given by the group lower bounds, the class lower bounds and sizes at most one. A zero would force all candidates onto one side. A union bound over at most $2^{2M/K}$ splits gives an exponentially small probability of a split with no sprinkled edge across it when $K$ is large. With total candidate mass at least $3\epsilon M$, the absence of such a split forces one component to contain all but $\epsilon M$ candidate vertices. Otherwise either one component already supplies a valid group or accumulating groups of size below $\epsilon M$ does. The finite-component upper bound now gives largest fraction $\eta$ per class and sublinear second component, with exponentially small probabilities for every fixed positive tolerance.

**Exact class counts.** 
Color whole components red independently with probability $q$. Conditional on a specified red vertex set, all cross-color edges are closed and the component factors are $q$ for red and $1-q$ for blue. Thus the two induced graphs are independent. Given exactly $m$ red vertices per class the red graph under a relabeling using only the red set has the required benchmark distribution, by exchangeability.

The conditioning event costs at most $\exp(o(M))$ in inverse probability. Leave the isolated vertices uncolored. In each class their number $I$ satisfies $I/M\to e^{-a}>0$. In the supercritical case first require the giant to be red, at cost $q$. The remaining nonisolated red counts differ from their conditional means by $o_{\Pr}(M)$ since the variance is at most total size times the remaining largest component size. When $\eta=0$ the same estimate applies without precoloring. Since $\eta+q(1-\eta)=\rho$, the remaining required count in each class is $qI+o_{\Pr}(M)$. On an event of probability bounded away from zero the errors can be bounded by a common deterministic $o(M)$. Stirling's formula for each independent binomial count gives point mass $\exp(-o(M))$ at these integers. This proves the cost bound.

Fixed finite red type counts before conditioning concentrate exponentially about $q$ times the parent frequencies by the bounded color estimate. Therefore after conditioning they converge, divided by $m$, to $q/\rho$ times those frequencies with exponential concentration. If $\eta>0$ and the giant is blue, the bounded components and the residual large components together supply at most $q(1-\eta)+\epsilon$ red fraction per class except with exponentially small probability. Take $\epsilon<\eta/2$. This is incompatible with the prescribed count. Thus the conditioned giant has fraction $\eta/\rho=\theta$ on each side, with second component sublinear. At $\eta=0$ the parent upper bound suffices.

**Tilting a bounded component statistic.** 
Let $F=\sum_C f(C)$ with bounded $f$ determined by the class-marked component type, vanishing for sizes above $K$. Include $\exp(tF)$ in the partition function $Z_t$. Interpolate along $U=B+s(W-B)$, with $B$ the benchmark matrix. On an absent edge $ij$ let

$$
R_{ij}=q^{-{\bf1}_{i\not\sim j}}\exp(t(F(A+ij)-F(A))),
$$

and put $R_{ij}=1$ on present edges. These multipliers are uniformly bounded for fixed $t,K$. Expanding by the edge gives

$$
\frac{\partial\log Z_t}{\partial U_{ij}}=
 \frac{\mathbb E_{\rm closed} R_{ij}}{1+U_{ij}\mathbb E_{\rm closed} R_{ij}}
 =\mathbb E R_{ij}+O(U_{ij}).
$$

The closed conditional law is the deleted law and the open probability is $O(U_{ij})$. Multiplying the error by $|W_{ij}-B_{ij}|$ and summing gives $o(n)$ because total activity is $O(n)$ and maximum activity vanishes.

On a fixed configuration give each vertex its rooted small-component type, or a large-component label. For different components the multiplier depends only on two labels, so each term uses a rectangle of the cut estimate. On the same large component correct $1/q$ to one using the same-block estimate. Within small components at most $O_K(n)$ pairs need correction, each contributing $o(1)$. These bounds are uniform, so integration gives $|\log Z_t(W)-\log Z_t(B)|=o(n)$. For a benchmark frequency $z$ with $|F/n-z|\le L$ and fixed tolerance $\epsilon$, both centered exponential moments are at most $e^{tn\epsilon/2}+e^{tnL-\delta n}$ for small positive $t$. Apply the comparison at $t,-t,0$, choose $tL<\delta$, and use Markov's inequality to transfer exponential concentration of finite-type frequencies.

**The missing mass forms one giant.** 
Let $H$ be the sum over components of $(|C|/n)^2$ in one class and of $|C\cap L|\,|C\cap R|/m^2$ in two classes. For the scaled matrix $U=xW/c$ and likewise for the benchmark, multiply the untilted derivative by each activity, sum and use the same-block estimate. This gives

$$
\mathbb E_U|A|/n=\frac{x}{2q}\{1-(1-q)\mathbb E_U H\}+o(1).
$$

On the benchmark $\mathbb E H\to\theta(x,q)^2$. Integrate in $x$ from zero using the derivative bound near zero. The log partition function per vertex thus converges on both models to

$$
\log q+\int_0^c \frac{1-(1-q)\theta(x,q)^2}{2q}\,dx .
$$

The ratio of partition functions at $ce^s,c$ gives the exponential moment of $|A|$. Taking small positive and negative $s$ and using differentiability gives exponential concentration of the edge density. Difference quotients of the convex log moment at zero also give convergence of its derivative. Since $q<1$, this proves $\mathbb E_W H\to\theta^2$.

For any $\epsilon>0$ the total fraction above a sufficiently large fixed $K$ is at most $\theta+\epsilon$ in each class with high probability. With $s_C=|C|/n$ and $C_1$ largest,

$$
H\le\sum_C s_C^2\le K/n+(\theta+\epsilon)s_{C_1},\qquad
 s_{C_1}\le\theta+\epsilon+K/n .
$$

The first step uses arithmetic and geometric means in the bipartite setting. For $\theta>0$ a fixed deficit in $s_{C_1}$ with probability bounded away from zero would contradict the limit of the bounded expectation of $H$ by taking $\epsilon$ small enough. Therefore $s_{C_1}\to\theta$ in probability. The class bounds force the same limit on both sides and the second component is sublinear. At zero the first upper bound on large-component mass suffices. No exponential rate for the perturbed giant is needed here.

**Individual membership averaged over a class.** 
If $\theta=0$ the size result suffices. Otherwise take a uniform vertex $i$ of a given class. By the partition row bound and the giant result, its row sum tends in probability to $c$, its weight into the largest component tends to $c\theta$, and its maximum weight into another component tends to zero. Omit vertices with row sum above $2c$, a vanishing fraction. For each remaining vertex, isolation has conditional probability at least $\prod_j(1+w_{ij}/q)^{-1}\ge e^{-2c/q}$ by successive exposure. Thus these convergence statements persist when choosing the vertex first and then conditioning it to be isolated. Removing it gives exactly the deleted-vertex law.

To restore vertex $i$, write $v_i(C)=\prod_{j\in C}(1+w_{ij})-1$. Reweight the deleted-vertex law by $\prod_C(1+v_i(C)/q)$ and normalize for that vertex. Each contacted component accounts for one merger. The factor lies between one and $e^{2c/q}$ since $0<q<1$ and expansion gives $1+v_i(C)/q\le\prod_{j\in C}(1+w_{ij}/q)$. Under this bounded tilt, contact occurs independently across components with probabilities $v_i(C)/(q+v_i(C))$. Vanishing maximum activity gives $v_i(C_1)\to e^{c\theta}-1$, so the giant contact probability tends to $\theta$ by its defining equation. The number of added open edges is tight by independent domination with bounded mean. Without contact only a tight number of sublinear components can be joined. Thus contact and membership in the final giant disagree with probability tending to zero. Taking conditional expectations, the triangle inequality and bounded convergence give vanishing class average of the absolute membership-probability error. This result permits exceptional prescribed vertices.

## Scope of the argument

The activity average and cut discrepancy must use the same convention for ordered or unordered edges. A factor of two in that convention changes the critical parameter. Vanishing maximum activity controls the linearization of logarithmic weights once the total activity is $O(n)$.

## Threshold versus a scalar fixed point
The row sums of the balanced benchmark tend to $c$, using its side size as the denominator for an edge activity. A total cut discrepancy $o(n)$ changes the mean row sum by $o(1)$, by taking both sets to be the whole graph. In fact, taking the row set where the signed discrepancies are positive and then its complement bounds the sum of absolute row errors by $2\Delta$. Thus almost all rows have the benchmark scale. The branching and transfer argument is still needed to conclude that a macroscopic component has the positive fixed-point fraction. In particular equality of the mean alone is insufficient.

## Application

When $c\le q$ the scalar equation supplies no positive giant fraction, while for $c>q$ it supplies exactly one. Converting the scalar solution to a largest component requires both the finite-component limit and the macroscopic concentration argument. An averaged benchmark estimate need not control any fixed vertex.

## Derivation for the stated claim

The transfer needs two observables. Concentration of all bounded component counts permits missing mass to split. In one class let $H=\sum_C(|C|/n)^2$. In two equal classes put $H=\sum_C |C_L||C_R|/m^2$. For the benchmark the conditional opening formula gives limiting edge density $c[1-(1-q)\theta^2]/(2q)$. For the perturbed law the identical computation has $\mathbb E H$ in place of $\theta^2$, since each fixed partition contributes an error at most four times the cut discrepancy, and $\sum w_e^2=o(n)$. Equality of limiting free energies on an open interval about $c$ forces equality of derivatives in log intensity. The slopes at zero of the finite convex functions lie between their secants to $-s$ and $s$. Pass to the limit for fixed $s$ and then let $s$ decrease to zero. For $c>0$ and $q<1$ division now gives $\mathbb E H\to\theta^2$. The mass above cutoff $K$ is at most $\theta+\epsilon$ with high probability for sufficiently large fixed $K$. Hence $H\le K/n+(\theta+\epsilon)|C_1|/n$ there by arithmetic-geometric means in two classes. This turns equality of expectations into concentration of the largest size. At $c=0$ the expected number of open edges is at most $\sum w_e/q=o(n)$, excluding a linear component.


[Sources and related work](references.md)

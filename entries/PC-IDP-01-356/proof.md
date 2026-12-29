# Conditioning on balanced red sizes

The proposed red-component construction conditions on an exact vertex count on each side with cost $\exp(-o(M))$ in a parent graph of size $M$ per class.

Color isolated vertices last. Their independent binomial counts can correct sublinear deficits at subexponential cost when their variances are linear.

## Setting

What cut control transfers a mean-field transition and what can fail at individual vertices? Cut estimates are uniform over partitions but permit exceptional individual vertices.

## Mean field and perturbations

For a symmetric nonnegative matrix $W$ with zero diagonal use the edge law proportional to $q^{k(A)}\prod_{ij\in A}w_{ij}$ with $0<q<1$. Compare with a constant complete or balanced complete bipartite benchmark $B$ of asymptotic row sum $c$. Write $\Delta=\max_{S,T}\lvert\sum_{i\in S,j\in T}(W-B)_{ij}\rvert$. The proposed transfer assumes $\Delta=o(n)$ and $\max w_{ij}=o(1)$.

For $0<x<1$,

$$
\frac{\log(1-(1-q)x)-\log(1-x)}{x}
 =\int_{1-q}^{1}\frac{ds}{1-sx}.
$$

This increases strictly from $q$ to infinity. Thus the giant equation has the stated unique positive root above the threshold. Take $\theta=0$ below or at threshold and put $\rho=q/(1-(1-q)\theta)$, $a=c/\rho$. Then $1-\rho\theta=(1-\theta)/(1-(1-q)\theta)=e^{-a\rho\theta}$. When $\theta>0$ the number $1-\rho\theta$ is the smaller extinction root by strict convexity. Otherwise $a\le1$. The total finite-progeny probability of a Poisson branching process of mean $a$ is this root. Its mass at $k$ follows by Lagrange inversion of $T(z)=z\exp(a(T(z)-1))$. Multiplying the total by $q/\rho$ gives exactly $1-\theta$.

## Independent parent graph and coloring

Here $m$ is the number in each class and $n=m$ or $2m$. In one class the reference has activity $c/m$ on distinct vertices. In two classes it has this activity only across the two equal parts. Assume $c>0$, $\max w_{ij}=o(1)$ and $\Delta=o(n)$ as above. All limits are for fixed $q\in(0,1)$. We give details because control of bounded components alone would allow several large components.

**The independent parent graph.** 
Use the component-coloring idea from the complete-graph work of Bollobas, Grimmett and Janson. Take $M$ nearest to $m/\rho$ in each class, with independent opening probability $c/(m+c)$ on eligible edges. The expected offspring converges to $a=c/\rho$. Breadth-first search stopped upon finding more than a fixed $K$ vertices has $M-O(K)$ candidates per step and probability $O(K^2/M)$ of extra edges among discovered vertices. The binomial-to-Poisson limit for the finitely many steps gives the rooted tree law, alternating classes in the bipartite case. Its finite size probabilities are $b_k=e^{-ak}(ak)^{k-1}/k!$ and the surviving fraction is $\eta=\rho\theta$ by the generating function above.

The count of vertices of any selected rooted types of size at most $K$ changes by at most $2K$ on changing one edge. This includes a change of internal type without a merger. In the exposure martingale a difference $Y$ is bounded by $2K$ and has conditional variance at most $4K^2p(1-p)$ for edge probability $p$. Total conditional variance is $O_K(M)$. For $|t|2K\le1$, Taylor expansion and centering bound each conditional exponential moment by $\exp(2t^2\mathbb E(Y^2\mid\text{past}))$. Iterating and taking small fixed $t$ of either sign gives exponentially small probabilities for fixed proportional deviations. The same argument works for independent bounded component colors.

For sufficiently large fixed $K$, the mass in components larger than $K$ is consequently within a prescribed tolerance of $\eta M$ per class except with exponentially small probability. This proves the needed upper bound, including the subcritical and critical cases. If $a>1$, start at probability $a'/M$ for $1<a'<a$ very close to $a$ and sprinkle independent edges to reach the desired probability. The second probability is at least $\beta/M$ for some $\beta>0$. Candidate components larger than $K$ after the first exposure contain at least $\gamma M$ vertices of each class with fixed $\gamma>0$. Their mass per class can be made arbitrarily close to $\eta M$ by continuity of survival, choosing $a'$ and then $K$.

Split the candidates into two groups with at least $\epsilon M$ vertices each. There are at least $\epsilon^2M^2$ eligible cross pairs in one class. For two classes write the group sizes divided by $M$ as $(l,r),(l',r')$. Then $lr'+rl'$ has a strictly positive minimum on the compact domain given by the group lower bounds, the class lower bounds and sizes at most one. A zero would force all candidates onto one side. A union bound over at most $2^{2M/K}$ splits gives an exponentially small probability of a split with no sprinkled edge across it when $K$ is large. With total candidate mass at least $3\epsilon M$, the absence of such a split forces one component to contain all but $\epsilon M$ candidate vertices. Otherwise either one component already supplies a valid group or accumulating groups of size below $\epsilon M$ does. The finite-component upper bound now gives largest fraction $\eta$ per class and sublinear second component, with exponentially small probabilities for every fixed positive tolerance.

**Exact class counts.** 
Color whole components red independently with probability $q$. Conditional on a specified red vertex set, all cross-color edges are closed and the component factors are $q$ for red and $1-q$ for blue. Thus the two induced graphs are independent. Given exactly $m$ red vertices per class the red graph under a relabeling using only the red set has the required benchmark distribution, by exchangeability.

## Conditioning with isolated vertices

Here $M$ counts parent vertices per class, so there are $2M$ in the bipartite case. Given the graph, color whole components red with probability $q\in(0,1)$ independently, leaving the isolated vertices uncolored. In the positive-giant regime require the giant to be red, at probability $q$. Let the limiting giant fraction per class be $\eta$, the number of isolates in a class be $I$, and prescribe $m=\rho M+O(1)$ red vertices there, where $\rho=q+(1-q)\eta$. On the typical graph event the residual nonisolated component sizes have maximum $o(M)$. Their conditional red-count variance is at most $q(1-q)M$ times this maximum. Thus the required remaining count in each class is $qI+o_{\Pr}(M)$. The same argument without a designated giant applies when $\eta=0$.

With probability bounded away from zero, simultaneously in each class $I\ge e^{-a}M/2$ and the residual error is within a common deterministic $o(M)$. For a required integer $j$ put $u=j/I$. Then $u\to q$ uniformly on this event. At parameter $u$ the binomial count $j$ is a mode, hence has probability at least $1/(I+1)$. Changing to parameter $q$ gives the lower bound $(I+1)^{-1}\exp(-I D(u\Vert q))$, where $D(u\Vert q)=u\log(u/q)+(1-u)\log((1-u)/(1-q))$. Continuity makes the exponent $o(M)$. The remaining counts in the two classes are independent. Their joint probability therefore costs only $\exp(-o(M))$.

[Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

# Sprinkling and the second component

The proposed benchmark proof adds independent edges after identifying large candidate components at a lower intensity.

A union bound over partitions needs a uniform lower bound on the available cross-side pairs. Total component sizes alone need not supply such a bound on a bipartite graph.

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

## Bounding the number of failed sprinkling cuts

Use $M$ vertices per class. Couple probabilities $p'<p$ by a second independent opening probability $(p-p')/(1-p')\ge\beta/M$. After the first exposure group the components larger than $K$ into two parts of total size at least $\epsilon M$ each. Suppose their combined mass on each side of the bipartition is at least $\gamma M$. Write their side sizes divided by $M$ as $(l,r),(l',r')$ and put $\delta=\min(\epsilon,\gamma)/2$. One side of one part has size at least $\epsilon/2$, say $l$. If $r'\ge\delta$ then $lr'\ge\delta^2$. Otherwise $r\ge\gamma-\delta\ge\delta$ and $l'\ge\epsilon-\delta\ge\delta$. Thus $lr'+rl'\ge\delta^2$.

There are at most $2^{2M/K}$ such splits and at least $\delta^2M^2$ eligible cross pairs in each. The probability some split gets no added edge is at most $\exp((2\log 2/K-\beta\delta^2)M)$. This decays exponentially for sufficiently large fixed $K$. If the total candidate size is at least $3\epsilon M$, absence of such a split places all but $\epsilon M$ candidates in a single final component. Indeed if the largest intersection has size at least $\epsilon M$, its complement must be smaller. Otherwise accumulate intersections to a size between $\epsilon M$ and $2\epsilon M$. The remaining mass would give a forbidden split. The finite-size concentration bound controls the additional final mass outside the candidate population.

For $a>1$, fix a tolerance $\xi>0$ smaller than $\eta/10$. Choose the first intensity close enough to the final one and $K$ large enough that the candidate mass per class lies between $(\eta-\xi)M$ and $(\eta+\xi)M$ outside an event of exponentially small probability. Use $\epsilon=\xi$ and $\gamma=\eta/2$ in the split estimate, increasing $K$ if necessary. The single resulting component contains at least $(\eta-2\xi)M$ vertices per class. The final mass in components above $K$ is at most $(\eta+\xi)M$ per class by the upper bound at the final intensity. Any other component therefore has at most $3\xi M$ vertices per class or at most $K$ vertices altogether. This proves convergence in probability of the largest fraction to $\eta$ on each side and sublinear size of the second largest. The error is exponentially small at any fixed positive tolerance. For one class there are at most $2^{M/K}$ choices and at least $\epsilon^2M^2$ cross pairs. The same mass comparison applies. At or below threshold the upper bound on the mass above $K$ already suffices.

[Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

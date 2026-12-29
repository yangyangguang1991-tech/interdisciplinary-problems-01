# A covariance test for every supercritical constant

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-255](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-255)

For a finite simple graph with positive finite edge activities $z_e$ let $A$ have mass proportional to $q^{k(A)}\prod_{e\in A}z_e$, counting isolated vertices in $k$. At four distinct labels $1,2,3,4$ write $X=[1\sim2]$, $Y=[3\sim4]$ for the open connection indicators and $\Delta=\operatorname{Cov}(X,Y)$. The sign question for four **distinct** vertices is the one posed by [Left to Solve](https://lefttosolve.com/physics/p/random-cluster-connectivity-positive-correlation/agent.txt), motivated by [Çiçeksiz and Ravichandran, Section 6](https://arxiv.org/pdf/2610.00549#page=35).

**Proposition.** Fix $0<q<1$, any one $c>q$, and any unbounded set of positive integers $\mathcal D$. The following assertions are equivalent.

1. Every such weighted graph has $\Delta\ge0$ at every ordered quadruple of distinct vertices.
2. For all sufficiently large $d\in\mathcal D$ the same inequality holds on every simple graph of maximum degree at most $d$ with common activity $c/d$.

It suffices in the second assertion to test quadruples with no edges between them. The equivalence leaves the truth of the unrestricted assertion undecided.

## Constructing four test vertices

Fix a weighted target on $m$ vertices. Let $\theta\in(0,1)$ solve
$$
 c=\int_{1-q}^1\frac{dt}{1-t\theta}
   =\frac{1}{\theta}\log\frac{1-(1-q)\theta}{1-\theta}.
$$
The integral increases strictly from $q$ to infinity. For each target edge $e=ij$ put $\alpha_e=\log(1+z_e)/(c\theta^2)$. Replace each vertex by a clique of size $N=d-D$, reserving a mark in it. Place $\lfloor d\alpha_e\rfloor$ distinct links between the unmarked vertices of the corresponding cliques. Successive cyclic shifts give disjoint perfect matchings on the two unmarked sets. Taking enough of them and a partial last matching uses at most $\lceil2\alpha_e\rceil+1$ incidences per vertex once $N-1\ge d/2$. Choose a fixed integer $D$ larger than every sum of these bounds at a target vertex. For large $d$ there are enough distinct shifts, the graph has maximum degree at most $d$, and the four test marks are pairwise nonadjacent.

Start with independent clique laws of activity $c/d$. The largest and second largest internal sizes divided by $N$ converge in probability to $\theta$ and zero, respectively. Indeed [Bollobás, Grimmett and Janson, Theorem 2.2](https://www.statslab.cam.ac.uk/~grg1000/papers/USmeanf.pdf#page=5) gives this at probability parameter $c/N$ for $c>q$, equivalent to activity $c/(N-c)$. Changing to $c/d$ multiplies the weight by $(1-(D+c)/d)^J$ for $J$ open edges. Its expectation stays bounded below by $(1-(D+c)/d)^{\mathbb E J}$, since $\mathbb E J=O(d)$ by the upper bound $c/(q(N-c)+c)$ on a single opening probability. The multiplier is at most one, which transfers the convergence.

## A proposal with independent random links

Select links independently of the cliques and one another with probability $p=c/(qd+c)$. If $S$ is the set selected and $r$ the number of mergers made, weight this proposal by $q^{|S|-r}$. This gives exactly the desired host law after normalization. In fact the proposal odds are $c/(qd)$, so multiplying by this power yields $(c/d)^{|S|}q^{-r}$. The weight is at most one and its expectation is at least the probability $(1-p)^{\sum_e\lfloor d\alpha_e\rfloor}$ of no links, which has a positive limit.

The selected counts on the different pairs converge jointly to independent Poisson variables of means $c\alpha_e/q$. For each fixed count $k$ this follows by taking the limit of $\binom{\lfloor d\alpha_e\rfloor}{k}p^k(1-p)^{\lfloor d\alpha_e\rfloor-k}$. The total count has bounded mean, so its tail is uniformly small. Conditional on any fixed counts, the selected links are uniform subsets. They have distinct endpoints with probability tending to one since each chosen endpoint conflicts with only boundedly many of the order $d$ candidates in any group.

Break largest-component ties uniformly. For finitely many specified vertices in a clique, membership in its largest component of size $g$ amounts to sampling a uniform $g$-subset. Sampling any fixed number without replacement differs from independent sampling with replacement by a probability at most the chance of a repeated draw, which is $O(1/N)$. Since $g/N\to\theta$, the memberships become independent Bernoulli variables of mean $\theta$. The chance two different specified vertices share a component outside the largest is at most the expected second largest size divided by $N-1$, hence tends to zero. These conclusions apply jointly to the selected endpoints and marks by the bounded tail.

For each pair, the number $L_e$ of selected links between largest components therefore tends to a Poisson variable of mean $\mu_e=c\alpha_e\theta^2/q$, independently across pairs and of the four mark memberships. Indeed independent thinning of a Poisson count of mean $a$ with probability $\theta^2$ gives generating function $\exp(a\theta^2(t-1))$. Put $F=\{e:L_e>0\}$. Except on an event of vanishing probability, every other link merges a previously separate small component and cannot connect two largest components by a detour. Thus
$$
 |S|-r=\sum_e L_e-m+k(F).
$$
A mark outside the largest component has no connection to another mark. The remaining marks are connected precisely according to $F$.

The bounded tilt and its positive limiting denominator allow these joint limits to be weighted and normalized, first truncating the counts and then removing the truncation. For a fixed $F$ the resulting mass is proportional to
$$
 q^{k(F)-m}\prod_e e^{-\mu_e}
 \prod_{e\in F}\sum_{\ell\ge1}\frac{(q\mu_e)^\ell}{\ell!}
 =
 q^{k(F)-m}\prod_e e^{-\mu_e}
 \prod_{e\in F}z_e .
$$
Hence $F$ has the target law in the limit. The tilt does not involve the four limiting mark memberships, so their independence from the target law persists.

## The sign implication

With $B_i$ denoting these independent Bernoulli memberships, the limiting indicators are $XB_1B_2$ and $YB_3B_4$. Their joint expectation is $\theta^4\mathbb E XY$ and their marginal product is $\theta^4\mathbb E X\mathbb E Y$. The limiting covariance is $\theta^4\Delta$. A repeated label would produce three retention factors in the joint term and four in the product, which explains the distinctness requirement.

A target with $\Delta<0$ would therefore give a strict violation for every sufficiently large $d$ and hence along $\mathcal D$. Conversely every test graph is already a weighted graph in the first assertion. This proves both implications.

[Sources and related work](references.md)

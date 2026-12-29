# A joint critical window for the absolute covariance of disjoint edges

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-325](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-325)

## Abstract

For the random-cluster law below one we determine the order of the largest absolute covariance of two edges at fixed positive distance over simple graphs of bounded maximum degree. The intensity and the degree may approach the transition together. We use disjoint paths for the upper estimate. For the lower estimate we compare a component exploration with an independent graph after weighting by cycle rank. Equal vertex classes joined around a cycle supply the required distances. The examples have negative covariance. No positive-covariance counterpart is asserted.

## 1. Statement

Fix $0\le q<1$ and a positive integer $r$. On a finite simple graph of maximum degree at most $d$ give an open edge set $A$ mass proportional to $q^{k(A)}v^{|A|}$, where $k$ counts components including isolated vertices. Write $v=q\lambda/d$ and $\lambda=1+s$. At $q=0$ use instead weight $(\lambda/d)^{|A|}$ on forests and zero otherwise. The distance of two edges is the shortest graph distance between their endpoint sets. Let $B_d$ be the supremum of $d^2|\operatorname{Cov}({\bf1}_e,{\bf1}_f)|$ over graphs and edges at distance exactly $r$.

**Theorem.** For $s_0=1/16$, integers $d\ge4096$ and $|s|\le s_0$,
$$
 B_d\asymp_{r} (1-q) M^2,\qquad
 M=\begin{cases}
 1/(d|s|)&s<-d^{-1/3},\\
 d^{-2/3}& |s|\le d^{-1/3},\\
 s^2&s>d^{-1/3}.
 \end{cases}
$$
The two implicit constants are positive and independent of $q,d,s$. For fixed $q$ in the central window the unscaled extremal absolute covariance has order $d^{-10/3}$. The upper estimate places no bound on the number of vertices.

**Context.** We use the deleted-edge viewpoint of [Çiçeksiz and Ravichandran](https://arxiv.org/pdf/2610.00549#page=9) and the increasing-event disjoint-occurrence inequality of van den Berg and Kesten, also covered by [van den Berg and Jonasson, Theorem 1.1](https://arxiv.org/pdf/1105.3862#page=3). The independent comparison uses the classical total-progeny identity of [Otter](https://doi.org/10.1214/aoms/1177730031) and [Dwass](https://doi.org/10.2307/3212112), derived below. The [companion manuscript](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-325) treats iterated limits and a weaker finite upper bound. The class here does not impose regularity, high connectivity or girth.

## 2. Two and four marked vertices

We first work with $0<q<1$. Keep the external degree bound $d$ and all parameters fixed under deletion. At one edge the opening odds given all other edges are $v$ or $v/q$ according as its ends are joined or separate. The probabilities remain between $v/(1+v)$ and $v/(q+v)$ given partial exposure by averaging. Coupling sequentially with uniform random numbers dominates the random-cluster graph by independent edges of probability $p=\lambda/(d+\lambda)$.

We bound the independent connection probability of two fixed distinct vertices by $O(M)$. When $s<-d^{-1/3}$ sum over lengths $j\ge1$. There are at most $d^{j-1}$ simple paths of length $j$ since the last vertex is fixed. Each contributes at most $(\lambda/d)^j$, giving the result. Otherwise put $b=\max(s,d^{-1/3})$ and $l=\lfloor1/b\rfloor$. The contribution through length $2l$ is at most $2le^2/d=O(b^2)$ because $db^3\ge1$.

Explore in breadth-first order from both marks simultaneously to depth $l$. Give each reached vertex an independent row of $d$ Bernoulli trials, using fresh entries for edges to unvisited vertices and filling unused slots with dummy trials. Continue all dummy branches independently. This embeds the exploration trees into independent branching trees of offspring law $\operatorname{Bin}(d,p)$. On connection at distance greater than $2l$, each tree reaches depth $l$. Indeed the first and last $l$ steps of a shortest open path are in the respective balls. A tie or earlier capture by the opposite root there would give distance at most $2l$. The remaining probability is at most $u_l^2$ for the branching survival probability $u_j$ to depth $j$.

Here $u_0=1$ and $u_{j+1}=1-(1-pu_j)^d\le1-e^{-\lambda u_j}$ by $\log(1-t)\ge-t/(1-t)$. For $x>0$, $(1-e^{-x})^{-1}\ge1/x+1/2$ by $\tanh(x/2)\le x/2$. Thus $1/u_l\ge\frac12\sum_{j=0}^{l-1}\lambda^{-j}\ge l/(2e)$. This proves the pair bound.

If no mark among four distinct marks is alone in its open component, there are edge-disjoint open paths for some pairing. For one component take a spanning tree and keep each edge whose removal leaves an odd number of marks on either side. The odd-degree vertices of the resulting forest are precisely the marks by parity. Pair incident edges locally, leaving one unpaired end at each odd vertex. This gives two trails and hence paths. For two components containing two marks each the conclusion is immediate. The event of no singleton mark is increasing. Domination and the disjoint-occurrence inequality on the independent graph bound its probability by three times the square of the uniform pair bound, hence by $O(M^2)$.

Delete the edges $e,f$ under test. Write $X,Y$ for the two endpoint connection indicators, $C$ for their covariance, $P$ for the probability that the two unordered pairs of endpoint components agree and have size two. We have $|C|+P=O(M^2)$ by the preceding bounds. Put $h=1-q$. Inserting one edge costs a factor $v(1-hX)/q$ or $v(1-hY)/q$. In the joint product one must subtract $v^2h/q^2$ on the crossing event since the second insertion makes no further merger. Taking the determinant of the four state masses gives
$$
 d^2\operatorname{Cov}({\bf1}_e,{\bf1}_f)
 =\lambda^2(h^2 C-hP)/Z_*^2,\qquad
 1\le Z_*\le(1+\lambda/d)^2 ,
$$
where $Z_*$ is the partition sum divided by the deleted partition sum. This proves the upper bound.

## 3. A family of test graphs and a change of measure

Take $2r+4$ classes around a cycle, each of size $m=\lfloor(d-2)/2\rfloor$. Join every two consecutive classes completely and use no other edges. Call the graph $G$. Its degree $D=2m$ lies between $d-3$ and $d-2$, and its order is comparable to $d$ for fixed $r$. We will find an induced subgraph $H$ formed by deleting at most $d/10$ vertices, possibly none, such that
$$
 \sum_{u,w\in H}\Pr_H(u\sim w)\ge c_1 d^2 M
$$
for some $c_1>0$. In this formula the sum includes the diagonal.

Let $\mathbb P_p$ be independent percolation with the parameter in Section 2. For any graph $L$ write
$$
 \nu_L(A)=|A|-|V(L)|+k(A),\qquad R(L)=\mathbb E_p q^{\nu_L(A)} .
$$
The desired law is $\mathbb P_p$ reweighted by $q^{\nu_L(A)}/R(L)$ since $p/(1-p)=\lambda/d$. The function $R$ cannot increase on adding vertices and edges by coupling, since cycle rank cannot decrease. For a specified connected component on $S$ with specified internal state of surplus $j$ (its cycle rank), its probability under the desired law is its independent probability multiplied by
$$
 q^j R(L-S)/R(L).
$$
This follows by forcing the boundary closed, then summing over the remaining edges. In particular every tree component has at least its independent probability.

## 4. Subcritical side and central window

Suppose $s\le d^{-1/3}$ and set $b=\max(|s|,d^{-1/3})$, $K=\lceil b^{-2}\rceil$. First use an auxiliary independent probability $p_-=(1-2b)/d$. Here $b\le1/16$ and $1-5b\le(D-K)p_-$. For a fixed root in $G$, process the component in breadth-first order. Test only edges to vertices still undiscovered, leaving untested the edges joining two active vertices. Until discovery of $K$ vertices, each step can use at least $D-K$ fresh trials. Hence the probability of discovering at least $K$ vertices dominates the total-progeny tail at $K$ for offspring $\operatorname{Bin}(D-K,p_-)$. One can couple by taking the first $D-K$ trials in each row until the target is reached. Its mean $\mu$ satisfies $1-Cb\le\mu\le1-2b$ for an absolute constant $C$, since $K/d\le2b$.

For $K\le k\le2K$ the probability of total progeny $k$ is
$$
 \frac1k\Pr(\operatorname{Bin}(k(D-K),p_-)=k-1)\ge c_2 k^{-3/2}.
$$
Indeed, for the generating function $T=z f(T)$ with offspring polynomial $f$, the substitution $z=t/f(t)$ in the coefficient residue for $T$ gives $[t^{k-1}]f^k-[t^{k-2}]f^{k-1}f'=[t^{k-1}]f^k/k$. For the lower estimate write $N=k(D-K)$ and $u=(k-1)/N$. At parameter $u$, Stirling's bounds give binomial mass at $k-1$ at least a constant times $k^{-1/2}$, since $Nu=k-1$ and $u\le1/2$. Changing to $p_-$ multiplies it by $\exp(-N D(u\Vert p_-))$ with $D(u\Vert p)=u\log(u/p)+(1-u)\log((1-u)/(1-p))$. The inequality $\log x\le x-1$ gives $N D(u\Vert p_-)\le N(u-p_-)^2/(p_-(1-p_-))=O(1)$ because $|k-1-k\mu|=O(kb+1)$. This proves the uniform estimate. Summing gives probability at least $c_3 b$ of reaching $K$.

The exploration is dominated above by offspring $\operatorname{Bin}(d,p_-)$, of mean $1-2b$. The expected total size is at most $1/(2b)$. Its active queue stopped at zero is a nonnegative supermartingale starting at one. Thus the probabilities of a component larger than $A K$ and a queue reaching $A/b$ are at most $b/(2A)$ and $b/A$, by Markov's inequality and stopping at first passage. Choose a fixed $A$ large enough to leave probability at least $c_3 b/2$ with size in $[K,AK]$ and maximum queue at most $A/b$.

On these histories at most $A^2K/b$ internal edges were skipped. Each was skipped when its earlier processed endpoint saw the other in the queue. Given the history, requiring them all closed costs a factor at least $(1-p_-)^{A^2K/b}$, bounded below by a positive constant since $db^3\ge1$. We have obtained a tree with probability at least a constant times $b$.

Pass to parameter $p$ for each such tree of order $k$. The number $N$ of edges touching its vertex set is at most $dk$. Exactly $k-1$ of them are open. As $p\ge p_-$ for large $d$, the log likelihood ratio is at least
$$
 -dk D(p_-\Vert p)+(k-1-dkp_-)\log\frac{p(1-p_-)}{p_-(1-p)} .
$$
The second term is nonnegative since $k\ge K$. The first is bounded below uniformly by the same relative entropy bound, using $|p-p_-|=O(b/d)$ and $k\le AK$. Summing over tree states and applying Section 3 yields expected component size at least a constant times $bK\ge1/b$ for every root. Summing over vertices proves the desired estimate with $H=G$ because $1/b=d M$.

## 5. The supercritical side

Let $d^{-1/3}<s\le s_0$. Take $\alpha=1/32$ and $\epsilon=1/256$. Suppose that for every induced subgraph $H$ obtained by deleting at most $\alpha sd$ vertices the sum in Section 3 is less than $\epsilon d^2s^2$.

Restore one deleted vertex to such an $H$. In the independent model each new incident edge opens with probability $p$. The surplus does not change unless two open links reach the same old component. Under the old reweighted law and independent new links this exception has probability at most
$$
 \frac{p^2}2\sum_{u,w\in H}\Pr_H(u\sim w)\le 2\epsilon s^2 .
$$
Here we used simplicity of the graph and $\lambda\le2$. The expectation of $q$ raised to the surplus increment in this experiment is exactly $R(H+\text{vertex})/R(H)$. It is at least $1-2\epsilon s^2$. Restoring vertices successively therefore gives
$$
 R(G-S)/R(G)\le \exp(4\epsilon s^2 k),\qquad |S|=k\le\alpha sd.
$$

Explore the independent component of one specified root in $G$ as above, exposing only edges to undiscovered vertices. In any completed history of size $k$ there are exactly $k-1$ successes in $N$ tested edges, with $k(D-k)\le N\le kd$. Compare with independent probability $p_0=1/(d+1)$. The same history at $p$ relative to $p_0$ has log likelihood
$$
 (k-1)\log(1+s)-N\log(1+s/(d+1)).
$$
Use $\log(1+s)\le s-s^2/3$ for $0\le s\le1/2$, and $\log(1+t)\ge t-t^2/2$ for $t\ge0$. For $k\le\alpha sd$ this expression is at most
$$
 -\log(1+s)+k\left(-s^2/3+s(4+k)/(d+1)+s^2/(2d)\right)
 \le -s/2-ks^2/4
$$
since $(4+k)/((d+1)s)+1/(2d)\le4d^{-2/3}+\alpha+1/(2d)<1/12$.

A history fixes the vertex set and closes its boundary. On summing untested internal edges the factor $q^j$ in Section 3 is at most one. Consequently the random-cluster probability of this history is at most its independent probability at $p_0$ times $\exp(-s/2-ks^2/4+4\epsilon s^2k)$. Choose $\epsilon\le1/32$. The total probability of components of size at most $\alpha sd$ is at most $e^{-s/2}$. The expected size at each root is at least $\alpha sd(1-e^{-s/2})\ge\alpha d s^2/4$. Since $G$ has at least $d$ vertices, summing contradicts the hypothesis for $\epsilon<\alpha/4$. This proves existence of the required $H$.

## 6. Placing the probes at prescribed distance

The graph $H$ has a bounded number of classes, each of size at least $d/3$ for large $d$. The following averaging argument permits diagonal terms.

For any vertex $w$, any vertex $u\ne w$, and any set $L$ of neighbors of $w$, write $t_i=\Pr_H(u\sim i)$. We claim
$$
 t_w\ge \frac{c_4}{d}\sum_{i\in L}t_i .
$$
Expose the graph away from $w$ and let $n$ count vertices of $L$ already in the component of $u$. Expose the other incident edges at $w$, leaving the $n$ links to these vertices unexamined. If contact has not occurred, each configuration opening just one remaining link weighs $\lambda/d$ times the configuration closing them all. Thus the conditional probability of contact is at least $n\lambda/(d+n\lambda)\ge n/(3d)$, including when contact already occurred. Hence $\mathbb E n\le3dt_w$. On failure the full count of vertices of $L$ connected to $u$ is still $n$, since a new path would use $w$. On success it is at most $d$. Consequently $\sum_{i\in L}t_i\le\mathbb E n+dt_w\le4dt_w$. Take $c_4=1/4$, which also works for $u=w$.

Some ordered class pair has sum of connection probabilities at least a constant times $d^2 M$. Move its second class successively along the class cycle to a class at distance $r$ from its first. Each move replaces a whole class by one completely adjacent to it. Sum the last inequality over the new class and then the first class. The sum retains a factor at least $c_4/3$ per move. After boundedly many moves some $u,w$ in the resulting classes satisfy $\Pr_H(u\sim w)\ge c_6 M$. Their distance is exactly $r$ since no class is empty and every edge moves one step on the cycle.

Take two disjoint copies of $H$ and join the copies of $u$ by one probe, the copies of $w$ by the other. The maximum degree is at most $d$ and the distance between the endpoint sets is $r$. In the deleted graph $X=Y=0$ and $P=\Pr_H(u\sim w)^2$ by independence. The determinant in Section 2 gives a negative covariance whose absolute value times $d^2$ is at least a positive multiple of $(1-q)M^2$ depending only on $r$.

For each finite graph the tilt in Section 3 converges as $q$ decreases to zero to conditioning on acyclicity. The uniform upper estimate passes to the limit graph by graph before taking a supremum. For fixed $d,s,r$ there are finitely many induced subgraphs of $G$ and choices of marks. Along a subsequence tending to zero one witness recurs, so the lower estimate passes to its limit too. At $q=1$ independence gives zero. This completes the proof of the theorem.

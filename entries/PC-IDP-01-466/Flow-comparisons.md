# Binomial and Poisson comparisons for flows with six random edges

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-466](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-466)

## Abstract

We prove the successive binomial tail comparisons for the gain in maximum flow when at most six unit edges are independently retained. The remaining capacities are arbitrary fixed nonnegative integers. A two-edge cut is treated by varying both probabilities on a ray. The other case reduces to a matching of sampled vertices in a bipartite graph with three vertices on each side. A stationary point calculation reduces the only remaining graph to equal probabilities within each side. A bivariate integer identity then finishes the proof. In particular the implied Poisson parameters of the flow are nonincreasing.

## 1. Statement and the comparison curves

In a finite network with distinct terminals, take a mixture of directed edges and undirected edges with one shared capacity each. Let $m\le6$ designated edges have independent Bernoulli capacities, with arbitrary success probabilities. All other capacities are fixed nonnegative integers. Let $f(A)$ be the maximum flow when exactly the designated edges in $A$ are present. Put $d=f(\varnothing)$ and $Y=f(A)-d$.

Write $S_k(X)=\Pr(X\ge k)$. For $1\le k\le n$ define $G_{n,k}$ by

$$
 G_{n,k}(S_k(H))=S_{k+1}(H),\qquad H\sim\operatorname{Bin}(n,p),\quad 0\le p\le1.
$$

The first argument increases continuously from zero to one. For $k=n$ this curve is identically zero. Say that $X$ satisfies the comparisons with budget $n$ if it is supported on the integers from zero to $n$ and $S_{k+1}(X)\le G_{n,k}(S_k(X))$ for all such $k$. Budget zero means the constant zero.

**Theorem.** The gain $Y$ satisfies the comparisons with budget $m$. The full flow satisfies them with budget $d+m$. If $\lambda_k$ matches the $k$th survival probability of the full flow to that of a Poisson variable, then $\lambda_{k+1}\le\lambda_k$, with zero and infinity allowed.

This proves the indicated case of [Gladkov, Conjecture 10.2](https://www.math.ucla.edu/~gladkovna/Papers/DecisionTrees.pdf#page=19) for the usual edge-disjoint path interpretation. The finite-budget statement concerns the network specified above. We do not infer the conjecture with an unrestricted number of random edges.

**Two orders on the curves.** Differentiating the binomial tails gives

$$
 G'_{n,k}(S_k(H))=\frac{(n-k)p}{k(1-p)}.
$$

In particular each curve is convex and nondecreasing. At fixed $k$ we have $G_{n,k}\le G_{n+1,k}$. Indeed, for $0<p<1$ put $a=S_k(H)$ and $b_*=S_{k-1}(H)$. The line through $(a,G_{n,k}(a))$ and $(b_*,a)$ has slope $\Pr(H=k)/\Pr(H=k-1)$. Adding a Bernoulli trial of probability $p$ places the corresponding point of $G_{n+1,k}$ on this line with the same derivative. The tangent is a lower bound, including at $a$.

We also need $G_{n-1,k-1}\le G_{n,k}$ for $2\le k\le n$. For $n=k$ this is immediate. Otherwise compare failure counts $R\sim\operatorname{Bin}(n,u)$ and $T\sim\operatorname{Bin}(n-1,v)$ with the same lower tail through $r-1$ for $r=n-k+1$. At interior values $u<v$, since adding a trial at fixed failure probability increases the upper tail of the failure count. On their common range the ratio of the masses of $R$ to those of $T$ is

$$
 \frac{c}{n-j}\left(\frac{u(1-v)}{v(1-u)}\right)^j,\qquad c>0.
$$

This is log-convex in $j$. The extra positive mass at $n$ forces a ratio below one somewhere from $r$ to $n-1$. If the ratio at $r-1$ were greater than one, log-convexity would force all preceding ratios above one too, contradicting the matched lower tails. Thus the mass at $r-1$ is no larger for $R$. Subtracting it gives the asserted order. Endpoints follow by continuity. The two orders allow padding by either a failure or a success, using $S_1=1$ for the first threshold after a sure success.

## 2. Conditioning and residual paths

**Mixture lemma.** Suppose $X_0,X_1$ satisfy the comparisons with budget $n$ and admit a coupling with $X_0\le1+X_1\le1+X_0$. Return $1+X_1$ with probability $r$ and $X_0$ otherwise by an independent choice. The result satisfies the comparisons with budget $n+1$.

It suffices to consider $1\le k\le n$ and $0<r<1$, by padding. Write $a=S_k(X_0)$, $b=S_{k-1}(X_1)$. Then $a\le b$ and $S_k(X_1)\le a$. For $a=0$ the next probability is zero. For $a=1$ the current probability is one. In this latter case $k\le n$ and $G_{n+1,k}(1)=1$. Otherwise form the tangent in Section 1 at the parameter giving $a$. If $b\ge b_*$, each of the two branch points lies at or below that line. This includes $k=1$.

For $k\ge2$ and $b<b_*$, put $s=(1-r)a+rb$ and $x(y)=(s-ry)/(1-r)$. We have $G_{n,k-1}(b)<a$ by strict increase and equality at $b_*$. On $[s,\min(1,s/r)]$ the decreasing function $x(y)$ meets $G_{n,k-1}(y)$ at a unique $y_0\ge b$. This follows by the endpoint inequalities and continuity. The next tail is bounded by the following convex function at $y=b$,

$$
 (1-r)G_{n,k}(x(y))+rG_{n,k-1}(y).
$$

At $s$ both terms before weighting are at most $G_{n+1,k}(s)$ by the two curve orders. At $y_0$ the binomial parameter matching tail $k-1$ to $y_0$ matches tail $k$ to $x(y_0)$. Thus the mixture is on the tangent from Section 1 at abscissa $s$, and again at most $G_{n+1,k}(s)$. Convexity finishes the proof. In particular sums of independent bits satisfy their comparisons by taking $X_0=X_1$ at every step.

**Residual networks.** Start with an integral maximum flow on the fixed network. An undirected integral flow can be treated as one signed value in an assigned direction. Its residual capacities in the two directions are capacity minus and plus this value. Opposite uses cancel. Adding any one designated edge increases the optimum by zero or one by the cut formula. The difference from a new optimum gives a feasible residual augmentation. Cancel opposite uses, remove cycles and decompose it into unit paths. Each path uses a new bit, and no designated bit is shared by the paths. Conversely each path or subfamily gives a feasible augmentation on the bits it uses.

Induct on $m$. The case zero is immediate. If a single bit raises the fixed optimum, condition on it. Subtract the minimum in each branch. They differ by one and the gain variables satisfy the coupling in the mixture lemma by unit increments. Thus this case follows by induction.

Assume henceforth that no singleton raises the optimum. Each augmenting path then needs at least two bits. Gain is at most three. If gain two is impossible there is nothing left to show. Let $L$ be the set reached from the source in the fixed residual network and let $R$ be the complement of the vertices reaching the sink. Then $L\subseteq R$. Both cuts have no outgoing residual capacity. Write $P,Q$ for the designated bits that can cross the respective cuts outwards. Both sets have at least two members if gain two is possible. They are disjoint, since an edge crossing both outward would alone give an augmenting path. For undirected edges the nested cuts force a common direction if both are crossed.

## 3. A two-edge cut

Suppose one of $P,Q$ has two members. Call their probabilities $p,q$. An augmentation of two uses both of these bits, one on each path. Condition on their four possible values. Let $a,b$ be the probabilities of positive gain in the two single-open branches and $D$ the probability of gain two in the both-open branch. In the other independent bits, each pair of paths witnesses the disjoint occurrence of the two increasing single-open success events. Hence

$$
 D\le ab
$$

by the van den Berg--Kesten inequality for increasing events. For the general product inequality see [Reimer's theorem as stated by van den Berg and Jonasson, Theorem 1.1](https://arxiv.org/pdf/1105.3862#page=3). For unequal dyadic probabilities one can realize each bit by a threshold on a separate block of fair bits. Disjoint witnesses lift to disjoint blocks, and continuity treats all other probabilities. The witnesses are the other bits on the respective paths. This use of the inequality does not assume independence of the two success events.

The first two survival probabilities are $S=pa+qb+cpq$ and $T=pqD$, for a real $c$ independent of $p,q$. We use a scalar fact valid for every $m\ge2$. Let $F=G_{m,1}^{-1}$. For $0\le t,z\le1$,

$$
 F(t^2z)\le 2t(1-t)\sqrt z+t^2F(z).
$$

To prove it put $x=1-mr^{m-1}+(m-1)r^m$, $0<r<1$. Then $F(x)=1-r^m$, $F'(x)=r/((m-1)(1-r))$, and

$$
 F(x)-xF'(x)=1-\frac{r+r^2+\cdots+r^{m-1}}{m-1}
 \le 1-r^{m/2}\le\sqrt x.
$$

The first inequality is the arithmetic-geometric mean bound. For the second, squaring and cancelling gives $m r^{m/2-1}-(m-2)r^{m/2}\le2$. Its left side is nondecreasing up to $r=1$. Hence $(2\sqrt x-F(x))/x$ has nonpositive derivative, which gives the scalar fact by comparing $t^2z$ and $z$. Take endpoint limits.

If one probability is zero the second tail vanishes. Otherwise write $(p,q)=t(p_0,q_0)$ with $\max(p_0,q_0)=1$. At this endpoint at least one bit is fixed present and the baseline has not changed by the no-singleton assumption. By induction and padding, $S_0\ge F(T_0)$ there. Multilinearity gives

$$
 S=t(1-t)(p_0a+q_0b)+t^2 S_0
 \ge 2t(1-t)\sqrt{T_0}+t^2F(T_0)\ge F(T),
$$

since $T_0=p_0q_0D$ and $T=t^2 T_0$. This proves the comparison. The cut excludes a third unit. In particular nothing else is needed for any $m\le5$.

## 4. The two cuts of size three

The remaining possibility is $m=6$, $|P|=|Q|=3$. Every designated edge belongs to exactly one group. A $P$ edge crossing outward goes from $L$ to $R\setminus L$, and a $Q$ edge goes from $R\setminus L$ to the complement of $R$. This also describes the outward orientation for undirected bits.

Make a bipartite graph on these six bits. Join a left bit to a right bit if a path of positive fixed residual capacity inside $R\setminus L$ joins the exit of the first to the entrance of the second. Allow a path of length zero. A selected adjacent pair suffices for positive gain by the definitions of $L,R$. Conversely take any augmenting path, its first departure from $R$ and its last departure from $L$ before that step. The intervening segment lies in $R\setminus L$ and uses no designated bit. It supplies the claimed adjacency. Two augmenting paths in one integral augmentation supply a matching of two active pairs, since their designated bits are disjoint.

Thus the first survival probability equals the probability of a nonempty matching of active vertices. The second is at most the probability of a matching of size two. We use the latter as an upper bound only. Internal bottlenecks can prevent simultaneous use of the two pairs.

**Reducing the bipartite graph.** Realize the matching number itself as a flow with the six vertex bits as unit source or sink arcs, and fixed unit arcs for the adjacencies. Whenever any vertex probability is zero or one the first comparison follows from the theorem for at most five bits and padding. The fixed minimum is zero when fixing just one bit. Other boundary probabilities may still be regarded as degenerate random bits.

An isolated vertex can be removed. If a leaf has probability $p$ and its neighbor probability $q$, each of the two matching tails is affine in $q$ and $pq$ with all other probabilities fixed. This holds because the leaf has no effect at $q=0$. The possible pairs $(q,pq)$ form a triangle. Holding the first tail fixed, the second is maximized on its boundary, by linearity on a line segment or on the whole triangle. Every boundary point admits some $p$ or $q$ equal to zero or one. This settles the leaf case.

At minimum degree two, missing edges form a matching. Any selected two vertices on each side admit a perfect matching, since the missing edges in that square are disjoint. Consequently the second tail depends only on the two side counts. Removing further edges until a perfect matching is missing leaves the second tail unchanged and can only decrease the first. It suffices to treat the six-cycle with the diagonal pairs missing.

## 5. Interior extrema on the six-cycle

Let $S,T$ be its first and second matching tails. If $T-G_{6,1}(S)$ had a positive maximum, it would occur at an interior point by Section 4 and compactness. Write $p_i,q_i$ for the left and right activation probabilities in missing pairs $i=1,2,3$. Put

$$
 a_i=\frac{p_i}{1-p_i},\quad b_i=\frac{q_i}{1-q_i},\quad
 A=\sum_i a_i,\quad B=\sum_i b_i,\quad
 U=\sum_{i<j}a_i a_j+a_1a_2a_3,\quad
 V=\sum_{i<j}b_i b_j+b_1b_2b_3.
$$

Call the probabilities of an empty side $z,w$, respectively. Then

$$
 S=(1-z)(1-w)-zw\sum_i a_i b_i,\qquad T=zw UV.
$$

Indeed both sides can be nonempty without an edge only on a missing singleton pair. Differentiate in $p_i$, using $z a_i=p_i\prod_{j\ne i}(1-p_j)$. The derivatives of $T,S$ divided by $zw/(1-p_i)$ are respectively $V(A-a_i)$ and $B+V-b_i+\sum_{j\ne i}a_j b_j$. Thus with $c=G'_{6,1}(S)>0$, $\ell=V/c$ and $h=U/c$, the stationarity equations are

$$
 \ell(A-a_i)=B+V-b_i+\sum_{j\ne i}a_j b_j,\qquad
 h(B-b_i)=A+U-a_i+\sum_{j\ne i}a_j b_j.
$$

Subtract the equations at two indices, first on the left side and then on the right side. The differences of $(1+a_i)b_i$ equal $\ell$ times the differences of $a_i$, while those of $(1+b_i)a_i$ equal $h$ times the differences of $b_i$. Subtracting these identities gives

$$
 b_i-b_j=\alpha(a_i-a_j),\qquad \alpha=\frac{1+\ell}{1+h}>0.
$$

So $b_i$ is affine in $a_i$. Since $(1+a_i)b_i-\ell a_i$ is constant, the $a_i$ satisfy one quadratic with leading coefficient $\alpha>0$. They take at most two values.

If there are two, relabel the triples as $(a,a,d)$ and $(b,b,e)$, with $a\ne d$. Then $e-b=\alpha(d-a)$ and the difference equations give $\ell=e+(1+a)\alpha$ and $h=d+(1+b)/\alpha$. Put $H=\alpha a-b=\alpha d-e$. At the exceptional index the stationarity equations read $2a\ell=2b+V+2ab$ and $2bh=2a+U+2ab$. Substituting $V=b^2(1+e)+2be$ and $U=a^2(1+d)+2ad$ gives

$$
 \begin{aligned}
  2(1+a)H&=2(b-a)e+b^2(1+e),\\
  2(1+b)H&=2(b-a)\alpha d-\alpha a^2(1+d).
 \end{aligned}
$$

Subtract the first equation from the second. Since $\alpha d-e=H$, the terms $2(b-a)H$ cancel, giving $0=-\alpha a^2(1+d)-b^2(1+e)$. This is impossible at an interior point. Each side must therefore have constant odds. The two sides may still differ.

## 6. The integer certificate and the final thresholds

Write $x,y$ for the common odds on the respective sides. In this paragraph put

$$
 \begin{aligned}
 A&=(1+x)^3(1+y)^3,\qquad D=x^2(3+x)y^2(3+y),\\
 B&=(1+x)^3+(1+y)^3-1+3xy,\qquad C=A+3B-D .
 \end{aligned}
$$

Here $1-S=B/A$ and $T=D/A$. The formula for the first comparison with four trials is $G_{4,1}(S)=1-4(1-S)^{3/4}+3(1-S)$. Since $C\ge0$, it suffices to check $C^4-256AB^3\ge0$.

For completeness the following gives the entire coefficient check. Write $L_i=\binom3i$ on $0\le i\le3$ and zero elsewhere. Use $A_{ij}=L_iL_j$, $B_{ij}=A_{ij}$ on the axes, $B_{11}=3$ and all remaining entries of $B$ zero. Set $D_{ij}=A_{ij}$ when both indices are at least two, and zero otherwise. For arrays $P,Q$ write

$$
 (P*Q)_{ij}=\sum_{r=0}^i\sum_{s=0}^j P_{rs} Q_{i-r,j-s}.
$$

Compute $(C*C)*(C*C)-256(A*B)*(B*B)$. For $i=2,\ldots,8$ the nonzero entries with $j\ge i$, starting at $j=i$ and proceeding without gaps, are

$$
\begin{array}{c|l}
2&1152,\ 9600,\ 35424,\ 76032,\ 104832,\ 96768,\\
 &60480,\ 25344,\ 6912,\ 1152,\ 96\\
3&67136,\ 206784,\ 369504,\ 424752,\ 328896,\\
 &174096,\ 62304,\ 14544,\ 2112,\ 176\\
4&526032,\ 767664,\ 712728,\ 441864,\ 186705,\ 53316,\ 9630,\ 972,\ 81\\
5&897264,\ 652392,\ 306612,\ 93852,\ 18828,\ 2268\\
6&361830,\ 124560,\ 24570,\ 2580,\ 324\\
7&31896,\ 4212\\
8&486
\end{array}
$$

All other upper-triangular entries are zero. Reflection gives the lower triangle. The included program `cycle_check.py` computes the signed differences for all 169 positions using integers. Hence the comparison holds with four trials at every such stationary point, and therefore also with six. This contradicts a positive maximum. Section 4 now proves the required first comparison for the original network.

**The second comparison.** If gain three is possible with no successful singleton, all six bits are needed. Fix three paths in a full augmentation of three. Each uses exactly two bits and the pairs are disjoint. Let $W$ count the intact pairs. It is a sum of three independent Bernoulli variables. Every subfamily of the paths can be sent, so $S_2(Y)\ge S_2(W)$, and $S_3(Y)=S_3(W)$ since each event requires all bits. Apply the comparison to $W$, use padding and monotonicity. Higher thresholds are immediate. This concludes the induction.

**Poisson limit.** Add $d$ sure successes to restore the baseline. For fixed $k$ and $0<s<1$ let $\lambda$ match its Poisson tail to $s$. The binomial parameter $p_n$ matching that same tail satisfies $np_n\to\lambda$ by comparison with $(\lambda\pm\epsilon)/n$ for every $0<\epsilon<\lambda$ and the binomial limit. The next tails converge to the next Poisson tail. The fixed-budget comparison persists on adding failures, so passage to the limit gives $\lambda_{k+1}\le\lambda_k$. At zero or one the assertion follows directly. This completes the proof of the theorem.

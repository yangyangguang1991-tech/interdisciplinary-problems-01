# Binomial and Poisson comparisons for flows with seven random edges

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-466](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-466)

## Abstract

We prove the successive binomial tail comparisons for maximum-flow gain with at most seven independent unit edges and arbitrary fixed integral capacities. The first threshold reduces to an acyclic network with multiple input labels. The second requires a comparison for three entrance and four exit trials, even when different feasible triples use incompatible path assignments. A weighted allocation of pairs of absent exits yields the four-trial comparison at the top threshold. The result implies the corresponding Poisson comparisons.

## 1. Statement and the comparison curves

In a finite network with distinct terminals, take a mixture of directed edges and undirected edges with one shared capacity each. Let $m\le7$ designated edges have independent Bernoulli capacities, with arbitrary success probabilities. All other capacities are fixed nonnegative integers. Let $f(A)$ be the maximum flow when exactly the designated edges in $A$ are present. Put $d_0=f(\varnothing)$ and $Y=f(A)-d_0$.

Write $S_k(X)=\Pr(X\ge k)$. For $1\le k\le n$ define $G_{n,k}$ by

$$
 G_{n,k}(S_k(H))=S_{k+1}(H),\qquad H\sim\operatorname{Bin}(n,p),\quad 0\le p\le1.
$$

The first argument increases continuously from zero to one. For $k=n$ this curve is identically zero. Say that $X$ satisfies the comparisons with budget $n$ if it is supported on the integers from zero to $n$ and $S_{k+1}(X)\le G_{n,k}(S_k(X))$ for all such $k$. Budget zero means the constant zero.

**Theorem.** The gain $Y$ satisfies the comparisons with budget $m$. The full flow satisfies them with budget $d_0+m$. If $\lambda_k$ matches the $k$th survival probability of the full flow to that of a Poisson variable, then $\lambda_{k+1}\le\lambda_k$, with zero and infinity allowed.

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

## 4. Two terminal cuts and at most one other arc

It remains to treat disjoint $P,Q$ of sizes at least three. Reverse the whole residual problem if necessary, so $|P|=3$ and $|Q|=3$ or $4$. Every augmentation uses a distinct outward edge at each cut for each path. Thus the gain is at most three. We prove the two required comparisons separately.

**The first threshold.** Inside $R\setminus L$, use positive fixed residual arcs for reachability. A bit of $P$ leaves $L$ and ends in this middle region. A bit of $Q$ departs from the middle region and ends outside $R$. Any augmenting path gives a segment between such bits by taking its first exit from $R$ and its last exit from $L$ before that. A bit of $P$ or $Q$ cannot occur inside the segment. There is at most one remaining bit $z$.

Build a directed acyclic network with the $P$ bits as entrance arcs, the $Q$ bits as exit arcs, and fixed links from each entrance to every exit reachable within the middle region by fixed arcs. If $z$ lies within the region, insert a single additional unit arc with its random state. Join any entrance reaching its tail to the start of this arc and join its end to each exit reachable from its head. For an undirected $z$, permit either endpoint at each test. If both tests use the same endpoint, a fixed connection already exists. Use capacity two for every fixed link.

A path in this auxiliary network implies a residual walk by adjoining fixed paths from the source and to the sink. Erasing cycles gives a residual path. The segment argument gives the converse. Two units in the original residual problem supply two paths in the auxiliary network with distinct entrances and exits and with at most one use of $z$. Consequently the probability of positive gain is unchanged and the second tail can only increase. Apply the acyclic comparison proved below, padding unused trials. No simultaneous routing assertion about the fixed interior is needed in this direction.

**Acyclic comparison.** In a directed acyclic network with $m$ independent unit arcs, fixed nonnegative integral capacities elsewhere and no fixed terminal path, put $Q_0=\Pr(K=0)$ and $R_1=\Pr(K=1)$ for its flow $K$. If $m=0$ then $K=0$. For $m\ge1$ the first comparison is precisely $R_1/Q_0\ge m(Q_0^{-1/m}-1)$ at $Q_0>0$. The zero endpoint follows by continuity. Use the following argument with fresh notation.

Remove zero-capacity fixed arcs. For now allow unlimited use of each remaining fixed arc. An input label specifies a set of starting vertices. Labels may coincide in their starting sets. A label succeeds if some path from its set reaches $t$, allowing paths of length zero. A pair is feasible if two distinct labels can supply paths sharing no random arc. Repeated fixed arcs do not obstruct feasibility.

Put $q=\Pr(\text{no success})$, let $u_i$ be the probability that only label $i$ succeeds and let $v$ be the probability that at least two labels succeed but no pair is feasible. Define

$$
 h_n(x)=n\log(1+x/n)\quad(n>0),\qquad h_0(0)=0.
$$

For $q>0$ we claim

$$
 -\log q\ \le\ \sum_i\log(1+u_i/q)+h_m(v/q). \tag{1}
$$

All functions on the right are increasing and concave on their domains. We shall use $h_{m-1}(x)+\log(1+y)\le h_m(x+y)$, by averaging the $m$ logarithms. For $m=1$ the argument $x$ is zero.

**Choice of an arc.** The case $m=0$ has no successes if $q>0$. Ignore random arcs that cannot be reached from any input even when all are present. Omitting such arcs only decreases the budget, since one can pad the list of logarithms by zeros. Among the remaining random arcs take $e$ with earliest tail in a topological ordering. Any path from a label to that tail uses only fixed arcs. Thus the set $I$ of labels that can reach it is fixed and nonempty. Write $p$ for its presence probability. We may treat the cases $0<p<1$ and then pass to limits on $q>0$ by continuity.

Use subscripts 0 and 1 for the two smaller instances specified below. Both have $e$ deleted. The first leaves the original labels unchanged. In the second, reachability of at least one label will be equivalent to success with $e$ present. Therefore $q=(1-p)q_0+pq_1$. First suppose $q_1>0$. Set $w_0=(1-p)q_0/q$ and $w_1=pq_1/q$. The elementary identity

$$
 -\log q=\sum_{a=0}^1 w_a(-\log q_a)+
 \sum_{a=0}^1 w_a\log(q_a/q) \tag{2}
$$

specifies the weights for averaging (1). In particular $\sum_a w_a x_a/q_a=((1-p)x_0+px_1)/q$.

**The two induction steps.**

**One label.** If $I=\{i\}$, add the head of $e$ to label $i$ in the second instance. With $e$ present, reachability and feasibility of a pair are unchanged by this replacement. Only label $i$ can use $e$, and any path beginning at its head can be prefixed by a fixed path and $e$. The other member of the pair uses neither $e$ nor any capacity constrained by that fixed prefix. Hence $u_j$ and $v$ are ordinary mixtures of the two branch probabilities. Moreover

$$
 q_0+u_{i,0}=q_1+u_{i,1}=q+u_i,
$$

because the event that every label other than $i$ fails is unchanged. The second sum in (2), together with the two weighted terms for $i$, is exactly $\log(1+u_i/q)$. Apply concavity to each remaining term and pad $h_{m-1}$ by a zero. This proves (1) in this case.

**At least two labels.** Add a new label $*$ starting at the head of $e$ in the second instance. Its probability of being the only success is $u_{*,1}=q_0-q_1$. If this occurs with $e$ present, every label in $I$ succeeds and every successful path uses $e$. This contributes to $v$. Also, whenever the second instance has multiple successes but no feasible pair, the original network with $e$ present has the same property. Indeed, multiple successes persist, since $*$ can be reached by at least two labels. In a feasible original pair at most one path uses $e$. Replacing that path by its suffix from the new label would give a feasible pair in the second instance. Finally a sole original label in the second instance remains the sole success. Consequently

$$
 u_i\ge(1-p)u_{i,0}+pu_{i,1},\qquad
 v\ge(1-p)v_0+pv_1+p(q_0-q_1).
$$

Now the second sum in (2) and the weighted term for $*$ add up to

$$
 \log(q_0/q)=\log\bigl(1+p(q_0-q_1)/q\bigr).
$$

Concavity handles the original labels and the two $h_{m-1}$ terms. Combining the last logarithm with their bound gives $h_m(v/q)$, as required.

**Zero branch.** If $q_1=0$, use only the first induction bound and add $\log(q_0/q)$ to it. In the shared case $v\ge(1-p)v_0+pq_0$. In the private case $q+u_i=q_0+u_{i,0}$, so the added term combines with the logarithm for $i$ exactly as before. All remaining probabilities used from the first branch are multiplied by at least $1-p=q/q_0$. This completes the induction.

Use two labels both starting at $s$. Neither can succeed alone, and $v$ is exactly the probability of a positive flow smaller than two in the relaxed network, by integral path decomposition. Restoring the fixed capacities preserves existence of a path and can only increase this probability. Therefore (1) proves the acyclic comparison.

## 5. The top event

Return to $P,Q,Y$ and assume three units of gain are possible. Take interior probabilities and pass to limits at the end. If some three augmentation paths use only random bits necessary for the top event, the count $W$ of intact paths is a sum of three independent trials. Any intact subfamily can be sent, so $S_2(Y)\ge S_2(W)$ and $S_3(Y)=S_3(W)$. Monotonicity and padding suffice.

For $|Q|=3$ all six terminal bits are necessary. Choose three paths requiring only those six if possible. Otherwise the extra bit is necessary as well. Now take $|Q|=4$. An exit triple is feasible if three units can be sent with just these exits and all three entrances. If no triple is feasible then every bit is necessary and the preceding argument works. This includes the possibility of needing a fourth outward crossing.

Call an exit optional if omitting it leaves a feasible triple. There are now $1\le r\le4$ optional exits. All others are compulsory. For each feasible triple choose a routing of three paths. Each path uses exactly one entrance and one exit and no other random bits. This gives a bijection for each omission. Each submatching certifies simultaneous transmission of that size. No compatibility between bijections is assumed.

Use failure odds, the ratio of absence to presence probabilities. Denote entrance odds by $x_i$, compulsory exit odds by $z_j$ and optional exit odds by $y_h$. Pad the last list by zeros to length four for the elementary symmetric sums $e_j=e_j(y)$. Use only actual optional exits as omission indices. Put

$$
 b=e_1,\qquad c=1+b,\qquad d=e_2/c,\quad u=e_3/c,\quad v=e_4/c.
$$

The top event requires all entrances and compulsory exits and allows at most one optional absence. Thus for $Z=\Pr(Y=3)$ and $D=\Pr(Y=2)/Z$ we have

$$
 Z^{-1}=\prod_i(1+x_i)\prod_j(1+z_j)(1+d+u+v).
$$

We prove

$$
 \left(1+\frac D3\right)^3\ge
 \prod_i(1+x_i)\prod_j(1+z_j)
 \left(1+d+\frac{3b}{4c}u+\frac{b^2}{2c^2}v\right). \tag{3}
$$

**Contributions to $D+3$.** With exits permitting three units, loss of one entrance leaves exactly two, contributing $\sum_i x_i$ to $D$. Thus $D+3$ starts with three quantities $a_i=1+x_i$. Consider two more kinds of exit states, initially with all entrances present and weights relative to $Z$.

**Compulsory loss.** If just compulsory exit $j$ is absent, the weight is $z_j/c$. Use any bijection. If in addition optional exit $h$ is absent the weight is $z_j y_h/c$. Use the bijection omitting $h$.

**Optional double loss.** If exactly two optional exits $h,k$ and no others are absent, the weight is $y_h y_k/c$. Use the bijection omitting either $h$ or $k$.

In each case multiply by $a_i$ for the entrance assigned to the additionally lost exit in the chosen bijection. This entrance can also be lost while two paths survive. Three units are impossible. Different exit states are disjoint. A choice between bijections can be averaged with any convex weights, since every choice alone gives a valid lower bound for that state.

## 6. Allocating the losses

For $r\le3$, put $\pi_h=y_h/b$. Allocate compulsory loss with no optional absence among bijections in these proportions. The compulsory loss $j$ now gives $\pi_h z_j$ to its assigned slot in bijection $h$, since $(\pi_h+y_h)/c=\pi_h$. Thus we bound $D+3$ below by an average with weights $\pi_h$. Inside each row of this average, the three $a_i$ have factors $1+z_j$ on the compulsory slots and one plus the allocated weight on each optional slot.

For $r=1$ there is no optional slot. For $r=2$ split the sole optional double loss in proportions $\pi_h$. This gives weight $d$ on the sole optional slot inside each row. The arithmetic-geometric mean inequality on the three terms of each row proves (3) in both cases.

**Three optional exits.** Choose $U\ge V$ with $U+V=e_2$ and $UV=3be_3/4$. For any pair set $H=b y_i y_j/(y_i+y_j)$. Direct expansion gives

$$
 H(e_2-H)=b e_3
 \left(1-\frac{y_i y_j}{(y_i+y_j)^2}\right)\ge3be_3/4.
$$

Thus both roots exist and $0\le V\le H\le U$. Split each amount $y_i y_j$ between rows $i,j$ so that row $i$ receives $\pi_i e_2$ across its two slots and each slot lies in $[\pi_i V,\pi_i U]$. First give the lower endpoints to both rows. Each pair now has a nonnegative remainder at most $(\pi_i+\pi_j)(U-V)$ by the bounds on $H$. Each row needs $\pi_i(U-V)$. Both totals equal $U-V$. Join a source to each pair with its remainder as capacity, join each pair to its rows with capacity $U-V$, and connect each row to the sink with its need. Every cut has capacity at least $U-V$, since one pair has enough neighboring capacity and any two pairs see all rows. This proves feasibility, including $U=V$.

Divide each allocated slot in row $i$ by $c\pi_i$ to obtain the weights inside its average term. Their sum is $d$ and product at least $UV/c^2$, by the minimum of a product at fixed sum on this interval. Thus the product of the two optional factors is at least $1+d+3bu/(4c)$. Apply the arithmetic-geometric mean inequality in each row.

**Four optional exits.** Sort the odds as $y_1\ge y_2\ge y_3\ge y_4$, set $y_5=0$ and $t_j=y_j-y_{j+1}$. Independently relabel the entrances so $a_1\le a_2\le a_3$. Define

$$
 B_j=\frac j2 t_j^2+t_j\sum_{i<j}i t_i,\qquad
 A_i=\sum_{j>i} B_j \quad(1\le i\le3).
$$

Expand the pair weights $y_h y_k$ in the differences $t_i$. For each $t_i t_j$ with $i<j$, the corresponding sum ranges over ordered pairs of distinct exits $h\le i$, $k\le j$. Use the bijection omitting $h$. For each fixed $h$ the $j-1$ choices of $k$ have distinct slots, so their multipliers add to at least $a_1+\cdots+a_{j-1}$. For $t_j^2$ use half the sum over ordered pairs up to $j$. This shows

$$
 D+3\ge\sum_{i=1}^3 a_i(1+A_i/c).
$$

The allocation identities and bounds needed for the product are

$$
 \sum_i A_i=e_2,\qquad 4\sum_{i<j}A_i A_j\ge3be_3,
 \qquad 2A_1 A_2 A_3\ge b^2 e_4. \tag{4}
$$

The first follows by counting with all multipliers equal to one. For the others the two differences have nonnegative coefficients in the $t_i$. Here is a finite expansion. For coefficient arrays use convolution $(F*G)_a=\sum_{0\le j\le a}F_jG_{a-j}$ in four coordinates. Let $T_i$ be the array with a single one at unit vector $i$. Start $E_0=1$ and $E_1,\ldots,E_4=0$. For $i=1,\ldots,4$ put $Y_i=\sum_{j\ge i}T_j$ and update $E_k$ by adding $Y_i*E_{k-1}$ for $k=i,\ldots,1$ in descending order. Form $C_i=\sum_{j>i} T_j*(jT_j+2\sum_{k<j} kT_k)$ for $i=1,2,3$. The arrays

$$
 \sum_{i<j} C_i*C_j-3E_1*E_3,\qquad
 C_1*C_2*C_3-4E_1*E_1*E_4
$$

have respectively 21 and 44 nonzero entries. Their coefficient sums are 89 and 2,000, and their smallest nonzero entries are 1 and 4 respectively. The companion integer program implements this expansion. Since $C_i=2A_i$, these checks prove (4). Multiplication and the arithmetic-geometric mean inequality give (3).

## 7. Returning to a binomial curve

Write $A=1+d+u+v$ and $C=1+d+\alpha u+\beta v$ with $\alpha=3b/(4c)$ and $\beta=b^2/(2c^2)$. Choose $t\ge0$ with $d=6t^2/(1+4t)$. Let a star denote the quantities for four equal odds $t$. We claim

$$
 \frac AC\le\frac{A_*}{C_*},\qquad
 A_*=\frac{(1+t)^4}{1+4t},\qquad C_*=(1+d/3)^3.
$$

If $d=0$ this is immediate. Otherwise the normalized elementary sums $e_j/\binom4j$ have decreasing successive ratios by Newton's inequalities for the real-rooted product $\prod_h(1+y_h X)$, with zero odds treated by continuity. In particular

$$
 e_2\le 3b^2/8,\qquad b e_3\le4 e_2^2/9,\qquad
 b e_4\le e_2 e_3/6.
$$

The first gives $b\ge4t$ since $b^2/(1+b)$ increases. The second gives $u\le4d^2 c/(9b)\le u_*$ and the third gives $v\le d c u/(6b)\le tu/4$. Both coefficients in $C$ increase with $b$, so they can be lowered to $\alpha_*,\beta_*$ for an upper bound on $A/C$. At these coefficients the ratio increases in $v$ because $0\le\beta_*\le\alpha_*<1$. Substitute $v=tu/4$. The resulting ratio increases in $u$, since the numerator and denominator have the same constant part and the numerator has the larger slope. Substitution of $u_*$ gives exactly the claimed bound.

We have $D\ge d$ from the exit loss states alone. For $w\ge0$ let $s$ solve $w=6s^2/(1+4s)$ and define

$$
 F(w)=\frac{(1+s)^4}{1+4s},\qquad
 \frac{F(w)}{(1+w/3)^3}=
 \frac{(1+s)^4(1+4s)^2}{(1+4s+2s^2)^3}.
$$

The logarithmic derivative of the last expression with respect to $s$ is $12s^2/((1+s)(1+4s)(1+4s+2s^2))$, hence nonnegative. Combining with (3) gives

$$
 Z^{-1}\le(1+D/3)^3\,A/C
 \le (1+D/3)^3\,F(d)/(1+d/3)^3\le F(D).
$$

For four equal trials with failure odds $s$, the reciprocal third survival probability is $F(w)$ and the ratio of the mass at two to the third survival probability is $w$. Since $F$ is strictly increasing, matching the third tail to $Z$ gives $w\le D$. Thus $Y$ has at least the matching binomial second tail. This proves the second comparison with four trials in the present case, and padding gives seven. Higher comparisons are automatic. The induction is complete.

**Poisson limit.** Add $d_0$ sure successes to restore the baseline. For fixed $k$ and $0<s<1$ let $\lambda$ match its Poisson tail to $s$. The binomial parameter $p_n$ matching that same tail satisfies $np_n\to\lambda$ by comparison with $(\lambda\pm\epsilon)/n$ for every $0<\epsilon<\lambda$ and the binomial limit. The next tails converge to the next Poisson tail. The fixed-budget comparison persists on adding failures, so passage to the limit gives $\lambda_{k+1}\le\lambda_k$. At zero or one the assertion follows directly. This completes the proof of the theorem.

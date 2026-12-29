# A positive sparse limit at prescribed distance

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-323](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-323)

## Deletion formula for small activity

Fix $0<q<1$, $c>0$, $h=1-q$. On a simple graph of maximum degree at most $d$ give each edge activity $w=c/d$ and weight a subset by $w^{|A|}q^{k(A)}$. Delete the two disjoint measured edges $e,f$. Let $X,Y$ indicate connection within the respective endpoint pairs, set $K=\operatorname{Cov}(X,Y)$ and let $p$ be the probability their four endpoints form two distinct components each containing one endpoint of each edge. Write $Z_*$ for the partition function divided by that with both edges absent.

A single insertion multiplies the base mass by $w(1-hX)/q$ or $w(1-hY)/q$. The joint factor is their product less $w^2 h/q^2$ on the crossing event, since there the second merge is redundant. The normalized two-by-two table determinant consequently gives
$$
 d^2\operatorname{Cov}({\bf1}_e,{\bf1}_f)=\frac{c^2(h^2K-hp)}{q^2 Z_*^2},\qquad 1\le Z_*\le(1+w/q)^2.
$$

## Realizing a finite weighted graph above threshold

Suppose $c>q$. Define $\theta\in(0,1)$ by $c=\int_{1-q}^1(1-t\theta)^{-1}\,dt$. The right side increases continuously from $q$ to infinity. For each vertex of a fixed finite simple graph $H$ take a clique of $N=d-D$ vertices, one marked. Here $D$ is a large constant chosen below. [Bollobas, Grimmett and Janson, Theorem 2.2](https://www.statslab.cam.ac.uk/~grg1000/papers/USmeanf.pdf#page=5) supplies giant fraction tending in probability to $\theta$ and second largest size $o_{\Pr}(N)$ at edge probability parameter $c/N$, that is, activity $c/(N-c)$. The likelihood ratio before normalization for changing to $w$ is $(1-(D+c)/d)^{|A|}\le1$. Its expectation is bounded below by a positive constant by Jensen, since the expected open count is $O(N)$ from the single-edge odds bound. Thus the conclusions transfer. By exchangeability, using a uniform tie break, finitely many specified distinct vertices have asymptotically independent giant memberships of probability $\theta$. The probability two meet outside the giant is bounded by the expected second largest size divided by $N-1$, tending to zero.

For each edge $ij$ of $H$ of activity $z_{ij}>0$ insert $\lfloor d\alpha_{ij}\rfloor$ candidate bridges between its two cliques, where $\alpha_{ij}=\log(1+z_{ij})/(c\theta^2)$. Use successive cyclic matchings on the unmarked vertices, truncating the last matching. For large $d$ each vertex has at most $\lceil 2\alpha_{ij}\rceil+1$ bridge incidences for this pair. Choose $D$ greater than their maximum incident sum plus four. There is room for all additions without exceeding degree $d$.

Start from independent clique laws. Each subset of $s$ open bridges has relative weight $w^s q^{-m}$ with $m\le s$ mergers. Its summed tail beyond $s>B$ is bounded by $\sum_{s>B}(c\sum\alpha_{ij}/q)^s/s!$. For fixed counts the proportion of choices with an endpoint repeated is $O(1/d)$ by bounded bridge degrees. Otherwise with probability tending to one no two relevant vertices meet outside a giant, including the marks. Each selected bridge having a nongiant endpoint contributes one merger since this endpoint belongs to a component used only once. The remaining selected bridges connect giants.

For a fixed pair, the binomial weight for $s$ bridges tends to $(c\alpha_{ij})^s/s!$. Classifying them independently in the limit as giant links with probability $\theta^2$ and others with probability $1-\theta^2$, the binomial expansion separates the two exponential series. The nongiant contribution is the common factor $\exp(c\alpha_{ij}(1-\theta^2)/q)$. At least one giant link contributes $\exp(c\alpha_{ij}\theta^2)-1=z_{ij}$ before merger weights. If the giant-link graph is $P$, its remaining factor is $q^{k(P)-|V(H)|}$. Normalization cancels the common factors. The tail bound applies also to each mark partition event, and the denominator includes the empty subset. Hence the marks have the limiting partition of $H$ with independent retention probability $\theta$, detaching unretained marks as singletons.

## Preserving the requested distance

For target distance $r\ge1$, before taking cliques subdivide each edge of $H$ into $r+1$ segments of activity $q/((1+q/z_{ij})^{1/(r+1)}-1)$. This preserves the partition law at original vertices. Indeed on a path a nonempty omitted set of size $j$ contributes a reduced separated factor $q^{j-1}$ times its reciprocal activity product after dividing by the all-present weight. The sum is $((1+q/v)^{r+1}-1)/q$ for segment activity $v$, here exactly $1/z_{ij}$. Gluing a separated path removes two terminal components, and a connected one removes one or two according to exterior connectivity. Thus the reciprocal factor determines its replacement in every exterior state.

Insert the probes on the four original marks, and a private path of length $r$ between one endpoint of each. Any other route between the two endpoint sets in the probe-deleted graph takes at least $r+1$ bridges. Traversing a probe cannot shorten the minimum distance between the endpoint sets. Hence this distance is exactly $r$. Each added edge has conditional opening probability at most $w/q$, so closing the connecting path costs $O(1/d)$ in total variation at fixed $r$. Limiting individual connection probabilities gain $\theta^2$, while their joint probability and the exact crossing probability gain $\theta^4$. Therefore $K\to\theta^4 K_H$, $p\to\theta^4 p_H$, and
$$
 \lim_{d\to\infty}d^2\operatorname{Cov}({\bf1}_e,{\bf1}_f)
 =c^2\theta^4(h^2K_H-hp_H)/q^2.
$$

## Graph and weights

Use [Heng Guo's eight-vertex graph](https://hexagonmath.org/pdf/2611.01368v1) on $0,\ldots,7$. In order, the five base groups are $\{0,1\}\times\{3,4,5\}$, $\{2\}\times\{3,4,5\}$, $\{6\}\times\{0,1\}$, $\{62\}$ and $\{7\}\times\{3,4,5\}$, each pair denoting an undirected edge. The two additional probes $01,67$ have positive activities $a,b$. Write $v_e$ for positive base activities. For probe state $i,j$ let
$$
 Z_{ij}=\sum_{S\subseteq E_{\rm base}} q^{k(S+i\,01+j\,67)-1}\prod_{e\in S}v_e
$$
where $k$ counts all components, including isolated vertices. Normalize the four masses $Z_{00},aZ_{10},bZ_{01},abZ_{11}$ by their sum $T$. Their determinant divided by $T^2$ is the inclusion covariance, by subtracting the product of the two marginals. The connected spanning law is obtained directly at $q=0$ with $0^0=1$.

## Polynomial orientation

Put $P=(Z_{10}Z_{01}-Z_{00}Z_{11})/(1-q)$. At $q=1$ all four $Z$ equal $\prod_e(1+v_e)$, so $P$ is a polynomial in all variables. Each single row has degree at most seven in $q$ and is multiaffine in the activities. Thus $P$ has degree at most thirteen in $q$ and at most two in each activity. The covariance is $-ab(1-q)P/T^2$. For $0\le q<1$ its sign is the opposite of that of $P$.

## Computing the four rows

For each subset of the fifteen base edges merge the corresponding vertex labels. Let $k$ be the number of distinct final labels minus one. Let $a_0,b_0$ be the indicators that the two endpoints of the respective probes have different labels. Let $i_0$ indicate that both indicators are one and the two unordered sets of endpoint labels agree. The exponents in rows $00,10,01,11$ are
$$
 k,\quad k-a_0,\quad k-b_0,\quad k-a_0-b_0+i_0.
$$
Indeed in the last case exactly one merge is redundant when $i_0=1$. Store these exponents together with the five counts of absent edges. There are respectively $900,860,956,895$ distinct keys after collecting identical terms. A record of multiplicity $m$, absence vector $u$ and exponent $k'$ contributes
$$
 m q^{k'}\prod_{j=1}^5 z_j^{n_j-u_j},\qquad n=(6,3,2,1,3)
$$
for group activities $z_j$. Equivalently multiply the row by $\prod_j X_j^{n_j}$ with $X_j=1/z_j$ to obtain the monomial $m q^{k'}X^u$.

## Integer interpolation on the activity line

Take $10^8 z=(3361440,7829674,53583,y,119260)$. Each row multiplied by $10^{120}$ has integer coefficients and is affine in $y$ since only the edge $62$ is varied. The determinant divided by $1-q$ and multiplied by $10^{240}$ is $F(y)=Ay^2+By+C$, with coefficients in $\mathbb Z[q]$. Compute the product differences by univariate convolution of scaled rows, then replace each coefficient by its cumulative sum in increasing $q$ degree. This divides by $1-q$ since consecutive differences recover the original coefficients and the final sum vanishes. Thus
$$
 C=F(0),\quad 2A=F(2)-2F(1)+F(0),\quad B=F(1)-A-C.
$$
The coefficient signs in ascending degree through nine for $A,B,C,F(1531163)$ are respectively `++++++++00`, `-++++++++0`, `++++++++++`, `-+++++++++`. Higher degrees vanish. For endpoint checks write $D=10^{21}$ and $E_f(t)=\sum_{j=0}^{13}[q^j]f\,t^jD^{13-j}=D^{13}f(t/D)$. All these operations are integral.

## Choosing the witness

Take the fifteen-edge base of Guo's graph as $H$, with $y=1531163$ in the activity line. The integer $E_{F(y)}(112075\cdot10^{11})$ is negative. The sign pattern shows strict increase on $q\ge0$, so at each $0<q\le112075/10^{10}$ the covariance in the finite witness is positive. Applying the same probe insertion identity with arbitrary positive probe activities on that base gives $h^2K_H-hp_H>0$. The limiting constant is therefore positive, proving order $d^{-2}$ for each fixed $c>q$ and fixed $r$.

[Sources and related work](references.md)

# Two probe edges on the Guo graph

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-O013 · First edition · v1.0.0

**Subject** · Probability theory

Which weights and subdivisions preserve a strict positive sign? Probe insertion allows the sign to be computed on a graph with the two probes removed.

## Definition and normalization

## The graph and the two observables

Use Guo's graph on vertices zero through seven. The base groups in order are all edges from $\{0,1\}$ to $\{3,4,5\}$, those from $2$ to $\{3,4,5\}$, those from $6$ to $\{0,1\}$, the edge $62$, and those from $7$ to $\{3,4,5\}$. One choice of base activities, multiplied by $10^8$, is

$$
(3361440,7829674,53583,1531163,119260).
$$

The probes $01$ and $67$ have arbitrary positive activities. The base law assigns mass $q^{k(A)}\prod_{e\in A}v_e$ with isolated vertices included. Let $X,Y$ indicate the two probe connections in the base graph and $I$ the event that both probes join the same two distinct components. Write $h=1-q$, $p=\mathbb E I$, $c=\operatorname{Cov}(X,Y)$. A single insertion multiplies the mass apart from its activity by $(1-hX)/q$ or $(1-hY)/q$. The joint factor is

$$
((1-hX)(1-hY)-hI)/q^2.
$$

On the crossing event one merge rather than two occurs. Thus the sign of the joint-minus-product determinant is the sign of $h(hc-p)/q^2$ after positive factors are removed. This directly explains how edge and connectivity covariance can both be positive.

## An integer witness

In the uniform connected spanning subgraph law, replace each base edge by a path of the indicated length and leave the two probes intact. Two missing edges on a path would isolate internal vertices. With exactly one missing edge there are as many choices as its length and no connection through the path. Hence for each prescribed probe state sum over all base subsets joining the original vertices after adding the prescribed probes, with weight the product of the lengths of the absent base edges. For lengths $(26,10,909,39,265)$ this gives the target counts

$$
\begin{array}{c|r}
00&2745995003438988821\\
10&48532505376895461077\\
01&350363554127435316515\\
11&6192298626368348601635
\end{array}
$$

The determinant of the two-by-two table divided by the square of the total is the covariance. The number of base edges after subdivision is $6\cdot26+3\cdot10+2\cdot909+39+3\cdot265=2838$. There are $2838-15$ additional vertices.

At positive $q$, a series path with fixed segment activities $v_i>0$ has reciprocal effective activity

$$
X=(\prod_i(1+q/v_i)-1)/q=\sum_{j\ge1}e_j q^{j-1}
$$

by separating the connected and disconnected boundary states. Here $e_j$ denotes the elementary symmetric polynomial in the reciprocals. Then $0\le 2X'\le X^2$. Indeed the coefficient at degree $j-2$ in the square includes the products on disjoint nonempty subsets splitting a $j$-set in $2^j-2\ge 2(j-1)$ ordered ways. This convention matters since the effective activity itself is decreasing. For parallel copies of a long path with small effective activity $x=1/X$, the effective bundle activity is $(1+x)^l-1$. Taking $l$ closest to $\log(1+v)/\log(1+x)$ approximates $v$ as $x\to0$.

## A fourth-power law at the sparse threshold

Here the graph class for the sharp result is all finite simple graphs of maximum degree at most $d$. It is important to specify the order of limits. Fix $0<q<1$ and a positive integer $r$. Give every edge activity $c/d$. Write $B_d(c,r)$ for the supremum of $d^2|\operatorname{Cov}({\bf1}_e,{\bf1}_f)|$ over edges whose endpoint sets have minimum distance $r$. Write $B_d^+$ for the corresponding supremum of the positive part. For $c>q$ sufficiently close to $q$ we obtain

$$
C_1(c-q)^4\le\liminf_{d\to\infty} B_d(c,r)
 \le\limsup_{d\to\infty} B_d(c,r)\le C_2(c-q)^4,
$$

where $0<C_1\le C_2$ may depend on $q,r$. For the positive part the same bounds hold if at this $q$ some finite weighted graph has positive covariance of two vertex-disjoint edge indicators. Without such a witness the positive part vanishes identically. The proof for the stated class needs neither a large-girth construction nor a graphon perturbation result.

### Uniform upper estimate

In the graph with both probe edges deleted, let $X,Y$ indicate the two tested connections, $K=\operatorname{Cov}(X,Y)$, and let $p$ be the probability of one of the two exact crossing partitions of the four endpoints. Write $h=1-q$. Inserting one probe multiplies the weight, apart from the activity, by $(1-hX)/q$ or $(1-hY)/q$. Inserting both multiplies by their product less $h/q^2$ on a crossing, since the two merges then accomplish only one merger. With $Z_*$ the ratio of the two-probe partition function to its deleted counterpart this gives

$$
d^2\operatorname{Cov}({\bf1}_e,{\bf1}_f)
   =c^2(h^2K-hp)/(q^2 Z_*^2),\qquad
 1\le Z_*\le(1+c/(qd))^2 .
$$

We bound $K,p$ without assuming a correlation inequality.

The conditional open probability is at most $c/(qd+c)$ even after partial exposure by averaging the full conditional probabilities. Sequentially using the same uniforms thus dominates the deleted law by independent percolation with that parameter. Put $\lambda=c/q$. For any two prescribed vertices the probability under the independent law of a path of length at most $2l$ is at most $d^{-1}\sum_{j=1}^{2l}\lambda^j$, by counting the at most $d^{j-1}$ choices of internal vertices. On the complement of this short-connection event for all six pairs, the four explored balls of radius $l$ are disjoint. If each mark must connect to at least one other mark then each exploration must survive $l$ generations. For a direct product bound explore simultaneously from all marks in breadth-first order, labelling vertices when first reached. Each discovered vertex is given an independent row of $d$ uniform variables, used only for untested edges to undiscovered vertices. Complete each row with dummy trials and continue each missing branch independently. Before a collision every assigned branch is contained in its root's independent branching tree. On the no-short-connection event any marked vertex connected to another mark has an open path to distance $l$ in its own tree, since a competing exploration reaching such a vertex by time $l$ would supply a path of length at most $2l$.

Let $u_l$ be survival to generation $l$ of a branching process with offspring $\operatorname{Bin}(d,c/(qd+c))$. The event that no mark is isolated in the restricted partition is increasing, including configurations with extra connections. Thus

$$
\Pr(XY=1),\ p\ \le u_l^4+\frac6d\sum_{j=1}^{2l}\lambda^j,\qquad
 \Pr(X=1),\Pr(Y=1)\le u_l^2+\frac1d\sum_{j=1}^{2l}\lambda^j .
$$

The second estimate uses just two roots. The crossing event itself need not be increasing. First send $d$ to infinity at fixed $l$, iterating the offspring generating function. Then let $l$ increase. The limit of the survival probabilities is the largest solution $\eta=1-\exp(-\lambda\eta)$, so $\limsup |K|\le\eta^4$ and $\limsup p\le\eta^4$ uniformly over the graphs. Since $-\log(1-\eta)\ge\eta+\eta^2/2$, one has $\eta\le2(\lambda-1)$ for $\lambda>1$ and zero otherwise. This proves the upper estimate.

There is also a joint bound. For $1\le\lambda\le 2$ and $d\ge4$, write $a=c/(qd+c)$. The second derivative of $1-(1-ax)^d$ on $[0,1]$ is at most $-b$ for an absolute $b>0$, because $d(d-1)a^2(1-a)^{d-2}$ is bounded below there. Thus $u_{j+1}\le\lambda u_j-bu_j^2/2$. For $v_j=u_j/\lambda^j$ this implies $v_{j+1}\le v_j-bv_j^2/4$ and hence $v_l\le4/(bl)$ by taking reciprocals. Use $l=\max(1,\lfloor\min(d^{1/5},1/(\lambda-1))\rfloor)$, interpreting division by zero as infinity. Then $\lambda^{2l}$ is bounded. For $\lambda<1$ use domination at one. Substitution gives

$$
|K|+p+d^2|\operatorname{Cov}({\bf1}_e,{\bf1}_f)|
 \le C_q\big((c-q)_++d^{-1/5}\big)^4 \qquad(0<c\le 2q).
$$

This gives a uniform finite-size estimate, without claiming a sharp joint crossover exponent.

### A realization using complete blocks

Let $H$ be any fixed finite simple graph with positive activities $z_{ij}$. Write $\theta$ for the positive solution

$$
c=\int_{1-q}^{1}(1-s\theta)^{-1}\,ds .
$$

The right side increases strictly from $q$ to infinity, and expansion at zero gives $\theta\sim 2(c-q)/(q(2-q))$ as $c\downarrow q$. We use the supercritical complete-graph theorem of Bollobas, Grimmett and Janson, Theorem 2.2. With edge probability parameter $c/N$ and cluster weight $q$, the largest component occupies a proportion tending in probability to $\theta$, and the second largest is $o_{\Pr}(N)$. No assertion at the critical point for $q<1$ is needed.

For each vertex take a separate clique of size $N=d-D$ with one distinguished mark. Here $D$ is a sufficiently large fixed integer depending on $H,c,q$. Use activity $c/d$ throughout. On the isolated clique this changes the benchmark activity $c/(N-c)$ by a ratio $1-(D+c)/d$. The likelihood factor before normalization is this ratio to the number of open edges, at most one. Its expectation is bounded away from zero by Jensen's inequality since the expected number of open edges under the benchmark is $O(N)$ by the single-edge bound. Hence the giant conclusions transfer. Exchangeability implies that finitely many distinct selected vertices have asymptotically independent giant memberships of probability $\theta$ by sampling without replacement. Two such vertices meet in a nongiant component with probability at most the expected second largest size divided by $N-1$, tending to zero.

For each $ij$ add $\lfloor d\alpha_{ij}\rfloor$ distinct candidate bridges, where

$$
\alpha_{ij}=\frac{\log(1+z_{ij})}{c\theta^2}.
$$

Use successive disjoint cyclic matchings between the two cliques, avoiding the distinguished marks. Each vertex receives at most $\lceil 2\alpha_{ij}\rceil+1$ such edges for that pair for large $d$. Choose $D$ to exceed the sum of those bounds at each block plus four. This leaves room for the probes and connecting path below. The resulting graph is simple.

To compute the limiting partition on the marks, start with independent clique laws and sum explicitly over subsets of open bridges. A set of $s$ bridges has relative weight $(c/d)^s q^{-m}$, where $m\le s$ is the number of mergers it effects. With $A=\sum_{ij}\alpha_{ij}$, the total tail beyond $B$ is bounded by $\sum_{s>B}(Ac/q)^s/s!$, uniformly in $d$. For fixed counts $s_{ij}$ the fraction of choices sharing endpoints is $O(1/d)$, by the bounded bridge degrees. For the other choices all involved nongiant vertices, including the marks, are in separate components with probability tending to one. A bridge with at least one nongiant endpoint therefore contributes one merger. A bridge joining two giants acts as a link in a graph on the blocks. Summing the limiting weights for pair $ij$ gives a common factor $\exp(c\alpha_{ij}(1-\theta^2)/q)$ for nongiant bridges, and weight $\exp(c\alpha_{ij}\theta^2)-1=z_{ij}$ for at least one giant link. Here $\binom{\lfloor d\alpha\rfloor}{s}(c/d)^s\to(c\alpha)^s/s!$, and each selected bridge has two independent giant endpoints with probability $\theta^2$. The remaining factor $q^{-m_{\rm giant}}$ is $q^{k-|V(H)|}$ for the macrograph. Normalizing cancels the common factors. The argument applies to the numerator of each mark partition event as well as the denominator, which is at least one before normalization. This proves convergence in total variation on the finite set of partitions.

In the limit one obtains the random-cluster partition of $H$, independently retaining each vertex with probability $\theta$ and detaching all others as singletons. Each two-point probability gains a factor $\theta^2$, and the joint probability and exact crossing probability gain $\theta^4$. Consequently $K$ and $p$ both acquire a factor $\theta^4$.

### Distance and sharpness

Make every macroedge a path of $r+1$ segments before applying the construction. Give each segment activity $q/((1+q/z_{ij})^{1/(r+1)}-1)$. To verify preservation of the terminal law, on a path with free endpoints the edges are independent with opening probabilities $v/(v+q)$. The probability of connecting its endpoints is their product. On attachment the separated mass has factor $q^{-2}$ and the connected mass has factor $q^{-2}$ or $q^{-1}$ according as host endpoints are separate or joined. Hence the virtual edge has activity $q$ times the ratio of connected to separated masses, giving exactly $z_{ij}$. Parallel macroedges, if needed, first combine by multiplying $1+z$.

Add the probe edges on the four specified marks and join one endpoint of each probe by a fresh path of length $r$. Use new internal vertices. These finitely many extra edges have total opening probability $O(1/d)$, and conditioning them all closed leaves the previous law on the other edges. In the underlying graph any route between distinct original blocks without these additions uses at least $r+1$ bridges. Thus the distance of the two endpoint sets is exactly $r$, including when $r=1$. In the graph with probes deleted the limiting partition remains the thinned partition. It follows that

$$
\lim d^2\operatorname{Cov}({\bf1}_e,{\bf1}_f)
              =c^2\theta^4(h^2 K_H-hp_H)/q^2 .
$$

For the absolute lower estimate take just two disjoint edges joining the two pairs crosswise at unit activity. Then $K_H=0$ and $p_H=(1+q)^{-2}$. For a positive lower estimate delete the probes of the stipulated positive witness and use its remaining graph. The insertion formula gives $h^2 K_H-hp_H>0$. These fixed nonzero constants give the matching fourth power by the expansion of $\theta$. This also proves a fixed-margin transfer for either sign of the connectivity covariance for every $c>q$ in this maximum-degree class. It leaves the general sign question, the optimal joint rate as $c$ varies with $d$, and the stronger structural restrictions separate.

## Five weights and fifteen independently variable weights

The underlying graph and the original sign counterexample are Guo's. The cited public discussion includes searches with five activity groups. We distinguish optimization along a line, a strict improvement over that line, and uniformity on a box. The following arithmetic uses the ordered groups of $6,3,2,1,3$ edges specified above.

For probe states $00,10,01,11$ form

$$
Z_{ij}(q)=\sum_{S\subseteq E_{\rm base}}q^{k(S+\text{specified probes})-1}
             \prod_{e\in S}z_e,\quad
 P(q)=\frac{Z_{10}Z_{01}-Z_{00}Z_{11}}{1-q}.
$$

The $Z$'s omit the two probe activities. At one they agree, so $P$ is polynomial. For positive probe activities $x,y$ the edge covariance has sign opposite to $P$ for $0\le q<1$, since its numerator is $-xy(1-q)P$. At zero this convention retains precisely the connected spanning edge sets. The value at one is obtained by continuity for the residual polynomial, while the actual edge covariance is zero there.

**One free parameter.** 
For activities $10^{-8}(3361440,7829674,53583,y_0,119260)$ the scaled polynomial $10^{240}P$ is $A(q)y_0^2+B(q)y_0+C(q)$ because the fourth group consists of just one edge. Compute $C$ at zero, $2A$ by the second difference at $0,1,2$, and $B$ by subtracting $A+C$ at one. The finite rule for obtaining these polynomials is to start from eight singleton labels, merge both ends of every selected edge and every prescribed probe, and add the product of the selected numerators times $10^{8(15-|S|)}$ to the coefficient with exponent one less than the number of remaining labels. In the determinant convolve the rows, subtract, then take cumulative sums of the coefficients in ascending degree to divide by $1-q$.

The resulting signs, from degrees zero to nine, are

$$
\begin{array}{c|l}
 C&++++++++++\\ B&-++++++++0\\ A&++++++++00\\
 1531163^2 A+1531163 B+C&-+++++++++
\end{array}
$$

where the last row means evaluation in $y_0$, not composition in $q$. All higher coefficients vanish. In particular every fixed positive $y_0$ gives a strictly increasing function of $q$. While $B<0$ the minimum over positive $y_0$ is $C-B^2/(4A)$, strictly increasing because $C,A$ increase and $-B$ decreases. For $B\ge0$ the infimum is $C>0$. At the two consecutive numerators $11207554721208725,11207554721208726$ over $10^{21}$ the signs of $4AC-B^2$ are respectively negative and positive, with $B<0$ at both. This proves uniqueness and isolation of the best threshold on this line. Below it the quadratic has two distinct positive roots and is negative between them. For the fixed value $1531163$ the corresponding isolating numerator pair is $11207554721195722,11207554721195723$. These integer tests use the first numbered program.

**A strictly higher threshold.** 
Use instead the center $z^0$ with five numerators

$$
\begin{gathered}
 33614465914836266,\quad78296897532411714,\quad535832704078626,\\
 15311663888535275,\quad1192598373591152
\end{gathered}
$$

over $10^{18}$. Even if each of the fifteen edge activities is allowed to vary independently within relative error $10^{-25}$ about its assigned center, the transition satisfies

$$
11207554721383137<10^{21}q_c<11207554721383138 .
$$

The lower endpoint is above the upper endpoint of the optimized line. Thus that line cannot contain a global optimizer. In the larger box of relative radius $10^{-10}$ there is still exactly one interior transition, without asserting the same narrow bracket there. In each assertion the weights are arbitrary fixed points of the box as $q$ varies.

Here are the certificate and the verification of its sufficiency. At the center let $A_j,B_j$ be cumulative sums through degree $j$ of the products $Z_{10}Z_{01},Z_{00}Z_{11}$ respectively after multiplying by $10^{540}$. For $R=10^{10},10^{25}$ put

$$
L_j=(R-1)^{30}A_j-(R+1)^{30}B_j,\qquad
 U_j=(R+1)^{30}A_j-(R-1)^{30}B_j .
$$

Each summand has degree at most thirty in the individual activities and a nonnegative coefficient before subtraction. These integers therefore enclose every coefficient of $10^{540}R^{30} P$ throughout the box. The degree is at most 13 since each row has degree at most seven and the numerator vanishes at one.

The companion integer calculation checks $U_0<0$, $\sum_{j=0}^{13}L_j>0$ and $S_i=\sum_{j=1}^i j L_j>0$ for each $1\le i\le13$. The derivative is bounded below, in the same scaling, by

$$
(1-q)\sum_{i=1}^{12}S_i q^{i-1}+S_{13}q^{12}>0
        \quad(0\le q\le1).
$$

Thus the zero exists and is unique. For the smaller box evaluate the polynomial with coefficients $U_j$ at the lower endpoint and that with coefficients $L_j$ at the upper. Their signs are negative and positive. All endpoint evaluations clear the denominator by multiplying by $10^{21\cdot13}$. The calculation enumerates all $32768$ subsets and uses no numerical root solver for certification. Grouping equal powers at the center is valid because the independent perturbations are bounded term by term before collecting. This does not settle monotonicity on the entire fifteen-dimensional orthant or the largest possible transition.

**How the global grouped certificate differs.** 
For the grouped reciprocal coordinates $X_i=1/z_i$, multiply $P$ by $\prod_i X_i^{2n_i}$, with $(n_i)=(6,3,2,1,3)$, and denote the resulting polynomial by $\widehat P$. This scaling matters for a derivative along a moving activity path. It preserves signs and zeros. For each subset $S$ of the five indices the relevant derivative polynomial is

$$
2\partial_q\widehat P+\sum_{i\in S}X_i^2\partial_i\widehat P.
$$

If these polynomials are strictly positive, independently selecting $i$ with probability $2X_i'/X_i^2$ proves strict increase along every admissible path. To verify positivity, the grouped computation first forms the 11417 nonzero coefficients by the same convolution, now recording absent edge counts. The only negative terms are 22 in degree zero and two in degree one in $q$. Derivative degrees two and above are then termwise nonnegative. For degrees zero and one the certificate pairs positive monomials of exponents $u,v$ around a negative exponent $e$ with $u+v=2e$. Spending $a,b$ units of coefficient gives at least $\lfloor\sqrt{4ab}\rfloor X^e$ by the arithmetic-geometric mean inequality. Deduct the spent amounts, checking nonnegative balances at every step. The 64 rows, the common integer scaling and the remaining strictly positive terms are checked by the grouped program. Finally $\widehat P(1)>0$ by the positive probability of the exact crossing with just $06,13,37$ open in the base and the insertion identity. This accounts for the endpoint in the grouped sign argument. It does not authorize independent differentiation in fifteen coordinates.

## A single equal-activity witness throughout an interval

Fix $\tau=0.0000112075$. The grouped programs check at the fixed five activities

$$
10^{-8}(3361440,7829674,53583,1531163,119260)
$$

that the residual determinant $P$ at $\tau$ is strictly negative. The same sign holds at any upper endpoint $\tau$ below the transition of a selected strictly feasible five-group point. Here we use the displayed point only for the indicated endpoint. To see why a single finite graph works for a whole interval, let $v>0$ be the desired common activity and write $X_i^*$ for the five reciprocal activities at the chosen point. First form a bundle of $k$ parallel edges of activity $v$, giving $B_k=(1+v)^k-1$. Next replace every base edge of group $i$ by a chain of

$$
\ell_i(k)=\left\lceil
       \frac{\log(1+\tau X_i^*)}{\log(1+\tau/B_k)}
       \right\rceil
$$

such bundles with private internal vertices. Leave each probe as one edge of activity $v$. At the upper endpoint the reciprocal effective activity satisfies

$$
1+\tau X_i^*\le 1+\tau X_i(\tau)
  =(1+\tau/B_k)^{\ell_i(k)}<(1+\tau X_i^*)(1+\tau/B_k).
$$

Hence one sufficiently large finite $k$ makes the scaled determinant $\widehat P$ strictly negative at $\tau$. Along this fixed graph each reciprocal lies on a series path with $0\le2X_i'\le X_i^2$. The grouped derivative argument proves $\widehat P(q,X(q))$ is increasing, so it stays negative on $[0,\tau]$. Eliminating the bundles and paths gives common positive factors in all four probe states even at zero, by the connected spanning convention. The two probe indicators therefore have strictly positive covariance throughout the compact interval and the minimum is positive by continuity. This argument puts bundles in series. Merely putting many long paths in parallel would require a separate derivative check.

## A strict local maximum with fifteen free activities

Here is a certificate for a local optimization problem on the fixed eight-vertex graph of Guo. The probes are unchanged. Use the five edge groups in the order of the activity table above. For full precision let $(c_1,\ldots,c_5,q_0)$ be the following integers in row order, each divided by $10^{60}$. The subscript on $q_0$ in this section denotes the rational reference value only.

$$
\begin{array}{r}
33614465914836256300134787475277872732557753593545814885613\\
78296897532411693214894503646381736211475516844414557534245\\
535832704078625425074724326043784942997505175409875535617\\
15311663888535274817547071413011987695972792443042198907014\\
1192598373591151447045168479110504724630759850540234573906\\
11207554721383137849521847106919680349533455339566168156
\end{array}
$$

Put $v_i=c_{j(i)}(1+x_i)$ for each of the fifteen edges separately, where $j(i)$ is its group, and write $q=q_0(1+y)$. In the entire closed box $\|x\|_\infty\le10^{-12}$, the transition $q_c(x)$ from positive to negative probe covariance has a unique maximizer. It is strictly interior, with $\|x\|_2<10^{-32}$ at the maximizer. Its maximum value $q_{\rm loc}$ satisfies

$$
A<10^{50}q_{\rm loc}<A+2,\qquad
  A=1120755472138313784952184710691968034953345533.
$$

All fifteen coordinates are free. No optimization over graphs or over activities outside this box is asserted.

**Determinant and normalization.** 
For a subset of the fifteen base edges and a fixed probe state $a,b$, let the exponent be the number of components after inserting the prescribed probes, minus one. Write $Z_{ab}$ for the sum of $q$ to this exponent times the product of the selected base activities, omitting the two probe activities. Put

$$
S=(Z_{10}Z_{01}+Z_{00}Z_{11})(0,0),\qquad
 P=(Z_{10}Z_{01}-Z_{00}Z_{11})/S
$$

in the coordinates $(x,y)$. Thus $S>0$ is fixed and the sign of $P$ is opposite to that of the covariance. Each center activity differs relatively by less than $10^{-14}$ from the center in the fifteen-activity calculation (relative to the new value). Hence this whole box is inside the old relative $10^{-10}$ box, since $(10^{-12}+10^{-14})/(1-10^{-14})<10^{-10}$. The single-transition result there applies pointwise throughout.

**Checks at a rational point.** 
The supplied \texttt{local-maximum/check.py} verifies at $(0,0)$

$$
\begin{gathered}
 |P|<10^{-60},\quad |P_{x_i}|<10^{-60},\qquad
 4\cdot10^{-7}<P_y<5\cdot10^{-7},\\
                 P_{xx}-4\cdot10^{-8}I\ \text{is positive definite}.
 \end{gathered}
$$

For clarity, a monomial of value $w$ at the center with exponent vector $\nu$ in the sixteen multipliers has derivatives $w\nu_i$ and $w(\nu_i\nu_j-{\bf1}_{i=j}\nu_i)$. The code sums these data over all $32768$ base subsets in each of the four probe states and uses the product rule. Each single table has common denominator $10^{60\cdot22}$ from fifteen edges and at most seven component powers. The extra zeroth index in the computation records values. When one index is zero the product formula counts a first derivative twice, and when both are zero it counts the value four times. The program divides out these factors. For the matrix test, clear denominators, divide by a common positive integer and use fraction-free symmetric elimination. The update $(a_{00}a_{ij}-a_{i0}a_{0j})/d$ uses $d=1$ initially and the preceding pivot thereafter. All divisions are checked. Each updated matrix is a positive multiple of the Schur complement if the current and preceding pivots are positive. All fifteen pivots are positive, proving the assertion by completing squares.

**From one point to an entire box.** 
Each product monomial has total degree at most $44$, activity exponents at most two, and $q$ exponent at most fourteen. Before subtraction the sum of the absolute center weights normalized by $S$ is one. For a relative change bounded by $u=10^{-12}$ or $10^{-46}$, the change of any remaining multiplier product from one is at most $(1+u)^{44}-1<45u$ by binomial expansion. Thus on the stated activity box and $|y|\le10^{-46}$, the change of each entry of $P_{xx}$ is at most $4\cdot45\cdot10^{-12}$. The operator norm change is at most fifteen times this amount. Also the change in $P_y$ is at most $14\cdot45\cdot10^{-12}$. Consequently

$$
P_{xx}\succeq 2\cdot10^{-8}I,\qquad P_y>3\cdot10^{-7}.
$$

At $x=0$ alone, varying $y$ changes each component of $P_x$ by at most $2\cdot45\cdot10^{-46}$. In particular $\|P_x(0,y)\|_2<10^{-42}$.

For each such $y$ let $m(y)$ be the minimum of $P(x,y)$ on the compact box. The minimizer is unique by strict convexity. Integrating the Hessian along a segment gives

$$
P(x,y)\ge P(0,y)-10^{-42}\|x\|_2+10^{-8}\|x\|_2^2 .
$$

Thus the minimizer has norm at most $10^{-34}$ and lies in the interior. The drop from $P(0,y)$ is at most $10^{-76}$ by minimizing the quadratic. The minimum is continuous by uniform continuity and increases by at least $3\cdot10^{-7}$ times the increment in $y$, by taking minima in the uniform pointwise comparison. At $y=-10^{-46}$ the center is negative. At $y=10^{-46}$ the center exceeds $3\cdot10^{-53}-10^{-60}$, so the minimum is positive. There is exactly one zero of $m$. At this zero all activity vectors except the unique minimizer have strictly positive determinant difference. The single-transition property therefore places their transitions strictly below the one at the minimizer. Rounding the two rational endpoints outwards proves the displayed bracket. Since permutations of the symmetric vertices preserve the box and the objective, uniqueness forces equal values within every edge orbit, without assuming that symmetry in the optimization.

[Research article](../../articles/PC-IDP-01-A013/README.md) · [Problem family](../../families/PC-IDP-01-F013/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-298](../../entries/PC-IDP-01-298/README.md) | Origin of the eight-vertex example | Literature review |
| [PC-IDP-01-299](../../entries/PC-IDP-01-299/README.md) | A threshold at fixed activities | Partially Resolved |
| [PC-IDP-01-300](../../entries/PC-IDP-01-300/README.md) | Tuning the edge from six to two | Partially Resolved |
| [PC-IDP-01-301](../../entries/PC-IDP-01-301/README.md) | The sign of a probe determinant | Partially Resolved |
| [PC-IDP-01-302](../../entries/PC-IDP-01-302/README.md) | Recovering a quadratic exactly | Partially Resolved |
| [PC-IDP-01-303](../../entries/PC-IDP-01-303/README.md) | Uniform activity by subdivision | Partially Resolved |
| [PC-IDP-01-304](../../entries/PC-IDP-01-304/README.md) | Transporting an equality across a joint | Partially Resolved |
| [PC-IDP-01-305](../../entries/PC-IDP-01-305/README.md) | A uniform connected-subgraph example | Partially Resolved |
| [PC-IDP-01-306](../../entries/PC-IDP-01-306/README.md) | A cographic example of rank ten | Partially Resolved |
| [PC-IDP-01-307](../../entries/PC-IDP-01-307/README.md) | Partition recursion for the example | Partially Resolved |
| [PC-IDP-01-308](../../entries/PC-IDP-01-308/README.md) | A strict improvement over the one-parameter optimum | Partially Resolved |
| [PC-IDP-01-309](../../entries/PC-IDP-01-309/README.md) | A sign transition for five activity groups | Partially Resolved |
| [PC-IDP-01-310](../../entries/PC-IDP-01-310/README.md) | A normalized polynomial for the probes | Partially Resolved |
| [PC-IDP-01-311](../../entries/PC-IDP-01-311/README.md) | A crossing at the independent endpoint | Partially Resolved |
| [PC-IDP-01-312](../../entries/PC-IDP-01-312/README.md) | A derivative cone for five groups | Partially Resolved |
| [PC-IDP-01-313](../../entries/PC-IDP-01-313/README.md) | Counting coefficients by sign | Partially Resolved |
| [PC-IDP-01-314](../../entries/PC-IDP-01-314/README.md) | A certificate with paired positive terms | Partially Resolved |
| [PC-IDP-01-315](../../entries/PC-IDP-01-315/README.md) | Paths of parallel bundles | Partially Resolved |
| [PC-IDP-01-316](../../entries/PC-IDP-01-316/README.md) | One graph over an interval | Partially Resolved |
| [PC-IDP-01-317](../../entries/PC-IDP-01-317/README.md) | A unit-activity example with 6485 edges | Partially Resolved |
| [PC-IDP-01-318](../../entries/PC-IDP-01-318/README.md) | A four-vertex partition check | Partially Resolved |
| [PC-IDP-01-319](../../entries/PC-IDP-01-319/README.md) | A certified local optimum in fifteen activities | Partially Resolved |
| [PC-IDP-01-320](../../entries/PC-IDP-01-320/README.md) | The repeated-merge correction | Partially Resolved |
| [PC-IDP-01-321](../../entries/PC-IDP-01-321/README.md) | Sparse positive edge covariance | Partially Resolved |
| [PC-IDP-01-322](../../entries/PC-IDP-01-322/README.md) | Subcritical edge decay | Partially Resolved |
| [PC-IDP-01-323](../../entries/PC-IDP-01-323/README.md) | A positive scale at small cluster weight | Partially Resolved |
| [PC-IDP-01-324](../../entries/PC-IDP-01-324/README.md) | Checking two cluster weights | Partially Resolved |
| [PC-IDP-01-325](../../entries/PC-IDP-01-325/README.md) | Fourth-power decay in the iterated limit | Partially Resolved |

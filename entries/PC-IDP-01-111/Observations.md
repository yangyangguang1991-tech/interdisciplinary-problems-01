# Observation losses and cluster sizes in the Ising model

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-111](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-111)

## Analytic verification of the four-colour sign law

This calculation can replace the finite sign enumeration in the common-visit proof. It concerns the local sign representation of the comparison in [Huang, Proposition 3.1 and Lemma 4.1](https://hexagonmath.org/pdf/2612.01421v1#page=6).

Use the binary vector space $E=\mathbb F_2^2$, the quadratic form $q(p)=p_1p_2$ and the coordinate interchange $P(p_1,p_2)=(p_2,p_1)$. Thus
$q(u+v)=q(u)+q(v)+u\cdot Pv$. For two independent families of fair signs write
$$
 \phi_{h,i}=\frac12\sum_{p\in E}(-1)^{q(i)+i\cdot p}s_p t_{p+h}.
$$
Every sign function on $E$ has a unique representation
$s_p=(-1)^{\alpha q(p)+b\cdot p+c}$, by evaluating first at $0$, then at both basis vectors and finally at $(1,1)$. Write $t_p=(-1)^{\beta q(p)+d\cdot p+e}$. Both sets of coefficients are uniform and independent. Set $B=b+d$ and $C=c+e$. Then $\alpha,\beta,B,d,C$ are still jointly uniform. The exponent of $s_p t_{p+h}$ is
$$
 (\alpha+\beta)q(p)+(B+\beta Ph)\cdot p+C+d\cdot h+\beta q(h).
$$

If $\alpha=\beta$, summing in $p$ gives magnitude two exactly at $i=B+\beta Ph$ and zero elsewhere. The support determines both $B$ and $\beta$. At its four sites the sign exponent is
$$
 q(B)+C+(d+\beta B)\cdot h.
$$
Conditional on this support the three affine coefficients are uniform. The eight sign patterns therefore form a subgroup with the uniform distribution.

If $\alpha\ne\beta$, the identity
$$
 \frac12\sum_p(-1)^{q(p)+u\cdot p}=(-1)^{q(u)}
$$
follows by summing in $p_1$, which forces $p_2=u_1$. All sixteen magnitudes are one. The sign exponent simplifies to
$$
 q(B)+C+(d+\beta B)\cdot h+i\cdot PB+\beta\,i\cdot h.
$$
The coefficient list $(q(B)+C,d+\beta B,PB,\beta)$ is uniform on six bits, since these coefficients recover $B,\beta,d,C$. Evaluation is an injective linear map on the six coefficients. Values at $i=h=0$, then at either argument zero, and finally at $i=h=(1,0)$ recover all six. Thus these 64 patterns also form a subgroup with the uniform distribution. In both cases each mixed monomial either vanishes or has constant magnitude times a character of the conditional sign subgroup. Its expectation is nonnegative. No finite search is needed for this step.

## Off-diagonal sources yield a further strict improvement

Use the notation and hypotheses of the deletion bound in Theorem 2 of the midpoint argument. For a nonzero displacement $x$ let $H_x$ be the lattice with $0,x$ deleted, and write $G^{H_x}$ for its free two-point function. For $k$ in $H_x$ set
$$
 W_x(k)=
 \left(\sum_{a\in H_x}G^{H_x}_{ak}\right)^2-
 \sum_{a\in H_x}(G^{H_x}_{ak})^2
 =\sum_{\substack{a,b\in H_x\\a\ne b}}G^{H_x}_{ak}G^{H_x}_{bk}.
$$
All these sums converge by domination by the full susceptibility $\chi$. Put $F_0=0$ and
$$
 F_x=\frac{(1-\ell^2)^2}{1-g_x^2}
 \sup_{k\in H_x} W_x(k)\big(g_x-g_x^{[k]}\big)^2,
 \qquad
 B_{\rm off}=\frac{1}{4\chi^4}\sum_x(A_x-T_x-F_x)^2 .
$$

**Theorem.** For every $d\ge1$ and every $0<K<\infty$ with $\chi<\infty$,
$$
 0\le T_x+F_x\le A_x,\qquad
 \frac14\le B_{\rm off}<B_{\rm del},\qquad
 D_4^+\ge\frac{3-\sqrt3}{4}\frac{\chi^4}{B_{\rm off}}.
$$
For $d\ge2$ and fixed $x\ne0$, $F_x$ is comparable to $\chi^2$ as $\chi$ tends to infinity with $K$ in any fixed compact subinterval of $(0,\infty)$. Constants in this last comparison may depend on the displacement, the dimension and the interval.

**Proof.** Fix a finite enclosing graph and a cube $V$ as in Theorem 2. Take $f=\mathbf1_V$ and observations $z,w\in V$ at distinct sites. Let $H$ be the graph with both observations deleted. In the nonvisit loss $L_f$, retain all the singleton events of Theorem 2, and separately all ordered source pairs $a\ne b$ in $V\cap H$ for which both currents use no edge incident with $z$ or $w$ and $k$ belongs to the source component $C$. Here $k$ is one prescribed vertex of $H$. The two classes are disjoint because their source labels differ.

Write $Z_H,Z$ for the vacuum current sums in $H$ and the enclosing graph. Restricting the two currents costs the factor $(Z_H/Z)^2$, which is at least $(1-\ell^2)^2$ by two successive vertex deletions. For the remaining currents, the one-visit identity gives exactly $G^H_{ak}G^H_{bk}$ for the mass of $k\in C$ in the normalization on $H$. Both observations are absent from $C$. In evaluating the loss the correlation in the complement of $C$ uses the original couplings there, even on edges with zero current. Since $k\in C$, that correlation is at most $g^{[k]}$ by deletion monotonicity. The additional contribution to $L_f$ is consequently at least
$$
 (1-\ell^2)^2(g-g^{[k]})^2
 \sum_{\substack{a,b\in V\cap H\\a\ne b}}G^H_{ak}G^H_{bk}.
$$
The inequality holds for each fixed $k$. One may maximize these lower bounds. Adding them over $k$ would generally count the same component more than once.

To make the limits explicit, first take displacements, deletion vertices and both new source labels in the $\ell^1$ ball of radius $R$ about $z$. Keep the original singleton correction only for deletion vertices in the ball. For $|x|_1\le R$ denote the two resulting lattice corrections by $T_x(R),F_x(R)$, with the supremum a finite maximum and an empty maximum zero. The factor $1/(1-g_x^2)$ in both corrections comes from the exact identity (3) of the midpoint argument. In the enclosing graph apply the bound only when this ball is in $V$. Free exhaustion with $V$ fixed gives
$$
 0\le A_x-T_x(R)-F_x(R).
$$
Only finitely many correlations, including correlations on punctured graphs, enter these finite upper bounds. The corrections increase to $T_x,F_x$ by nonnegativity and because every fixed vertex and every finite set of source labels are eventually included. Thus $T_x+F_x\le A_x$. With $R$ fixed the fraction of eligible first sites tends to one as $V$ increases. Elsewhere the old estimate $A_x$ suffices. The normalized sum of squared masses in (2) therefore has successive upper limits bounded by
$$
 \sum_{|x|_1\le R}(A_x-T_x(R)-F_x(R))^2+
 \sum_{|x|_1>R}A_x^2.
$$
Since $\sum_x A_x^2<\infty$, dominated convergence and the normalization in Theorem 2 give the stated bound for $D_4^+$. The origin contributes $1/4$. At $x=3e_1$ take $k=e_1$. The path estimate of Theorem 2 is strictly positive, and the two choices $(a,b)=(e_1,2e_1),(2e_1,e_1)$ give $W_x(k)\ge2\tanh K$. Thus $F_x>0$ at this displacement in every dimension. Strict decrease of $(A_x-u)^2$ on $[0,A_x]$ proves the strict comparison.

For the last assertion fix $d\ge2$, $x\ne0$ and $k$ internal to one simple path from $0$ to $x$, using the square detour for adjacent observations. The path estimate is bounded away from zero on the prescribed compact interval. Write $h_y=\sum_a G^{H_x}_{ay}$. We show $h_k\gtrsim\chi$. Let $S$ be the set of surviving neighbours of the two removed vertices, enlarged to contain $k$. In a finite box restore the two spins as independent unbiased signs and then restore their at most $4d$ incident edges. Expand each factor after dropping its constant $\cosh K$ as $1+\tanh K\,\sigma_i\sigma_j$. The normalizing expectation is at least one since the empty subset contributes one and all other contributions are nonnegative. In the numerator for $G_{ak}$, $a\in H_x$, only edge subsets of even incidence at both restored spins survive. Each surviving moment in the punctured graph is a product moment of $\sigma_a$ and an odd number of spins with labels in $S$. Cancel pairs in the latter list. Its expectation is at most $\sum_{y\in S}G^{H_x}_{ay}$. In fact, at a fixed total of a current with the prescribed sources and a vacuum current, the component of $a$ contains another label $y$ by parity. Switching the pair $a,y$ to the vacuum colour and dropping the connectivity restriction gives a product of the pair correlation and a moment bounded by one. Sum over the possible partners, using the empty path for a coincident label. After exhaustion and summation over $a$ this proves
$$
 \chi\le2+2^{4d}\sum_{y\in S}h_y.
$$
The punctured lattice is connected. Indeed choose a large cube containing the two missing sites and any two sites to be connected. Of the $2d$ coordinate rays from each surviving site at most two hit a missing vertex. Follow a clear ray to the outer boundary of a larger cube, whose faces form a connected set in dimension at least two. Thus each $y\in S$ has a fixed path to $k$ in $H_x$. The path lower bound gives $G^{H_x}_{yk}\ge c>0$ uniformly on the compact interval. The inequality $G^{H_x}_{ak}\ge G^{H_x}_{ay}G^{H_x}_{yk}$ follows by two-current switching with the label $y$ repeated, so $h_y\le h_k/c$. Since $h_k\ge1$, this proves $h_k\gtrsim\chi$. Finally $W_x(k)\ge h_k^2-h_k$, while $F_x\le A_x\le\chi^2$. This proves the assertion about the scale of the correction. It does not assert a uniform fractional improvement in the full denominator.

## A single cluster with large intersections in all four boxes

Use the infinite-volume free FK-Ising measure at criticality in dimension three and the boxes of entry 118. Write $U_R=\sum_{\|x\|_\infty\le R}G(x)$, $L=R^3 U_R$, $D_0=\bigcup_{i=1}^4 B_i$ and $m_i(D)=|D\cap B_i|$ for a cluster $D$. Put $s_D=|D\cap D_0|$ and $W=\sum_D\prod_i m_i(D)$. It suffices that $|D_0|\le CR^3$, the diameter of $D_0$ is at most $CR$, $U_{\lceil CR\rceil}\le C' U_R$, and $\mathbb E W\ge cL^2$. The last hypothesis is where the entry uses the critical fourth-cumulant lower bound. Under these assumptions there are constants $a,p>0$ independent of $R$ such that
$$
 \mathbb P\{\exists D\ \text{with}\ m_i(D)\ge a\sqrt L\ \text{for every }i\}\ge p.
$$

To prove this, let $S=\sum_D s_D^2$. The connection identity gives $\mathbb E S=\sum_{x,y\in D_0}G(x,y)\le C_1L$. In the expansion of $W^2$ one prescribes two ordered quadruples, each internally connected. The two clusters can agree. Either way, every cluster contains an even number of the eight labels with multiplicities. By independent spin colouring the probability of this parity event equals the eight-spin moment. The latter is at most the sum of its 105 pairing products. Indeed, in the finite two-current expansion pair the first label with another in the same component of the total current, which exists by parity, and switch on a path between them. After dropping the connectivity restriction one gets their pair correlation times the remaining spin moment. Summing over choices, iterating, and taking the free limit gives the bound, with empty paths for coincident labels. Summing each product over eight sites in $D_0$ independently gives
$$
 \mathbb E W^2\le105(\mathbb E S)^4\le C_2 L^4 .
$$
By Cauchy-Schwarz on the event $W\ge cL^2/2$, this event has probability at least $p_0=c^2/(4C_2)$. Choose $M>2C_1/p_0$. Markov's inequality shows that with probability at least $p_0/2$ both $W\ge cL^2/2$ and $S\le ML$ hold. On this intersection some cluster with $s_D>0$ has
$$
 \frac{\prod_i m_i(D)}{s_D^2}\ge\frac{W}{S}\ge\frac{cL}{2M}.
$$
The ratio on the left is at most $s_D\min_i m_i(D)$, and $s_D\le\sqrt{ML}$. Take $a=c/(2M^{3/2})$ and $p=p_0/2$. This proves the single-cluster statement without a fifth moment or an independence assumption about the two quadruples. The argument allows overlapping boxes and gives a lower bound on the probability, without implying uniqueness of a large cluster.

**Further scope and attribution.** [Li, Mei and Xia, Theorem 1.5 and the discussion immediately following it](https://arxiv.org/pdf/2612.27027v2#page=2) give multipoint connection estimates and discuss cluster volumes. Their all-point estimate uses additional inputs. It is unnecessary for the four-box deduction above. If their Theorem 1.5 and Proposition 1.3 and the uniform comparison $g(\lceil CR\rceil)\asymp U_R/R^3$ are assumed, the same deduction works for any fixed number $m\ge3$ of boxes of sizes at least $c_0R^3$ and joint diameter at most $CR$. Indeed at least $c_m R^{3m}$ ordered choices have distinct sites for all sufficiently large $R$. Every spanning-tree edge length and the diameter are at most $\lceil CR\rceil$, so the decreasing free arm and those comparisons bound the connection probability from below by $c_m(U_R/R^3)^{m/2}$. Thus $\mathbb E W_m\gtrsim L^{m/2}$ for $W_m=\sum_D\prod_{i=1}^m m_i(D)$. For arbitrary $m\ge3$ there is a parity issue when two disjoint clusters each carry an odd number of labels. Instead use the deterministic inequality
$$
 W_m\le\sum_D s_D^m\le S^{m/2},
$$
since $s_D^{m-2}\le S^{(m-2)/2}$. Here $D_0$ is the union of all $m$ boxes and $S=\sum_D|D\cap D_0|^2$. Expanding $S^m$ prescribes $m$ internally connected pairs. Each cluster then contains an even number of labels with multiplicities. Independent colouring followed by the pairing inequality gives
$$
 \mathbb E W_m^2\le\mathbb E S^m\le(2m-1)!!(\mathbb E S)^m.
$$
Indeed each pairing contributes $(\sum_{x,y\in D_0}G(x,y))^m$ after summing its labels. This argument also handles coincident labels. With positive probability $W_m\gtrsim L^{m/2}$ and $S\lesssim L$ simultaneously. Some cluster then has $\prod_i m_i(D)/s_D^2\gtrsim L^{m/2-1}$, whereas that ratio is at most $s_D^{m-3}\min_i m_i(D)$. This yields the stated lower bound for every intersection. For one or two boxes repeat boxes to make four. These deductions carry no claim of priority.


## Reproduction

Run **python -B observations.py** with assertions enabled and compare with **observations.txt**. The enumeration on five labeled vertices includes every simple edge set and every unordered pair of distinct observations. It checks the finite inequality in the stated specialization. The two counts are the total number of tests and the number with positive additional correction. No lattice limit is inferred from these counts.

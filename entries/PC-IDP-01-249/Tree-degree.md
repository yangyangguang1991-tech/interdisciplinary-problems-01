# A rational degree bound for three terminals and a sharp cactus comparison

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-249](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249)

## Abstract

We control a three-terminal random-cluster comparison by a rational degree bound obtained from a coupling of two complementary samples. A separate argument on tree skeletons gives a sharp uniform comparison for cactus graphs with two-terminal substitutions. The bounds apply to the indicated classes and do not decide the general connectivity conjecture.

## 1. Statement

Give each open set $F$ in a finite undirected multigraph weight $q^{k(F)}\prod_{e\in F}v_e$. Here $0<q<1$, all activities are finite and nonnegative, and $k(F)$ counts components including isolated vertices. Use three distinct vertices as roots $o,i$ and mark $j$. Given that the roots are separate, let $a,b$ be the probabilities that $j$ reaches $o,i$ respectively. Write $u=a+b$. Let $m$ be the probability that $j$ reaches the common root after identifying $o,i$ and using the same activities.

Partition the edges into $X,Y$. Set $r(F)=|V|-k(F)$ and $\nu(F)=|F|-r(F)$. Define
$$
 J=r(X)+\nu(Y),\qquad d=\max(3,2J+1),\qquad
 B_d=(d+4)^2\left(\frac{d+2}{d+1}\right)^{2(d-1)}-4.
$$

**Theorem.** For $0<K\le4$,
$$
 \frac{1-q}{q}\le\frac{K}{B_d}
 \quad\Longrightarrow\quad
 (1-q)(m^2-u^2)\le Kqab.
$$
On a cactus the conclusion holds for $K=2$ throughout $0<q<1$. This constant is best possible uniformly in $q$ even for a path on three vertices. The cactus conclusion persists on replacing any skeleton edge by an unmarked network attached only at the two endpoints. The three designated vertices must stay on the skeleton.

The degree estimate refines the tilt in the [three-terminal comparison](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249) under the heading *Keeping the degree factor in the three-terminal estimate*. Every odd $d\ge3$ is allowed. Indeed
$$
 \left(\frac{d}{d-1}\frac{d+1}{d+2}\right)^{d-1}
 =\left(1+\frac{2}{(d-1)(d+2)}\right)^{d-1}
 >1+\frac{2}{d+2}.
$$
Consequently $B_d<(d+2)^2(d/(d-1))^{2(d-1)}-4$. This comparison concerns the degree-only denominator. A test exploiting a special partition or the actual activities may be better still.

## 2. Finite-graph inputs and interpolation

Use two results from [OpenAI, Site pressure and boundary gluing](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex). The incident-edge lemma gives nonpositive covariance for two distinct edge indicators at a common vertex. The unwired-target lemma gives a nonincreasing probability of hitting a target set when that set is identified. Both apply to finite graphs for every parameter strictly between zero and one. The calculation requires numerical signs for physical networks. No sign is assumed for abstract terminal tables.

Replace $q$ by $t\in(0,1]$, keep the activities in $X$ fixed, multiply each activity in $Y$ by $t/q$ and divide every mass by $t^{|V|-r(X)}$. The exponent of $t$ in a state is
$$
 r(X)+|F\cap Y|-r(F).
$$
This is nonnegative by rank subadditivity and is at most $J$ because $r(F)\ge r(F\cap Y)$ and nullity is nondecreasing. At $t=q$ the normalization leaves the desired law unchanged.

Denote by $N,A,B,C,D$ the resulting masses for all separate, the mark joined only to $o$, the mark joined only to $i$, the roots alone joined, and all together, respectively. They are polynomials of degree at most $J$ with nonnegative coefficients. Put
$$
 U=A+B,\quad S=N+U,\quad Z=S+C+D,\quad
 T=S+t(C+D),\quad E=DN-CU,\quad F_0=(1-t)E.
$$
Wiring divides the mass of separated-root states by $t$. Thus at parameter $t$,
$$
 u=U/S,\quad m=(U+tD)/T,\quad
 m-u=tE/(ST),\quad (U+D)/Z-m=F_0/(ZT).
$$
The target comparison with target $\{o,i\}$ implies $F_0\ge0$. The empty set ensures positive denominators at every $t>0$.

For a connection of the mark to $o$, insert a probe of activity $w>0$ on that pair and an additional root-to-root edge of activity $v>0$. The probe's opening odds are $w(1-(1-t)x_v)/t$, where $x_v$ is the connection probability in the graph without the probe. This follows by separating endpoint states according to whether insertion reduces the component count. Differentiating the probe probability in $\log v$ gives the covariance with the root-edge indicator, by differentiating the finite quotient of masses. The incident-edge lemma makes the derivative nonpositive. Hence $x_v$ is nondecreasing in $v$ for $0<t<1$. Its endpoints are $(A+D)/Z$ and $m$, by deletion and contraction. Since $ZT(m-(A+D)/Z)=BT-F_0$, the same calculation at the other root gives, including the endpoints by polynomial continuity,
$$
 0\le F_0(t)\le \min(A(t),B(t))T(t),\qquad 0\le t\le 1.
$$
In particular a zero attachment at $q$ gives $m=u$. Otherwise take $B(q)\le A(q)$ after a permutation of roots and define
$$
 y=\frac{B(q)}{U(q)}\in(0,1/2],\qquad
 R=\frac{m}{u}-1=\frac{qE(q)}{T(q)U(q)}\ge0
$$
at the desired parameter. The theorem reduces to $R(2+R)\le B_d y(1-y)$ since $ab=u^2y(1-y)$.

## 3. A derivative estimate and a variable tilt

The polynomials $F_0$ and $BT$ have degree at most $d$. For $q\le v\le1$,
$$
 |F_0'(v)|\le d^2 B(1)T(1)/v.
$$
Indeed on $[0,v]$ the range lies in $[0,B(1)T(1)]$. Rescale both intervals to $[-1,1]$. For the Lagrange interpolation nodes $x_k=\cos(k\pi/d)$, $0\le k\le d$, the derivatives at one of the cardinal polynomials have signs $(-1)^k$. For $k>0$ differentiate the factor with root $x_0=1$, leaving $k$ negative denominator factors. For $k=0$ the derivative is a sum of positive reciprocals. The sum of their absolute values is the derivative of the interpolating polynomial with values $(-1)^k$, namely $\cos(d\arccos x)$, which is a polynomial by the cosine recurrence. Its derivative at one is $d^2$ by the sine quotient. Undoing the scaling proves the estimate.

Use $F_0(1)=0$, integrate the bound over $[q,1]$ with $1/v\le1/q$, and divide by $1-q$. Since $B(q)T(q)\ge q^d B(1)T(1)$, this gives $R\le d^2 q^{-d}y$. Bernoulli's inequality yields
$$
 (d+4)\left(1+\frac{1}{d+1}\right)^{d-1}
 \ge (d+4)\frac{2d}{d+1}\ge2(d+2).
$$
Thus $B_d\ge4(d+2)^2-4>4d(d+1)$. Under the theorem's premise,
$$
 q^{-d}\le\exp(4d/B_d)\le\exp(1/(d+1))\le 1+1/d,
 \qquad R\le(d^2+d)y .
$$

For $0<s\le1$ put $t=q(1-s/d)$ and $f=(1-s/d)^{d-1}$. Since $DN$ has degree at most $d-1$ and $CU$ is nondecreasing,
$$
 fE(q)\le E(t)+(1-f)C(q)U(q).
$$
Multiply by $q/(T(q)U(q))$. The inequalities $E(t)\le B(t)T(t)/(1-t)$, $qC(q)\le T(q)$ and $1-t\ge qs/d$, together with monotonicity of $B,T$, give
$$
 1+R\le (1-s/d)^{1-d}(1+dy/s).
$$

## 4. Choosing the tilt

If $dy\ge1$, use $s=d/(d+2)$. The derivative of $(1+dy/s)^2/(y(1-y))$ has the sign of $(d+2s)y-s$, positive on $[1/d,1/2]$. The maximum is $(2+d/s)^2=(d+4)^2$. Since $1/(y(1-y))\ge4$, subtraction from the squared tilt estimate yields the required $B_d$.

For $dy<1$, use $s=\sqrt{dy}$. Put $A_d=(d/(d-1))^{d-1}$. The function $(1+s)(1-s/d)^{1-d}$ is convex on $[0,1]$ since it is the product of two positive, nondecreasing convex functions. Its chord gives $R\le(2A_d-1)s$. Combining the derivative and tilt estimates gives
$$
 \frac{R(2+R)}{y(1-y)}
 \le \frac{2d^2+2d+(2A_d-1)^2d}{1-1/d}.
$$
For $d=3$ this is $729/8<96$ using $A_3=9/4$. For $d=5$ it is below $175$ using $A_5=625/256<5/2$. Both are bounded by $4(d+2)^2-4$. For $d\ge7$, $A_d<\mathrm e<68/25$ implies $(2A_d-1)^2<20$. The exponential bound follows by summing the series through order five and bounding the tail from order six by a geometric sum of ratio $1/7$. Finally
$$
 (4(d+2)^2-4)(1-1/d)-(2d^2+22d)
 =2d^2-10d-4-12/d>0 .
$$
Since $d$ is odd, this exhausts all cases and proves the rational degree bound.

## 5. Uniform comparison on a tree skeleton

We rederive the forest estimate under *Zero rank range* in the [entry manuscript](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-249/proof.md) to track the constant and its sharpness.

On a forest the edges are independent with opening probabilities $v_e/(q+v_e)$, since $k(F)=|V|-|F|$. Suppose first all three vertices lie in a single tree. Let $\alpha,\beta,\gamma$ be the probabilities that each of the three paths from the median of $o,i,j$ to $o,i,j$, respectively, is open. The median is the unique common vertex of the three pairwise paths. The arms are edge-disjoint, and a path of length zero has probability one. The root connection probability is $x=\alpha\beta<1$. Conditional on its failure the two attachment probabilities are
$$
 a=\frac{\gamma\alpha(1-\beta)}{1-x},\qquad
 b=\frac{\gamma\beta(1-\alpha)}{1-x}.
$$
Both the conditional and wired laws leave the independent mark arm unchanged, since wiring reweights states solely by the root connection. Hence $u,m\le\gamma$. The probability of all three connected is $x\gamma$. Reweighting states with roots together by $q$ and the others by one gives
$$
 m=\frac{(1-x)u+qx\gamma}{1-(1-q)x},
 \qquad m-u=\frac{qx\gamma(1-\alpha)(1-\beta)}{(1-x)(1-(1-q)x)}.
$$
If $ab=0$ the displayed formula gives equality $m=u$. Otherwise
$$
 \frac{(1-q)(m^2-u^2)}{qab}
 =\frac{(1-q)(1-x)}{1-(1-q)x}\frac{m+u}{\gamma}
 \le 2(1-q)<2 .
$$
If the roots are disconnected in the forest, wiring multiplies all state masses by the same factor and the hit event is unchanged, giving $m=u$. If only the mark is in another component, both probabilities vanish.

For sharpness take the path $o,j,i$ with $\alpha=\beta=1-\epsilon$, $\gamma=1$ and $q=\epsilon^2$, where $0<\epsilon<1$. The two activities are $q(1-\epsilon)/\epsilon$. Here $u=2(1-\epsilon)/(2-\epsilon)\to1$, hence $m\to1$ as well. The first factor in the ratio tends to one since $q/(1-x)\to0$. Thus no constant smaller than two works uniformly in $q$.

Finally an unmarked replacement network with terminal masses $S_0,T_0$ for separation and connection acts as an edge of activity $qT_0/S_0$. Indeed the two vertex identifications reduce the component count by two unless both the outside and the inside join the terminals, in which case the reduction is one. Consequently the ratios of joined to separated inside mass for an outside state are $T_0/S_0$ and $qT_0/S_0$, according as the outside endpoints are separate or joined. The common factor is $S_0/q^2$ and cancels on normalization. This preserves the external terminal partition law, hence also the wired probability by the reweighting formula. Repeating for networks with disjoint interiors proves the stated extension.

## 6. Moving the roots and the mark

There is an extension of the all-parameter result to every cactus with the three vertices on its skeleton. We give the direct calculation, since it distinguishes a physical terminal law from a relaxed table. The root operation is a specialization of the oriented composition discussed in the [entry](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249) in connection with [Peng's three-terminal analysis](https://gist.github.com/Magicalliuning/c77dc85412d5c822276663fd6b92236f/f5e9caa9a6579fbe8bb359368ad387aad8ec221f) and [Liu's two-port work](https://doi.org/10.5281/zenodo.25149280). No priority claim is made for this operation.

**Root extension.** Suppose the inequality with $K=2$ holds for a physical network at the chosen $q$. Join a fresh vertex to $o$ by one edge and move the first root from $o$ to this vertex. The inequality with $K=2$ still holds.

Put $h=1-q$, and let $x$ be the probability of connection of the original roots and $D$ the probability all three vertices are connected. Here $D$ is normalized. The empty state gives $x<1$. As in Section 5 put
$$
 r=\frac{m-u}{q}=\frac{D-xu}{1-hx}\ge0.
$$
The sign follows from the target identification comparison. Let $\alpha$ be the probability of the new edge being open. Before wiring, it is independent of the old graph because it is a bridge. Prime the new quantities. Counting by the state of this edge gives
$$
 x'=\alpha x,\qquad D'=\alpha D,\qquad
 a'=\frac{\alpha(1-x)a}{1-\alpha x},\qquad
 b'=\frac{(1-x)b+(1-\alpha)D}{1-\alpha x}.
$$
Indeed, the attachment to the second root when the old roots were together now requires closure of the new edge. If $\alpha=0$ then $a'=r'=0$. If $a=0$, the original inequality gives $r=0$, whence $D=xb$, $a'=0$, $b'=b$ and $r'=0$.

Suppose $\alpha a>0$. Write $c=hr/a$, $w=b/a$, $B=q/(2h)$, $A=1+B$. The hypothesis becomes
$$
 w(1-c)\ge c+Bc^2.
$$
In particular $0\le c<1$ and $w\ge F(c)=(c+Bc^2)/(1-c)$. Put $\theta=(1-hx)/(1-h\alpha x)$ and $s=(1-\alpha)/\alpha$. Substitution of the primed probabilities gives
$$
 \begin{aligned}
 D'-x'u'&=\frac{\alpha(1-x)}{1-\alpha x}\bigl(D-x(\alpha a+b)\bigr),\\
 1-c'&=\theta(1-c),\qquad
 w'=w+sv,\qquad v=\frac{w+x+(1-hx)c/h}{1-x}.
 \end{aligned}
$$
Thus $0\le c'<1$. Using $F(c)=A/(1-c)-(1+2B)+B(1-c)$ gives
$$
 F(c')-F(c)\le\frac{A(1/\theta-1)}{1-c}
 =\frac{Ahx(1-\alpha)}{(1-hx)(1-c)}.
$$
On the other hand
$$
 (1-x)(1-c)v\ge x+(1+1/h-2x)c+(x-A)c^2\ge x .
$$
The first inequality uses $w(1-c)\ge c+Bc^2$. The quadratic is concave with endpoint values $x,A$. Since $Ah=(1+h)/2\le1$, $1-x\le1-hx$ and $s\ge1-\alpha$, we have $sv\ge F(c')-F(c)$. This proves $w'\ge F(c')$, as required. Interchanging the two roots permits the same extension at either end.

**Mark extension.** An edge extending the mark is independent of the other edges before and after wiring. It multiplies $a,b,m$ by its opening probability. Both sides of the quadratic comparison acquire the square of that probability.

**Cactus reduction.** Work in a connected cactus, built from edges and simple cycles meeting at single cut vertices. Form a tree with one node for each vertex and one node for each block, joining each block node to the vertices of that block. The tree property follows by adding one block at a time along one vertex. Take the median in this tree of the three designated vertices. Components attached at just one vertex and carrying no terminal can be discarded since the number of components adds with a fixed subtraction at the attachment.

If the median is a vertex, the three branches from it to the designated vertices meet only there. Each nontrivial branch is a two-terminal replacement of an edge, so Section 5 applies. If the median is a block, it must have at least three incident branches and hence is a cycle. The three distinct exit vertices on the cycle split it into three arcs. Each arc is a two-terminal replacement, as is each nontrivial branch from an exit to its designated vertex. Thus the reduced graph is a triangle with at most one pendant edge at each vertex, the three marks taken at the outer ends, or at the corresponding triangle vertices when no pendant is present.

On the triangle itself an edge directly between the roots has no effect on $a,b$ because it must be closed under separation. After wiring it becomes an independent loop and has no effect on $m$. Deleting it leaves a tree, so the triangle satisfies the comparison with $K=2$. The root and mark extensions restore the pendant edges. This proves the assertion for all cacti, including unmarked two-terminal substitutions by Section 5. The sharpness example there remains in the class. The argument does not treat arbitrary networks with no such skeleton.

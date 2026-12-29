# The coefficient-four question

It remains open here whether every actual three-terminal input satisfies the quadratic criterion with constant four.

A negative self-pair score requires $z>0$, $g+k<qz/2$ and $(1+2g/(hz))(1+2k/(hz))<1/h$. The family reduction and closure formulas narrow the search. Realizability of such a triple is unresolved. For $d=2\min(n-1,r)+1$ on the median block, the bounds with constants two and four hold for $0<1-q\le1/(16d^2)$ and $0<1-q\le1/(8d^2)$ respectively. If $d\ge4$ and the smaller attachment is at most a $1/d$ fraction of their sum, the coefficient-four comparison holds for $(1-q)/q\le1/(40d)$. For $K=2,4$ a further sufficient condition for the coefficient-$K$ test is $(1-q)/q\le K/(\mathrm e^2(d+2)^2)$, using the actual degree factor in the tilted evaluation. This is still a size-dependent interval. In the partition test, $d=2(r(X)+\nu(Y))+1$ suffices for either constant $K=2,4$ when $(1-q)/q\le K/(\mathrm e^2(d+2)^2)$.

## Proofs and computations for this entry

The stronger constant $4-q$ holds for every placement of the three terminals on partial 2-trees, with two-terminal substitutions allowed. A further calculation covers split queries on four arms meeting at the same boundary edge or at adjacent triangles, in the configurations specified in the crossing argument.

[Three-terminal inequalities and two connectivity tests on partial 2-trees](Width-two.md) / [PDF](Width-two.pdf) / [TeX](Width-two.tex)

[width_two.py](width_two.py) / [Output](width_two.txt)  
[unpacked.py](unpacked.py) / [Output](unpacked.txt)  

[A smaller cone when two terminals lie on a completion edge](Arms.md) / [PDF](Arms.pdf) / [TeX](Arms.tex)


[Connectivity comparisons when a separator splits both queries](Crossing.md) / [PDF](Crossing.pdf) / [TeX](Crossing.tex)

[crossing.py](crossing.py) / [Output](crossing.txt)  

[Eliminating a marked vertex with two neighbors](Ear.md) / [PDF](Ear.pdf) / [TeX](Ear.tex)

[ear_check.py](ear_check.py) / [Output](ear_check.txt)  

The primary verification uses the Python standard library. The second implementation uses NumPy for explicit integer coefficient arrays.

## Setting

Which interface, graph size and activity restrictions imply nonnegative connectivity covariance? The sign question is distinct from bounds on its ratio to an exact crossing probability.

## Random-cluster connectivity

An open edge set $A$ on a finite multigraph has mass $q^{k(A)}\prod_{e\in A}z_e$ with $0<q<1$, $z_e\ge0$, and isolated vertices counted. Let $Z$ normalize the law. Test $X=[0\sim1]$ and $U=[2\sim3]$ with means $x,u$ and covariance $c$. Write $I$ for the indicator of either exact two-block crossing, $02$ with $13$ or $03$ with $12$. Put $p=\mathbb E I$, $h=1-q$, $b=1/q=1+t$. The all-connected partition contributes zero to $I$. The two-sided targets are

$$
p\max(x,u)\le c,\qquad hc\le p(2-h\max(x,u)).
$$

For $p>0$ these are precisely $\lvert R\rvert\le1-h\max(x,u)$ for $R=1-hc/p$. Treat each choice of marginal $x$ or $u$ separately. Since $p,h$ are nonnegative, imposing both choices is equivalent to the displayed maximum bounds. For each choice multiplying the slacks by $Z^2$ gives polynomials of degree at most two in each activity. The maximum itself is generally only piecewise polynomial after clearing denominators. Coefficient nonnegativity for both choices is sufficient for the evaluation claim. The unrestricted conjecture asks for the sign of $c$.

On a tree, edges are independent with opening probabilities $z_e/(q+z_e)$ by counting components. On the path $2,0,1,3$ with probabilities $a,b_0,d$, the covariance is $ad b_0(1-b_0)$, the crossing probability $ad(1-b_0)$ and the larger marginal $b_0$. This proves sharpness of one as a putative uniform lower multiplier. If there are no two disjoint paths between the two sets of terminals, Menger gives a separator of at most one point, possibly a terminal. After removing the separator, no remaining component meets both sets. Edges split into pieces sharing only the separator. The mass factorizes up to a fixed power of $q$ and the two events use disjoint groups of pieces. Thus their covariance vanishes.

## Composition and coefficient tests

For a two-terminal replacement with isolated-network masses $S$ for separation and $T$ for connection, attachment multiplies weights by $S/q^2$ and inserts a virtual edge of activity $qT/S$. Indeed separation removes two components on identification. Connection removes one when the host is already connected at the terminals and two otherwise. Parallel bundles have effective activity $\prod(1+z_e)-1$ by summing nonempty configurations.

Glue two blocks on a pair of vertices tested in both. Denote their interface probabilities by $u,v$, their exterior probabilities by $x,y$, their crossing probabilities by $p_1,p_2$ and their covariances by $c_1,c_2$. Put $K=1-huv$, $D_i=p_i-hc_i$. Under the product law the gluing density is $(1-hUV)/K$ for interface indicators $U,V$. The new first event is $X+I_1 V$ and the second $Y+I_2 U$. Here crossing in a block means the exterior components are distinct and each touches one interface vertex. This also shows that the new exact crossing requires both old crossings. Consequently

$$
x'=x+vD_1/K,\quad y'=y+uD_2/K,\quad p'=p_1p_2/K .
$$

For the product event multiply the two indicator formulas, using $I_1U=I_2V=0$. Its expectation after gluing, times $K$, is

$$
xy-h(xu+c_1)(yv+c_2)+p_1(yv+c_2)+p_2(xu+c_1).
$$

Subtract the product of the marginals to obtain $K^2(p'-hc')=D_1D_2$. Thus $R'=R_1R_2/K$ where defined. Under both local ratio bounds $\lvert R_i\rvert\le K$, hence $\lvert R'\rvert\le\min_i\lvert R_i\rvert$. For fixed $q<1$, if $\lvert R'\rvert\to1$ then $u,v\to0$. The stronger normalized comparison additionally needs a bound on the new exterior margins.

For a three-terminal restriction use the masses $A$ for separation, $B_i$ for the pair opposite $i$, $C$ for all joined, with the terminal component factors removed when using reduced coordinates. The algebraic tests use

$$
D=AC-\sum_{i<j}B_i B_j,\qquad
 F_i=B_i(A+\sum_{j\ne i} B_j+bC)-tD.
$$

An alternative numerical description conditions on roots separated, with probabilities $a_1,a_2$ that the mark reaches each root. Put $u_0=a_1+a_2$, and let $m_0$ be the hit probability after wiring the roots. The proposed family tests are $h(m_0^2-u_0^2)\le\gamma q a_1a_2$ and $m_0\le 2u_0/(1+h)$. For $\gamma\ge2$ the first is a norm inequality

$$
\left\|(\sqrt h\, m_0,\sqrt{\gamma q}\,(a_1-a_2)/2)\right\|_2
 \le\sqrt{h+\gamma q/4}\,u_0.
$$

This proves convex closure for fixed $q$ and hence the mixed bilinear inequality by Cauchy--Schwarz. It does not prove that every real network lies in the cone.

For an activity monomial, put every squared edge in both samples and assign each single edge to exactly one sample. With primes denoting the second sample let $g=(X-X')(U-U')$, $f_x=XI'+X'I$, $f_u=UI'+U'I$. Symmetrization gives twice the lower and upper coefficient scores for $a=x,u$, after clearing common factors,

$$
b^d(g-f_a),\qquad b^d(2b(I+I')-t(g+f_a)),
 \qquad d=2n-2-k(A)-k(A').
$$

These are summed over the colors. The exponent can be negative on small supports and must be handled before a claim about polynomial coefficients. In a fixed eleven-vertex enumeration with the indicated clearing power it can instead be shifted to $22-k(A)-k(A')$. Unmarked components must be counted.

## Scale separation and a sparse limit

For $m$ ordinary edges put $w=z/q$, $c_0=q^5/4$, $\lambda=c_0^{m+1}q^{4m}/(6\cdot8^m)$ and $\delta_0=1$, $\delta_{j+1}=\lambda\delta_j^{5m}$. Call an edge free if $\min(w,w^{-1})>\delta_{m+1}$. Among $m+1$ intervals $(\delta_{j+1},\delta_j]$ one is empty. With $a=\delta_j$ the remaining coordinates are either interior or at most $\epsilon=\lambda a^{5m}$ after inversion of large ones. The proposed leading estimate $L_0=c_0^{m+1}q^{4m}a^{3m}/2^m$ and coefficient norm bound $3\cdot4^m a^{-2m}$ satisfy the exact identity $3\cdot4^m a^{-2m}\epsilon=L_0/2$. This controls terms with an extra small factor once the leading estimates are supplied for every minimal support. The structural reduction and finite core coverage are independent requirements.

At activity $c_d/d$ on a simple graph of maximum degree $d$, the conditional open probability is at most $s_d=c_d/(qd+c_d)$. Sequential coupling dominates exploration by independent bond percolation at $s_d$. For a fixed pair the number of paths of length $j$ is at most $d^{j-1}$. Thus paths up to any fixed length $l$ have total probability $O_l(1/d)$ when $\limsup c_d\le q$. A longer shortest path forces exploration to depth $l$, bounded by survival of a branching process with offspring $\operatorname{Bin}(d,s_d)$. For fixed $l$ the limit superior is at most survival to $l$ for Poisson mean one, by iterating the generating function. This tends to zero with $l$. The proof is uniform in graph size.

If partitions are independently thinned by retaining each vertex with probability $\theta$ and detaching all others, each marked connection needs two retentions and the joint event needs four. For distinct terminals covariance is multiplied by $\theta^4$. A total variation discrepancy $\epsilon$ changes each event probability by at most $\epsilon$ and the covariance by at most $3\epsilon$. This proves the sign-transfer implication conditional on an appropriate construction.

## Three-terminal tests and their exact range

Use roots $i,j$, mark $v$, and $h=1-q$. Let $r_0$ be the probability that the roots connect, $t_0$ the probability of a single terminal block, and $a,b$ the probabilities of reaching the individual roots from the mark conditional on root separation. Locally $b$ denotes the second probability. Put $u=a+b$, let $m$ be the hit probability after wiring the roots and put

$$
z=(m-u)/q,\qquad g=a-hz,\qquad k=b-hz .
$$

We use two inputs from the cited work on the random-cluster model below one. Wiring the target set cannot improve the probability of hitting it. Also two edges sharing a vertex have nonpositive covariance. These are target and incident-edge statements only.

**One network.** 
Identification tilts by $1-h{\bf1}_{i\sim j}$ apart from a constant. Thus

$$
m=\frac{(1-r_0)u+qt_0}{1-hr_0},\qquad z=\frac{t_0-r_0u}{1-hr_0}.
$$

The difference between unwired and wired hit probabilities is $h(1-r_0)z$, hence $z\ge0$. For $x=\Pr(i\sim v)$ we have $x=(1-r_0)a+t_0=m-(1-r_0)k$. Insert a probe from $i$ to $v$. Its odds equal its activity times $(1-hx)/q$. Increasing the activity between the roots cannot increase these odds by the incident-edge inequality, since differentiation with respect to log activity gives covariance for the probe probability. Passing to infinite activity gives $m\ge x$, hence $k\ge0$ and symmetrically $g\ge0$. In particular $hz\le\min(a,b)$ and $u\le m<1$, using the empty configuration for strictness with finite activities.

Repeat the target comparison with target $\{i,v\}$ and mark $j$. It gives $t_0(1-x)\ge x((1-r_0)b+r_0-t_0)$, or $x(1-b)\ge a$ after dividing by $1-r_0$. Put $\lambda=(1-r_0)/(1-hr_0)$ and $e=(r_0-t_0)/(1-hr_0)$. Dividing $x(1-b)-a$ by $1-hr_0$ gives $z-\lambda ab+eb$. Exchanging the roots proves

$$
z\ge\lambda ab-e\min(a,b).
$$

**Two networks.** 
Identify just the two roots. Use suffixes for inputs and write $r,s,J$ for root connection, mark connection and their intersection probabilities after gluing. Write $C=J-rs$. Put

$$
T=a_1b_2+b_1a_2,\quad N=a_1a_2+b_1b_2,\quad U=u_1u_2=T+N,\quad W=m_1m_2 .
$$

Given separation the sides are independent. After wiring they meet at just one point. When both root pairs connect before gluing, the relative product weight is multiplied by $q$, giving $1-r=(1-r_1)(1-r_2)/(1-hr_1r_2)$. Consequently

$$
\begin{aligned}
 p&=(1-r)T,&s&=J+(1-r)N,\\
 (1-hr)W&=(1-r)U+qJ,& (1-r)/(1-hr)&=\lambda_1\lambda_2,\\
 C&=(1-r)\{rT+(1-hr)(W-U)/q\}. &&
 \end{aligned}
$$

This gives $C\ge rp$. To obtain $C\ge sp$, keep configurations where exactly one side joins its roots but misses its mark. These give $(r-J)/(1-hr)\ge e_1\lambda_2+e_2\lambda_1$. Since $T\ge u_2\min(a_1,b_1)$, we have

$$
u_2z_1+Te_1\lambda_2
 \ge\lambda_2u_2(z_1+e_1\min(a_1,b_1))
 \ge\lambda_1\lambda_2(a_2^2+b_2^2)a_1b_1 .
$$

Add the exchanged inequality. The sum on the right is $\lambda_1\lambda_2 TN$. On the left use $(W-U)/q=u_2z_1+u_1z_2+qz_1z_2$. This gives $(1-hr)(W-U)/q+T(r-J)\ge(1-r)TN$, as required.

**Which upper bound matters.** 
When $T=0$ either one side has $m=u=0$ or both vectors occupy the same axis with $z_i=0$. Thus $C=p=0$. Otherwise put $\theta=h(W-U)/(qT)$, so $hC/p=hr+(1-hr)\theta$. For $s\le r$ the upper target is exactly $\theta\le2$. If $s>r$, the target holds automatically. Indeed $1-m_i=\lambda_i(1-u_i)+qe_i$ gives

$$
\frac{r-J}{1-r}=\frac1q\left(\frac{1-W}{\lambda_1\lambda_2}-(1-U)\right)
 \ge\frac{z_1(1-u_2)}{1-m_1}+\frac{z_2(1-u_1)}{1-m_2}
 \ge2\sqrt{z_1z_2}.
$$

For the first inequality substitute $\lambda_i\le(1-m_i)/(1-u_i)$ and use $(1-W)/((1-m_1)(1-m_2))=1/(1-m_1)+1/(1-m_2)-1$. Put $d_i=hz_i/u_i$, $v_i=(a_i-b_i)/u_i$, $l=\sqrt{d_1d_2}$, $\tau=1-v_1v_2=2T/U$. Since $|v_i|\le1-2d_i$ and $d_i\le1/2$,

$$
\tau\ge2(d_1+d_2-2l^2)\ge4l(1-l)\ge2l,\qquad
 \theta=\frac{2(d_1+d_2+ql^2/h)}{\tau}\le1+(1+1/h)l .
$$

Now $0<(s-r)/(1-r)\le U-2\sqrt U l/h$ implies $l<h/2$ and $(s-r)/(1-hr)\le1-2l/h$. Therefore $2-\theta-h(s-r)/(1-hr)\ge q(1-l/h)>q/2$.

For the pairing of root $i$ with the first mark and $j$ with the second, write $x=m_1-(1-r)k_1$, $y=m_2-(1-r)g_2$. Directly $p'=(1-r)b_1a_2$ and $C'=J+(1-r)a_1b_2-xy$. Substitution gives

$$
p'-hC'=(1-r)(1-hr)k_1g_2 .
$$

This is nonnegative. Treat the second network as a root edge in the first. This leaves $a,b,m$ unchanged and gives $(1-hx)b_1-(1-hr)k_1=h(x(1-b_1)-a_1)\ge0$. With $g_2\le a_2$ this gives $C'\ge xp'$. Exchange sides for $y$ and exchange marks for the last pairing.

**The coefficient-four obstruction.** 
For $\gamma\ge2$ put $E_\gamma(a,b)=hu^2+\gamma qab$, $F_\gamma=\sqrt{E_\gamma/h}$ and $H_\gamma=hU+\gamma qT/2$. Direct expansion gives

$$
H_\gamma^2-E_\gamma(a_1,b_1)E_\gamma(a_2,b_2)
   =\tfrac{\gamma q}{4}(4h+\gamma q)(a_1b_2-b_1a_2)^2.
$$

Thus $F_\gamma$ is superadditive on the quadrant by expanding the square of the sum. If each $m_i\le F_\gamma(a_i,b_i)$, then $hW\le H_\gamma$, and taking identical copies proves necessity for this family bound. For $\gamma=4$ this is exactly $\theta\le2$ for $T>0$. The preceding strict bound when $s>r$ deals with the other marginal. Writing $D=h(\gamma-2)$, $E=h[1+(3-\gamma)h]$ gives

$$
E_\gamma(a,b)-hm^2=qQ_\gamma,\qquad Q_\gamma=\gamma gk+D(g+k)z-Ez^2 .
$$

In particular $Q_{3+1/h}\ge0$. A failure at four requires

$$
z>0,\qquad g+k<qz/2,\qquad 4gk<hz(qz-2g-2k).
$$

Equivalently for $z>0$, $(1+2g/(hz))(1+2k/(hz))<1/h$. Thus a smaller region suffices for a self-pair search than the complement of $g+k\ge qz$. For a pair with second triple $G,K,Z$, the exact mixed slack is

$$
2T-h(W-U)/q=2(gK+kG)+h\{(g+k)Z+(G+K)z-qzZ\}.
$$

Hence one side with $g+k\ge qz$ suffices for arbitrary partners. The condition is necessary against all abstract nonnegative partners by setting $G=K=0$ and taking $Z$ small and positive. Realizability of that partner is a different question.

### Composition rules for the two sufficient tests

Write $\mathcal S$ for $g+k\ge qz$, equivalent to $u\ge(1+h)m/2$. First identify the roots and the mark, respecting labels, in both networks. Set $v_i=(a_i,b_i)$ and

$$
\begin{aligned}
 B&=hU+qT,& D_0&=1-hW,\\
 V&=(1-u_2)v_1+(1-u_1)v_2,& R&=V+q(a_1a_2,b_1b_2).
 \end{aligned}
$$

The output vector is $R/(1-B)$ and the wired probability is $M=(m_1+m_2-(1+h)W)/D_0$. Indeed, given root separation, opposite attachments are forbidden and equal attachments reweighted by $q$. Under wiring, two hits are reweighted by $q$. In particular $1-M=(1-m_1)(1-m_2)/D_0$. These parallel rules use the construction discussed by Liu and Peng.

Let $P=(1-u_2)m_1+(1-u_1)m_2$ and $Z_0=B-hW$. Expansion gives

$$
P+qN-(1-B)M=(m_1-u_1)(m_2-u_2)-(1-M)Z_0 .
$$

Under the two quadratic tests $F_\gamma(R)\ge F_\gamma(V)+qN\ge P+qN$, proving closure if $Z_0\le0$. Otherwise expansion of the quadratic with $H_\gamma\ge B$ gives

$$
h(F_\gamma(V)^2-P^2)\ge2(1-u_1)(1-u_2)Z_0.
$$

Since $hm_i\le u_i$, $hP\le u_1+u_2-2U\le1-U\le1-B=D_0-Z_0$. Thus $h(2P+(1-M)Z_0)\le2D_0$ and $D_0(1-M)\le(1-u_1)(1-u_2)$. Comparing squares gives $F_\gamma(V)\ge P+(1-M)Z_0$, proving the quadratic closure.

For $\mathcal S$ fix $x=m_1$, $y=m_2$ and set $c=(1+h)/2$. Thus $cx\le u_1\le x$ and $cy\le u_2\le y$. Write $d_i=h(m_i-u_i)/q=hz_i$. The incident-edge bounds give $d_i\le\min(a_i,b_i)$. Subtracting $d_i$ from both attachment probabilities on side $i$ gives
$$
 N\ge d_1u_2+d_2u_1-2d_1d_2,\qquad
 B=U-qN\le B_*=U-q(d_1u_2+d_2u_1-2d_1d_2)\le U<1 .
$$
The last estimate holds on the entire rectangle since $2d_i\le u_i$ there. The output sum $1-(1-u_1)(1-u_2)/(1-B)$ decreases with $B$. It therefore suffices to show
$$
 (u_1+u_2-U-B_*)(1-hxy)-c(x+y-2cxy)(1-B_*)\ge0 .
$$
This polynomial is affine in each of $u_1,u_2$ separately, so it suffices to check the corners $u_1=\alpha x$, $u_2=\beta y$ with $\alpha,\beta\in\{c,1\}$. Write $B_*=wxy$ there. The expression to check is
$$
 F=(\alpha x+\beta y-(\alpha\beta+w)xy)(1-hxy)
   -c(x+y-2cxy)(1-wxy).
$$

For $\alpha=\beta=1$ we have $w=1$ and
$$
 \begin{aligned}
 F&=(1-c)\{(1-xy)(1-hxy)-(1-x)(1-y)(1+xy)\}\\
  &\ge (1-c)\{(x+y)(1+xy)-4xy\}\ge0 ,
 \end{aligned}
$$
by the arithmetic-geometric mean inequality.

For $\alpha=\beta=c$ we have $w=(1+3h^2)/4$. Expansion gives
$$
 F=xy\left\{\frac{hq}{2}(1-x)(1-y)
 +\frac{q^2(1+3h)}8\big(x(1-y)+y(1-x)+qxy\big)\right\}\ge0.
$$

For $\alpha=c$, $\beta=1$ we have $w=(1+h^2)/2$ and
$$
 F=y\left\{(1-y)\frac q2(1-x+qcx^2)
       +y(1-c)(1-wx)(1-hx)\right\}\ge0 .
$$
Exchanging the two sides gives the last corner. This proves the output sum is at least $cM$ and establishes parallel closure.

**Oriented series operation.** 
The left roots are $i,j$ with mark $v$. The right roots are $i,v$ with mark $w$. The output is $i,j$ with mark $w$. First absorb the right root connection into the left as an edge of effective activity $qs_0/(1-s_0)$ for right root probability $s_0$. Write $G,K,Z$ for this adjusted left triple, $\beta=K+hZ$, $M=G+K+(1+h)Z$, and $g,k,z$ for the right triple. Then, with $A=(1+h)(1-\beta)$, the oriented update of Peng is

$$
g'=g+Gk+Az,\qquad k'=Kk,\qquad z'=Zk+\beta z.
$$

Indeed if the output root separation probability is $w_0$, the $i,v$ separation probabilities before and after wiring the output roots are $1-M+w_0K$ and $1-M$. The difference of the two $i,w$ probabilities is $w_0Kk$, proving the middle equation. With the output roots separated, reaching $j$ from $w$ requires the attachment through $v$, giving $k'+hz'=\beta(k+hz)$. The first equation follows from $m'=m-(1-M)k$.

Set $L=\gamma\beta(1-\beta)-2hZ$. Substitution gives

$$
L=Q_\gamma(G,K,Z)+(1-M)(\gamma\beta-2hZ)+q(\gamma\beta-hZ)Z .
$$

It is nonnegative when the adjusted left test holds. Suppressing the subscript on $Q$, expansion gives

$$
\begin{aligned}
 Q(g',k',z')={}&KQ(g,k,z)+k^2Q(G,K,Z)+DZg(k+hz)+P_1kz+P_2z^2,\\
 \gamma P_1={}&(\gamma+2h)L+\gamma DG\beta+h^2(\gamma-2)(\gamma-2+\gamma\beta)Z,\\
 \gamma P_2={}&(D(1+h)+E)L+h^2(\gamma-2)(1+(\gamma-1)h)Z .
 \end{aligned}
$$

Since $D(1+h)+E=h(\gamma-1+h)$, closure follows even for $E<0$. For $\mathcal S$ the new slack is $g+(G+K-qZ)k+(1+h-2\beta)z$. Here $0\le G+K-qZ=M-2Z\le1$. The first two terms are at least $q(G+K-qZ)z$, and $q(G+K-qZ)+1+h-2\beta=(1+h)(1-M)+2G+2hZ\ge0$.

For a fixed adjusted left side and arbitrary abstract right inputs use the three rays of the nonnegative orthant, since the feasible output cone is convex. The second ray imposes the left test and the first is automatic. The last ray maps to $(A,0,\beta)$, giving the additional condition $\beta\le(\gamma-2)(1+h)/(\gamma-1+h)$ for the quadratic test or $\beta\le(1+h)/2$ for $\mathcal S$. These are tests of a fixed linear map. If the left piece simply extends a root with connection probability $s$ and the right root probability is $r_0$, the adjusted left piece is two independent effective edges. Its $\beta=s(1-r_0)/(1-sr_0)\le s$. Each single edge with an isolated third vertex has $z=0$, so parallel closure gives both left tests. Converting $s$ to $qs/(1-s)$ gives sufficient ceilings $2(1+h)$ for four and $1+h$ for $\mathcal S$. Finally an edge of activity $\omega$ added directly to a mark and its first root gives $1-u'=(1-u)/(1+\omega(a+(1-u)/q))\le q/(q+\omega)$ by conditioning on root separation. This proves the opposite, lower activity threshold for that operation.

**Completing the two-port bound.** 
For the margin formula reported by Dash-bee in board message 2701165, put $w_1=xu+c_1$, $n_1=1-x-u+w_1-p_1$, $M_{1x}=p_1(1-hx)$ and $M_{2v}=p_2(1-hv)$. Then

$$
K^2p'(1-hx')=M_{1x}M_{2v}+hp_1p_2v\{n_1+q(x-w_1)\}.
$$

Indeed substituting $p',x'$ and $D_1=p_1-h(w_1-xu)$ gives the displayed identity. The remainder is nonnegative since $n_1$ is the mass of neither event excluding the two exact crossings. As $K^2|p'-hc'|=|D_1D_2|$, the two local bounds imply the $x'$ bound. Interchange blocks for $y'$. This justifies chain closure without dropping the changing exterior marginals.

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

## The finite core and the mixed boundary argument

Use $u,v$ for the marginals, $C$ for covariance, $p$ for exact crossing and $R=1-hC/p$ when $p>0$. The following argument identifies two dependencies of the boundary claim. The incident case uses the cited target and adjacent-edge comparisons. The small graph case uses the finite four-terminal calculation through nine vertices. Both are needed in addition to the ten- and eleven-vertex enumeration.

**Free weights and an essential subproblem.** 
Scale ordinary weights by $w_i=z_i/q$. The equivalent law has mass $q^{|A|-r(A)}w_A$ with graphic rank $r$. Use the thresholds from the scale-separation section and a vacant interval $(\epsilon,a]$. The elements with $\min(w_i,1/w_i)>a$ are the interior parameters. For the others the designated operations are weak deletion ($w_i\le\epsilon$) and strong contraction ($1/w_i\le\epsilon$). Suppose first there is a common cycle of the two additional test edges and every designated operation destroys all such cycles. Then every crossing must include every weak element and omit every strong one, since a violation gives a crossing surviving the corresponding operation. We seek

$$
|R|\le1-h\max(u,v),\qquad
 (1-|R|)/h\ge q^m\prod_{i\ {\rm not\ weak}}\frac{z_i}{1+z_i}
$$

with the second inequality required only if a test is reachable using ordinary edges. In the presence of a common cycle one test is reachable exactly when both are. The two paths obtained by removing the tests connect the pairs of endpoints crosswise. The conditional opening probability of an actual edge is at least $z_i/(1+z_i)$, giving the indicated product as a lower bound on simultaneous opening of the nonweak edges.

If the probes are parallel $R=1-hu$. For $AB,AD$ let $T$ denote the all-connected probability. Hitting $\{A,B\}$ from $D$ has probability $v+p$ so the target comparison gives

$$
v+p\ge(v+p-hT)/(1-hu),\quad\text{hence}\quad C=T-uv\ge up .
$$

Exchange probes for $vp$. The incident-edge inequality gives $R\ge0$ by inserting the two probes. A three-edge cycle with two formal edges has neither probe reachable. A parallel triple with one actual edge cannot have that edge designated weak. These observations also handle the small base cases of the induction.

**Separation into pieces.** 
Restrict to the doubly connected block containing both tests. Other blocks contain no essential edges and removing them only increases the desired product bound. In a simple three-vertex-connected augmented block each ordinary edge may be deleted or contracted while retaining a common cycle. Indeed after removing another vertex the original graph is still doubly connected, and deleting the edge leaves it connected. On contracting the edge, removing its merged vertex amounts to removing two original vertices. Removing any other vertex preserves connectivity and no probe becomes a loop. Thus such a block has only interior parameters. If at most nine vertices meet interior edges, all vertices of the block are accounted for by minimum degree three. With at most fifteen actual edges, $3n\le2(15+2)$, giving $n\le11$. The core estimates below give the first bound, and opening all actual edges gives the second.

Otherwise split at two vertices with two or more edges per side and an interface path on each side. Parallel edges can form one side. When splitting at a separating pair, every component away from it touches both vertices by double connectivity. If the tests are on different sides, the earlier two-port calculation applies. Essentiality passes to each side since a remaining local crossing can be combined with a crossing on the other side. For the normalizer $K=1-hv_Lu_B$ the formula $R=R_LR_B/K$ and the nonnegative remainder in the two-port bound prove the first inequality. Both $|R_L|,|R_B|\le K$, so the result has modulus at most either. If the combined tests are reachable, some side has a reachable local test, since borrowing the other side requires a path through its interface. Apply the second estimate on that side. Its ordinary count is at most $m$ and missing factors are at most one.

If both probes are on one side replace the other by an edge with activity $q\alpha/(1-\alpha)$ for its original interface probability $\alpha$. Left operations commute with the replacement at the level of deletion and contraction. A remote essential weak edge forces the replacement to be essential weak by deleting the whole remote piece. An essential strong edge forces essential strong by contracting it. Both types cannot occur since they would impose incompatible conditions on a crossing. If neither occurs, the replacement is interior and uses only existing endpoint vertices. A remote essential strong edge must directly join the two interface vertices, since otherwise its contraction leaves an interface path. Thus whenever the replacement is nonweak there is a remote path using no weak edge. Its factor is

$$
\frac{q\alpha}{1-h\alpha}\ge q
                \prod_{i\ {\rm remote,\ not\ weak}}\frac{z_i}{1+z_i}.
$$

The reduction of at least one edge pays for this extra $q$. If the replacement is weak its factor is absent. This completes the module induction subject to the finite core inputs.

**The two larger core sizes.** 
Keep at most fifteen actual edges on at most eleven vertices with four distinct marked vertices and impose

$$
\sum_{j=0}^3(2-d_j)_+\le2(15-r)
$$

for actual degrees $d_j$ and actual edge count $r$. The augmented core satisfies the condition. Each removed edge costs at most two in the deficit. In a fixed monomial delete absent edges and contract doubled edges meeting an unmarked vertex. This does not identify two marks. Remove loops and combine parallel edges by the nonnegative substitutions already given. An unmarked isolated vertex or leaf contributes $q$ or $q+d$ respectively to the normalizer. Suppressing a degree-two vertex with incident activities $d,e$ gives activity $de/(q+d+e)$ and multiplier $q+d+e$ by summing over the two incident edges. For degree $j$ in the replacement edge the cleared factor is $(de)^j(q+d+e)^{2-j}$, nonnegative for $j\le2$. Each operation preserves the degree budget, and reduces the size or the number of edges.

For $s=6,7$ remaining interior vertices all interior degrees are at least three and every edge incident to them has exponent one. Write $k$ for their internal edge count and $l$ for their attachments. The degree budget after removing mark-to-mark edges gives $3s\le2k+l\le22$ and $3s-15\le k\le11$. Sort interior graphs by degree, quotient by degree-preserving permutations and filter by these budgets. This gives 138 and 245 interior types respectively. Assign marked neighbor sets and minimize lexicographically under the interior automorphism group and the eight permutations preserving the pair system. For each representative assign exponents zero through two to the six possible marked edges, retaining the budget. The following counts list representatives and surviving patterns.

$$
\begin{array}{c|rr|rr}
 k+l& s=6&\text{patterns}&s=7&\text{patterns}\\ \hline
9&2&1458&0&0\\10&23&15295&0&0\\11&381&147469&8&2280\\
12&4439&598683&198&13998\\13&31649&922663&2387&34943\\
14&105890&475620&9603&27947\\15&64966&64966&5446&5446\\ \hline
\text{total}&207350&2226154&17642&84614
\end{array}
$$

An independent labeled count groups degree frequencies and recurses on marked neighbor sets. It agrees with the stabilizer expansion, giving 1581554014 labeled configurations before marked edges and 12029744178 labeled exponent patterns afterwards.

In the symmetrized formula take $b=1/q=1+t$, $d=22-k_{\rm red}-k_{\rm blue}$, a nonnegative exponent here. For the two marginal choices the sums compute the coefficients of $2b^{22}Z^2(C-ap)$ and $2b^{23}Z^2(2p-h(C+ap))$ with $a=u,v$. One computation assigns complementary colors to all incident edges. Store the two marked partitions and the sum of numbers of unmarked components. Then add direct-edge contributions, combining color swaps. The two sizes visit 4498135040 incident subsets in total. The other computation uses reversible component unions and six equivalence bits on marks. It does not combine color swaps. For the first marginal it directly adds

$$
2b^d X(Y-Y'-I'),\qquad 2b^d\{2bI-tX(Y-Y'+I')\},
$$

and exchanges $X,Y$ for the other. Expand initially in $b$, then use the triangular binomial expansion to powers of $t$. The four arrays of length 24 agree in all 221833728 integer positions. The maximum is 1241790880 and no negative coefficient occurs. A bound of $8\cdot2^{15}\binom{23}{11}$ per position fits signed 64-bit arithmetic. Both procedures use the same representative generator. This calculation overlaps the cited cycle-rank-six report for connected cores on at least ten vertices, without checking that entire report.

**Passing from essential pieces to small perturbations.** 
For the original coefficient numerator $N=Z^2 C$ use the nullity normalization and divide $N$ and $P=Z^2p$ by the square of the product of the strong $w_i$. Expand only in the small exterior coordinates $x_i=w_i$ for weak and $x_i=1/w_i$ for strong. On restricting to an exterior subset $J$, the discarded weak edges are deleted and discarded strong edges $T$ contracted, with a factor $q^{2(|T|-r(T))}$. Call $J$ admissible if the two probes retain a common cycle and both connections are reachable. Otherwise the restriction of $N$ vanishes by block separation or a constant indicator. Every nonzero term of $N$ therefore contains a minimal admissible $J$ in its support. This does not apply to $P$. With queries $01,23$ and ordinary edges $02,13$ only, neither query can connect, but opening both edges gives a crossing.

If deleting a retained weak edge keeps the common cycle but loses reachability, both connection polynomials contain this variable. Their product has no linear term in it. In $Z Z_{XY}$ take one all-open and one all-closed sample within the minor. Their exterior monomial is exactly $x_J$ and their contribution is at least $q^{2m}a^{2m}$. All contributions of this product are nonnegative. Otherwise every designation is essential since contraction preserves reachability. The two restricted polynomials both contain $x_J$. A crossing paired with a sample taking precisely the retained strong edges gives coefficient at least $q^{2m}a^{2m}$ in the normalized $P$. The ratio after dividing by $x_J$ and sending the remaining exterior variables to zero is at least $q^m(qa/2)^m$ by the product estimate, since each nonweak $w_i\ge a$ and $qa/(1+qa)\ge qa/2$. Thus the coefficient in normalized $N$ is at least $L_0$ of the scale-separation argument in either case. There are at most $4^m$ ordered sample pairs with absolute total coefficient sum at most $3\cdot4^m a^{-2m}$. Assign each higher term to one contained minimal admissible support and charge its additional factor at most $\epsilon$. The exact identity for $L_0/2$ proves strict positivity when the full support is admissible. This argument depends on the indicated small-core certificate. It does not cover arbitrarily many free edges.

## Regular bipartite realization

Let $H$ be a fixed connected loopless multigraph on $m\ge2$ vertices, and choose a spanning tree $F$. Uniformly over $0<a\le v\le b<\infty$ and $0\le q\le Q<\infty$, the joint law of the edge indicators of $H$ at common activity $v$ can be approximated in total variation with error $O(d^{-A})$ for any fixed $A>0$. The host can be simple, bipartite, $d$-regular, $d$-vertex-connected and of girth at least $g$, for any integer $g\ge4$ and every sufficiently large $d$, with

$$
\log |V(G)|\le (d/2)\log(1+b)+O_{H,a,b,Q,A}(g\log d).
$$

The injection on tree edges is induced by vertices and preserves the tree distances. The other edge indicators are read at distinct edges, whose endpoints can differ from the tree representatives. This is important when $H$ has short cycles. Tang and Zhang's degree completion at cut vertices is a different construction.

**Base blocks.** 
Let $h=\max(8,g+3,2m+4)$ and $N=d^{20h}$. Start with $d$ independent uniform perfect matchings between two sets of $N$ vertices. For a fixed set of size $s\le N$ with side sizes $x\le y$, a boundary below $ds/20$ requires at least $k=\lceil19ds/40\rceil$ internal edges and hence $x\ge19s/40$, $y\le21s/40$. Choosing the $k$ slots on the smaller side and using sampling without replacement gives probability at most

$$
\binom{dx}{k}(y/N)^k\le(20\mathrm e)^{ds/40}
 (21s/(40N))^{19ds/40}\le e^{-ds/5}(s/N)^{19ds/40}.
$$

Here $dx-k\le ds/40$ and $(\mathrm e dx/t)^t$ increases up to $dx$. Multiplying by $(2\mathrm e N/s)^s$ and summing over $s$ gives $o(1)$ uniformly in $h$.

Include parallel pairs as cycles of length two. Any prescribed $t\le2h$ edges with multiplicities occur with probability at most $(2d/N)^t$, by assigning matching labels and exposing one slot at a time. Thus the expected number of cycles shorter than $h$ is at most $\sum_{2\le t<h}(4d)^t$. With probability tending to one there are at most $(4d)^{2h}$. Two distinct short cycles meeting at a vertex contain two cycles sharing just one vertex or three internally disjoint paths between two vertices. In the second case take a segment of one cycle leaving and returning to the other. Both patterns have $t\le2h$ edges and $t-1$ vertices, with $O(h^3)$ length choices. Their total probability is $O(h^3(4d)^{2h}/N)=o(1)$.

Fix a realization with all three properties. For one edge $xy$ of each short cycle choose an auxiliary edge $uv$ at distance at least $h$ from all short cycles and the other auxiliary edges, with $x,u$ on the same side. A greedy choice works since the forbidden neighborhoods through radius $h+1$ have size $O(h(4d)^{2h}d^{h+1})=o(N)$. Replace $xy,uv$ simultaneously by $xv,uy$. From an auxiliary endpoint a segment of unchanged edges leading to another switch position must have length at least $h$, except for a return to its own auxiliary partner, which takes at least $h-1$ by the old girth there. All switch endpoints are distinct. Thus no short cycle is created and all the old ones are removed. The resulting simple graph has boundary at least $ds/25$ for $s\le N$ since at most one old incidence per vertex was lost.

In a copy remove $O_H(d)$ edges to free one slot on each side per edge. First remove up to $\Delta(H)$ edges at one center on the designated side. All further removals are disjoint and at distance at least $h$ from earlier ones, using the same neighborhood bound. Call each vertex with a free slot a port. Two different ports in the remaining block are at distance at least $h-2$, including endpoints of a deleted edge or neighbors of the same center, by restoring the omitted paths of length one or two and using the girth. With $D_0=\max(1,\Delta(H))$, minimum degree is at least $d-D_0$, and every $s$-set with $s\le N$ has boundary at least $ds/40$.

**Balancing the cycle.** 
Take a main block for every vertex, in cyclic order. Between consecutive main blocks insert $L-1$ intermediate blocks, making a strip of $L\ge2$ interfaces. For $m=2$ use separate strips in the two directions. Orient the tree from one color class to the other, orient remaining edges arbitrarily, and write $i_j,o_j$ for in- and outdegrees. Read each original edge from a left port to a right port. Tree edges in a block all use the same center. Use distinct noncentral ports for all other incidences. Set

$$
t_0=0,\quad t_j=t_{j-1}+i_j-o_j,\quad w=\lceil d/2\rceil,\quad
 A_j=\lceil(w+t_j)/2\rceil,\quad B_j=A_j-t_j .
$$

Then $t_m=0$. On every interface of strip $j$, use $A_j$ edges from the preceding left side to the subsequent right, and $B_j$ in the other orientation. Both counts are positive and $b_j=A_j+B_j$ is $w$ or $w+1$. Main block $j$ needs the same number of slots on each side since $o_j+B_{j-1}+A_j=i_j+A_{j-1}+B_j$ with cyclic indices. Intermediate blocks need $b_j$ on each side. Make precisely these deletions and join the slots, reserving noncentral ports for strips. All strip edges together are a matching. Even parallel original edges use distinct host edges. The result is simple, bipartite and regular.

The external edges form the tree and isolated edges. A cycle crossing blocks therefore contains a positive internal segment between distinct ports, of length at least $h-2$. An internal cycle has length at least $h$. A shortcut between centers would also require such a segment, impossible since tree distances are at most $m-1$.

**Deleting fewer than $d$ vertices.** 
In one block, a remaining component of size $s\le N$ has at most $d(d-1)$ boundary edges in the original block, giving $s\le40d$. Write $t$ for that boundary and $U$ for its external neighbors. Two vertices have at most one common neighbor by the girth. Cauchy--Schwarz on the numbers of incidences into the component gives

$$
d-1\ge |U|\ge\frac{t^2}{t+s(s-1)}\ge\frac{ds}{40^2\cdot41}.
$$

Hence $s$ is bounded absolutely. For $s\ge2$ we now get $|U|\ge s(d-D_0-s+1)-\binom s2>d-1$ by counting repeated neighbors. Two isolated vertices would need at least $2(d-D_0)-1>d-1$ deletions. There is thus one component larger than $N$ in each block, with at most one additional isolated vertex in the entire host.

Without an isolated vertex at most one interface can be cut, since its matching has at least $w$ edges and $2w\ge d$. This leaves the cycle connected. An isolated center has no strip edges. An isolated noncentral port requires all $d-1$ internal neighbors deleted, none of which is a port by separation. Thus it costs at most one strip edge. A nonport cannot be isolated. Any isolated vertex still has an external neighbor surviving in a large component, by its $d$ distinct neighbors in the host. This proves vertex connectivity $d$.

**A uniform strip bound.** 
A block is good if its ports communicate via open internal edges. Conditional opening probability of each edge is at least $\rho=a/(a+\max(1,Q))$ by the two possible odds $v,v/q$, with forced openings at $q=0$ when needed for connectedness. Conditioning also on connection of two specified vertices preserves this lower bound, since for fixed other edges the constraint is increasing. A bad block has a port in an open internal component with size $s\le N$. At a specified vertex at most $d^{2s-2}$ connected sets have this size, by a traversal of a spanning tree. Revealing the boundary edges gives the uniform failure estimate

$$
\epsilon_d=C_H d\sum_{s\ge1}d^{2s-2}(1-\rho)^{ds/40}
 =\exp(-\Omega(d)).
$$

Contract the ends of a strip separately. Write $A_*,B_*$ for its separated and connected masses with powers $q^{k-2}$ and $q^{k-1}$ respectively. Only components missing both ends count in these exponents. Hence replacing the strip with one edge of activity $B_*/A_*$ contributes the same factor $A_*$ for every outside state and preserves the terminal partition. The formula holds at zero by taking the constant terms. They are positive even at zero by using a spanning tree and cutting its terminal path. Under the law counted by $B_*$, both blocks at any specified interface are good with probability at least $1-2\epsilon_d$, treating contracted ends as good. For each such interface erase every open edge of that interface. This splits the terminal component into exactly two components containing the two terminals, because each side's ports communicate internally and traversal between sides requires the selected interface. The adjusted power of $q$ is unchanged. Every interface had an open edge before erasing. The image identifies the erased position uniquely as the only empty interface. Restoring an arbitrary nonempty subset there has total weight multiplier at most $(1+v)^{b_j}-1$. Counting all choices gives

$$
L(1-2\epsilon_d)B_*\le ((1+v)^{b_j}-1)A_*.
$$

This uses no union bound over the length. Condition on goodness of all main blocks at total variation cost at most $m\epsilon_d$. Their internal components disjoint from ports contribute common factors. Summing the strips out leaves $H$ with $m$ extra edges of activities at most $(1+b)^{w+1}/(L(1-2\epsilon_d))$. Closing them all recovers the desired law. The probability of any open extra edge is of the order of at most the displayed bound when it is small, by expanding the finite sum and using the contribution of a spanning tree of $H$ as uniform denominator. This also works for $q=0$. Take $L=\lceil d^A(1+b)^{w+1}\rceil$. The host has exactly $2NmL$ vertices, proving the stated estimate.

**Joint readout.** 
Conditioning on good main blocks and a lack of terminal connections across every added strip gives precisely the original edge law. On this event the partition read at the tree centers is a deterministic function of those same edge states. Thus the two conditioning costs already estimated also bound the joint total variation error on edge indicators and the observed partition, even when parallel edges carry separate labels.

## A reduction to neighbors of a single vertex

For fixed $0<q<1$ one can instead read the full connectivity partition of an arbitrary fixed finite positive-weight graph in the regular hosts. Here use common activity $v_d=200\log(d)/d$. Add a star with a new center and all original vertices as its leaves. Use the star as the spanning tree, with each star edge of activity $v_d$. Replace each original edge of activity $z$ by $\lceil\log(1+z)/\log(1+v_d)\rceil$ parallel copies, all of activity $v_d$. Their aggregate activity is $z+O_z(v_d)$. The star activities go to zero, and the finite partition sum at their zero values stays positive since $q>0$. Thus the induced partition on the original vertices converges in total variation to the prescribed law.

The star has fixed degree, all other port allocations are disjoint, and the total number of original copies is $O(d/\log d)$. Consequently $|t_j|=o(d)$ and the balancing and vertex deletion arguments are unchanged. With $\rho=v_d/(1+v_d)$ we have $(1-\rho)^{d/40}=d^{-5+o(1)}$, giving $\epsilon_d\le d^{-4+o(1)}$ in the initial block estimate. Choose $L=\lceil d^2(1+v_d)^{w+1}\rceil\le d^{102+o(1)}$. Each reduced extra cycle edge has activity $O(d^{-2})$ and conditional opening probability at most its activity divided by $q$. Thus closing the finitely many extra edges has vanishing cost without a growing-graph partition estimate. The port contraction preserves connectivity of all designated centers on the good main-block event. The size is $d^{O_H(g)}$.

In particular a negative witness for the two-pair connectivity inequality of the cited random-cluster problem would give witnesses with four neighbors of the star center, for all sufficiently large $d$ and arbitrary prescribed girth. The six graph distances between those neighbors are two by bipartiteness. Conversely these hosts are already among the graphs in the unrestricted question. Connectivity is tested in the entire graph. This is an equivalence for the sign question and gives no determination of the sign.

## Uniform estimates close to independent percolation

**Four terminals and arbitrary activities.** 
Let $m$ be the number of edges and $r=m-|V|+k(E)$ the cycle rank. Use the variables $X,U,c,p,h$ of the opening section. We claim

$$
0\le c,\qquad (1-q)c\le p
       \quad\text{if}\quad 0\le1-q\le\frac1{(r+1)2^m}.
$$

Here $q>0$ and the graph and its nonnegative activities are arbitrary. Both inequalities hold coefficient by coefficient after multiplication by $Z^2$ in this range. This concerns the covariance sign and the strengthened upper bound. The stronger lower estimate involving $\max(x,u)$ is a separate assertion.

**Two copies at a fixed monomial.** 
As in the two-copy approach, specify disjoint sets $D,S$ of doubled and single edges. All other edges are absent. Contract the components of $D$, carrying the terminal labels along, and retain the edges of $S$, including loops. Write $n'$ for the new vertex count, and $j(A)=|A|-n'+k(A)$ on this contracted graph. A split is specified by $A\subseteq S$ and $B=S\setminus A$. The component weight is

$$
q^{2n'-|S|}\,q^{j(A)+j(B)},\qquad 0\le j(A)+j(B)\le j(S)\le r .
$$

Indeed a spanning forest of $S$ leaves at most $j(S)$ extra edges in total, each contributing at most one to one of the two nullities. Contracting a forest in $D$ and deleting the remaining edges outside $S$ cannot increase cycle rank. The possibly negative common exponent presents no problem since $q>0$. Up to the common factor, the coefficient of $Z^2 c$ is

$$
C(q)=\sum_{A\subseteq S}q^{j(A)+j(B)}X(A)(U(A)-U(B)).
$$

For $Z^2p$ the summand after the weight is $I(A)$, the indicator of one of the two exact crossings.

**Why zeros at one persist.** 
Under uniform independent bits on $S$, $2^{-|S|}C(1)$ is the covariance of $X(A)$ with the increasing function $U(A)-U(B)$. It is nonnegative by the elementary product correlation inequality. One proof conditions on a bit and adds the conditional covariance to the covariance of the conditional means, inducting on the number of bits. If a bit is relevant to both connections, condition on that bit first. Each conditional mean then increases strictly, since every assignment of the other bits has positive probability. In this case $C(1)>0$.

Otherwise the two events depend on disjoint sets of edge blocks. Here is the structural detail needed for this implication. Decompose each connected component at cut vertices into maximal two-connected blocks and single bridges. Parallel pairs count as a block and loops may be put aside. A connection between distinct vertices in the same component is the conjunction of the required internal connections in the blocks along the unique route in the block and cut-vertex tree. Every edge in such a block is relevant. For a bridge this is direct. In a two-connected block subdivide the chosen edge and join the new vertex to the two distinct required endpoints by paths disjoint except at the new vertex. This follows by adding a sink adjacent to the endpoints and using the two-path form of Menger's theorem, since removing any one old vertex leaves access to the other endpoint. The two paths give a simple path through the chosen edge. A block of two parallel vertices is immediate. Concatenating these paths along the tree and retaining only the resulting simple path proves relevance. Disconnected or coincident pairs give constant events and need no blocks.

Nullity is additive over the blocks, since cycles lie in a single block and maximal forests there combine to a maximal forest. Thus the weight of a split factors over blocks, even for $q\ne1$. Complementing $A$ on all blocks determining $U$ preserves the weight and $X$ while reversing the difference $U(A)-U(B)$. It follows that $C(q)=0$ identically whenever $C(1)=0$.

**Strict coefficients.** 
Assume a common relevant edge exists. Then there is a split with $I(A)=1$. Indeed there must be two vertex-disjoint paths joining the first terminal pair as a set to the second terminal pair as a set. Zero-length paths are allowed for a shared vertex. Otherwise a separator of at most one vertex meets all paths between the two sets by Menger's theorem, allowing the separator to be an endpoint. After removing it, no component contains labels from both sets. Each simple path within the first pair uses only components containing a first-pair label and their incidences to the separator. The analogous statement for the second pair contradicts common relevance. Opening precisely the two disjoint paths gives the required split, hence the crossing coefficient after removal of the common factor is at least $q^r$.

Pair complementary splits. Each pair contributes the weight times
$(X(A)-X(B))(U(A)-U(B))\in\{-1,0,1\}$. Write $P,N$ for the positive and negative counts. Then $P-N=C(1)\ge1$ by integrality and $P+N\le2^{m-1}$. Therefore

$$
1-(1-q^r)2^{m-1}\le q^rP-N\le C(q)\le 2^{m-1}.
$$

In the claimed interval $1-q^r\le r(1-q)$ and $q^r\ge1-r(1-q)$, giving $C(q)>0$ and $(1-q)C(q)\le q^r$. This completes the coefficient proof. The program in `coefficient-band` groups the ordered edge sets independently on five vertices and checks both the zero polynomials and an endpoint comparison. It is a check of the argument on that graph.

**Removing the dependence on the number of edges at fixed cycle rank.** 
In a connected graph remove nonterminal leaves, summing their incident edge and discarding a common factor. Discard loops, combine parallel edges, and replace a nonterminal vertex of degree two on edges of activities $a,b$ with the edge of activity $ab/(q+a+b)$. Indeed summing the three states without a through connection gives $q+a+b$, while the through state has weight $ab$ before the outside component count. These operations preserve every terminal partition probability and do not increase cycle rank. In the resulting connected graph with at least two vertices at most four vertices can have degree less than three, and each has degree at least one. Thus $2m'\ge3n'-8$, and $m'=n'-1+r'$ gives $m'\le3r'+5$. Consequently it suffices that

$$
1-q\le ((r+1)2^{3r+5})^{-1},
$$

even for arbitrarily long subdivisions and unrestricted positive activities. This last statement is for evaluations. Series reduction need not preserve a coefficientwise assertion in the original variables. Neither interval is uniform as cycle rank grows.

### An inverse-polynomial interval for the three-terminal test

For three distinct terminals in an $n$-vertex graph of cycle rank $r$, put $d=2\min(n-1,r)+1$. The following argument uses the two finite-graph inputs on target wiring and incident edges stated in the three-terminal section. In the range

$$
0<1-q\le 1/(16d^4)
$$

the stronger coefficient-two inequality $hm^2\le h(a+b)^2+2qab$ holds for every choice of nonnegative activities. Here $m$ again denotes the wired hit probability. In particular coefficient four suffices in this range. The bound is uniform over graph size at a fixed cycle rank.

**Keeping the denominator positive.** 
Vary the cluster parameter $t\in(0,1)$, using either fixed activities or $t v_e/q$ so the requested activities $v_e$ are recovered at $t=q$. Write $N,A,B,C,D$ for the masses of complete separation, attachment only to the first root, attachment only to the second, connection of the roots alone and connection of all three. Divide all five by $t$ for fixed activities, or by $t^n$ for scaled activities. In the first convention every power is $k-1\le n-1$. In the second it is the nullity $|F|+k(F)-n\le r$ of the chosen edges $F$. Choose the smaller degree bound. The resulting polynomials have nonnegative coefficients. With

$$
S=N+A+B,\quad T=S+t(C+D),\qquad E=DN-C(A+B)
$$

the identities are $a=A/S$, $b=B/S$, $m=(A+B+tD)/T$, $z=E/(ST)$. All denominators are positive at positive $t$. The two inputs in this notation say

$$
0\le (1-t)E(t)\le A(t)T(t),\qquad
              (1-t)E(t)\le B(t)T(t).
$$

These follow respectively from $z\ge0$ and $(1-t)z\le\min(a,b)$, applied separately at each $t$, including when the activities vary. The three bounding polynomials have degree at most $d$.

**A derivative estimate.** 
Write $F=(1-t)E$ and let $P$ be either upper polynomial. On $[0,1]$ we have $0\le F\le P(1)$ by continuity and positivity of the coefficients of $P$. For $0<u\le1$,

$$
|F'(u)|\le d^2 P(1)/u .
$$

For a proof when $P(1)>0$ rescale $[0,u]$ to $[-1,1]$ and the value range to $[-1,1]$. Interpolate at $\cos(j\pi/d)$, $0\le j\le d$. The derivatives of the cardinal polynomials at one have signs $(-1)^j$. For $j>0$ differentiate the vanishing factor at one and count the negative denominator factors. For $j=0$ the logarithmic derivative is a sum of positive terms. The sum of the absolute derivatives is consequently the derivative at one of the interpolant with values $(-1)^j$. This is $\cos(d\arccos x)$, a degree $d$ polynomial by the cosine recurrence, with derivative $d^2$ at one. Rescaling proves the estimate. If $P(1)=0$, $F$ vanishes identically.

Since $F(1)=0$, integrating from $q$ to one gives $E(q)\le d^2P(1)/q$. As $P(q)\ge q^d P(1)$ this gives

$$
z\le K\min(a,b),\qquad K=d^2q^{-d-1}\le2d^2.
$$

Indeed $q^{d+1}\ge1-(d+1)/(16d^4)\ge1/2$. Using $m=a+b+qz$ and $(a+b)\min(a,b)\le2ab$ yields

$$
h(m^2-(a+b)^2)\le q ab\,h(4K+qK^2)
 \le q ab\,\frac{8d^2+4d^4}{16d^4}\le 2qab .
$$

No division by $a$ or $b$ is needed. The mixed inequality in the preceding three-terminal argument with $\gamma=2$ now gives $hW\le hU+qT$ for any two such networks in their common interval. Substitution gives $hC\le p$ for the two-root composition. This reduces the range requiring further study but leaves open the unrestricted coefficient-four assertion.

**Scope of sources.** 
The fixed OpenAI source cited in this study contains the incident-edge comparison under the label `lem:adjacent-rayleigh` and the lemma on wiring an unwired target. They are inputs to the last argument. The four-terminal coefficient proof above instead uses only the independent-bit inequality and the graph decomposition. For comparison, the notes by Liuning Peng discuss two-copy coefficients at independent percolation and attachment rules. The work by Steve and Remy Altes concerns specified trees of blocks. The restrictions in the two displayed intervals are part of the conclusions. No priority claim for these intervals is made.

## Bounds from the blocks used by both connections

The following refinement localizes the sufficient interval. It can be applied even when the cycle rank of the entire graph is arbitrarily large. The comparison propagated here is $0\le c$ and $hc\le p$. In particular it implies the stated upper bound $hc\le p(2-h\max(x,u))$. The stronger lower bound involving the marginals is not assumed.

#### Two local changes.

First delete any direct edge of either test. To see why an affirmative comparison survives reinsertion, add an edge of activity $z$ for $X$ and write $w=\mathbb E(XU)$ and $D=1+(z/q)(1-hx)$. Conditioning on its absence or presence gives

$$
 1-x'=(1-x)/D,\quad
 u'=\{u+(z/q)(u-hw+p)\}/D,\quad
 u'-w'=(u-w)/D,\quad p'=p/D .
$$

The additional term $p$ occurs because a new $U$ connection requires the two exact crossing components. Their indicators refer to the old configuration. Thus

$$
 D^2 c'=(1+z)c+(z/q)(1-x)p,\qquad
 D^2(p'-hc')=(1+z)(p-hc).
$$

The same calculation applies to $U$. The formulas permit coincident labels across the two tests, counting the crossing as an event, and a constant test can be treated directly.

Next split a graph into its blocks at articulations. Ignore loops. Constant tests have zero covariance. For two feasible nonconstant connections each event is the product of the internal connection tests along its block route. Block laws are independent by additivity of the forest rank. The common blocks form a path in the block and cut-vertex tree, possibly empty. Write $f,g$ for the products of the success probabilities on the two exclusive parts, and use $x_i,u_i,w_i,c_i,p_i$ on the shared blocks, projecting labels to the appropriate local endpoints. Then

$$
 c=fg\left(\prod_i w_i-\prod_i x_i u_i\right),\qquad
 p\ \ge\ fg\sum_i p_i\prod_{j\ne i}w_j.
$$

Indeed fix a shared block with an exact local crossing. Require success of the exclusive tests and both internal connections in every other shared block. The four global labels are then attached to their projections onto the chosen block. No external path can identify two distinct vertices of that block. The global crossing follows and these events for different choices of block are disjoint. With no common block the covariance is zero. If $0\le c_i$ and $hc_i\le p_i$ on each common block, telescoping the difference of products and using $0\le x_i u_i\le w_i$ proves both comparisons. There is no factor for the number of blocks.

#### A numerical bound on each remaining piece.

Reduce each common block separately. Sum out loops, merge parallel edges, and eliminate nonterminal degree-two vertices by the series formula above. Remove irrelevant leaves. One may repeat direct-edge deletion and the block split whenever these apply to a smaller graph. Stop on a constant test, on a single bridge, or on a piece with minimum degree at least two and all nonterminals of degree at least three. A bridge with two active tests has $X=U$ and $p=1-x$, hence satisfies both comparisons. Each recursive operation reduces the number of edges or retains only proper blocks. Tests on the smaller graphs use the projected endpoints.

If a terminal piece has cycle rank $R\ge1$, then $2m\ge3n-4$ and $m=n-1+R$ give $m\le3R+1$. It is permissible to use the actual edge count. Put $M=2^{m-1}$. A sufficient condition on this piece is

$$
       1-q\le \min\left\{\frac1{M+R},\frac{2}{R(M+1)}\right\}.
$$

In the earlier two-copy proof, put $d=P-N\ge1$ and $v=P+N\le M$ for a nonzero coefficient at independence. Then

$$
 C(q)\ge q^R P-N=\tfrac12\{(1+q^R)d-(1-q^R)v\}
            \ge 1-\tfrac12 R(1-q)(M+1).
$$

The crossing coefficient is at least $q^R\ge1-R(1-q)$ and $C(q)\le M$, proving the other inequality. The zero coefficients at independence have already been handled. Taking the least of the bounds over the remaining pieces proves the assertion. In particular when all these ranks are at most $R$, one can replace $M$ by $2^{3R}$ uniformly. Size and rank in blocks used by only one test are unrestricted. None of the series or block operations is claimed to preserve coefficientwise positivity in the original variables.

#### A localized three-terminal estimate.

There is also a way to use the degree estimate without counting the whole network. For a connected graph form the incidence tree of blocks and vertices, including non-articulation vertices as leaves. Take the median of the three terminal vertices in this tree, namely the unique common node of the three pairwise routes. When it is a block, retain that block with its three distinct entry vertices as terminals. The three remaining arms attach individually at these vertices. Branches with just one contact sum to constants. When the median is a vertex the network is equivalent for the three terminals to a star. An arm whose endpoints are already the same needs no edge.

To verify the reduction, an arbitrary two-ended arm with isolated connection probability $s$ is equivalent for all exterior partition probabilities to a single edge of activity $qs/(1-s)$. Composing the two isolated graphs identifies two contact pairs. This reduces the combined component count by two unless both contacts are joined in each graph, when it reduces the count by one. If the outside contacts are already joined, the connected arm state therefore has an extra relative factor $q$. These are exactly the edge odds $s/(1-s)$ and $qs/(1-s)$. Equivalently this follows by summing configurations conditional on the two contact partitions. For disconnected terminals the three-terminal comparison follows directly from the single possible attachment or from $m=0$.

For $\gamma\ge2$ the quadratic criterion is preserved when a root is extended by one edge. In the oriented series formula take the left piece to be the new root edge and an isolated other root. Absorbing the right root connection gives a path of at most two edges. The path satisfies the criterion by parallel closure on its three vertices, since a single edge with an isolated third vertex has $z=0$. The oriented series result now applies. For an edge extending the mark, all three probabilities $a,b,m$ acquire the same factor, its opening probability, by independence at the articulation even after the two roots are wired. Thus the homogeneous comparison persists. A star is obtained from two edges meeting at the central mark by extending the mark, with zero-length arms interpreted by omission or a limit.

It follows that it suffices to impose the earlier interpolation estimate on the median block only. A direct edge between the roots of the block may be discarded, since neither the law conditional on separation nor the wired law is changed. With $d$ the degree bound on the resulting three-terminal instance, a more precise sufficient test is

$$
 K=d^2 q^{-d}\frac{-\log q}{1-q},\qquad
 (1-q)(4K+qK^2)\le\gamma .
$$

Indeed integration of the derivative bound gives $F(q)\le d^2P(1)(-\log q)$. Substitution into $z\le K\min(a,b)$ and the preceding estimate for $h(m^2-u^2)$ proves the claim. The simpler interval $1-q\le1/(16d^4)$ still suffices for $\gamma=2$. The finite-graph inputs for interpolation are proved below following the cited pressure argument. The one-block question for general parameters is not resolved here.

#### Related arguments.

The public discussion of the random-cluster problem records test-edge removal and one-vertex joins in Kuprel's note 2908620 and related two-copy comparisons in note 2910136. The discussion also reports restricted formal results, including rongou's note 2919719. The block identities and numerical estimates above are given with derivations and do not require accepting those computational reports. No claim to priority over the discussion is made.

## Finite-graph inputs for the interpolation bounds

#### Attribution.

Here we give the finite argument behind the two signs used above. This is an exposition of the positive site pressure theorem and the incident-edge and target lemmas in the fixed OpenAI source cited below. In particular the pressure method and these signs are prior results. The source also credits the negative-parameter sign to work of Dong as discussed by Jackson and Sokal, and the expansion method to the repulsive-gas literature of Scott and Sokal.

#### A site polynomial.

Fix $h=1-q$ in $(0,1)$. Remove a vertex $o$ and write $H$ for the graph left. Loops can be discarded and parallel edges within $H$ combined. For its edge activities $v_e$ let the auxiliary product law choose $e$ with probability $v_e/(1+v_e)$. If $\mathcal C$ denotes the resulting components, define

$$
        F(x)=\mathbb E_{\rm prod}\prod_{K\in\mathcal C}
                      (1-h\prod_{i\in K}x_i).
$$

For each link from $o$ to $i$ with activity $w$ include a factor $(1+w)^{-1}$ in $x_i$. Summing the hub links on one component gives $q+\prod(1+w)-1$ since only the empty choice leaves the component separate. Thus the partition sum on the original graph is $qF(x)$ times the product of one plus the activity over every edge.

We verify nonpositivity of every nonconstant coefficient of $\log F$. Put $y_i=x_i/\prod_{e\ni i}(1+v_e)$, the product using only edges of $H$. To select exactly a union $T$ of marked components in the expansion, all boundary edges must be absent. Internal edges were counted twice in the change of variables. Consequently the coefficient of $\prod_{i\in T}y_i$ equals

$$
 \prod_{e\in H[T]}(1+v_e)\sum_{A\subseteq E(H[T])}(-h)^{k(T,A)}v_A,
 \qquad v_A=\prod_{e\in A}v_e ,
$$

where the first product runs over edges. Repeated powers have zero coefficient.

#### Repeated derivatives.

Represent a derivative at zero by labeled slots carrying vertex types. Between each pair with adjacent types allow two independent edge choices $A,B$ with the corresponding activity. Between equal types allow a third choice $L$ with activity $-1$. Sum the weights $v_Av_B(-h)^{k(A)}(-1)^{|L|}$ on the slots, counting isolated slots in $k(A)$. A repeated type cancels by toggling an edge of $L$. Otherwise the sum is exactly the square-free coefficient just computed. The weights factor over components of the union. Hence the derivative of $\log F$ is the sum restricted to connected unions. Explicitly, partitioning the slots into connected components gives the sum over set partitions of products of connected sums. Differentiating the exponential of a series with those connected derivatives gives exactly this partition formula and constant term one, proving the identity formally.

Fix the union $D=A\cup B$ with $b$ components. Each edge of $D$ supplies $v_e$ and, if selected into $A$, an extra $1+v_e$ from the optional choice in $B$. The ordinary contribution is $v_D$ times one factor

$$
                 \sum_{A\subseteq E(K)}(-h)^{k(K,A)}
                          \prod_{e\in A}(1+v_e)
$$

per connected component $K$ of $D$. Each factor is negative. With weights $w_e=1+v_e$ the one-vertex base is $-h$, a loop contributes a factor $1+w_e$, a bridge gives $w_e-h$ on contraction, and any other edge gives the sum of deletion and $w_e$ times contraction, both connected. Meanwhile contracting the components of $D$ leaves the alternating sum over connected spanning selections of equal-type edges. A loop cancels it, disconnection gives zero, and otherwise its sign is $(-1)^{b-1}$ by deletion minus contraction, starting with one vertex and no edges. Thus every grouped contribution is nonpositive. Dividing the derivatives by multiplicity factorials and undoing the positive rescaling preserves the signs.

#### From coefficients to probabilities.

The diagonal series of $-\log F$ has nonnegative coefficients and positive radius at zero. If its radius $R$ were at most one, $F(R,\ldots,R)>0$ would continue the real branch analytically across $R$. For each derivative the sums at $R$ then equal the finite limits from below by monotone convergence. Taylor expansion there at $R+\epsilon$ for small positive $\epsilon$, followed by summing the nonnegative terms in the other order, would give convergence of the original series beyond $R$. Therefore the diagonal radius exceeds one and the multivariate series converges absolutely on a larger polydisk. Exponentiating gives the original polynomial there by the identity theorem.

For distinct hub links, each site monomial becomes a product of nonpositive powers of $1+w$ with nonnegative mixed second derivative in those two activities. The sum of individual edge logarithms has mixed derivative zero. Thus the mixed derivative of the log partition sum is nonpositive. At positive activities multiplying by their product gives the edge covariance by differentiating the finite partition sum. Zero activities follow by continuity and loops are independent. In particular the chance of connection from a vertex to a target vertex cannot decrease as an edge at the target is strengthened. Indeed the odds of an auxiliary edge between them are its activity times $(1-hP)/q$, where $P$ is the connection probability before adding that auxiliary edge. The odds cannot increase by the covariance sign.

#### Wiring a target set.

Compare hitting a set with hitting its identified vertex. Use induction on the edge count. If the starting vertex belongs to the set both chances are one, and without incident edges both are zero otherwise. Choose an incident edge $e$ at a target $s$. Identify the target set by strengthening auxiliary edges from $s$ to the other targets to infinite activity. The marginal of $e$ decreases weakly by the incident sign. Conditional on its state, deletion or contraction commutes with the identification, taking the image of the target set. Thus induction compares the two conditional hit probabilities for each state, with zero activities handled by deletion. Under identification the open conditional probability is at least the closed one by the single-target monotonicity just proved, with equality for a loop. Averaging the two comparisons first with the larger open probability and then decreasing that probability proves the claimed ordering. These arguments furnish both inputs for every positive value of the interpolation parameter.

## Two estimates with improved dependence on size

#### A bound using vertices for four terminals.

With $n\ge2$ vertices put $\tau=2^{-(3n-4)}$. For arbitrary activities, both $c\ge0$ and $hc\le p$ hold coefficientwise after clearing $Z^2$ whenever

$$
                        0\le h=1-q\le \tau^2/n .
$$

This gives a bound exponential in the number of vertices even for a dense graph. It also applies on each remaining shared block in the preceding reduction. In that application only an evaluation conclusion is asserted after the network has been reduced.

#### Simplifying one coefficient.

Start with the complementary splits after deleting absent and contracting doubled edges. We may reduce to a simple graph for these sums. A loop contributes the common factor $2q$ to the nullity-weighted sums. For a parallel class of size $l>1$, group together its two monochromatic choices. They give the contribution of a single ordinary edge, with its two possible colors, times $q^{l-1}$. For each mixed choice both colors connect the endpoints, so contract them in both copies and remove the class. Each color contributes its class size minus one to the extra nullity. The combined factor for these choices is $(2^l-2)q^{l-2}$. These operations preserve all tests, including the exact crossing indicator in the corresponding copy. They reduce the edge count and can be repeated if contraction creates a new class. Every resulting sum has at most $n$ vertices and positive prefactor. This argument groups choices within a specified coefficient. Replacing the original network by an effective edge before choosing its exponents would not justify this conclusion.

#### A short certificate for a specified crossing.

In a simple graph suppose there are vertex-disjoint paths from one pair of endpoints to another, allowing either pairing and paths of length zero. Endpoints within a pair are distinct. Choose paths minimizing their total length. This uses the same minimal-path observation as the graphic counting argument in the study of matroid probes. Here only one path has to be isolated. If together they occupy $s$ vertices, they use $s-2$ edges and neither has a chord. Each outside vertex has at most three neighbors on each path, since otherwise it bypasses a segment of length at least three.

Number each path from zero starting at the first pair. For two distinct edges between the paths with equal sums of endpoint indices, write their indices as $(i,j),(k,l)$ with $i<k$ and $j>l$. Replacing the two middle segments by these edges and exchanging the final segments preserves disjointness. Thus $(k-i)+(j-l)\le2$ by minimality. There are at most two edges per sum, with sums from zero through $s-2$. Fix the path edges open, all edges between paths closed and all edges from the first path to outside vertices closed. At most

$$
               (s-2)+2(s-1)+3(n-s)=3n-4
$$

bits have been specified. Whatever the other bits do, the two paths lie in distinct components. The probability of the required crossing under independent fair bits is at least $\tau$.

#### Conditioning on a common edge.

If the tests have no common relevant edge, use the block cancellation proved above. Otherwise choose a common relevant edge $e$. For either test a simple connecting path through $e$ exists, by taking a configuration on which $e$ is pivotal. Removing $e$ from this path gives two disjoint paths between the test endpoints and the endpoints of $e$. Apply the preceding certificate in the graph with $e$ deleted. It forces $e$ to be pivotal, so each fair-bit influence is at least $\tau$. The same certificate for the two original pairs, using the disjoint paths established in the strict-coefficient argument, bounds the crossing count below by $2^m\tau$, where $m$ is now the number of simple edges.

Write $C(1)=P-N$ for the complementary-pair count. Conditional on $e$, the two increasing functions $X(A)$ and $U(A)-U(\bar A)$ have nonnegative covariance. Their conditional means increase by the first influence and twice the second influence, respectively. The between-conditions term thus gives

$$
               C(1)\ge 2^{m-1}\tau^2 .
$$

In the weighted sums divide every split weight by its maximum. The minimum normalized weight is at least $w=q^{n-1}$, since the two forest ranks sum to a number between the rank of the full graph and twice that rank. Thus, with $C_*,J_*$ the normalized covariance and crossing sums,

$$
  C_*\ge w(P-N)-(1-w)N
       \ge2^{m-1}\{w\tau^2-(1-w)\},\qquad
  C_*\le2^{m-1},\qquad J_*\ge2^mw\tau .
$$

For precision, $1-w\le(n-1)h$ and $(n-1)\tau^2\le1$ for $n\ge2$, the latter following at two and then by a factor at most $2/64$ per increment. Hence $(1-w)(1+\tau^2)\le\tau^2$, giving $C_*\ge0$. Also $w\ge1/2$ and $h\le\tau$, proving $hC_*\le J_*$. The proof includes branches of the simplification with fewer vertices, since $n$ throughout can be any upper bound on their size.

#### Quadratic dependence on the degree.

Use the polynomials defined in the interpolation argument. For the whole graph or the median block the following bounds hold.

$$
 \begin{aligned}
  h\le1/(16d^2)&\ \Longrightarrow\ h(m^2-u^2)\le2qab,\\
  h\le1/(8d^2)&\ \Longrightarrow\ h(m^2-u^2)\le4qab .
 \end{aligned}
$$

The improvement comes from applying positivity to the two products in $E$ separately. Set $v=\min(a,b)$ and $t=q(1-1/(2d))$. For $P$ either $AT$ or $BT$ the previously proved input and monotonicity of $P$ give $E(t)\le 2d P(q)$. Since the nonnegative-coefficient product $DN$ has degree at most $d-1$,

$$
 (DN)(t)\ge(1-1/(2d))^{d-1}(DN)(q)\ge (DN)(q)/2 .
$$

The subtracted product $C(A+B)$ cannot increase on moving from $q$ to $t$. It follows that $E(q)\le 4dP(q)+C(q)(A(q)+B(q))$. Divide by $S(q)T(q)$ and use $qC(q)\le T(q)$. We have two distinct controls

$$
        0\le z\le 4dv+u/q,\qquad z\le 2d^2v .
$$

For the second, the derivative estimate still applies because $q^{d+1}\ge1-(d+1)/(8d^2)\ge1/2$. Multiplying the first bound by $qz$ and using $4qdvz\le qz^2/2+8qd^2v^2$ gives

$$
       2uz+qz^2\le 4uz+16qd^2v^2\le32d^2ab ,
$$

since $uv\le2ab$ and $v^2\le ab$. Finally $m=u+qz$. This proves both implications, including vanishing attachments. The median-block reduction and the two-network inequality above apply with these enlarged intervals. Outside them the general assertion for realizable inputs remains open.

## A larger interval by coupling complementary samples

#### Statement.

For $n\ge2$ vertices put

$$
   L=3n-4,\qquad \tau=2^{-L},\qquad
   \gamma_L=\int_0^1(1-t^2)^{L/2}\,dt .
$$

For arbitrary nonnegative activities the sign and $hc\le p$ hold coefficientwise after clearing $Z^2$ whenever

$$
                    1-q\le\frac{\tau\gamma_L}{n-1}.
$$

In particular the simpler choice $1-q\le2^{-L}/(2(n-1)\sqrt L)$ works. On $0\le t\le1/\sqrt L$ the integrand is at least $1-Lt^2/2\ge1/2$ by Bernoulli's inequality. This argument needs a short pivotal certificate for only one of the two events per edge.

#### Interpolating the two copies.

Reduce a specified coefficient to simple graphs as above. First work in a block used by both connections, with $m$ ordinary edges. Here $X,U$ are the local endpoint tests and every edge is relevant to both. For $-1\le t\le1$ take a fair bit vector $A$ and a second vector $B_t$ obtained by independently keeping each bit with probability $(1+t)/2$ and flipping it otherwise. Write $H(t)=\mathbb E[X(A)U(B_t)]$. These are auxiliary fair-bit expectations. For an edge $e$ let $\partial_e X$ denote the difference on setting that bit to one and then to zero, a function of the remaining bits, and put $I_e(X)=\mathbb E\partial_e X$. Then

$$
 H'(t)=\frac14\sum_e\mathbb E[\partial_e X(A)\partial_e U(B_t)] .
$$

Indeed each coordinate pair has probabilities $(1+t)/4$ on each equal assignment and $(1-t)/4$ on each unequal assignment. Differentiating its factor in the finite product and summing the four assignments gives the displayed product of differences. The function is polynomial even at the endpoints. This is the product-space correlation derivative formula, derived here to fix its normalization.

For each $e$ fix a pivotal certificate for $U$ on $l\le L$ other bits by the two-path argument. Conditional on the first vector off $e$, let $a$ of the specified bits agree with that vector. The probability that the certificate holds for $B_t$ is $2^{-l}(1+t)^a(1-t)^{l-a}$. Averaging its probabilities at $t$ and $-t$ and taking the geometric mean as a lower bound gives at least $\tau(1-t^2)^{L/2}$. The first difference $\partial_e X(A)$ is nonnegative and is fixed by the conditioning. Hence

$$
 \frac{C(1)}{2^m}=H(1)-H(-1)
             \ge \frac{\tau\gamma_L}{2}\sum_e I_e(X).
$$

The notation $C(1)$ is the unweighted signed split count. In obtaining this identity, $B_{-1}=\bar A$ and $B_1=A$.

#### Bounding the unsigned count.

Flip the bits of $A$ one at a time in a fixed order. Each intermediate input is still uniform. If $X(A)\ne X(\bar A)$, at least one of those flips crosses a pivotal assignment. A union bound followed by complementary pairing gives

$$
  P+N\le2^{m-1}\Pr(X(A)\ne X(\bar A))
                     \le2^{m-1}\sum_e I_e(X).
$$

Therefore $P-N\ge\lambda(P+N)$ with $\lambda=\tau\gamma_L$. As before, divide the complementary weights by their maximum. Their minimum is at least $w=q^{n-1}$. With $v=P+N$,

$$
  C_*\ge wP-N\ge \tfrac v2\{(1+w)\lambda-(1-w)\}\ge0 .
$$

Indeed $1-w\le(n-1)(1-q)\le\lambda$. This proves the block sign without squaring the exponential cost of the certificate.

#### Returning to the full coefficient.

For a simple graph still under consideration, give each complementary assignment probability proportional to its nullity weight. The block assignments are independent by additivity of nullity. The same-color product expectation $\mathbb E[X(A)U(A)]$ and the opposite-color expectation $\mathbb E[X(A)U(\bar A)]$ factor over the block routes. The factors on exclusive blocks agree by complement symmetry. On shared blocks the first is at least the second by the calculation above. The products therefore have this order. A constant test gives zero signed difference by symmetry or constancy. This argument works within the complementary coefficient law, independently of the earlier network reduction on evaluated probabilities.

For the upper estimate normalize the weights globally on the simple graph. If there is no common relevant edge use exact cancellation. Otherwise the earlier short crossing certificate yields $J_*\ge2^m w\tau$ while $C_*\le 2^{m-1}$, now using the full simple edge count. The assumptions give $w\ge1/2$ and $h\le\tau$. Thus $hC_*\le J_*$. Combine the simple-graph branches with their positive prefactors. The bound may also be used separately on each remaining common piece in the evaluation argument. It still leaves open the sign for graphs of unbounded order at an arbitrary fixed $q$.

## An exact interpolation for essential exterior edges

#### Hypotheses and the common factor.

Fix the interior activities and $0<q<1$. Use the setting of the essential-operation argument. Let $I$ be the exterior edges, with a prescribed state for each, open for a weak edge and closed for a strong edge. Assume that forcing any one exterior edge to the opposite state destroys every crossing of the two probes. This is implied by the stated common-cycle condition, since a crossing together with the two probes supplies a common cycle. We require a crossing of positive weight in the original graph. The interpolation below addresses these hypotheses only.

For each exterior edge let $y_i$ be its activity if weak and the reciprocal of its activity if strong. Divide each unnormalized mass by the product of the strong activities. Each exterior pattern now has monomial $y_A=\prod_{i\in A}y_i$, where $A$ lists exactly the prescribed states attained. Denote the partition sum by $Z=\sum_{A\subseteq I} z_A y_A$. In particular $z_A>0$, since interior edges may all be closed. Write $x_A,u_A,c_A,p_A$ for the conditional marginals, covariance and crossing probability for that pattern. Then

$$
           Zp=y_I z_I p_I,\qquad p_I>0 .
$$

The positive coefficient is the sum over all interior crossings for the prescribed exterior pattern. Thus after taking out $y_I$ the crossing numerator has no remaining dependence on these variables. In particular $Z^2p/y_I$ has strictly positive constant term $z_\varnothing z_Ip_I$.

For any face $y_i=0$ there is no crossing even with arbitrary positive values of the other exterior coordinates. Conditioning on this one state deletes or contracts the edge, retaining the test labels. The two events then have zero covariance by the separation argument. More explicitly, in the remaining positive support graph two disjoint paths between the endpoint sets, allowing trivial paths, would give a crossing by taking only their edges open. Without them a vertex separator of size at most one splits the two tests into independent pieces. A test made constant by identification is automatic. If both probes have the same two distinct endpoints, two trivial paths already supply the crossing. The same reasoning gives $c_A=0$ for all $A\ne I$.

The polynomial $Z^2c$ has degree at most two in each coordinate, and its restriction to each such face vanishes on an open orthant, hence identically. Therefore it is divisible by $y_I$. The quotient has degree at most one in every exterior coordinate. This proves the common factor without relying on positivity for the signed polynomial.

#### Coefficients after removing the factor.

For $S\subseteq I$ let $\overline S=I\setminus S$ and define

$$
 B_S=\frac1{2z_S z_I}
     \sum_{J\subseteq\overline S} z_{S\cup J}z_{I\setminus J}
        (x_{S\cup J}-x_{I\setminus J})(u_{S\cup J}-u_{I\setminus J}).
$$

In particular $B_I=0$. The coefficient of $y_S$ in $Z^2c/y_I$ is exactly $z_S z_I(c_I+B_S)$. To verify it, the conditional covariance formula gives

$$
 Z^2 c=Zy_I z_I c_I+
   \tfrac12\sum_{A,B\subseteq I}z_A z_B y_Ay_B
                    (x_A-x_B)(u_A-u_B).
$$

For the monomial $y_Iy_S$ one must have $A\cap B=S$ and $A\cup B=I$. These ordered pairs are exactly the pairs in the sum defining $B_S$. This also explains why using only the covariance at the fully prescribed state would lose a term.

#### A necessary and sufficient test at fixed interior activities.

Set $\lambda_S=z_S y_S/Z$. The weights are positive and sum to one. The identities above give

$$
       \left(x,u,\frac{c}{p}\right)=
       \sum_{S\subseteq I}\lambda_S
             \left(x_S,u_S,\frac{c_I+B_S}{p_I}\right).
$$

Consequently the full two-sided estimate holds for every choice of positive exterior coordinates if and only if

$$
 p_I\max(x_S,u_S)\le c_I+B_S,\qquad
 h(c_I+B_S)\le p_I(2-h\max(x_S,u_S))
                     \quad(S\subseteq I).
$$

For sufficiency average the inequalities separately for each choice of marginal. For necessity send the coordinates of $S$ to infinity and the others to zero. One weight tends to one, and the displayed finite average gives the limit even when the actual crossing probability tends to zero. Similarly the sign alone is equivalent to $c_I+B_S\ge0$ for every $S$, and the upper comparison $hc\le p$ is equivalent to $h(c_I+B_S)\le p_I$. These are exact finite tests at fixed interior activities, without a claim of sign for each monomial in the interior activities.

With one exterior edge the correction at the opposite state is simply $(x_I-x_\varnothing)(u_I-u_\varnothing)$. In general every nonempty $S$ can also be checked in a proper minor by forcing the prescribed states in $S$. Its remaining prescribed pattern has crossing probability $p_I$ and each remaining opposite operation still precludes crossing. The forced edges give a common factor in all its $z$ coefficients, which cancels in the ratio. The case $S=\varnothing$ still needs the displayed signed sum even if all such minor estimates are known. This identifies a specific requirement on an induction over exterior edges.

#### The forest limit.

For fixed original graph and fixed $w_e\ge0$ use activities $qw_e$. After division of a single partition sum by $q^{|V|}$ the weight of an edge set $A$ is $q^{|A|-|V|+k(A)}\prod_{e\in A}w_e$. The exponent is exactly the cycle rank, nonnegative and zero precisely for forests. All event sums therefore converge to their unrooted forest sums. The limiting partition sum is at least one from the empty forest. Products, normalized probabilities and their maxima converge, giving

$$
     p_0\max(x_0,u_0)\le c_0\le p_0(2-\max(x_0,u_0))
$$

whenever both original inequalities hold along a sequence $q\downarrow0$ with these activities. The zero subscript here denotes the forest law. At zero limiting crossing mass these inequalities imply zero covariance directly, without dividing by that mass. The stronger upper bound $c_0\le p_0$ would follow from $hc\le p$ under the same hypothesis on the sequence. A result confined to a neighborhood of one does not supply that hypothesis.

## An asymmetric three-terminal bound and a refined coefficient test

#### Unequal attachments.

Use the notation $u=a+b$, $v=\min(a,b)$, $d=2\min(n-1,r)+1$ of the interpolation argument. The following sufficient condition for the coefficient-four test concerns evaluated probabilities:

$$
             0<v<u/2,\qquad
             \frac{h}{q}\le\frac{u-2v}{16d^2v+4du}.
$$

In particular if $d\ge4$ and $v\le u/d$, the simpler condition $h/q\le1/(40d)$ suffices. If $v=0$, then $hz\le v$ already gives $z=0$ for $h>0$. For the balanced region the earlier general interval remains available.

To prove the estimate keep a free number $0<s<1$. Evaluate the positive products at $t=q(1-s/d)$ with the same activity convention as in the degree argument. Then $(DN)(t)\ge(1-s)(DN)(q)$ by the degree bound, and $\bigl(C(A+B)\bigr)(t)\le\bigl(C(A+B)\bigr)(q)$. Thus

$$
   (1-s)E(q)\le E(t)+s\bigl(C(A+B)\bigr)(q).
$$

Since $1-t\ge qs/d$ and $E(t)$ is bounded by either $A(t)T(t)/(1-t)$ or $B(t)T(t)/(1-t)$, multiplication by $q/(S(q)T(q))$ yields

$$
                qz\le\frac{dv/s+su}{1-s}.
$$

Here $qC(q)\le T(q)$. Take $s=(1+\sqrt{1+u/(dv)})^{-1}$. Substitution and the square-root bound give

$$
 qz\le 2dv(1+\sqrt{1+u/(dv)})\le4dv+2\sqrt{duv},\qquad
 q^2z^2\le32d^2v^2+8duv.
$$

Consequently $hqz^2\le2v(u-2v)$ under the displayed condition. The incident comparison $hz\le v$ gives $2huz\le2uv$. Adding proves $h(2uz+qz^2)\le4v(u-v)=4ab$, exactly the desired bound. If $v/u\le1/d$ and $d\ge4$, the numerator of the condition is at least $u/2$ and the denominator at most $20du$. This proves the linear dependence on $d$ in that range. For two networks the two self-tests may be established by different criteria before applying the mixed estimate. Neither a hypothesis on $v/u$ nor an assessed value of $a,b$ is a statement about individual polynomial coefficients.

#### The weight range on negative splits.

A sharper four-terminal test retains the two missing connections in a negative complementary pair. Work in one connected block with $n$ vertices, $m$ edges and cycle rank $r$, with both local tests active. Let $P,N$ be the positive and negative pair counts as in the interpolation argument at independence, and let $V=P+N$. Write

$$
        b=\min(r,n-1),\qquad a=\min(r,\max(0,n-3)).
$$

In this paragraph $a,b$ are rank bounds. The total rank of the two colors is at least $n-1$, since their union is connected. Its excess above $n-1$ is at most $b$, both by the edge count and by the individual rank bounds. On a negative pair each color fails one test, so each color has rank at most $n-2$. The excess there is at most $a$. For $n=2$ a negative pair is impossible. Dividing complementary weights by $q^{m-(n-1)}$ gives one divided by $q$ to the power of the excess. The normalized signed sum is therefore at least

$$
                      P-q^{-a}N .
$$

In particular, given any proved $\lambda\in[0,1]$ with $P-N\ge\lambda V$, a sufficient condition for the sign is

$$
                         q^a\ge\frac{1-\lambda}{1+\lambda}.
$$

When $V=0$ the sign holds identically. When $V>0$ one can use the exact integer fraction $(P-N)/V$, or the following lower bound without counting negative pairs.

#### Different certificate sizes.

For each edge $e$ in the block take a certificate of length $l_e$ for its being pivotal for $U$, excluding $e$. In the interpolation proof keep its own length, and let $I_e(X)$ be the fair influence. Then

$$
  \lambda_X=
    \frac{\sum_e I_e(X)\,2^{-l_e}\gamma_{l_e}}{\sum_e I_e(X)},
          \qquad \gamma_j=\int_0^1(1-t^2)^{j/2}\,dt ,
$$

satisfies $P-N\ge\lambda_X V$. Indeed the integrated derivative lower bound has numerator as above times $2^{m-1}$, while $V$ is bounded by the denominator times $2^{m-1}$. Every edge in this block is relevant, so the denominator is positive. One may also exchange the two tests and take the larger of the lower bounds. The same bound works with any subset of the summands in the numerator, retaining the full denominator. A zero certificate length gives $\gamma_0=1$.

#### An interval depending only on vertex count.

After the simple-graph reduction set $L=3n-4$, $\tau=2^{-L}$, $\lambda=\tau\gamma_L$ with $n\ge2$ an upper bound on the vertex count. The following two tests together imply both the sign and $hc\le p$ coefficientwise:

$$
        q^{\max(0,n-3)}\ge\frac{1-\lambda}{1+\lambda},
                 \qquad 1-q\le 2q^{n-1}\tau .
$$

For the sign use the preceding argument on every shared block and factor the two expectations as before. For the second test use the entire simple graph, possibly disconnected. Subtract the rank of its full edge set from the sum of the two ranks. This excess is between zero and $n-1$. The same normalization now bounds the signed sum above by $2^{m-1}q^{-(n-1)}$, where $m$ is the full edge count. In the presence of a common relevant edge the earlier crossing certificate gives a normalized crossing sum at least $2^m\tau$. Otherwise the signed sum vanishes. The second condition is exactly sufficient for this comparison. The simplification coefficients are positive, so summing restores the original claim. For $n\ge4$ one explicit simultaneous choice is

$$
        h\le \min\left\{\frac{2\lambda}{(1+\lambda)(n-3)},\ \tau\right\}.
$$

Indeed the first restriction gives the sign by Bernoulli's inequality and the second gives $q^{n-1}\ge1-(n-1)\tau\ge1/2$. This remains a neighborhood of one depending on size. In particular the refinement by two rank units does not give uniform positivity over all graphs.

[Sources and related work](references.md) / [Typeset source](article.tex)

## Scope of the deduction

The median-block argument removes the external arms from the degree test. The automatic relaxed constant exceeds four by $q/(1-q)$ for $0<q<1$. A proof of constant four therefore needs additional structure of realizable inputs or a different inequality on the unrestricted block. The interpolated bound controls the term linear in $z$. The second estimate keeps the positive and negative products in $E$ separate before evaluation at a smaller parameter. Multiplying by $qz$ and absorbing half the square avoids using the square of the interpolation constant. Keeping the degree shift free until the last minimization gives a sufficient width of order one divided by the degree when one attachment is sufficiently rare. This test uses the actual ratio of the two attachments.

## A sufficient condition using root separation

For $d=2\min(n-1,r)+1\ge4$, let $\sigma$ be the probability of root separation in the independent law defined by the polynomial convention in the manuscript. The coefficient-four bound follows when $(1-q)/q\le\min(1/(40d),\sigma^2/2)$. For $\sigma\ge1/\sqrt{20d}$ this supplies an interval of order $1/d$ without a balance requirement. See the section on transferring a separation estimate in [the TeX manuscript](article.tex). The unrestricted question remains open.

## Transferring a separation estimate to the coefficient-four test

Assume the finite three-terminal setting of the interpolation argument, with distinct roots and mark. Use the same polynomial convention throughout, including at parameter one. In particular the independent-edge activities at one are the original activities in the fixed convention and the originals divided by $q$ in the scaled convention. Write $\sigma>0$ for the probability of root separation in this independent law, and $d=2\min(n-1,r)+1$. For $d\ge4$ the coefficient-four comparison holds if

$$
        \frac{1-q}{q}\ \le\ \min\left\{\frac1{40d},\frac{\sigma^2}{2}\right\}.
$$

Thus the interval has order $1/d$ even for balanced attachments if $\sigma\ge1/\sqrt{20d}$. This test concerns evaluated probabilities. The comparison with the size-only test depends on $\sigma$.

### The independent law.

Let $N,A,B,C$ now denote probabilities, respectively for complete separation, attachment only to the first root, attachment only to the second, and connection only between the roots. Interchange roots so $A\ge B$. The partition inequality used here is the one written in the proof of Theorem 1.3 in [Gladkov, Percolation inequalities and decision trees, Section 7.2, immediately after (17)](https://arxiv.org/pdf/2408.08457v2#page=12). We use its explicit partition form, avoiding any ambiguity between a union and an intersection of separation events. Here is the exploration argument in this notation:

$$
                N+(N+A)^2\ \ge\ \frac{N^2}{N+B}+\frac{N^2}{N+C}.
$$

Name the second root $x$, the first root $y$ and the mark $w$. In an independent-edge sample explore the component of $x$, querying every edge incident to it. Replace all queried states by states from one independent second sample. Conditional on the exploration, the resulting configuration has the original product law. In particular the probability that $x$ initially misses $y,w$ and subsequently reaches at least one is $(N+A)(1-N-A)$. Requiring initial complete separation instead loses at most $A$. This gives a lower bound $N-(N+A)^2$.

On initial complete separation, follow a new path from $x$ until it first meets the original component of $y$ or $w$. If it meets that of $y$ first, the connection to $y$ still occurs when we first freeze the entire explored component of $w$, then resample just the exploration from $x$ in the remainder with the same second sample. Indeed the initial component of $x$ in the remainder is unchanged. The path prefix avoids the frozen component and the suffix can use the original edges inside the component of $y$. The other possibility exchanges $w$ and $y$.

For the first possibility condition on the exploration from $w$ on the event it misses $x,y$, of probability $N+C$. Write $\alpha$ for the conditional probability of separation of $x,y$ in the remainder. Resampling the exploration of $x$ there gives conditional probability $\alpha(1-\alpha)$ for initial separation followed by connection. The mean of $\alpha$ on this conditioning event is $N/(N+C)$. Concavity gives an unconditional contribution at most $N-N^2/(N+C)$. Freezing $y$ instead gives at most $N-N^2/(N+B)$. Adding the two upper bounds and comparing with the lower bound proves the partition inequality.

Put $a_*=A/\sigma$, $b_*=B/\sigma$, $u_*=a_*+b_*$ and $m_*=1-N-C$. These are the independent-law values since wiring preserves the edge law and the event of hitting at least one root. As $N=\sigma(1-u_*)>0$, the inequality implies

$$
 N^2\frac{m_*}{1-m_*}\le \frac{NB}{N+B}+2NA+A^2\le B+2NA+A^2 .
$$

Put $L=2u_*+b_*/\sigma$. After division by $\sigma^2$ the right side is at most $b_*/\sigma+2a_*(1-u_*)+a_*^2\le L$. Consequently

$$
 m_*\le\frac{L}{(1-u_*)^2+L}\le L .
$$

### Transfer and constants.

Restore the polynomial notation and put $j=(d-1)/2$. The numerator $A+B+tD$ and denominator $T$ of the wired probability have nonnegative coefficients and degree at most $j+1$. The corresponding polynomials $A+B,S$ for the attachment sum have degree at most $j$. For any such polynomial $P$ of degree at most $l$, $q^lP(1)\le P(q)\le P(1)$. Applying this to the ratios gives $u_*\le q^{-j}u(q)$ and $b_*\le q^{-j}\min(a(q),b(q))$, since each individual attachment obeys the same estimate. The ordering of the attachments may change. Thus

$$
          m(q)\le q^{-(j+1)}m_*\le q^{-d}\left(2u(q)+\frac{\min(a(q),b(q))}{\sigma}\right).
$$

At $q$ suppress the argument. If $u=0$, this proves $m=0$. Otherwise set $y_0=\min(a,b)/u$. For $y_0\le 1/d$ use the unequal-attachment estimate above, including its zero case. For $1/d<y_0\le1/2$ put $\eta=(1-q)/q$. Then

$$
 \frac{m^2}{u^2}\le (1+\eta)^{2d}(2+y_0/\sigma)^2
       \le 2\left(8+\frac{2y_0^2}{\sigma^2}\right)=16+4y_0^2/\sigma^2,
$$

since $2d\eta\le1/20$ and $e^{1/20}<2$. Now

$$
 \frac{\eta}{y_0}\left(\frac{m^2}{u^2}-1\right)
      \le 16d\eta+2\eta/\sigma^2\le\frac75<2\le 4(1-y_0).
$$

Multiplication by $q y_0u^2$ gives $h(m^2-u^2)\le4qab$. The case of $q=1$ follows directly. No positive lower bound on $\sigma$ independent of the network has been assumed. The transfer by itself gives no size-independent interval for arbitrary networks.

## An optimized size bound for the two quadratic tests

Use the polynomial notation of the three-terminal interpolation argument. Set $j=n-1$ with fixed activities or $j=r$ with the scaled activities $tv_e/q$. In either case put $d=2j+1$. One may choose the smaller $j$ for the size bound. For the separation bound the independent law must be computed using the same convention as its chosen $j$. Write $\mathrm e=\exp(1)$. For $K=2$ or $4$ the following implication holds:

$$
       \frac{1-q}{q}\le\frac{K}{\mathrm e^2(d+2)^2}
                   \quad\Longrightarrow\quad
       (1-q)(m^2-u^2)\le Kqab,\qquad u=a+b .
$$

Equivalently the new sufficient range for $1-q$ is $K/(\mathrm e^2(d+2)^2+K)$. At large $d$ its length divided by the earlier $K/(32d^2)$ tends to $32/\mathrm e^2$. Take the better bound at small $d$. The same estimate applies on a median block wherever the preceding local reduction applies.

### Two bounds on the increment.
The case $q=1$ is immediate. If $v=\min(a,b)=0$ the incident estimate gives $z=0$ for $q<1$. Otherwise put $y=v/u\in(0,1/2]$ and $R=qz/u$, so $m/u=1+R$. Retain the degree factor in the comparison at $t=q(1-s/d)$, $0<s\le1$, and write $f=(1-s/d)^{d-1}$. Take $s<1$ if $d=1$. We have

$$
            fE(q)\le E(t)+(1-f)C(q)(A(q)+B(q)).
$$

Indeed $(DN)(t)\ge f(DN)(q)$ by its degree and $\bigl(C(A+B)\bigr)(t)\le\bigl(C(A+B)\bigr)(q)$. The incident inequalities at $t$, nonnegative coefficients of the upper products and $1-t\ge qs/d$ give

$$
          1+R\le f^{-1}(1+dy/s)\le \exp(s)(1+dy/s).
$$

For the second step use $-\log(1-x)\le x/(1-x)$ and $(d-1)s/(d-s)\le s$. Independently, the derivative estimate before imposing a size restriction gives

$$
                  R\le d^2q^{-d}y\le(14/13)d^2y .
$$

In fact $q^{-d}\le\exp(4d/(7(d+2)^2))\le\exp(1/14)\le14/13$. We used $(d+2)^2\ge8d$ and $\mathrm e^2>7$.

### Balancing the two bounds.
For $dy\ge1$ take $s=1$. The ratio $(1+dy)^2/(y(1-y))$ is increasing from $1/d$ to $1/2$, since the sign of its derivative is the sign of $(d+2)y-1$. Hence

$$
          \frac{R(2+R)}{y(1-y)}\le\mathrm e^2(d+2)^2 .
$$

For $dy<1$ take $s=\sqrt{dy}$. Convexity gives $\exp(s)-1\le(\mathrm e-1)s$. Thus $R\le(2\mathrm e-1)\sqrt{dy}$ and $R^2\le20dy$. For the numerical estimates, summing the exponential series through degree five and bounding the remaining ratios by $1/7$ gives $8/3<\mathrm e<68/25$. Bound the linear term by the derivative estimate. This yields

$$
        \frac{R(2+R)}{y(1-y)}
        \le \frac{56}{13}d^2+40d\le7(d+2)^2<\mathrm e^2(d+2)^2 .
$$

The middle inequality follows from $35d^2-156d+364>0$ by its negative discriminant. Since $ab=u^2y(1-y)$, multiplication by $(1-q)u^2$ proves the implication. This argument uses the two incident and wiring inputs stated in the interpolation section. It does not provide their unrestricted four-terminal counterpart.

## Disjoint crossing certificates and the order of the fair probability

### Claim.

Let a simple graph on at most $n$ vertices admit two vertex-disjoint paths joining a first terminal pair to a second, with either pairing allowed. Terminals within each pair are distinct. A terminal shared between pairs can be joined to itself by a path of length zero. In the fair independent edge law let $J$ be the event that there are two distinct components, each containing one terminal from each pair. Other components are unrestricted. For $n\ge2$ put

$$
                 L=3n-4,\qquad \tau=2^{-L},\qquad \rho=n\tau .
$$

Then $\Pr(J)\ge\rho$. Over simple graphs admitting such paths the minimum has order $n\,2^{-3n}$. This is an order estimate for the fair crossing probability. It makes no assertion of optimality for the random-cluster interval derived below.

### A bound on the edges between two paths.

Add isolated vertices if needed. Choose paths $P,Q$ minimizing total length over both pairings, and number each from its endpoint in the first pair. Let $s$ be their total number of vertices. For edges between the paths with indices $(i,j),(k,l)$ where $i<k$ and $j>l$, minimality gives

$$
                            k-i+j-l\le2 .
$$

Indeed one can follow the two initial segments, cross these two edges and use the exchanged final segments. The new paths are disjoint. Thus any inversion must have increments exactly one in both directions. Among the $s-1$ possible index sums, only the $s-3$ interior sums can occur twice when $s\ge3$, and none can occur three times. A doubled sum has the two edges $(i,j),(i+1,j-1)$.

Two consecutive sums cannot both be doubled. Write the next double as $(k,l),(k+1,l-1)$ with $k+l=i+j+1$. If $k\le i$, the edges $(k,l),(i+1,j-1)$ give an inversion of total length at least three. If $k\ge i+1$, use $(i,j),(k+1,l-1)$. Hence there are at most

$$
                        s-1+\lfloor(s-2)/2\rfloor
$$

edges between the paths, also valid when $s=2$.

### Several disjoint events.

Open both paths and close every edge leaving the vertex set of $P$. The component of its initial terminal is then exactly this vertex set. Each outside vertex has at most three neighbors on $P$, and three such neighbors are consecutive, since a segment of length at least three could be bypassed in two steps. Write $w=n-s$ and let $k$ count the outside vertices with three neighbors on $P$. The number of specified bits is at most

$$
 (s-2)+(s-1)+\lfloor(s-2)/2\rfloor+3w-(w-k)
             =L-\lceil s/2\rceil-(w-k).
$$

For each of those $k$ vertices replace the middle of its three neighbors in $P$ by that vertex. This retains the endpoints, disjointness and minimum length. The same prescription on the new paths uses at most $L-\lceil s/2\rceil$ bits. These $k+1$ events are pairwise disjoint, since the component of the initial terminal has a different vertex set in each one. Consequently

$$
 \Pr(J)\ge \tau\,2^{\lceil s/2\rceil}(2^{w-k}+k)
     \ge \tau\,s(w+1)\ge \tau n .
$$

Here $2^z\ge z+1$ for integral $z\ge0$, and $2^{\lceil s/2\rceil}\ge s$ follows from $s=2,3$ by increments of two. No independence between certificates is used.

### A family of the same order.

For $k=n-4\ge2$ join four independent terminals to every vertex of a clique of size $k$. This graph admits the two paths. In an exact crossing, look at the component of one fixed terminal. There are two choices of its partner. Its clique subset has size $t$ with $1\le t\le k-1$, since both components must use a clique vertex. Its entire cut must be closed. This accounts for $2k$ incident edges of the terminals and $t(k-t)$ clique edges. A union bound gives

$$
 \Pr(J)\le 2^{1-2k}\sum_{t=1}^{k-1}\binom{k}{t}2^{-t(k-t)}
                  \le(8k+32)\,2^{-3k}.
$$

The two endpoints of the sum contribute at most $4k\,2^{-k}$ together, counting a coincident endpoint at most twice. The interior contributes at most $2^k2^{-2(k-2)}=16\,2^{-k}$. This proves the order assertion.

In fact this example has probability asymptotic to $2k\,2^{-3k}$. When the chosen component or its complement contains just one clique vertex, that vertex must also have both edges to its two terminals open. The endpoint contribution in the union bound therefore gains a factor of $1/4$. The interior estimate is of smaller order. For the reverse bound choose one of the four mixed terminal pairs and one clique vertex, require exactly this component by opening its two terminal edges and closing the cut, and require the remaining vertices to be connected. For $k>2$ these choices are disjoint. The last requirement, on independent edges, has probability tending to one. Each remaining terminal misses the remaining clique with probability $2^{-(k-1)}$, and a fair clique on $b=k-1$ vertices is disconnected with probability at most

$$
       \sum_{j=1}^{\lfloor b/2\rfloor}\binom bj2^{-j(b-j)}
                       \le (1+2^{-b/2})^b-1=o(1).
$$

The resulting lower bound is $4k\,2^{-(3k-1)}(1/4)(1-o(1))$ as claimed.

### Application to the four-terminal comparisons.

For the original finite graph on at most $n$ vertices with arbitrary finite nonnegative activities, both the covariance sign and $hc\le p$ hold whenever

$$
               0\le h=1-q\le\frac{2^{-(3n-4)}}{\sqrt{3n-4}} .
$$

Here $c$ is the covariance of the two tested connections and $p$ the exact crossing probability. We prove the coefficient comparisons after the same contraction, deletion and parallel-class reduction as in the two-copy argument.

Work first on a shared block of a simple branch. Delete any edge $e$ relevant to test $U$ and apply the path construction to its endpoints and those of $U$. A simple path witnessing relevance supplies the required paths upon removal of $e$. An exact crossing makes $e$ pivotal. The disjoint events above are assignments on at most $L$ bits each, with total fair probability at least $\rho$. For a fixed first input, the conditional probabilities of a certificate of length $l$ in the second input at noise parameters $t,-t$ have arithmetic mean at least $2^{-l}(1-t^2)^{l/2}$. Disjointness permits addition of these bounds even conditionally. The coupling derivative argument and the flip bound for the unsigned count therefore yield

$$
        P-N\ge\lambda(P+N),\qquad
        \lambda=\rho\gamma_L,\qquad \gamma_L=\int_0^1(1-t^2)^{L/2}\,dt .
$$

Here $P,N$ again denote signed pair counts, unrelated to the path names. On $[0,1/\sqrt L]$ Bernoulli's inequality gives $(1-t^2)^{L/2}\ge1/2$, so $\gamma_L\ge1/(2\sqrt L)$. Also $(n-1)\lambda\le n(n-1)\tau\le1/2$ by the value at two and the ratio $(n+1)/(8(n-1))$ at each increment. Thus

$$
        1-q^{n-1}\le(n-1)h\le (n-1)\tau/\sqrt L
                              \le 2\lambda/(1+\lambda).
$$

After normalizing by the maximum weight, the signed sum is at least $q^{n-1}P-N\ge0$. Factorization on block routes transfers the sign to the full branch.

For the upper comparison, if no edge is relevant to both tests, the signed sum vanishes by the block argument. Otherwise the original terminal pairs admit the required disjoint paths. On the whole simple graph with $m$ edges the normalized crossing sum is at least $2^m q^{n-1}\rho$ and the normalized signed sum at most $2^{m-1}$. Since $(n-1)\tau\le1/2$, we have $q^{n-1}\ge1/2$ and $h\le\rho$. This proves the upper comparison. Branch factors are positive, and isolated vertices permit the same $n$ in every branch. These estimates impose no lower bound on the activities.

### Finite check and scope.

The program `crossing.py` counts fair crossings using connected components and a subset sum transform. It separately checks all shortest path pairs and their replacement certificates on the labelled simple graphs through six vertices, with representatives for each possible terminal overlap. This check illustrates the proof. The argument still gives a neighborhood of one that depends on graph size. For a decomposition where both comparisons are known to pass through local blocks, the bound can be applied with the corresponding local size.



## Bounds from a partition of the edges

The following estimates allow a dense part of a graph to be treated differently from its sparse remainder. All graphs are finite. Let $E=X\sqcup Y$ be any partition of the ordinary edges. Write $r(F)$ for graphic rank, $\nu(F)=|F|-r(F)$ for nullity and set

$$
        j_X=r(X)+\nu(Y),\qquad
        M_X=2r(X)+|Y|-r(E),\qquad L_X=3M_X+5 .
$$

Isolated vertices are immaterial. In the four-terminal setting write $c$ for the covariance, $p$ for the exact crossing probability and $h=1-q$. For $0<q\le1$ the two bounds $c\ge0$ and $hc\le p$ hold coefficientwise in the ordinary activities after multiplication by $Z^2$ if

$$
                   h\le\frac{2^{-L_X}}{(M_X+1)\sqrt{L_X}} .
$$

For the three-terminal quadratic comparison put $d=2j_X+1$. For $K=2$ or $4$ a sufficient condition is

$$
   h/q\le K/(\mathrm e^2(d+2)^2)
      \quad\Longrightarrow\quad h(m^2-u^2)\le Kqab .
$$

One may separately minimize $j_X$ and $M_X$ over all $X$. Both parameters are at most the smaller of the full rank and the full nullity after minimization, by using the two trivial partitions. The estimate with the full vertex count and the elementary estimate using the full cycle rank can still be better for some graphs.

### Tilting just the sparse part.

For the quadratic comparison use the activity $v_e$ on $X$ and $tv_e/q$ on $Y$ as the cluster parameter varies over $0<t\le1$. Remove $t^{|V|-r(X)}$ from all five partition weights. A configuration $F$ then contributes the power

$$
             r(X)-r(F)+|F\cap Y|\ \in\ [0,j_X] .
$$

The lower bound follows from $r(F)\le r(X)+|F\cap Y|$. For the upper bound use $r(F)\ge r(F\cap Y)$ and $\nu(F\cap Y)\le\nu(Y)$. Both extremes occur among all edge sets, at $F=X$ and $F=Y$. In particular the upper bound uses $\nu(Y)$ before contraction. At $t=q$ the activities are the given ones. The polynomial identities for $S,T,E(t)$ in the interpolation proof, with $E(t)$ denoting the difference of products there, are unchanged. The products bounded above have degree at most $2j_X+1$, and $DN$ and $C(A+B)$ have degree at most $2j_X$. The target and incident inequalities hold at each $t$ with the indicated activities. Thus both the derivative estimate and the optimized tilt apply with this $d$, proving the second assertion. In any independent separation test using this convention the independent activities must likewise be scaled only on $Y$.

### The range of complementary weights.

Write $M=M_X$ and $L=L_X$. We have $M\ge j_X\ge0$ by subadditivity of rank. For any complementary split $A,E\setminus A$ the quantity

$$
   r(A)+r(E\setminus A)-r(E)
$$

lies in $[0,M]$, since each rank is bounded by $r(X)$ plus the number of its edges from $Y$. The sum of the two nullities equals $\nu(E)$ minus this quantity. After normalization the complementary weights are therefore between $q^M$ and one. This also holds in every minor with the inherited edge partition. Indeed deletion reduces $|Y|$ by one for a deleted edge of $Y$, while a rank drop on deleting an edge of $X$ forces a rank drop in $X$ as well. Under contraction of a nonloop the total rank drops by one. If the edge is in $X$ its rank drops by one too, and otherwise $|Y|$ drops by one and the rank of $X$ cannot increase. Loops can simply be deleted. This proves that the inherited value of $M_X$ never increases.

### Reducing one coefficient.

Use the complementary assignment formula for the singles after contracting the doubles and deleting absent edges. Treat loops and parallel edges by the positive branch factors of the simple-graph reduction. A nonterminal leaf gives two choices with unchanged nullity. At a nonterminal vertex of degree two with distinct neighbors, equal colors on its two edges correspond to a single edge of that color joining the neighbors. Opposite colors give two choices with no through connection. In the first case suppression is a contraction followed by relabelling, and in the second both edges are deleted. Neither changes the sum of the two nullities on its branch. Thus this is a positive sum of two smaller complementary problems at a fixed coefficient. A connected piece with no labelled terminal attached to the rest by just one bridge can also be discarded. Summing its internal colors and the color of the bridge gives a positive factor independent of the remaining colors by additivity of nullity. The same applies to a separate unmarked component.

If a test is constant, the signed difference vanishes and the upper comparison is immediate. If there is no common relevant edge then the block factorization gives zero as well. Otherwise all terminals lie in one connected component. We may therefore work in a connected simple branch with no unmarked pendant piece and with all nonterminal degrees at least three. Write $R=r(X)$ now for the inherited part on this branch, and $T=|Y|+R-r(E)$, so $R+T\le M$. Count $s$ isolated vertices and $b$ components of size at least two in the spanning graph of $X$. Then

$$
        |Y|=s+b-1+T,\qquad 2|Y|\ge 3s+2b-8 .
$$

Indeed an isolated vertex needs three incidences of $Y$, reduced by at most two if marked. A nonsingleton component needs at least two incidences, counting an internal $Y$ edge twice. With fewer incidences it either contains a mark or is a discardable piece. A unique component occupying the whole graph has marks. The combined deficit is at most two per terminal. Consequently $s\le2T+6$ and $|Y|\le b+3T+5$.

### Counting only prescribed bits.

When two disjoint paths between terminal pairs exist, choose a pair of minimum total length over both pairings. Open both paths and close every edge leaving the first. This is an exact crossing certificate. It uses at most $L$ prescribed bits. The same count holds in the graph with one edge unavailable, using paths shortest in that graph and keeping the original component partition and incidence budget.

To prove the count, charge all prescribed $Y$ edges at cost at most $|Y|$. In one nonsingleton component of $X$ of size $v$, suppose $a$ vertices are on the paths. If $a=0$ there is no charge. If just one path meets this component the path edges cost at most $a-1$ and the remaining vertices cost at most $3(v-a)$ by the shortcut argument. This is at most $3(v-1)-1$ when $a\ge2$. For $a=1$ each off-path vertex costs at most one by simplicity, which suffices for $v\ge2$.

If both paths meet the component, number their vertices in the component in the induced order on each path, skipping intervening vertices elsewhere. The inversion argument is still valid, since the gaps in the full orders are at least the compressed gaps. Thus at most $a-1+\lfloor(a-2)/2\rfloor$ cross edges are prescribed there. The path edges cost at most $a-2$ and off-path vertices cost at most $3(v-a)$. The sum is again at most $3(v-1)-1$. Summing over the components gives the promised bound

$$
                  3R-b+|Y|\le 3(R+T)+5\le L .
$$


### Sign and upper comparison.

For the sign we may argue by induction on the number of ordinary edges. All previous branch reductions strictly decrease it, and the zero-edge case is constant. If there is more than one block, use induction on each shared block for its two local tests. Each is a proper minor. Complement symmetry equates the two expectations on every exclusive block, and independence of the block assignments multiplies the comparisons of nonnegative factors. Otherwise, in a single shared block each edge is relevant to both tests. For an edge $e$ a simple path realizing relevance to the second test splits at $e$ into disjoint paths between the endpoints of that test and the two ends of $e$. The preceding count applies in the graph without $e$, without paying for new low degrees there. A certified crossing makes $e$ pivotal.

The complementary coupling and flip estimate therefore give

$$
 P-N\ge\lambda(P+N),\qquad \lambda=2^{-L}/(2\sqrt L)
$$

for the unweighted positive and negative counts. Indeed each conditional pair of pivotal probabilities at $t,-t$ has average at least $2^{-L}(1-t^2)^{L/2}$ from the one certificate, and the integral of the last factor is at least $1/(2\sqrt L)$. As $M\lambda\le1$,

$$
        1-q^M\le Mh\le 2\lambda M/(M+1)\le 2\lambda/(1+\lambda).
$$

The normalized signed sum is at least $q^M P-N\ge0$.

For the upper comparison work on the whole reduced branch. A shared relevant edge implies two disjoint paths between the original terminal pairs. In fact a separator of size one would put the two pairs on opposite sides, with the separator itself allowed in either pair. Every simple path joining the ends of one test would use only edges on its side, so none could be relevant to both. This uses the vertex form of Menger's theorem, allowing length-zero paths at common terminals. Thus under fair bits the exact crossing probability is at least $2^{-L}$. In the normalized sum its mass divided by the number of configurations is at least $q^M2^{-L}$. The signed mass divided by the same number is at most $1/2$ by complementary pairing. Since $Mh\le1/2$ and $h\le2^{-L}$, this proves the upper comparison. All branches have positive common multipliers, so the two bounds hold for the original coefficient.

### Size of the improvement.

For $a\ge3$ join a complete graph on $a$ vertices to a prism on two cycles of length $a^2$ by three disjoint edges between them. Use the complete graph for $X$. Then $r(X)=a-1$, $|Y|=3a^2+3$, $r(E)=2a^2+a-1$ and $M_X=a^2+a+2$. The full nullity is $3a^2/2-3a/2+4$. Thus the exponential term can improve even over the better of the separate rank and nullity estimates. The factor $M_X$ is still unbounded on this family. These arguments provide sufficient conditions only.

## Keeping the degree factor in the three-terminal estimate

With the notation of the optimized size bound, take $d\ge20$ and $K\in\{2,4\}$. The quadratic comparison holds under the larger sufficient condition

$$
 \frac{1-q}{q}\le\frac K{B_d},\qquad
 B_d=\max\left\{(d+2)^2\left(\frac{d}{d-1}\right)^{2(d-1)}-4,
                         \frac{14}{3}d^2+40d\right\}.
$$

In particular the bound is rational for each integer degree. The same argument applies when the degree estimate comes from the partition of the edges. The two incident inequalities and the derivative inequality are the inputs.

### Proof.

The cases $q=1$ and $\min(a,b)=0$ follow as before. Otherwise put $y=\min(a,b)/(a+b)$, $R=m/(a+b)-1\ge0$. Because $B_d\ge14d^2/3$,

$$
 q^{-d}\le\exp(dK/B_d)\le\exp(6/(7d))\le 7/6 .
$$

For the last inequality use $6/(7d)\le1/7$ and $\exp(x)\le1/(1-x)$ for $0\le x<1$. Thus $R\le(7/6)d^2y$ by the derivative estimate.

If $dy\ge1$, take $s=1$ in the tilted estimate before replacing its degree factor by an exponential. Then $1+R\le(d/(d-1))^{d-1}(1+dy)$. The ratio $(1+dy)^2/(y(1-y))$ is increasing on $[1/d,1/2]$ by differentiation, and $1/(y(1-y))\ge4$. Subtracting this last term gives the first member of the maximum as a bound for $R(2+R)/(y(1-y))$.

If $dy<1$, the tilt $s=\sqrt{dy}$ still gives $R^2\le20dy$, without using any earlier bound on $1-q$. Combining with the new derivative bound gives the second member, since $1-y\ge1/2$. In either case $m^2-(a+b)^2\le B_d ab$, proving the implication. The first member of the maximum is strictly below $\mathrm e^2(d+2)^2$ by $\log(1+x)<x$. For the second use $40/d\le2$ and $\mathrm e^2>7$. The improved estimate still deteriorates with the degree.

## An entropy bound for the three-terminal comparison

Let $G=(V,E)$ be a finite graph with finite nonnegative activities $v_e$ and random-cluster weights $q^{k(F)}\prod_{e\in F}v_e$ on $F\subseteq E$, where $k$ counts all components and $0<q<1$. Fix distinct roots $i,j$ and a mark $w$. Write $N,A,B,C,D$ for the masses of complete separation, attachment of $w$ to $i$ only, attachment to $j$ only, connection of the roots alone and connection of all three. We use $Z=N+A+B+C+D$ and

$$
 S=N+A+B,\quad U=A+B,\quad T=S+q(C+D),\quad
 a=A/S,\quad b=B/S,\quad u=a+b,\quad m=(U+qD)/T .
$$

Thus $a,b$ are conditional on root separation. Identifying the roots multiplies the weight of separated configurations by $1/q$ while preserving that of joined configurations, so $m$ is the wired hit probability.

### Statement.

Write $\rho(F)=|V|-k(F)$ and $\nu(F)=|F|-\rho(F)$. Choose any partition $E=X\sqcup Y$ and set $J=2\rho(X)+\nu(Y)$. One may also take $J=\rho(E)$, as shown below. Put $h=1-q$ and $\sigma=\min(A,B)/Z$. If $\sigma>0$, set

$$
 L=\max\{1,\log(1/(q\sigma))\},\qquad
 H=1+\min\{2J,6\sqrt{JL}\}.
$$

Using the incident-edge comparison specified below, we obtain

$$
 \frac{h}{q}\le\frac{1}{25H^2}
 \quad\Longrightarrow\quad
             h(m^2-u^2)\le 4qab .
$$

If $\sigma=0$ the conclusion holds at every $q$. The logarithm involves the smaller unconditional attachment probability. In particular, for $J\ge2$, $q\ge1/2$ and $\sigma\ge J^{-c}$ with fixed $c>0$, the sufficient interval for $h/q$ has length at least a positive constant depending on $c$ times $1/(J\log J)$. This follows from $L\le 1+\log 2+c\log J$ and $H^2\le49JL$. The assertion concerns inputs satisfying the probability condition at the tested parameter.

### The incident-edge input.

Use the incident-edge inequality in the OpenAI source on self-dual random-cluster interfaces below one, source lemma `adjacent-rayleigh`. For a finite random-cluster graph at weight $0<t<1$, the indicators of two distinct edges sharing a vertex have nonpositive covariance. We invoke this preprint result for arbitrary finite nonnegative activities. No assertion about nonincident edges is needed.

To see the exact consequence, recompute the five masses and $S,T,U,Z,a,b,u,m$ at $t$, replacing $q$ by $t$ throughout. Add a probe from $i$ to $w$ of positive activity $\ell$ and an edge between the roots of variable positive activity. The derivative of the probe probability with respect to the logarithm of the root activity is the covariance of their indicators. In the graph without the probe, let $x$ be the probability of $i\sim w$. The probe odds are $\ell(1-(1-t)x)/t$ by splitting on that connection. Increasing the root activity therefore increases $x$ weakly. Taking the limits zero and infinity gives $m\ge(A+D)/Z$. Indeed the infinite limit contracts the root edge. The same argument applies to $j$. With $E_0=DN-CU$,

$$
 m-u=\frac{tE_0}{ST},\qquad
 m-\frac{A+D}{Z}=\frac{BT-(1-t)E_0}{ZT}.
$$

Substitution and exchange of the roots give

$$
             (1-t)(m-u)\le t\min(a,b).
$$

This settles the zero case at $q$. For the rest of the proof suppose $\sigma>0$ and $m>u$ at $q$, since otherwise the result is immediate.

### A rank statistic on independent edges.

At $t$ keep the activities in $X$ fixed and multiply those in $Y$ by $t/q$. Write $\theta=-\log t$. The resulting measure is an exponential tilt of independent edges of odds $v_e$ in $X$ and $v_e/q$ in $Y$. Up to an overall constant its density is $\exp(\theta R(F))$, where

$$
            R(F)=\rho(F)-|F\cap Y|+\nu(Y).
$$

This follows by expanding $t^{k(F)+|F\cap Y|}$. Use the presence bits in $X$ and the absence bits in $Y$. The statistic increases weakly in each bit and takes values between $0$ and $\rho(X)+\nu(Y)$. Indeed its minimum is at $F=Y$ and its maximum at $F=X$. Resetting a bit to zero lowers $R$ by zero or one.

The sum of these decreases is at most $J$. In $X$, only bridges of $F$ contribute and they form a forest of size at most $\rho(X)$. In $Y$, a contributing missing edge has its ends already connected by $F$. Adding all such edges together preserves rank. To bound their number, contract $F\cap X$. On the remaining set $Y$ the rank function is

$$
       \rho'(W)=\rho(W\cup(F\cap X))-\rho(F\cap X).
$$

Starting from $W=F\cap Y$, all contributing missing edges increase nullity one each. Their number is at most $|Y|-\rho'(Y)\le\nu(Y)+\rho(X)$. This proves the bound. If all activities are fixed one may simply use $R=\rho(F)$ and $J=\rho(E)$, by the bridge argument alone.

### Concentration for two independent samples.

Take two copies of the product law before tilting. Denote their expectation by $\mathbb E_0$, the sum of their statistics by $W$, its mean by $\mu$, and write $K(s)=\log\mathbb E_0\exp(s(W-\mu))$. The range of $W$ lies in $[0,2J]$. We give the entropy calculation, following the self-bounding method of Boucheron, Lugosi and Massart as discussed by Vondrak. For $Y_0>0$ write

$$
 \operatorname{Ent}(Y_0)=\mathbb E_0(Y_0\log Y_0)-
                 (\mathbb E_0Y_0)\log(\mathbb E_0Y_0).
$$

It is at most the sum of the expected entropies obtained by varying one bit at a time. For completeness, the entropy under a two-factor product equals the mean entropy in the first factor plus the entropy of its mean in the second. The latter is bounded by the mean of the second-factor entropies by convexity. Convexity follows by writing entropy as the expectation of $x\log(x/y)-x+y$ with $x=Y_0$ and $y=\mathbb E_0Y_0$. This function is jointly convex, since its second differential is $(dx-(x/y)dy)^2/x$. Induction proves the product inequality.

For a single bit the entropy is the minimum over constants $b_0>0$ of the bit expectation of $Y_0\log(Y_0/b_0)-Y_0+b_0$, by differentiation. Use $Y_0=\exp(sW)$ and $b_0=\exp(sW_i)$ where $W_i$ resets that bit to zero. The difference $W-W_i$ is binary and the sum of the differences is bounded by $2J$. Dividing the resulting entropy inequality by $\mathbb E_0\exp(sW)$ gives

$$
 sK'(s)-K(s)\le 2J(e^{-s}+s-1)
              \le J s^2 e^{\max(0,-s)} .
$$

Integrate the derivative of $K(s)/s$, whose limit at zero is zero. For $s>0$ integrate from zero to $s$. For $s<0$ integrate from $s$ to zero and multiply by $|s|$. It follows that

$$
 K(s)\le Js^2\ (s\ge0),\qquad
 K(s)\le J|s|(e^{|s|}-1)\le 2Js^2\ (-1\le s\le0).
$$

The last inequality uses convexity and $e<3$.

### Comparison of three positive products.

Interchange the roots if needed so $B\le A$ at $q$. Put $\theta_0=-\log q$, $y=B/U\in(0,1/2]$ and $R_0=m/u-1>0$, all at $q$. For varying $t$ suppress the argument of the five masses and use

$$
       P_t=(U+tD)S,\qquad Q_t=UT,\qquad B_t^*=BT .
$$

In this display $B$ is always the mass for the same labeled root. The incident-edge estimate at $t$ gives

$$
 P_t\le Q_t+\frac{t}{1-t} B_t^* .
$$

Each product, divided by $Z^2$ at its own parameter, is the expectation of a function of two samples with values in $[0,1]$. For instance $P_t$ uses a first-copy weight one on either single attachment and $t$ on full connection, multiplied by the second-copy indicator of root separation. For $Q_t$ and $B_t^*$ the first factor tests either attachment or the specified attachment, and the second factor equals one on separation and $t$ otherwise. At $q$ these expectations are all at least $q\sigma$, since $T\ge qZ$, $P_q>Q_q$ and $Q_q\ge B_q^*$. They have ratios $P_q/Q_q=1+R_0$ and $B_q^*/Q_q=y$.

Set $t=q\exp(-\Delta)$ with $0<\Delta\le1/H$. Going from $q$ to $t$ multiplies the first test function pointwise by at least $\exp(-\Delta)$ wherever it is positive, and does not increase the other two. All three experience the same tilt of the two-copy law. For any one of the three test functions $f$ frozen at $q$, let $\mathbb E_f$ denote expectation in the two-copy law at $q$ reweighted by $f$ and normalized. We claim that the ratio of any two values of $\mathbb E_f\exp(\Delta(W-\mu))$ is at most $\exp((H-1)\Delta)$.

The range of $W$ suffices if $H-1=2J$, including $J=0$. Otherwise $J>9L$ and $w_0=\sqrt{L/J}<1$. The hypothesis implies $\theta_0\le h/q\le1/(25H^2)\le w_0/4$ because $H^2\ge36JL$ and $L\ge1$. Also $\Delta\le1/H\le w_0$. Since $0\le f\le1$ and its expectation at $q$ is at least $\exp(-L)$, for $s=\pm w_0$ we have

$$
 \log\mathbb E_f e^{s(W-\mu)}
         \le L+K(\theta_0+s)-K(\theta_0)\le 3L .
$$

Here $K(\theta_0)\ge0$ by Jensen's inequality. The positive argument costs at most $25L/16$ and the negative one at most $2L$. By convexity of the log moment generating function and its zero value at zero, its value at $\Delta$ lies between $-3L\Delta/w_0$ and $3L\Delta/w_0$. The lower bound follows from the secant on $[-w_0,0]$. Taking ratios proves the claim.

Canceling the common tilt normalizer and using $t/(1-t)\le1/(e^\Delta-1)\le1/\Delta$ now gives

$$
             1+R_0\le e^{H\Delta}(1+y/\Delta).
$$


### Final estimate.

Choose $s=\min(1,\sqrt{Hy})$ and $\Delta=s/H$. If $Hy\le1$, convexity gives $e^s\le1+(e-1)s$ and $R_0\le(2e-1)\sqrt{Hy}$. Otherwise $R_0\le(2e-1)Hy$. In both cases $R_0^2\le25H^2y$ since $H\ge1$, $y\le1$ and $e<3$. Consequently $hR_0^2\le qy$. If $y\le1/4$, the incident-edge estimate at $q$ gives $hR_0\le qy$, whence $hR_0(2+R_0)\le3qy\le4qy(1-y)$. If $y\ge1/4$, then $h/q\le1/25\le y/4$, so $2hR_0\le2\sqrt{hqy}\le qy$. Now $hR_0(2+R_0)\le2qy\le4qy(1-y)$. Multiplication by $u^2$ proves the claimed inequality.

### Scope.

As an illustration, take $J=10^6$, $q\ge1/2$ and $\sigma\ge10^{-12}$. Then $L<29$, $H<33001$, and $h/q\le 1/(25\cdot33001^2)$ suffices. For the same rank parameter the degree estimate $4/(e^2(2J+3)^2)$ gives a shorter interval. When $L$ is of order $J$ or larger, the new estimate need not improve the degree estimate. Neither the argument nor the example yields an interval independent of the graph in the absence of further information.

## An interval using only the total attachment probability

The probability of attaching to just one root may be extremely small for one of the roots. The following refinement dispenses with a lower bound for that individual probability. Use the notation of the preceding entropy proof, including the same incident-edge input and the same product law before tilting. Write

$$
 D_*=\rho(X)+\nu(Y),\qquad \kappa=\rho(X)+\rho(Y)-\rho(E),\qquad
 \Gamma=\mathbb E_0 R+\kappa .
$$

Here $D_*$ is a rank bound, unrelated to the terminal mass $D$. When $U>0$ define

$$
 L_*=\max\{1,\log(Z/(qU))\},\qquad
 H_*=1+\min\{2D_*,5\max(L_*,\sqrt{\Gamma L_*})\}.
$$

Then

$$
 \boxed{\quad\frac{1-q}{q}\le\frac{1}{9H_*^2}
       \quad\Longrightarrow\quad
       (1-q)(m^2-u^2)\le4qab .\quad}
$$

If either attachment vanishes, including the case $U=0$, the conclusion follows at every $q$ from the incident-edge comparison. One may replace $\Gamma$ by $D_*+\kappa$ for a bound requiring no product expectation.

### A rank inequality for each configuration.

For one copy write $R_i$ for the statistic with bit $i$ reset to zero in the presence and absence convention. The number of contributing missing edges of $Y$ is at most

$$
 |Y\setminus F|-\rho(F\cup Y)+\rho(F).
$$

Indeed all such edges can be added first without increasing rank, leaving at least $\rho(F\cup Y)-\rho(F)$ further edges to account for the rank gain. The contributing edges in $X$ are independent bridges, at most $\rho(F\cap X)$ in number. Since $R=\rho(F)-|F\cap Y|+\nu(Y)$,

$$
 \sum_i(R-R_i)\le R+\rho(F\cap X)+\rho(Y)-\rho((F\cap X)\cup Y)
                 \le R+\kappa .
$$

The last inequality is diminishing returns for rank. Concretely, each edge added to $F\cap X$ has gain at least as large before adjoining $Y$ as after adjoining it. Also $0\le R\le D_*$. The zero-range case is treated separately below.

### A centered exponential bound.

Write $W=R^{(1)}+R^{(2)}$, $\mu=\mathbb E_0 W$ and $K(s)=\log\mathbb E_0 e^{s(W-\mu)}$. The preceding one-bit entropy inequality now gives

$$
 sK'(s)-K(s)\le(e^{-s}+s-1)(K'(s)+2\Gamma).
$$

In fact the tilted mean of $W+2\kappa$ is $K'(s)+2\Gamma$. For $G(s)=K(s)+2\Gamma s$ we obtain $(1-e^{-s})G'(s)-G(s)\le0$. Hence $G(s)/(e^s-1)$ decreases on either side of zero and tends to $2\Gamma$ there. Multiplying back by the denominator, reversing the inequality for negative $s$, gives

$$
                   K(s)\le 2\Gamma(e^s-1-s)\qquad(s\in\mathbb R).
$$


### The two different expectation scales.

Again take $B\le A$ at $q$, $y=B/U\in(0,1/2]$ and $R_0=m/u-1>0$. Use the nonnegative test functions for $P_q,Q_q,B_q^*$ from the preceding comparison. Call them $f_P,f_Q,f_B$. Their expectations at $q$ satisfy

$$
 \mathbb E_q f_P\ge\mathbb E_q f_Q=UT/Z^2\ge qU/Z,\qquad
 \mathbb E_q f_B=y\mathbb E_q f_Q .
$$

For any of these functions define $\psi_f(s)=\log\mathbb E_f e^{s(W-\mu)}$ under its normalized reweighting of the two-copy law at $q$. The comparison at $t=q e^{-\Delta}$ gives, for $\Delta>0$,

$$
 1+R_0\le
 e^{\Delta+\psi_{f_Q}(\Delta)-\psi_{f_P}(\Delta)}
 +\frac y\Delta e^{\Delta+\psi_{f_B}(\Delta)-\psi_{f_P}(\Delta)} .
$$

Indeed the first test loses at most a factor $e^{-\Delta}$ pointwise, while the other two can only decrease before tilting. The two-copy normalization cancels and $t/(1-t)\le1/\Delta$.

If $H_*=1+2D_*$, either difference of log moments is at most $2D_*\Delta$ by the range of $W$. Otherwise put $w=\min(1,\sqrt{L_*/\Gamma})$, with $w=1$ at $\Gamma=0$. Then $H_*=1+5L_*/w\ge6$. The hypothesis implies $\theta_0=-\log q\le(1-q)/q\le w/10$. For $0\le x\le 11w/10$,

$$
 2\Gamma(e^x-1-x)\le2\Gamma w^2(e^{11/10}-1-11/10)\le2L_* .
$$

Use the power series, $\Gamma w^2\le L_*$ and $e^{11/10}\le(11/4)(10/9)<31/10$. At $-w\le x\le0$ the bound is $\Gamma x^2\le L_*$. By $0\le f\le1$ and $K(\theta_0)\ge0$,

$$
 \psi_f(s)\le\log(1/\mathbb E_q f)+K(\theta_0+s)-K(\theta_0).
$$

It follows that $\psi_{f_P}(-w)\le2L_*$, $\psi_{f_Q}(w)\le3L_*$ and $\psi_{f_B}(w)\le3L_*+\log(1/y)$. Convexity and $\psi_f(0)=0$ bound the slopes at $0<\Delta\le w$ by the secants on the two sides of zero. Therefore

$$
 1+R_0\le e^{H_*\Delta}
       \left(1+\frac y\Delta\, e^{\Delta\log(1/y)/w}\right).
$$

In the range case the same formula holds with the last exponential replaced by one, with no restriction on $\Delta$.

### Balancing the small attachment.

First suppose $D_*\ge1$. Set $\Delta=\sqrt{2y}/H_*$. In the exponential case it is at most $w$ and

$$
 \frac{\Delta\log(1/y)}{w}
 \le\frac{2\sqrt2}{5e}<\frac3{14},
$$

because $\sqrt y\log(1/y)$ has maximum $2/e$ on $(0,1]$. Use $8/3<e<11/4$, $7/5<\sqrt2<10/7$ and $e^{3/14}\le14/11$. By the chord bound for $e^x$ on $[0,1]$,

$$
 \frac{R_0}{H_*\sqrt y}
 \le \frac{\sqrt2(e-1)}{H_*}+
      \frac e{\sqrt2}\begin{cases}
        1&\text{in the range case},\\
        14/11&\text{otherwise}.
      \end{cases}
$$

This is below three in both cases, since $H_*\ge3$ in the first and $H_*\ge6$ in the second. Thus $hR_0^2\le qy$. If $y\le1/4$, use $hR_0\le qy$ from the incident-edge input to get $hR_0(2+R_0)\le3qy\le4qy(1-y)$. If $y\ge1/4$, then $h/q\le1/81\le y/4$ gives $2hR_0\le2\sqrt{hqy}\le qy$. The desired inequality follows after multiplication by $u^2$.

### Zero rank range.

If $D_*=0$, the graph after removing loops is a forest. If the mark cannot reach one root in the positive support, one single attachment vanishes and the incident-edge inequality applies. Otherwise all three sites lie in one tree. Take their unique median. Let $x,y_0,z_0$ be the probabilities of the three paths from the median to the two roots and to the mark, respectively. Their edge sets are disjoint and the forest edges are independent, since every open edge lowers the component count by one. A path of length zero has probability one. With $d=1-xy_0>0$ the exact masses give

$$
 a=\frac{z_0 x(1-y_0)}d,\qquad b=\frac{z_0 y_0(1-x)}d,\qquad
 \frac{m-u}{q}=\frac{z_0xy_0(1-x)(1-y_0)}{d(1-hxy_0)} .
$$

When $z_0>0$ this last quantity is $ab\,d/[z_0(1-hxy_0)]\le ab/z_0$. Also $u\le z_0$ and $m\le z_0$ because root wiring reweights only the first two paths. Thus $h(m-u)(m+u)\le2hqab\le4qab$ at every $q$. The case $z_0=0$ is immediate.

### Quantitative scope.

Since $\Gamma\le D_*+\kappa\le 2\rho(X)+\nu(Y)$, the new bound needs only $U/Z$ to have an inverse polynomial lower bound to obtain an interval of order at least $1/(J\log J)$ for $J\ge2$. The logarithm contains no ratio between the two attachments. For the fixed-activity choice $X=E$, $\kappa=0$ and $\Gamma$ is the expected rank under independent edges of odds $v_e$. A deterministic upper bound for this mean is $\sum_e v_e/(1+v_e)$. The estimate can therefore use sparse independent sampling even on a graph of large rank. These are sufficient conditions at the tested input and leave the unrestricted coefficient-four question undecided.

## Using the total attachment estimate
For $X=E$ let $r$ denote full rank, so $D_*=r$, $\kappa=0$ and $\Gamma\le r$. Suppose $r\ge2$, $q\ge1/2$ and $(A+B)/Z\ge r^{-c_0}$ with $c_0$ fixed. Put $l=1+\log2+c_0\log r$. Then $L_*\le l$ independently of how unevenly the attachments split. The sufficient condition $h/q\le[9(1+5\max(l,\sqrt{rl}))^2]^{-1}$ follows by increasing the denominator in the total attachment theorem. In particular one attachment may decay faster than any power of $r$. If either is exactly zero the incident-edge result gives $m\le u$. Thus no continuity argument through a logarithm of zero is needed. The estimate still depends on the network.

## An analytic estimate for the coefficient two
There is also a concentration argument for the stronger inequality

$$
                  h(m^2-u^2)\le 2qab .
$$

It uses a polynomial approximation on a short interval in the logarithm of the cluster parameter. In addition to the incident-edge comparison it uses the target wiring inequality in the same OpenAI work. For an unwired target consisting of the two roots, the probability of hitting the target is at least its value after wiring. Equivalently $DN\ge CU$ in the mass notation, since the difference is $(1-t)(DN-CU)/(ZT)$ at parameter $t$. This invocation is for actual finite graphs at positive activities, with zero activities obtained by deletion.

### Parameters at the given graph.

Take $B\le A$. If $B=0$, the incident-edge bound settles the claim. Otherwise let

$$
 b_0=BT/Z^2,\quad L_0=\max(1,\log(1/b_0)),\quad
 w_0=\min(1,\sqrt{L_0/\Gamma}),\quad
 H_0=1+5L_0/w_0,\quad n_0=\lceil\log_2(4/b_0)\rceil ,
$$

where $w_0=1$ when $\Gamma=0$. With $H_*$ as in the total attachment estimate, a sufficient condition is

$$
   h/q\le\min\left\{\frac1{18H_*^2},\ \frac1{148 H_0 n_0^2}\right\}.
$$

On a forest the formula at zero rank range already proves the coefficient-two result. For $D_*\ge1$ and $m>u$ use $y=B/U$ and $R_0=m/u-1$. The earlier balancing argument gives $R_0^2\le9H_*^2 y$. It remains to control the term linear in $R_0$ when $y$ is small.

### A holomorphic form of the comparison.

Put $\theta=-\log q$ and $r=1/H_0$. Then $0<\theta\le r/4$ and $\theta\le w_0/10$. Let $s$ be complex. For $i=P,Q,B$ denote by $f_i(t)$ the two-sample test in the comparison of three positive products, retaining the same labeled root for the third test. Define entire functions by finite sums

$$
 A_i(s)=\mathbb E_q[f_i(e^{-s})e^{(s-\theta)(W-\mu)}],\qquad
 F(s)=(e^s-1)(A_P(s)-A_Q(s)).
$$

For real $s>0$, all three expectations have the same positive multiplier relative to their normalized expectations at $t=e^{-s}$ with the prescribed activity scaling. Indeed on each copy the law changes by the exponential of $(s-\theta)R$ up to normalization. The incident bound and target wiring give

$$
                    0\le F(s)\le A_B(s),\qquad F(0)=0 ,
$$

because $P_t-Q_t=t(DN-CU)$. At $\theta$ one has $A_B(\theta)=b_0$, $A_Q(\theta)=b_0/y$ and $F(\theta)=(h/q)R_0 A_Q(\theta)$.

For $|s|\le r$ each test in absolute value is bounded by $e^{r+\theta} f_i(q)$, as its nonzero values are one or $e^{-s}$. Every $\mathbb E_q f_i(q)$ is at least $b_0$. In the centered exponential bound replace the probability scale by $L_0$. At both $\pm w_0$ the log moment under reweighting by $f_i(q)$ is at most $3L_0$, since $K(\theta\pm w_0)\le2L_0$ and $K(\theta)\ge0$. By convexity its value at $\Re s-\theta$ is at most $3L_0(r+\theta)/w_0$. Consequently

$$
 |A_i(s)|\le e^{(r+\theta)(1+3L_0/w_0)}A_i(\theta)
           \le4 A_i(\theta).
$$

Here $r+\theta\le5r/4\le w_0$ and $e^{5/4}<4$. Since $r\le1/6$, $e^r-1\le1/5$. Hence $|F(s)|\le2$ on the disk, and $|F(s)|\le4b_0$ on the real segment $[0,r/2]$.

### A derivative bound with logarithmic degree.

Let $V$ be the Taylor polynomial of $F$ at zero of degree $n_0$. Cauchy's coefficient estimate gives, for $0\le s\le r/2$,

$$
 |F(s)-V(s)|\le4(s/r)^{n_0+1}\le b_0 s/r .
$$

Thus $|V|\le 9 b_0/2$ there. At any point in the segment take the longer subinterval from that point to an endpoint. Its length is at least $r/4$. On an interval of length $\ell$ a polynomial of degree $n$ bounded by $M$ has endpoint derivative at most $2n^2 M/\ell$. Indeed map to $[-1,1]$ and interpolate at $\cos(j\pi/n)$ for $0\le j\le n$. At one the cardinal polynomial derivatives alternate in sign by their factored forms. The sum of their absolute values is the derivative at one of the interpolant with values $(-1)^j$, namely the Chebyshev polynomial $\cos(n\arccos x)$, whose derivative at one is $n^2$. Reflection handles the other endpoint. Therefore $|V'|\le36 n_0^2 b_0/r$. Since $V(0)=0$, adding the Taylor remainder gives

$$
                   F(\theta)\le37 n_0^2 b_0 H_0\theta .
$$

Divide by $A_Q(\theta)$ and use $\theta\le h/q$ to obtain $R_0\le37n_0^2H_0y$.

### Combining the two estimates.

Under the stated hypotheses $2(h/q)R_0\le y/2$ and $(h/q)R_0^2\le y/2$. Their sum is at most $y\le2y(1-y)$. Multiplication by $qu^2$ proves the claim. In particular when $\Gamma=O(J)$ and both unconditional single attachments are at least $J^{-c}$ for fixed $c>0$ with $q\ge1/2$, one has $H_*^2=O(J\log J)$ and $H_0n_0^2=O(\sqrt J(\log J)^{5/2})$ as $J\to\infty$. The sufficient range for the stronger comparison thus includes a constant times $1/(J\log J)$ under these hypotheses. No such lower bound on the attachment probabilities is known uniformly over activities.

## Limit of the argument

For nonnegative $g,k$ and $z>0$ the strict product test expands to $4gk<hz(qz-2g-2k)$. Thus either $g\ge qz/2$ or $k\ge qz/2$ rules out a negative self-pair score. The entropy bound gives the coefficient-four test when $h/q\le 1/(25H^2)$, with $H=1+\min\{2J,6\sqrt{JL}\}$. Here $J$ is the rank parameter and $L$ uses the smaller unconditional attachment probability as specified above. For probabilities bounded below by an inverse power of $J$ this gives an interval of order at least $1/(J\log J)$ as $J$ grows. It does not exclude all negative self-pairs.

## Mathematical supplements

[Mixed edge scalings in the three-terminal comparison](Mixed-scalings.md) / [PDF](Mixed-scalings.pdf) / [TeX](Mixed-scalings.tex)

[Rank and product tests](mixed_product.py) / [Output](mixed_product.txt)

Run from this directory with Python 3.11 or newer. Keep assertions enabled.

```text
python -B mixed_product.py
```

The mixed scaling result gives a sufficient interval depending on a partition and its shared rank. The unrestricted comparison remains outside this conclusion.

## Three-terminal pressure estimates

Sections 2 to 4 derive the two pressure inputs used by the mixed scaling argument. Section 5 gives a different, sufficient tree test for the coefficient-four problem. A failed test leaves the original inequality undecided.

Run `python -B tree_check.py` with Python 3.11 or newer and assertions enabled.

[Tree bounds and pressure proof](Tree-bounds.md) / [Rational tests](tree_check.py) / [Output](tree_check.txt)

[Degree and cactus bounds](Tree-degree.md) / [Degree and cactus bounds source](Tree-degree.tex) / [Degree and cactus bounds PDF](Tree-degree.pdf)

## Further bounds

The uniform factor two holds for a cactus skeleton with two-terminal substitutions and the three designated vertices on the skeleton. The degree bound depends on the graph. See the [proof](Tree-degree.md).

## Further results

[A larger range for the coefficient four](Additional-results.md)

## Cycle rank at most four

For every cluster weight strictly between zero and one, the coefficient-four inequality holds on every graph of cycle rank at most four and after arbitrary two-terminal edge substitutions. The proof separates a finite polynomial calculation from the operations used to recover all graphs in this class. The unrestricted question remains open.

[Proof](Rank-four.md) / [Paper](Rank-four.pdf) / [Source](Rank-four.tex) / [Programs and counts](Cone-calculation.md)

## Three-terminal coefficients and composition

The coefficient-four criterion holds for every three-terminal host of cycle rank at most six or with at most sixteen ordinary edges, including arbitrary two-terminal replacements. A stronger allocation result gives the two upper margins after gluing. The unrestricted criterion remains open here.

[Theorem and proof](Coefficient-cone.md) / [PDF](Coefficient-cone.pdf) / [TeX](Coefficient-cone.tex) / [Programs and output](cone/README.md)

## Repeated changes at the three sites

Attaching an arbitrary two-terminal network to any pair of the three sites or moving a site along a new two-terminal network preserves the coefficient inequalities with the stated allocation. The sites after the operation specify the next step. One consequence covers the last three vertices of the third power of a path of any length and the associated gluing at two roots. No global size bound applies to the resulting networks.

[Theorem and proof](Extensions.md) / [PDF](Extensions.pdf) / [TeX](Extensions.tex) / [Arithmetic](extensions.py) / [Output](extensions.txt)

Run **python -B extensions.py** with Python 3.11 or later. The 3600 equalities use polynomial interpolation. The coefficient signs and induction are proved separately.

## Unions along a common triple

When two networks share all three sites and no other vertices, the coefficient inequalities with a movable deduction are preserved. A linear test for the deduction reduces the sign calculation to 21 pairs of rays. This permits any number of stars on the same hubs. After making two such networks, identify just their two roots to obtain the stated four margins for the roots and marks.

[Proof](Three-site-unions.md) / [Paper](Three-site-unions.pdf) / [TeX](Three-site-unions.tex) / [Finite starting classes and four margins](Coefficient-cone.md)

Use Python 3.11 or later with assertions enabled. Run **python -B unions.py** for the [direct expansion](unions.py) and compare the [table](unions.txt). Run **python -B interpolate.py** for the [interpolation and partition calculations](interpolate.py) and compare the [output](interpolate.txt). Both programs use only the standard library.

## A three-vertex cover with arbitrary marks

Theorem 2 gives the quadratic test with constant four for arbitrary choices of the mark and the two roots on this graph class. It also permits a movable deduction at each monomial.

Here a cover is a set of at most three vertices meeting every edge. There is no bound on the number of vertices outside it. The transfer and its separate reconstruction address the four margins and the three-site allocation.

[Proof](Cover.md) / [Paper](Cover.pdf) / [TeX](Cover.tex) / [Transfer](hubs.py) / [Counts](hubs.txt) / [Partition inversion](lattice.py) / [Output](lattice.txt)

Run **python -B hubs.py** and **python -B lattice.py** in this directory with Python 3.11 or later and assertions enabled. Both calculations use only the standard library. Compare their coefficient digests and the two output files. The general question beyond this class is separate.

## Four covering vertices containing the queries

When a vertex cover of at most four vertices contains all query sites, the four activity coefficient inequalities and the three-site allocation hold for every cluster weight strictly between zero and one. Direct edges, arbitrarily many exterior stars on any of the four triples or on the full cover, and two-terminal replacements are included. For three covering vertices the companion result allows arbitrary query positions. The general problem remains separate.

[Proof](Marked.md) / [Paper](Marked.pdf) / [TeX](Marked.tex) / [Signs](marked.py) / [Output](marked.txt) / [Refinement sums](spectra.py) / [Output](spectra.txt)

Run **python -B marked.py** and **python -B spectra.py** in this directory with Python 3.11 or later and assertions enabled. The first calculation tests 8,709,120 polynomials on 1,134 product columns. The second compares every column with a product formula for its 225 cumulative sums and checks the single-edge maps and query weights. The paper explains the two distinct roles of these programs.

## One exterior query site

A vertex cover of size at most four may miss one distinct query site. At cluster weight $0<q<1$, all four coefficient inequalities still hold. For three sites the adjusted sum is at least $(2-q)z$ and the allocation constant improves to $4-q$. The stronger sum bound also holds with arbitrary site placements on a graph with a three-vertex cover. The example on $K_{2,3}$ shows first-order sharpness for the sum bound as $q$ tends to zero. The host graph must meet the cover hypotheses before any two-terminal replacements.

Read [Theorem 3 and its proof](Marked.md#a-single-marked-vertex-outside-the-cover) or the [paper](Marked.pdf) with its [source](Marked.tex). Run **python -B linear.py**, **python -B exterior.py** and **python -B scorecheck.py** with Python 3.11 or later in this directory. Leave assertions enabled. The calculation uses the local transfer modules and tests 115,240,320 signs for the exterior site. A separate implementation compares 345,600 score vectors.

[Linear tests](linear.py) / [Output](linear.txt) / [Exterior site](exterior.py) / [Output](exterior.txt) / [Score check](scorecheck.py) / [Output](scorecheck.txt)

## A simultaneous restriction on all edges

In any least-edge failure, the wired responses of ordinary root connection and mark attachment have the same strict sign at every edge. Summing over an incident star bounds the gap in the coefficient-four test. The argument gives necessary conditions only.

[Derivation](Response.md) / [Exact examples](response.py) / [Expected output](response.txt)

## Component sizes and three-terminal connectivity bounds

A connected-component estimate proves the coefficient-four test when $1-q\le4/(n^2-4)$. Connected cuts give sufficient conditions at all cluster weights for dense graphs. The unrestricted case remains separate. A sharper expansion keeps only cuts separating the two specified vertices. This gives sufficient conditions in terms of bridges and a direct link even when the rest of the graph has unrestricted size.

[Detailed proof](Components.md) / [PDF](Components.pdf) / [TeX](Components.tex)

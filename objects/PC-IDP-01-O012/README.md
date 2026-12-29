# Two terminal pairs in a finite random-cluster law

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-O012 · First edition · v1.0.0

**Subject** · Probability theory

Which interface, graph size and activity restrictions imply nonnegative connectivity covariance? The sign question is distinct from bounds on its ratio to an exact crossing probability.

## Definition and normalization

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
In the earlier gluing identity put $w_1=xu+c_1$, $n_1=1-x-u+w_1-p_1$, $M_{1x}=p_1(1-hx)$ and $M_{2v}=p_2(1-hv)$. Then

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

In the claimed interval $1-q^r\le r(1-q)$ and $q^r\ge1-r(1-q)$, giving $C(q)>0$ and $(1-q)C(q)\le q^r$. This completes the coefficient proof. The program in \texttt{coefficient-band} groups the ordered edge sets independently on five vertices and checks both the zero polynomials and an endpoint comparison. It is a check of the argument on that graph.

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
The fixed OpenAI source cited in this study contains the incident-edge comparison under the label \texttt{lem:adjacent-rayleigh} and the lemma on wiring an unwired target. They are inputs to the last argument. The four-terminal coefficient proof above instead uses only the independent-bit inequality and the graph decomposition. For comparison, the notes by Liuning Peng discuss two-copy coefficients at independent percolation and attachment rules. The work by Steve and Remy Altes concerns specified trees of blocks. The restrictions in the two displayed intervals are part of the conclusions. No priority claim for these intervals is made.

[Research article](../../articles/PC-IDP-01-A012/README.md) · [Problem family](../../families/PC-IDP-01-F012/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-190](../../entries/PC-IDP-01-190/README.md) | Five nonisolated internal vertices | Partially Resolved |
| [PC-IDP-01-191](../../entries/PC-IDP-01-191/README.md) | Two coefficient bounds for exact crossings | Partially Resolved |
| [PC-IDP-01-192](../../entries/PC-IDP-01-192/README.md) | Eliminating repeated star centers | Partially Resolved |
| [PC-IDP-01-193](../../entries/PC-IDP-01-193/README.md) | Replacing one edge by a network | Partially Resolved |
| [PC-IDP-01-194](../../entries/PC-IDP-01-194/README.md) | Successive two-vertex gluings | Partially Resolved |
| [PC-IDP-01-195](../../entries/PC-IDP-01-195/README.md) | Error propagation along a chain | Partially Resolved |
| [PC-IDP-01-196](../../entries/PC-IDP-01-196/README.md) | Alternation in an eight-vertex chain | Partially Resolved |
| [PC-IDP-01-197](../../entries/PC-IDP-01-197/README.md) | Strict covariance in the tested class | Partially Resolved |
| [PC-IDP-01-198](../../entries/PC-IDP-01-198/README.md) | A path criterion for equality | Partially Resolved |
| [PC-IDP-01-199](../../entries/PC-IDP-01-199/README.md) | Connectivity on unrestricted graphs | Open |
| [PC-IDP-01-200](../../entries/PC-IDP-01-200/README.md) | Recursive three-vertex interfaces | Partially Resolved |
| [PC-IDP-01-201](../../entries/PC-IDP-01-201/README.md) | Sharpness of the lower coefficient | Partially Resolved |
| [PC-IDP-01-202](../../entries/PC-IDP-01-202/README.md) | A common bag of size four | Partially Resolved |
| [PC-IDP-01-203](../../entries/PC-IDP-01-203/README.md) | Defect and marginal tests at three terminals | Partially Resolved |
| [PC-IDP-01-204](../../entries/PC-IDP-01-204/README.md) | Eighteen covering vertices for defect allocation | Partially Resolved |
| [PC-IDP-01-205](../../entries/PC-IDP-01-205/README.md) | Sixteen inputs for stars and triangles | Partially Resolved |
| [PC-IDP-01-206](../../entries/PC-IDP-01-206/README.md) | Local checks at six vertices | Partially Resolved |
| [PC-IDP-01-207](../../entries/PC-IDP-01-207/README.md) | Strictness of the three-terminal defect | Partially Resolved |
| [PC-IDP-01-208](../../entries/PC-IDP-01-208/README.md) | Adding adjacent probes | Partially Resolved |
| [PC-IDP-01-209](../../entries/PC-IDP-01-209/README.md) | Disjoint paths and a separating vertex | Partially Resolved |
| [PC-IDP-01-210](../../entries/PC-IDP-01-210/README.md) | Equality from the lower estimate | Partially Resolved |
| [PC-IDP-01-211](../../entries/PC-IDP-01-211/README.md) | An extra edge breaks the small table list | Partially Resolved |
| [PC-IDP-01-212](../../entries/PC-IDP-01-212/README.md) | A six-vertex obstruction with relaxed inputs | Partially Resolved |
| [PC-IDP-01-213](../../entries/PC-IDP-01-213/README.md) | A four-vertex obstruction for the upper test | Partially Resolved |
| [PC-IDP-01-214](../../entries/PC-IDP-01-214/README.md) | Which vertices can be measured | Literature review |
| [PC-IDP-01-215](../../entries/PC-IDP-01-215/README.md) | Formal statements and evidence of proof | Literature review |
| [PC-IDP-01-216](../../entries/PC-IDP-01-216/README.md) | Removing a branch restriction at six vertices | Partially Resolved |
| [PC-IDP-01-217](../../entries/PC-IDP-01-217/README.md) | Chains of modules with two constrained sides | Partially Resolved |
| [PC-IDP-01-218](../../entries/PC-IDP-01-218/README.md) | One arbitrary side in each module | Partially Resolved |
| [PC-IDP-01-219](../../entries/PC-IDP-01-219/README.md) | A joint bound on two margins | Partially Resolved |
| [PC-IDP-01-220](../../entries/PC-IDP-01-220/README.md) | Sharpness from a double star | Partially Resolved |
| [PC-IDP-01-221](../../entries/PC-IDP-01-221/README.md) | A six-capacity polyhedron | Partially Resolved |
| [PC-IDP-01-222](../../entries/PC-IDP-01-222/README.md) | Joining two consecutive degrees | Partially Resolved |
| [PC-IDP-01-223](../../entries/PC-IDP-01-223/README.md) | A decomposition into 130 inputs | Partially Resolved |
| [PC-IDP-01-224](../../entries/PC-IDP-01-224/README.md) | Refinement of a multilinear certificate | Partially Resolved |
| [PC-IDP-01-225](../../entries/PC-IDP-01-225/README.md) | Orientation of the output terminals | Literature review |
| [PC-IDP-01-226](../../entries/PC-IDP-01-226/README.md) | The five-state module identity | Partially Resolved |
| [PC-IDP-01-227](../../entries/PC-IDP-01-227/README.md) | A threshold on two strengthening constants | Partially Resolved |
| [PC-IDP-01-228](../../entries/PC-IDP-01-228/README.md) | From wiring to numerical comparisons | Partially Resolved |
| [PC-IDP-01-229](../../entries/PC-IDP-01-229/README.md) | A numerical lower bound for arbitrary sides | Construction reviewed |
| [PC-IDP-01-230](../../entries/PC-IDP-01-230/README.md) | Normalization in a six-vertex reduction | Partially Resolved |
| [PC-IDP-01-231](../../entries/PC-IDP-01-231/README.md) | Different root and separator assumptions | Literature review |
| [PC-IDP-01-232](../../entries/PC-IDP-01-232/README.md) | The unrestricted upper bound remains open | Open |
| [PC-IDP-01-233](../../entries/PC-IDP-01-233/README.md) | One remaining root-pair test | Partially Resolved |
| [PC-IDP-01-234](../../entries/PC-IDP-01-234/README.md) | A margin when mark connectivity is larger | Partially Resolved |
| [PC-IDP-01-235](../../entries/PC-IDP-01-235/README.md) | Measuring each root with one mark | Partially Resolved |
| [PC-IDP-01-236](../../entries/PC-IDP-01-236/README.md) | A reduction to a self-pair | Partially Resolved |
| [PC-IDP-01-237](../../entries/PC-IDP-01-237/README.md) | A continuous family of self-tests | Partially Resolved |
| [PC-IDP-01-238](../../entries/PC-IDP-01-238/README.md) | A weaker universal numerical constant | Partially Resolved |
| [PC-IDP-01-239](../../entries/PC-IDP-01-239/README.md) | A one-sided linear criterion | Partially Resolved |
| [PC-IDP-01-240](../../entries/PC-IDP-01-240/README.md) | Two slack terms under gluing | Partially Resolved |
| [PC-IDP-01-241](../../entries/PC-IDP-01-241/README.md) | Parallel closure at three terminals | Partially Resolved |
| [PC-IDP-01-242](../../entries/PC-IDP-01-242/README.md) | Series closure with a shared root | Partially Resolved |
| [PC-IDP-01-243](../../entries/PC-IDP-01-243/README.md) | Series closure of the linear test | Partially Resolved |
| [PC-IDP-01-244](../../entries/PC-IDP-01-244/README.md) | Testing a fixed series map | Partially Resolved |
| [PC-IDP-01-245](../../entries/PC-IDP-01-245/README.md) | An effective activity for extending a root | Partially Resolved |
| [PC-IDP-01-246](../../entries/PC-IDP-01-246/README.md) | A strong edge from the mark | Partially Resolved |
| [PC-IDP-01-247](../../entries/PC-IDP-01-247/README.md) | A polynomial and graph audit | Partially Resolved |
| [PC-IDP-01-248](../../entries/PC-IDP-01-248/README.md) | Attribution of the two-copy method | Literature review |
| [PC-IDP-01-249](../../entries/PC-IDP-01-249/README.md) | The coefficient-four question | Open |
| [PC-IDP-01-250](../../entries/PC-IDP-01-250/README.md) | Joint approximation of edges and partitions | Partially Resolved |
| [PC-IDP-01-251](../../entries/PC-IDP-01-251/README.md) | Common neighbors as representatives | Partially Resolved |
| [PC-IDP-01-252](../../entries/PC-IDP-01-252/README.md) | Bundles and a weak added star | Partially Resolved |
| [PC-IDP-01-253](../../entries/PC-IDP-01-253/README.md) | Four neighbors suffice for a sign test | Partially Resolved |
| [PC-IDP-01-254](../../entries/PC-IDP-01-254/README.md) | Independent thinning in the supercritical regime | Partially Resolved |
| [PC-IDP-01-255](../../entries/PC-IDP-01-255/README.md) | A covariance test for every supercritical constant | Partially Resolved |
| [PC-IDP-01-256](../../entries/PC-IDP-01-256/README.md) | Vanishing connectivity at and below criticality | Partially Resolved |
| [PC-IDP-01-257](../../entries/PC-IDP-01-257/README.md) | Margins at and above the sparse threshold | Partially Resolved |
| [PC-IDP-01-258](../../entries/PC-IDP-01-258/README.md) | An effective activity across blocks | Partially Resolved |
| [PC-IDP-01-259](../../entries/PC-IDP-01-259/README.md) | Fourteen unconstrained weights | Partially Resolved |
| [PC-IDP-01-260](../../entries/PC-IDP-01-260/README.md) | Counting parallel bundles | Partially Resolved |
| [PC-IDP-01-261](../../entries/PC-IDP-01-261/README.md) | Connectivity margins for graphs of cycle rank at most six or with at most sixteen edges | Partially Resolved |
| [PC-IDP-01-262](../../entries/PC-IDP-01-262/README.md) | An equivalent normalized ratio | Construction reviewed |
| [PC-IDP-01-263](../../entries/PC-IDP-01-263/README.md) | A common endpoint | Partially Resolved |
| [PC-IDP-01-264](../../entries/PC-IDP-01-264/README.md) | Ten vertices and cycle rank | Literature review |
| [PC-IDP-01-265](../../entries/PC-IDP-01-265/README.md) | From ten vertices to smaller certificates | Partially Resolved |
| [PC-IDP-01-266](../../entries/PC-IDP-01-266/README.md) | Exponent patterns at six internal vertices | Partially Resolved |
| [PC-IDP-01-267](../../entries/PC-IDP-01-267/README.md) | Four integer sums from two colors | Partially Resolved |
| [PC-IDP-01-268](../../entries/PC-IDP-01-268/README.md) | A ten-vertex computation | Partially Resolved |
| [PC-IDP-01-269](../../entries/PC-IDP-01-269/README.md) | Orbit coverage and direct checks | Partially Resolved |
| [PC-IDP-01-270](../../entries/PC-IDP-01-270/README.md) | A limiting ratio of modulus one | Partially Resolved |
| [PC-IDP-01-271](../../entries/PC-IDP-01-271/README.md) | Three-connected augmented cores | Partially Resolved |
| [PC-IDP-01-272](../../entries/PC-IDP-01-272/README.md) | Crossing necessity at a separator | Partially Resolved |
| [PC-IDP-01-273](../../entries/PC-IDP-01-273/README.md) | Replacing the remote piece | Partially Resolved |
| [PC-IDP-01-274](../../entries/PC-IDP-01-274/README.md) | Essential operations at the boundary | Partially Resolved |
| [PC-IDP-01-275](../../entries/PC-IDP-01-275/README.md) | Loss of reachability at a weak edge | Partially Resolved |
| [PC-IDP-01-276](../../entries/PC-IDP-01-276/README.md) | No cancellation in the first crossing term | Partially Resolved |
| [PC-IDP-01-277](../../entries/PC-IDP-01-277/README.md) | Uniformity near a boundary face | Partially Resolved |
| [PC-IDP-01-278](../../entries/PC-IDP-01-278/README.md) | A limitation on a five-vertex complete graph | Partially Resolved |
| [PC-IDP-01-279](../../entries/PC-IDP-01-279/README.md) | Fifteen arbitrary weights | Partially Resolved |
| [PC-IDP-01-280](../../entries/PC-IDP-01-280/README.md) | Essential operations and a quantitative margin | Partially Resolved |
| [PC-IDP-01-281](../../entries/PC-IDP-01-281/README.md) | Dependence on the adjacent case | Construction reviewed |
| [PC-IDP-01-282](../../entries/PC-IDP-01-282/README.md) | At most eleven vertices in an irreducible core | Partially Resolved |
| [PC-IDP-01-283](../../entries/PC-IDP-01-283/README.md) | Transmission of a ratio margin | Partially Resolved |
| [PC-IDP-01-284](../../entries/PC-IDP-01-284/README.md) | Reachability under compression | Partially Resolved |
| [PC-IDP-01-285](../../entries/PC-IDP-01-285/README.md) | Overlap with a cycle-rank-six report | Literature review |
| [PC-IDP-01-286](../../entries/PC-IDP-01-286/README.md) | Reducing while keeping terminal degrees | Partially Resolved |
| [PC-IDP-01-287](../../entries/PC-IDP-01-287/README.md) | Six and seven internal vertices | Partially Resolved |
| [PC-IDP-01-288](../../entries/PC-IDP-01-288/README.md) | A labeled coverage calculation | Partially Resolved |
| [PC-IDP-01-289](../../entries/PC-IDP-01-289/README.md) | A two-color census through eleven vertices | Partially Resolved |
| [PC-IDP-01-290](../../entries/PC-IDP-01-290/README.md) | A second calculation with rollback | Partially Resolved |
| [PC-IDP-01-291](../../entries/PC-IDP-01-291/README.md) | A separating interval for heterogeneous scales | Partially Resolved |
| [PC-IDP-01-292](../../entries/PC-IDP-01-292/README.md) | Normalizing a mixed boundary | Partially Resolved |
| [PC-IDP-01-293](../../entries/PC-IDP-01-293/README.md) | A lower term from lost reachability | Partially Resolved |
| [PC-IDP-01-294](../../entries/PC-IDP-01-294/README.md) | A quantitative leading crossing term | Partially Resolved |
| [PC-IDP-01-295](../../entries/PC-IDP-01-295/README.md) | Bounding the remainder by half | Partially Resolved |
| [PC-IDP-01-296](../../entries/PC-IDP-01-296/README.md) | Uniform thresholds and parallel free edges | Partially Resolved |
| [PC-IDP-01-297](../../entries/PC-IDP-01-297/README.md) | The gap beyond the boundary theorem | Open |

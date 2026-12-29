# Refinement of a multilinear certificate

The reported refinement covers 11424416900 combinations with 138307558 direct sign tests.

An axis is expanded from 31 to 130 tables. At a potentially negative position all relevant positive terms must be restored before discarding the position.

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

## A finite test for the joint defect
In this section use $b=1+t=1/q$ and $\Lambda=b^2(1+2t)$. For terminal states $0,1,2,3,4$ (all separate, one specified singleton, all joined), let $W=(A,B_1,B_2,B_3,C)$ sum the weights $b^{n-k(F)-\rho}\prod_{e\in F}z_e$ with $\rho=0,1,1,1,2$ respectively. Use symmetric tables $N$ whose entry $N_{ij}$ represents the product $W_iW_j$ without doubling. As linear functionals write

$$
 D=AC-\sum_{i<j} B_iB_j,\qquad
 F_i=AB_i+\sum_{j\ne i}B_iB_j+bB_i C-tD,\qquad
 P_{ij}=F_i+F_j-D-B_iB_j .
$$

Here the indices of $B$ run from one to three. Suppose the entries and all these functionals are coefficientwise nonnegative in the activities and $t$. Write $E_{ij}$ for unit entries in slots $ij,ji$ (once on the diagonal), $J=E_{04}$ and

$$
 U_{ij}=E_{ij}+\mathbf1_{\{1\le i<j\le3\}}J,\qquad
 \widetilde U_{ij}=\begin{cases}U_{ij}&j=4,\\ bU_{ij}&j<4.\end{cases}
$$

With $0\le i\le j\le4$ and $04$ excluded, $N=D(N)J+\sum N_{ij}U_{ij}$. Indeed the correction counts the three terms subtracted in $D$.

Fix an activity monomial. At degree $k$ in $t$, let $S=D_k$ and $T=D_{k-1}$, taking $D_{-1}=0$. Read the nine capacities $\alpha_i,\beta_i,w_i$ from the coefficients of $N_{0i},bN_{i4},N_{jl}$ at degree $k$, with $\{i,j,l\}=\{1,2,3\}$. Put $u_i=\alpha_i+\beta_i$. The conditions on $F_i,P_{ij}$ are exactly

$$
 u_i+w_j+w_l\ge T,\qquad
 u_i+u_j+w_1+w_2+w_3\ge 2T+S\quad(i\ne j).
$$

The first sum counts two mixed slots incident to $i$. Adding two such inequalities counts the common slot twice, and the subtraction in $P_{ij}$ counts it once. The six capacities $u_i,w_i$ are nonnegative.

For $S,T>0$ the vertex list up to permutations, with $B=S+T$, is

$$
\begin{array}{ccc|r}
 (u_1,w_1)&(u_2,w_2)&(u_3,w_3)&\text{multiplicity}\\ \hline
 (0,0)&(0,T)&(0,B)&6\\
 (0,0)&(0,0)&(T,2T+S)&3\\
 (0,0)&(T,0)&(T,B)&6\\
 (0,0)&(B,0)&(B,T)&6\\
 (T,0)&(T,0)&(T,S)&3\\
 (T,0)&(B,0)&(B,0)&3\\
 (T+S/2,0)&(T+S/2,0)&(T+S/2,0)&1
\end{array}
$$

Here is a rational verification procedure. Normalize $S=1$. For every six of the twelve rows solve the six equalities simultaneously for the constant and linear terms in $T$ using the same pivots. Discard singular matrices. For each slack $a+cT$ impose $T\ge-a/c$ if $c>0$, $T\le-a/c$ if $c<0$, and reject $a<0$ if $c=0$. Include singleton intersections at positive $T$. Of 924 matrices 494 are invertible. The feasible formulas cover the positive ray and give the displayed 28 distinct vertices. The recession cone is the full nonnegative orthant, by the signs of the rows and the coordinate bounds. Thus any feasible point is a convex combination of these vertices plus unused nonnegative capacities. On the boundary increase both $S,T$ by $\epsilon$ and each of the six coordinates by $3\epsilon$. This is feasible. Compactness of the finite weight simplex yields the same decomposition on taking a limit.

Split each positive $u_i$ between $\alpha_i$ and $\beta_i$ in the given ratio, using that same ratio on all contributing vertices and the unused part. Independent choices of the two endpoints of each split realize these ratios by convex combination. The resulting list $\mathcal R$ consists of 116 coefficient pairs $(a,c)$ for vectors $Sa+Tc$ of length nine. The numbers of distinct first and second coordinates of the pairs are 23 and 41.

The number $D_k$ occurs twice. It is the demand $S$ at degree $k$ and $T$ at degree $k+1$. Multiplying the convex weights at these two degrees gives a coupling with the correct marginals even if the decompositions differ. Hence a unit of $D_k$ may require any vector $a+td$ among $23\cdot41$ combinations. For each combination look first for $l=1$, then $l=2$, and choose $(a,c),(e_1,d),\ldots,(e_l,d)$ in $\mathcal R$, allowing repetition, with

$$
 c+\sum_{j=1}^l e_j\ \le\ la+d
$$

coordinate by coordinate. The two counts by least $l$ are 623 and 320. The justification is the identity

$$
 (1+lt)(a+td)=(a+tc)+t\sum_{j=1}^l(e_j+td)
                   +t(la+d-c-\sum_j e_j).
$$

The first terms pay for exactly $1+lt$ copies of $J$. Multiply by the missing factor of $(1+t)(1+2t)$ to align all choices with nonnegative coefficients. A final multiplication by $b$ converts $\beta_i$ back to its slot and the other capacities to multiples of $bU$. The unused capacities and the diagonals are free. Thus $\Lambda N$ is a nonnegative polynomial combination of the fourteen $\widetilde U_{ij}$ and the 116 tables

$$
 bJ+\sum_\nu(a_\nu+tc_\nu)\widetilde U_\nu,\qquad(a,c)\in\mathcal R .
$$

Here $\nu$ denotes the corresponding off-diagonal slot. Doubling a half-integral table and halving its weight does not change the cone. This is a reduction to a finite test. The sign of a host applied to these inputs needs a separate verification.

## Completeness of the negative-coefficient screen
An initial axis has fourteen free tables and seventeen covers. The covers consist of three singleton columns with two choices for each, one singleton and the opposite double column with six choices, or two distinct double columns with three choices. Every split table dominates the corresponding cover $bJ+t\sum_{\nu\in I}\widetilde U_\nu$ with a nonnegative linear combination of free tables left over. To see this, in each row of the vertex list use the positive $T$ coefficients. The first and second rows respectively contain two double columns or a singleton and its opposite double. Rows three and four contain a singleton and its opposite double. The last three contain all singletons. Use the chosen split for each singleton. If the table is doubled, double the cover.

Replacing one axis by these combinations cannot create a negative coefficient unless a contributing old entry had a negative coefficient. Evaluating every such candidate from its full sum preserves the complete negative list by induction, even if cancellations occur. There are $130^2+40\cdot130^4$ final assignments. For the integer sign extraction, each matrix has sum at $t=1$ at most 64, local rank sum at most ten, and the absolute score polynomial has coefficient sum at most eight. Thus each coefficient is bounded by $64^4 2^{10}8=2^{37}$ in magnitude, and degree is at most $4\cdot2+10+1=19$. At base $2^{40}$ the lowest negative coefficient, if any, has its top bit set because all preceding nonnegative digits fit without a carry. A negative total also fails. If every coefficient is nonnegative, all top bits vanish. This explains the sign test, independently of how many positions the program reports visiting.

## Dependence on the inputs

The difference between the full and direct counts is $11286109342$. To omit an assignment safely, its potential negative terms must all be absent or covered by a verified nonnegative lower bound. If positive terms were temporarily suppressed for screening, failure of that screen requires evaluation of the restored coefficient.

## Further results

[Companion calculations](Additional-results.md)

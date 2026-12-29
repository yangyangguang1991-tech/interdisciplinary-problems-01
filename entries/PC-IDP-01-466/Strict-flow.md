# Strict log-concavity of flow tails in Bernoulli networks

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Entry](README.md) / [Paper](Strict-flow.pdf) / [TeX](Strict-flow.tex) / [Sources](references.md)

[Program](orientation.py) / [Output](orientation.txt)  
[Program](strictness.py) / [Output](strictness.txt)  
[Program](stability.py) / [Output](stability.txt)  
[Program](two_switch.py) / [Output](two_switch.txt)  
[Program](spare.py) / [Output](spare.txt)  
[Program](terminal_cuts.py) / [Output](terminal_cuts.txt)  
[Program](sixteen.py) / [Output](sixteen.txt)  

[Program](twelve.py) / [Output](twelve.txt)  
[Program](reconstruct.py) / [Output](reconstruct.txt)  

## Statement and attribution

For independent Bernoulli bonds we determine the equality cases in the log-concavity of the upper tails of maximum flow. Our argument uses two return arcs from each vertex, a cubic derivative identity and propagation of equality through conditioning. It includes a finite lower bound for the determinant gap. No priority claim is made for the strict form.

The weak inequality answers [Nikita Gladkov, Conjecture 1.4](https://arxiv.org/pdf/2408.08457v2#page=2). It is proved by [Xu Cao and Wenxuan Xiao, Log-Concavity of Maximum Flows in Random Networks](https://doi.org/10.5281/zenodo.25332540). We credit that paper for orientation reversal, the directed representation and the polynomial method for random flows. Their second version, [Disjoint paths and log-concavity in random networks](https://doi.org/10.5281/zenodo.25720964), uses loads and treats more general capacities and dependent choices. The polynomial results used in this approach are due to Branden and Huh. We include the weak argument to make the strictness proof self-contained. The remaining question in the entry is [Gladkov, Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19), concerning fitted Poisson means.

## The weak comparison

Consider a finite multigraph with distinct vertices $s,t$. Each edge is directed or undirected and has unit capacity when present. The edges are independently present with arbitrary probabilities in $[0,1]$. An undirected edge has only one unit shared between its directions. Fixed nonnegative integral capacities are also allowed. Write $K$ for the maximum integral flow from $s$ to $t$, and put $S_k=\Pr(K\ge k)$, with $S_0=1$.

**Weak comparison (Cao and Xiao).** For all integers $k\ge1$,
$$
 S_k^2\ge S_{k-1}S_{k+1}.
$$
Consequently $S_k^{1/k}$ is nonincreasing for $k\ge1$, or equivalently $\log(S_k)/k$ is nonincreasing with the extended convention $\log 0=-\infty$.

This gives the assertion of [Gladkov, Conjecture 1.4](https://arxiv.org/pdf/2408.08457v2#page=2) for bond percolation. The disjoint witnesses for a connection furnish edge-disjoint paths and conversely. They may share vertices. For integral flows one can cancel opposite uses of undirected edges and remove circulations to recover paths. The proof gives the probability inequality directly. It makes no assertion of coefficientwise nonnegativity in the individual odds.

## The orientation model

Give every edge of a fixed loopless undirected multigraph an independent random orientation, possibly deterministic and with arbitrary biases. Use unit capacity in the chosen direction. Parallel edges are distinct. Let $D$ be the set of vertex indegree vectors of **all** orientations of this graph. Even the edges given deterministic directions in the probability law are free to be reoriented when forming $D$. Each indegree vector occurs only once in this set, whatever the number of orientations yielding it. Write $e_i$ for the coordinate vector at vertex $i$.

**Reversal identity.** If the realized orientation has indegree vector $d$, then
$$
 K\ge k\quad\Longleftrightarrow\quad d+k(e_s-e_t)\in D .
$$
In fact, reverse $k$ arc-disjoint paths to increase the indegree at $s$ by $k$, decrease that at $t$ by $k$ and leave all other indegrees unchanged. Conversely choose an orientation with the indicated new indegrees. Put one unit of flow, in the realized direction, on precisely those edges whose directions differ. At every vertex the outflow minus inflow is the new indegree minus the old one. This gives a feasible flow of value $k$.

**Exchange.** For $a,b\in D$ and $a_i>b_i$ there exists $j$ with $a_j<b_j$ for which both
$$
 a-e_i+e_j,\qquad b+e_i-e_j
$$
belong to $D$. To see this, choose two orientations realizing $a,b$. Retain their disagreeing edges in the direction of the first orientation. The indegree minus outdegree in this digraph is $a-b$. No edge enters the set of vertices from which $i$ is reachable. The sum of $a-b$ over this set is therefore nonpositive, and the set contains a vertex $j$ with $a_j<b_j$. Reverse a directed path from $j$ to $i$ in the first orientation and the reverse path in the second. This proves the exchange. A constant-sum nonnegative integer set with this simultaneous exchange property is called M-convex.

## The probability as a normalized coefficient

Fix any integer $M\ge2$, independently of the number $m$ of edges. For a multi-index $\alpha$ use $x^\alpha=\prod_i x_i^{\alpha_i}$ and $\alpha!=\prod_i\alpha_i!$. Introduce
$$
 F(x)=\sum_{a\in D}\frac{x^{a+M e_t}}{(a+M e_t)!}.
$$
The translation preserves exchange. For edge $e$ with endpoints $u,v$ let $p_e$ be the probability its head is $v$. Put $\partial_i=\partial/\partial x_i$ and form the degree-$M$ polynomial
$$
 H=\left(\prod_{e=uv}\big((1-p_e)\partial_u+p_e\partial_v\big)\right)F .
$$
Each term of the expanded operator corresponds to an orientation, has its probability as weight and differentiates by the indegree vector $d$ of that orientation. Acting on $x^\alpha/\alpha!$ this gives $x^{\alpha-d}/(\alpha-d)!$ if $d\le\alpha$ coordinatewise and zero otherwise. For $\beta_k=k e_s+(M-k)e_t$, therefore,
$$
 \beta_k!\,[x^{\beta_k}]H
 =\Pr(d+\beta_k\in D+M e_t)=S_k,\qquad 0\le k\le M .
$$
The orientation probabilities enter in the operator. Counting realizations a second time in $F$ would invalidate the identity.

The [M-convex set theorem of Brändén and Huh](https://arxiv.org/pdf/1902.03719#page=31), Theorem 3.10, shows that $F$ is Lorentzian. Their [Corollary 2.11](https://arxiv.org/pdf/1902.03719#page=13) gives closure under the nonnegative directional derivatives used here. We give the required quadratic statement and its proof below as well.

Take $1\le k<M$. The Hessian of the quadratic $\partial_s^{k-1}\partial_t^{M-k-1}H$ has at most one positive eigenvalue. Its principal submatrix with indices $s,t$ in that order is
$$
 \begin{pmatrix}S_{k+1}&S_k\\ S_k&S_{k-1}\end{pmatrix}.
$$
Indeed its entries are the corresponding full derivatives of $H$ of order $M$. If its determinant were positive, the two nonnegative diagonal entries would both be positive and the form would be positive definite on their plane. This contradicts the Hessian bound. The determinant inequality proves the result in the orientation model since $M$ is arbitrary.

## Reduction from edge percolation

Replace any fixed integral directed capacity by that many parallel deterministic arcs. A fixed undirected capacity can first be replaced by that capacity in each direction, since cancelling opposite flows recovers a feasible net flow. Discard loops throughout.

For each random undirected edge $uv$ of probability $p$, replace it by **two independent directed Bernoulli arcs** of probability $p$, one in each direction. This preserves the law of $K$. To prove this, fix all the other edges and omit $uv$. Let $c$ be the current minimum cut capacity. A source side contains $s$ and excludes $t$. Its cut capacity counts arcs leaving it and undirected edges crossing it. The intersection of two minimum source sides is again minimum. Indeed the outgoing capacity is submodular. For two source sides the excess of the sum of their capacities over the sum for their intersection and union counts precisely the directed capacity between their two differences, in either direction. An undirected edge can be counted using one arc in each direction. Both intersection and union have capacity at least $c$, proving the assertion.

If a minimum cut keeps $u,v$ together there is no increase under either replacement. Otherwise every minimum cut separates them and all do so in the same direction, since two opposite choices would have an intersection containing neither endpoint. Thus a single one of the two directed arcs determines whether every old minimum cut rises. The increase is exactly one if it does and zero otherwise, by integrality and the unit bound on the increase of an old minimum cut. This gives the same conditional law as the undirected edge. The cut and flow values agree by integral max-flow min-cut. For completeness one can obtain this equality on the directed representation by augmenting from zero along positive residual paths until none exists. Each augmentation can be integral and increases the bounded value. The final reachable set from $s$ then has every outward arc saturated and every inward arc unused. Repeating the replacement one edge at a time proves the claim.

Finally replace a directed Bernoulli arc $u\to v$ by two new private vertices $a,b$, fixed arcs $u\to a$ and $b\to v$, and an edge between $a,b$ independently oriented toward $b$ with probability $p$. In this orientation the gadget carries at most one unit from $u$ to $v$, and it can carry that unit. In the other orientation conservation at $a,b$ forces all three arc flows to vanish. Extending a flow along each working chain and restricting it back thus preserve the optimum for every realization of these orientations. This is precisely the orientation model above. No restriction on the probabilities or the topology was used.

## A self-contained quadratic argument

We record the needed special case of the Lorentzian argument to make the dependence on normalization and exchange explicit. Let $J$ be a finite nonempty M-convex set of nonnegative integer vectors of total degree $d\ge2$, and $F_J=\sum_{\alpha\in J}x^\alpha/\alpha!$. After $d-2$ nonnegative directional derivatives, the Hessian has at most one positive eigenvalue. The assertion includes zero polynomials. The proof below uses real symmetric linear algebra.

**Coordinate derivatives.** A coordinate differential monomial $\partial^\gamma$ leaves the normalized generating polynomial of
$$
 J_\gamma=\{\alpha-\gamma:\alpha\in J,\ \alpha\ge\gamma\}.
$$
When nonempty this set still has exchange. In the two simultaneous moves the coordinate reduced in each vector is strictly larger than the corresponding coordinate of the other vector, so the lower bounds survive. At degree two the Hessian $A$ has entries $A_{ij}=\mathbf1_{\{e_i+e_j\in J_\gamma\}}$, including the diagonal. Delete zero rows and columns. If $2e_i$ is present, then $e_i+e_j$ is present for every active $j$. Indeed, if a vector using $j$ did not use $i$, exchange at coordinate $j$ with $2e_i$ forces $e_i+e_j$.

Among indices with diagonal zero, the condition $A_{ij}=0$ is an equivalence relation. For transitivity suppose $A_{ij}=A_{jk}=0$ while $A_{ik}=1$, with $i,j,k$ distinct. Take an allowed pair $e_j+e_\ell$ using $j$. Its other index differs from $i,j,k$. Exchange at $j$ with $e_i+e_k$ forces a pair joining $j$ to $i$ or $k$, impossible. Thus $A$ equals the all-ones matrix minus the all-ones blocks of these classes. Its quadratic form is nonpositive on the hyperplane with coordinate sum zero, as required.

**Positive directions.** Induct on the number of strictly positive directions, the other derivatives being coordinate derivatives. Remove one positive direction $z$ to leave a homogeneous cubic $C$. If $C$ is zero there is nothing to prove. Write $A_i$ for the Hessian of $\partial_i C$ and $A$ for the Hessian of the derivative of $C$ along $z$. By induction each $A_i$ has at most one positive eigenvalue. Symmetry of third derivatives gives
$$
 A=\sum_i z_i A_i,\qquad A_i z=A e_i.
$$

The matrix $A$ is nonnegative and its graph on active indices is connected. To see this, do all coordinate derivatives first. The residual exponent set has total degree at least three and has exchange. Its vectors form a connected graph under unit transfers, since applying exchange toward another vector decreases the sum of absolute differences. Adjacent vectors share a positive coordinate. All pairs of distinct coordinates present in one vector give positive off-diagonal entries of $A$, because the remaining derivatives are strictly positive and can consume every other unit. Every index in such a vector is active, including one supported alone, which gives a positive diagonal entry. This proves connectedness, with a singleton allowed.

Work only on those active coordinates. For each $i$,
$$
 z^{\mathsf T}A_i z=(Az)_i>0.
$$
Thus $A_i$ is nonpositive on the subspace of $u$ with $u^{\mathsf T}A_i z=0$, since otherwise one obtains a positive definite two-plane. Subtracting the $A_i$-projection of any $u$ onto $z$ gives
$$
 u^{\mathsf T}A_i u\le\frac{((Au)_i)^2}{(Az)_i}.
$$
Multiplying by $z_i$ and summing yields $u^{\mathsf T}A u\le u^{\mathsf T}A L A u$ with $L$ the diagonal matrix having entries $z_i/(Az)_i$. Hence $B=L^{1/2}A L^{1/2}$ satisfies $B\preceq B^2$ in quadratic form order. Each eigenvalue obeys $\lambda\le\lambda^2$.

The positive vector $w=L^{-1/2}z$ satisfies $Bw=w$. Conjugating $B$ by the diagonal matrix of $w$ gives a nonnegative matrix with row sums one. All eigenvalues have modulus at most one by taking a component of maximum modulus in an eigenvector. An eigenvector for one is constant in the conjugated coordinates, by propagation of a maximum through the connected graph. Since $B$ is real symmetric, one is a simple eigenvalue. The preceding quadratic inequality leaves no other positive eigenvalue. Congruence gives the same bound for $A$, completing the induction.

Approximate each nonnegative direction by strictly positive directions. Hessians converge entrywise and positivity on a fixed two-plane is open, so the bound persists. This establishes the required quadratic statement.

## Consequences and scope

On the positive part of the survival sequence the ratios $S_j/S_{j-1}$ decrease weakly, and their first $k$ terms have geometric mean $S_k^{1/k}$. Once a survival probability vanishes, all subsequent terms vanish. In a locally finite connected graph take the induced balls about $s$ large enough to contain $t$. The event of $k$ edge-disjoint finite paths is the increasing union over these balls. Passing to limits proves the same inequalities there.

The conclusion does not by itself give [Gladkov, Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). For example, abstract survival probabilities $1,1/2,1/4,0,\ldots$ are log-concave. The Poisson mean matching the first positive index is $\log 2$, giving a second tail of $(1-\log 2)/2<1/4$. This example concerns the logical implication between properties of distributions. It is not proposed as a network realization.

## Strictness and the equality cases

The next argument strengthens the weak inequality for independent Bernoulli edges. It uses two deterministic return arcs at every vertex to keep certain quadratic forms strictly positive in the directions needed for conditioning.

**Theorem.** For a finite mixed network with independent Bernoulli unit edges and fixed nonnegative integral capacities, for every $k\ge1$,
$$
 S_k^2=S_{k-1}S_{k+1}
 \quad\Longleftrightarrow\quad
 S_k=0\ \text{or}\ S_{k+1}=1 .
$$
The same holds for a countable network with events witnessed by finite paths. In particular this covers locally finite bond percolation. If $0<S_{k+1}<1$, then $S_{k+1}^{1/(k+1)}<S_k^{1/k}$.

**Linear algebra.** Let $A$ be real symmetric with at most one positive eigenvalue. Suppose $z^{\mathsf T}Az>0$. The form is nonpositive on the hyperplane $y^{\mathsf T}Az=0$. If on that hyperplane $x^{\mathsf T}Ax=0$, then $Ax=0$. Indeed, applying nonpositivity to $x+\lambda y$ for both signs of arbitrarily small $\lambda$ gives $y^{\mathsf T}Ax=0$ for all $y$ on the hyperplane. The vector $z$ completes it to the entire space.

**Return arcs.** Work first on the finite oriented graph obtained above. Add two deterministic arcs from every vertex other than $s$ to $s$, including auxiliary vertices. No simple path from $s$ to $t$ can use a new arc, so the maximum flow is unchanged. They are ordinary edges when forming $D$ and have fixed heads only in the derivative operator.

Take $M=k+1$ and apply the orientation derivatives and $\partial_s^{k-1}$ to $F$. Denote the resulting Hessian by $A$. Its $(i,j)$ entry is the probability of feasibility of net supply
$$
 (k-1)e_s+e_i+e_j-(k+1)e_t .
$$
The reversal identity for this demand has the same proof. Reverse precisely the arcs of an integral unit-capacity flow to obtain the specified change of indegrees. Conversely the set of changed arcs gives the flow. Units with both endpoints at $t$ cancel. In particular the submatrix on $s,t$ is as before. Moreover
$$
 1\ge A_{ij}\ge S_{k+1}\qquad\text{for all }i,j .
$$
When $k+1$ paths from $s$ to $t$ exist in the original graph, send the two extra units first to $s$ on the new arcs whenever needed and then use those paths. This works even for $i=j$. Cycles in the constructed flow are allowed.

Suppose equality holds with $S_k>0$. Then $S_{k-1},S_{k+1}>0$. Set $r=S_k/S_{k-1}$ and $x=e_s-r e_t$. Since $x^{\mathsf T}A e_t=x^{\mathsf T}Ax=0$ and $A_{tt}>0$, the observation gives $Ax=0$.

**Propagation under one revelation.** Choose any genuinely random edge. Let $v$ be its vector of head probabilities. Omit its directional derivative to leave a cubic $C$. Let $B_l$ be the Hessian of $\partial_l C$ for a possible head $l$. The quadratic result gives at most one positive eigenvalue for each $B_l$, and symmetry gives
$$
 A=\sum_l v_l B_l,\qquad B_l v=A e_l.
$$
In particular $v^{\mathsf T} B_l v=(Av)_l\ge S_{k+1}>0$ and $x^{\mathsf T}B_l v=0$. Hence $x^{\mathsf T}B_l x\le0$. Their weighted sum is zero. Every head of positive probability therefore gives equality, and the observation applied to $B_l$ and $v$ gives $B_l x=0$. Its $s,t$ submatrix is exactly the conditional tail matrix when this head is fixed. Thus in either branch
$$
 S_k^{(l)}=r S_{k-1}^{(l)},\qquad S_{k+1}^{(l)}=r S_k^{(l)} .
$$
If the probability at index $k-1$ vanishes, the other two vanish in all further subbranches. Otherwise the same argument applies with the same $r$. Reveal all orientations. Some deterministic leaf of positive probability has $K\ge k-1$. At this leaf the two identities and $r>0$ force $r=1$. By weak log-concavity all previous successive ratios are at least $r$ and at most one. Thus $S_{k+1}=1$. The reverse implication in both endpoint cases is immediate by monotonicity.

**Countable networks.** Use a countable independent orientation model obtained by replacing each edge locally as before. Its finite exhaustion by complete gadgets has the correct flow laws. Since any fixed number of finite paths uses only finitely many edges, the limits agree with the desired probabilities. We condition only in the orientation model. It is not necessary for the replacement to preserve joint laws of other observables.

To pass the propagation argument to the limit, fix one edge with head vector $v$ and restrict the finite matrices to $s,t$ and its two endpoints, omitting repeated indices. Add the return arcs separately on each finite graph. All entries are probabilities, including those of $B_l$ for either possible head. Pass to a common convergent subsequence of these bounded matrices. A principal submatrix and its limit have at most one positive eigenvalue since strict positivity on a two-plane persists under small perturbations. The matrix identities survive restriction because $v$ is supported on the retained indices. The tail submatrices converge to the required unconditional and conditional probabilities by finite witnesses. The lower bound by $S_{k+1}$ also passes to the limit. The observation and the propagation argument now apply without assuming equality at a finite stage.

Repeat for any finite list of revealed edges in an enumeration. The two conditional identities hold almost surely at each stage. By convergence of bounded conditional-expectation martingales their limits are the corresponding identities for event indicators. On the event $K\ge k-1$ of positive probability the first identity gives $r=1$. The argument with the preceding ratios finishes the proof. Finally strict decrease of the geometric means follows because the newest ratio is strictly below the last of the preceding ratios when $0<S_{k+1}<1$.

## A quantitative bound for finite networks

Consider a finite network with independent Bernoulli unit capacities of arbitrary parameters and fixed integral capacities. The terminals are $s,t$ and the maximum integral flow is $K$. Set $S_j=\Pr(K\ge j)$ with $S_0=1$. Let $n$ count one for each nondeterministic directed arc and two for each nondeterministic undirected edge. Deterministic capacities are excluded from this count. The weak log-concavity theorem and the orientation representation are due to [Cao and Xiao](https://doi.org/10.5281/zenodo.25332540), with a [later version](https://doi.org/10.5281/zenodo.25720964). We give an explicit bound for the gap by following the Hessian under successive conditionings.

**Theorem.** Fix $k\ge1$ and put $a=S_{k-1}$, $b=S_k$, $c=S_{k+1}$ and $D=b^2-ac$. If $0<c<1$ then for every $0<\theta<1$,
$$
 1-c\ \le\ 
 \left(\frac1c+\frac{k+1}{\theta c\sqrt{(1-\theta)c}}
 \sum_{j=1}^n\left(\frac2{\theta c}\right)^j\right)\sqrt D .
$$
In particular the gap is strictly positive for $S_k>0$ and $S_{k+1}<1$. When $c=0$, the gap is exactly $b^2$. If $b=0$ or $c=1$ it vanishes. The displayed estimate does not have a uniform positive constant independent of network size, and no optimality is claimed.

In the notation of the return-arc argument write $H=A$. Besides the lower bound $c$ we have $H_{ij}\le a$, since a flow with these supplies decomposes after cycle removal into paths to $t$ with at least $k-1$ paths from $s$. All these facts apply after any conditioning on heads. The same quadratic argument proves weak log-concavity at all indices in these conditional networks.

## A single conditioning step

At a node of the conditioning tree reuse $a,b,c,D$ for its conditional quantities. Assume $c>0$ and write $r=b/a$, $x=e_s-r e_t$. The next edge has head distribution $v$. For each $l$ in its support let $B_l$ be the conditional Hessian after fixing its head at $l$, with tails $a_l,b_l,c_l$ and gap $D_l$. The cubic formed by omitting this edge derivative has a symmetric tensor of third derivatives, so
$$
 H=\sum_l v_l B_l,\qquad B_l v=H e_l .
$$
Set $w_l=v^{\mathsf T}B_l v=(Hv)_l\ge c$, $T_l=H_{tl}\le a$ and $u_l=(Hx)_l$. For a symmetric matrix $A$ with at most one positive eigenvalue and a vector $y$ with $y^{\mathsf T}Ay>0$, the matrix
$$
 \frac{(Ay)(Ay)^{\mathsf T}}{y^{\mathsf T} A y}-A
$$
is positive semidefinite. Indeed, subtract the $A$-projection onto $y$ from any test vector. The remaining vector is $A$-orthogonal to $y$ and cannot have positive quadratic form, since that would give a positive definite plane.

Apply this observation to $H,e_t$. Since $x^{\mathsf T} H e_t=0$ and $x^{\mathsf T} H x=-D/a$, the two-vector Cauchy inequality gives
$$
 u_l^2\le (D/a)(T_l^2/a-H_{ll})\le D(1-c/a).
$$
Apply the same observation to $B_l,v$. Then
$$
 P_l=u_l^2/w_l-x^{\mathsf T} B_l x\ge0,\qquad
 \sum_l v_l P_l\le D(1/c-1/a)+D/a=D/c .
$$
Writing $m_l=b_l-r a_l=x^{\mathsf T}B_l e_t$, Cauchy now gives
$$
 |m_l-u_l T_l/w_l|\le \sqrt{P_l(T_l^2/w_l-a_l)} .
$$
Put $L_l=T_l^2/w_l$ and $U_l=u_l^2/w_l$. We have
$$
 m_l^2\le\big(\sqrt{L_l U_l}+\sqrt{(L_l-a_l)P_l}\big)^2.
$$
Furthermore $D_l=m_l^2+a_l(P_l-U_l)$ by expansion. Inserting the preceding bound and regrouping shows that
$$
 D_l\le\big(\sqrt{(L_l-a_l)U_l}+\sqrt{L_l P_l}\big)^2 .
$$
Both quantities are at most $2L_l(U_l+P_l)$. Since $L_l\le a^2/c$, $U_l\le D/c$ and $a\le1$, this proves
$$
 \sum_l v_l\max\{D_l,m_l^2\}\le 4D/c^2 .
$$
In particular no division by a child probability $a_l$ or $c_l$ is needed in this estimate.

## Following a successful leaf

Reveal the $n$ independent orientations in any fixed order. Use superscript $(j)$ for the random conditional quantities after $j$ reveals and reserve $a,b,c,D$ for the root. Put $q=\theta c$ and let $G_j$ be the event that $c^{(i)}\ge q$ for every $i\le j$. The probability of $\{K\ge k+1\}\cap G_n$ is at least $c-q$. Indeed at the first node with $c^{(i)}<q$ the conditional success probability is smaller than $q$, and the first such nodes are disjoint.

Define $m^{(j)}=b^{(j)}-r^{(j-1)}a^{(j)}$ on $G_{j-1}$ and zero elsewhere, where $r^{(i)}=b^{(i)}/a^{(i)}$ on $G_i$. By the one-step estimate,
$$
 \mathbb E\big[\mathbf1_{G_j}D^{(j)}\big]\le(4/q^2)^j D,\qquad
 \mathbb E\big[(m^{(j)})^2\big]\le(4/q^2)^j D .
$$
These follow by induction from the conditional inequalities at nodes in $G_{j-1}$, retaining only children in $G_j$ for the gap. On $G_j$, the difference $r^{(j)}-r^{(j-1)}$ equals $m^{(j)}/a^{(j)}$ with $a^{(j)}\ge q$. On $\{K\ge k+1\}\cap G_n$ the final ratio is one. Telescoping on this event and applying the triangle inequality in $L^2$ yields
$$
 \sqrt{c-q}(1-r)\le\frac{\sqrt D}{q}\sum_{j=1}^n(2/q)^j .
$$
Finally log-concavity through index $k$ gives $b\ge r^k$ by multiplying the first $k$ ratios. Since $c=br-D/a$,
$$
 1-c\le 1-r^{k+1}+D/a\le(k+1)(1-r)+\sqrt D/c .
$$
Here $0\le D\le1$ and $a\ge c$. Combining the bounds gives the stated result.

This quantitative estimate concerns independent Bernoulli bonds with finite network size. It does not imply the adjacent fitted-mean comparison in [Gladkov, Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19).


## Two-switch reduction for fitted tails

For a nonnegative integral variable $X$ write $S_k(X)=\Pr(X\ge k)$. Put $T_{n,k}(p)=S_k(\operatorname{Bin}(n,p))$ and define $G_{n,k}$ for $1\le k\le n$ by
$$
 G_{n,k}(T_{n,k}(p))=T_{n,k+1}(p),\quad 0\le p\le1.
$$
The $n$-trial comparison means support in $[0,n]$ and $S_{k+1}(X)\le G_{n,k}(S_k(X))$ for all such $k$. Budget zero permits only zero. We use the comparisons for gains above a fixed minimum. The Poisson question for bond percolation is [Gladkov, Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19).

We give the scalar facts needed below. These facts are also used in the single-switch and seven-edge arguments of this entry. For $1\le k<n$ the derivative on the interior is
$$
 G'_{n,k}(T_{n,k}(p))=\frac{(n-k)p}{k(1-p)}
$$
by differentiation of binomial tails. In particular $G_{n,k}$ is convex. At $x=T_{n,k}(p)$ with $0<p<1$ let $L$ be its tangent line, and put
$$
 A=T_{n-1,k}(p),\qquad B=T_{n-1,k-1}(p).
$$
Then $A<x<B$ and
$$
 L(A)=T_{n-1,k+1}(p),\qquad L(B)=A.
$$
Indeed the line through these two points has slope equal to the ratio of masses at $k$ and $k-1$ for the smaller binomial. This is the displayed derivative. Adding a trial of success probability $p$ puts the point at $x$ on that line.

We have $G_{n-1,k}\le G_{n,k}$ by evaluating the tangent bound at $A$ as $p$ varies, with the endpoint cases by continuity. Also $G_{n-1,k-1}\le G_{n,k}$ for $2\le k\le n$. For the latter, the case $n=k$ is immediate. Otherwise compare the failure counts $R\sim\operatorname{Bin}(n,u)$ and $T\sim\operatorname{Bin}(n-1,v)$ at matched lower tails through $h=n-k$. For an interior match, $0<u<v<1$. The ratio of their masses on the common range is
$$
 \frac{C}{n-j}\left(\frac{u(1-v)}{v(1-u)}\right)^j,\qquad C>0.
$$
It is log-convex. Since $R$ has excess mass at $n$, some ratio after $h$ must be less than one. A ratio greater than one at $h$ would force every earlier ratio above one by log-convexity, contradicting the matched lower tails. Thus the mass for $R$ at $h$ is no greater, and subtracting this mass gives the comparison. In particular adding a sure success costs one trial and padding with a failure is also valid.

It follows by convexity and the endpoint bounds that
$$
 \begin{aligned}
 G_{n-1,k}(z)&\le L(z) &&(A\le z\le x),\\
 G_{n-1,k-1}(z)&\le L(z) &&(x\le z\le B,\quad k\ge2).
 \end{aligned}
$$
Only the specified intervals are used.

## The two-switch lemma

Take a nonnegative integer function $f$ of $n$ independent bits, with $f(0)=0$ and coordinate increments zero or one. For two selected bits, write $f_{ij}$ for the four functions obtained by setting their values to $i,j\in\{0,1\}$. The remaining bits have fixed arbitrary probabilities. Assume that
$$
 f_{11}(0)=1,\qquad f_{11}(y)\le f_{00}(y)+1
 \quad\text{for all other assignments }y .
$$

**Two-switch lemma.** Suppose the following hold.

* With either one of the selected bits fixed at either value, the output satisfies the $n$-trial comparison for every parameter of the other bit.
* The two outputs $f_{00}$ and $f_{11}-1$ satisfy the $(n-1)$-trial comparison.

Then $f$ satisfies the $n$-trial comparison for every choice of the two parameters. In fact at a single index $k<n$ the pointwise upper bound on $f_{11}$ can be replaced by just $S_{k+1}(f_{11})\le S_k(f_{00})$.

To prove it, let $U(p,q)=S_k(f)$ and $V(p,q)=S_{k+1}(f)$ as the two parameters vary. They are affine separately and nondecreasing. Write $U_{ij},V_{ij}$ for their corner values. Suppose $V-G_{n,k}(U)$ has a positive maximum. The boundary hypothesis puts the maximum in the interior. At the maximum $x=U$ lies strictly between zero and one, since $V\le U$ and $G_{n,k}(1)=1$. If $U_p=0$, then $U$ is constant on the horizontal segment and the maximum of $V$ occurs at an endpoint, impossible. Thus $U_p,U_q>0$.

Set $\eta=G'_{n,k}(x)$ and $W=V-\eta U$. Then both first derivatives of $W$ vanish at the maximum. The second directional derivative of the objective along $(U_q,-U_p)$ is $-2U_pU_q W_{pq}$ because the derivative of $U$ in this direction is zero and the pure second derivatives of $W$ vanish. Hence $W_{pq}\ge0$. Expanding the separately affine polynomial $W$ about the maximizing point now gives
$$
 W_{00}=W(p,q)+pqW_{pq},\qquad
 W_{11}=W(p,q)+(1-p)(1-q)W_{pq}.
$$
Both corners therefore lie strictly above the tangent line in the $(U,V)$ plane.

By monotonicity $U_{00}\le x\le U_{11}$. The first tangent interval and the comparison for $f_{00}$ force $U_{00}<A$. For $k\ge2$ the second interval and the comparison for $f_{11}-1$ force $U_{11}>B$. When $k=1$ the identity $U_{11}=B=1$ holds instead. In both cases
$$
 V_{11}>L(U_{11})\ge L(B)=A>U_{00},
$$
contrary to the assumed corner inequality. The last index follows from the support bound $f\le n$. This proves the lemma.

## Applications to networks

Take a finite directed or undirected network, permitting a mixture of the two types. Fixed capacities are nonnegative integers. Exactly $m$ edges have independent Bernoulli unit capacities with arbitrary probabilities, with one shared unit for an undirected edge. Use $K$ for the maximum integral flow and $d$ for its value when all the random edges are absent. The function $K-d$ satisfies the bit conditions by the cut formula.

**Path pairs.** Designate $r$ pairs of the random edges with no edge in two pairs. In each pair the edges form a path $s,u,t$ with $u$ distinct from the terminals. Either edge may be undirected, and a directed edge must point along the path. The intermediate vertices of different pairs need not be distinct. The remaining edges and the fixed network are unrestricted.

For each pair and every state of the other edges,
$$
 K_{11}=K_{00}+1 .
$$
Indeed every cut with $s$ on its source side and $t$ outside gains exactly one. If $u$ is inside, the second edge contributes, and otherwise the first does. The assertion is unaffected by fixing any other edges.

Start with the following general reduction. Suppose that after fixing one edge from each pair at either value in every possible way and allowing arbitrary probabilities for the unfixed edges, the remaining gain above its own minimum satisfies the $(m-r)$-trial comparison. Then $K-d$ satisfies the $m$-trial comparison. Induct on $r$. Upon fixing one selected edge the induction hypothesis applies with $m-1,r-1$ and the new minimum is $d$ or $d+1$, giving the boundary bound by adding one failure or one success. For the double restrictions obtain the required $(m-1)$-trial comparison directly. Fix a single selected edge at zero and put the other at probability zero. Induction gives the $(m-1)$-trial comparison above minimum $d$ because the single-zero restriction has that minimum for all parameters of its partner. Since $K_{11}-1=K_{00}$, this supplies both corner bounds. Apply the two-switch lemma.

In particular use the [seven-edge result](Seven-arcs.md), for which the term "random" allows probabilities zero and one. If $m-r\le7$, the gain satisfies the $m$-trial comparison and the total flow satisfies the $(m+d)$-trial comparison. This includes fourteen Bernoulli edges arranged in seven such pairs and arbitrary fixed capacities anywhere else. The fixed network may couple all seven intermediate vertices. The argument does not require the paths to be independent components. Arbitrarily many additional direct Bernoulli edges between the terminals can be included by the one-switch argument below. The use of the seven-edge result in this corollary is separate from the general reduction.

**One switch.** For a direct unit edge the restriction at one is identically one plus the restriction at zero. More generally, let a switch raise the minimum by one with arbitrary other assignments increasing by at most one. If both restricted gains satisfy their $(m-1)$-trial comparisons, fix the other probabilities and maximize $V-G_{m,k}(U)$ over the switch probability. At a putative positive interior maximum both endpoints lie strictly above the tangent, because $V-\eta U$ is affine with zero derivative. The two tangent intervals give exactly the contradiction above, using $V_1\le U_0$. This proves the single-switch step as well.

**Eight random edges without a fixed network.** Suppose the whole network consists of at most eight independent unit edges. The $m$-trial comparison holds for all placements of the terminals and all orientations. It remains to consider $m=8$ with no direct random edge from $s$ to $t$ or undirected edge between them and no path pair. Arcs directed the wrong way at a terminal and loops can be discarded, and then padding restores the original budget. Otherwise every feasible simple path has at least three edges, so the value cannot exceed two. It remains to check the first comparison.

Restrict to the connected component of the underlying graph containing both terminals, or note that $K=0$ if none exists. At most seven vertices leave at most five interior vertices, so the [terminal trial theorem](Terminal.md) for interior matching number at most two supplies the first comparison. With at least eight vertices a connected underlying multigraph with at most eight edges is a tree or has one extra edge. In the tree case there is at most one unit of flow. In the second case, a bridge separating $s$ from $t$ also gives at most one. Otherwise both lie on the unique cycle, allowing a cycle of length two formed by parallel edges. Only two simple paths can connect them. Each is usable according to the orientations and retentions of its own disjoint set of edges. Thus $K$ is the sum of two independent Bernoulli indicators. If their parameters are $p,q$ the failure probability is $(1-p)(1-q)$, and the second tail $pq$ is at most $(1-\sqrt{(1-p)(1-q)})^2$ by the arithmetic-geometric mean inequality on $1-p,1-q$. This is the two-trial comparison, and padding suffices.

## Passage to the Poisson question

The finite-budget comparison implies the consecutive Poisson comparison by padding. At a fixed interior tail $x$ and positive index $k$, choose the larger binomial budget $N$ and fit the parameter $p_N$ by $T_{N,k}(p_N)=x$. Then $Np_N$ tends to the unique $\lambda$ with $\Pr(\operatorname{Pois}(\lambda)\ge k)=x$. Indeed test the trial parameters $(\lambda\pm\epsilon)/N$ with $0<\epsilon<\lambda$. Each of the first $k+1$ masses at these parameters converges by the binomial formula, so strict monotonicity brackets the fitted parameter. The next survival probability converges by the same bracketing. Endpoints use the conventions zero and infinity.

The reduction does not cover arbitrary pairs that give a unit gain only at the empty assignment. In a directed graph with four unit arcs $s\to u$, $s\to w$, $u\to t$, $w\to t$, choose $s\to u$ and $w\to t$ as the two switches. Add a fixed unit arc $u\to w$. The two switches alone give a unit path, but in the presence of the other two random arcs they can give two units while those other arcs alone give none. Thus the needed corner inequality may fail already at index one. This is a limitation of the reduction, not a counterexample to the comparison.


## Nearly minimal path packings

We give a bound at a single threshold that uses one spare edge. This also extends the preceding eight-edge assertion. We count edges with multiplicity. All edges in this section are independent Bernoulli unit edges with arbitrary probabilities including zero and one. No additional fixed network is present. Delete loops and arcs entering $s$ or leaving $t$ as these do not occur on simple paths. For now assume there is no direct terminal edge.

Let $m$ be the number of edges and $r$ the maximum number of edge-disjoint paths of length two between the terminals with every edge available. If the numbers of usable links from $s$ to an interior vertex $v$ and from $v$ to $t$ are $a_v,b_v$, then $r=\sum_v\min(a_v,b_v)$.

**Theorem.** For $2\le h\le m$ with $h>r$ set $L=3h-r$. If $m\le L+1$, the comparison at $k=h-1$ holds with budget $m$. For $m=L+1$ one can use the smaller curve $G_{h+1,h-1}$ at this index.

**Independent minima.** The minimum of two independent variables with a common budget $n$ also has that budget. At any $k<n$ write $G=G_{n,k}$. It suffices to show $G(xy)\ge G(x)G(y)$ on the unit square since simultaneous survival probabilities multiply. For $x=T_{n,k}(p)$ and $z=p/(1-p)>0$ the derivative formula gives
$$
 \frac{xG'(x)}{G(x)}=\frac{n-k}{k}
 \frac{\sum_{j=k}^n\binom nj z^{j+1}}
      {\sum_{j=k+1}^n\binom nj z^j}.
$$
On common powers $i$ the coefficient ratios are $i/(n-i+1)$, increasing with $i$. The numerator has one additional higher power. The quotient therefore increases, since in the derivative numerator the terms with powers $i>j$ pair to give $(i-j)(A_i B_j-A_j B_i)z^{i+j-1}\ge0$ for numerator and denominator coefficients $A,B$. Thus $F(t)=-\log G(e^{-t})$ is concave on $t\ge0$ with $F(0)=0$. Applying concavity separately at $u$ and $v$ on $[0,u+v]$ gives $F(u)+F(v)\ge F(u+v)$, proving the claim by continuity. The last index follows from the support. Also an independent Bernoulli summand raises any budget by at most one. The one-switch proof above applies to the restrictions $Y$ and $Y+1$ for a variable $Y$ with the original budget. The corner relation is equality. At budget zero the assertion is immediate.

**Minimal packings.** Any packing of $h$ edge-disjoint simple paths uses at least $L$ edges since at most $r$ paths can have length two. If there is no packing the result is immediate. If every packing uses all $m$ edges, fix one packing. The number $J$ of its paths that are open is a sum of $h$ independent indicators. Then $K\ge J$ and $\{K\ge h\}=\{J=h\}$, because all edges are necessary. Hence the $h$-trial comparison for $J$ gives the claimed comparison after padding.

The remaining case has $m=L+1$ and some packing using exactly $L$ edges. Every such packing consists of $r$ paths of length two and $h-r$ paths of length three. It uses $h$ source links, $h$ sink links and $h-r$ interior links. Exactly one of these three groups contains an extra edge. At every vertex the number of short paths through it is precisely $\min(a_v,b_v)$, since these upper bounds sum to $r$. The remaining source and sink demands of the length-three paths have disjoint supports.

Suppose the extra edge is interior. All terminal links are used. The remaining source and sink demands are fixed and prescribe both endpoint degree lists of the used interior links. Any two distinct choices of these links differ by the deletion of one link and the insertion of another. The two links must therefore have the same endpoints and the same required direction. An undirected link is usable in that direction.

Suppose instead the extra edge is at the sink. All source links and all interior links are used. The residual source demand is fixed. Each interior link has exactly one endpoint in its support and must lead to the other endpoint. This determines the residual sink demand, hence also the total number of used sink links at each vertex. Once again differing choices exchange usable parallel links. The case of a spare source link follows by reversing the network and interchanging terminals.

**Several interchangeable links.** Let $B$ be the set of edges that can be omitted by at least one packing of $h$ paths using $L$ edges. If $|B|=1$, a fixed such packing gives $J$ as before, since every feasible state must contain that packing. Indeed a proper subset of the full graph supporting $h$ paths must use exactly $L$ edges. Otherwise all $b=|B|$ links in $B$ are interchangeable in the required direction by the preceding argument. A fixed minimal packing uses $g=b-1$ of them on distinct paths, since a simple path cannot use parallel links twice.

Remove those $g$ links from their paths. Let $X$ count how many of the $g$ paths have every remaining edge open. Let $Y$ count open links in $B$ and $Z$ count open paths among the other $h-g$ paths. These counts depend on disjoint edge sets. Assign open links to the successful incomplete paths in any order. This gives
$$
 K\ge J=Z+\min(X,Y),\qquad \{K\ge h\}=\{J=h\}.
$$
Indeed survival at $h$ requires all edges outside $B$ and at least $b-1$ in $B$, and these conditions suffice by the assignment. Both $X$ and $Y$ have budget $b$ by Bernoulli addition and padding. Thus $J$ has budget $b+h-g=h+1$ by the minimum and addition properties. The inequality at $h-1$ follows by monotonicity of the comparison curve and the exact top event. This proves the theorem.

## Up to ten Bernoulli edges

**Corollary.** With no additional fixed network, the $m$-trial comparisons hold at every index for every mixed network of $m\le10$ independent Bernoulli unit edges. This implies the corresponding fitted Poisson comparisons. The proof uses the [seven-edge theorem](Seven-arcs.md) with arbitrary fixed capacities and the first comparison of the [terminal trial theorem](Terminal.md). Both proofs are included in this entry.

**Nine edges.** As before, remove unusable edges and pad if necessary. A usable direct edge can be added to the eight-edge result by one switch. If there is no direct edge and $r\ge2$, the path-pair reduction applies since $9-r\le7$. For $r\le1$ a packing of four paths would use at least $12-r>9$ edges. The preceding theorem at $h=3$ gives the second comparison since $9\le3\cdot3-r+1$. It remains to prove the first comparison.

Here is the degree argument we use for both nine and ten edges, in that order. If either terminal has degree at most one then $K\le1$. Omit isolated interior vertices. If there are at most five interior vertices, apply the terminal trial theorem, since there cannot be three disjoint interior edges. Otherwise the degree sum is at most twenty. After accounting for at least four terminal incidences, some interior vertex among the six or more has degree at most two. A leaf can be removed. At degree two a simple path through that vertex must use both edges. If its neighbors coincide, or the orientations permit no traversal, remove both edges. In every other case replace the pair by a single edge of retention probability the product of the two probabilities, directed if just one traversal direction is permitted. The new edge is independent of the others. Paths correspond under suppression and expansion, including disjointness, since at most one path uses the pair. For nine edges this reduces to at most eight, proving the first comparison after padding and completing the nine-edge case. For ten edges use the nine-edge conclusion.

**One sure terminal link.** Suppose the graph has nine unit edges, no direct edge and at most one edge-disjoint two-step path, in the sense $r\le1$. One of the nine edges is a sure link from $s$ to an interior vertex $u$, possibly undirected. Then the stronger budget eight suffices. Indeed the packing proof for $h=3$ gives budget at most four at index two, even with a probability one, and there cannot be four paths. For the first comparison contract the sure edge. Reachability is unchanged. A simple path from the merged vertex lifts by starting at $s$ and first using the sure link if it departs from $u$. Conversely contraction sends every path to a walk from which cycles can be removed. Two disjoint paths remain edge-disjoint after the same operation, deleting any loops at the merged vertex. Thus contraction preserves $S_1$ and can only increase $S_2$. Apply the eight-edge result after contraction. Reversal gives the same assertion for a sure link into the sink.

**Ten edges.** A direct edge is handled by one switch. For $r=0$ four paths would require twelve edges and $h=3$ satisfies $10=L+1$. This and the degree argument suffice. Now choose any two-edge terminal path with links $A,B$. Write $K_{ij}$ for the flow when their bits are fixed at $i,j$. We have $K_{11}=K_{00}+1$ pointwise. In particular $K_{00}$ and $K_{11}-1$ have budget eight by the eight-edge result, and hence budget nine.

To check the boundary for the two-switch lemma, first set either bit to zero. There are at most nine remaining edges with no fixed background, so budget nine suffices. Next set $A=1$. The switch $B$ raises the minimum from zero to one. The restricted gain at $B=1$ is $K_{00}$, with budget eight. The restriction at $B=0$ leaves eight random edges and the sure link $A$. If the eight random edges contain a two-step path, the path-pair reduction with $8-1=7$ applies, with $A$ as the fixed background of flow zero. Otherwise every two-step path in the remaining graph uses $A$, so $r\le1$ there. The sure-link argument gives the same budget eight. The one-switch step therefore supplies budget nine all along this boundary. The argument for $B=1$ interchanges source and sink. Padding the four boundary comparisons to ten and the two corner comparisons to nine now proves the result by the two-switch lemma.

## A limitation of the source arrival argument

Consider the source supply at an intermediate vertex $v$. Let $K$ be the flow before adding an extra deterministic unit arc from the source to $v$, and let $K'$ be the flow afterwards. Write
$$
 Q=\Pr(K=0),\quad R=\Pr(K=1),\quad p_j=\Pr(K=j,K'=j+1).
$$
Under the addition of a Poisson number of such arcs with mean $x$, define $Q(x)$ and $R(x)$ similarly. Their derivatives at zero are $-p_0$ and $p_0-p_1$. At $Q>0$ this gives
$$
 \left.\frac{d}{dx}\left(\frac{R(x)}{Q(x)}+\log Q(x)\right)\right|_{x=0}
 =\frac{R p_0-Qp_1}{Q^2}.
$$
Nonnegativity of this derivative would supply a simple induction from absent source arcs, but it can fail.

Take six independent fair arcs from the source to $v$ in parallel and two independent fair arcs from $v$ to the sink in parallel. Let $A,B$ be their numbers of successes. The flow is $\min(A,B)$ and the added unit gives $\min(A+1,B)$. Using the $256$ equiprobable assignments,
$$
 256Q=67,\qquad 256R=132,\qquad 256p_0=3,\qquad 256p_1=6 .
$$
Indeed $A=0$ or $B=0$ gives $4+64-1$ assignments. The cases $A=1,B\ge1$ and $A\ge2,B=1$ give $6\cdot3+57\cdot2$. Gains from zero or one require $A=0,B\ge1$ or $A=1,B=2$, respectively. Since $132\cdot3<67\cdot6$, the derivative is negative. This is an obstruction to monotone interpolation, not to the first Poisson comparison itself.

## A scalar estimate for a common trial budget

Use $S_j(X)=\Pr(X\ge j)$ and $T_{n,j}(p)=S_j(\operatorname{Bin}(n,p))$. Write $G_{n,k}$ for the increasing curve defined by $G_{n,k}(T_{n,k}(p))=T_{n,k+1}(p)$ for $1\le k<n$. Fix
$$
 h\ge3,\qquad n\ge2h-1,\qquad d=n-h+1,\qquad j=\lfloor h/2\rfloor,\qquad C=j!(h-j)!.
$$
For $y=T_{n,h}(p)$ set $F(y)=T_{n,h-1}(p)$, so that $F=G_{n,h-1}^{-1}$. We claim
$$
 H(y)=F(y)-yF'(y)\le \max\{y,(y^{h-1}/C)^{1/h}\},\qquad 0<y<1.        \tag{1}
$$

**Reduction to a rational function.** Put $a=dp/(1-p)$ and
$$
 L=\sum_{i=0}^{n-h}\frac{\binom n{h+i}}{\binom nh}(a/d)^i,\qquad
 b=\frac{d-1}{d(h+1)},\qquad L_0=1+ba.
$$
Differentiating the tails gives $F'(y)=(h-1)/a$. Since $F(y)-y$ is the mass at $h-1$, we obtain
$$
 y=\frac{\binom nh(a/d)^h L}{(1+a/d)^n},\qquad
 H(y)/y=1+\frac{h/L-(h-1)}{a}.
$$
We need only consider $H(y)>y$. Then $L_0\le L<h/(h-1)$ and
$$
 0<a<1/((h-1)b)\le M=\frac{h(h+1)}{(h-1)^2}\le3 .
$$
With $A=h+(a-h+1)L$ we have
$$
 H(y)^h/y^{h-1}=\frac{\binom nh}{d^h(1+a/d)^n}\frac{A^h}{L^{h-1}} .   \tag{2}
$$
The second factor decreases in $L$ on the interval from $1$ to the current $L$ because $A>0$ throughout and its logarithmic derivative has sign $(a-h+1)L-h(h-1)<0$. We can thus replace $L$ by $1+(h-1)a/(h(h+1))$, using $d\ge h$.

**Dependence on the budget.** For fixed $h,a$ the first factor in (2) is nonincreasing for real $d\ge h$, using $\binom nh/d^h=\prod_{i=0}^{h-1}(1+i/d)/h!$. Multiply its logarithmic derivative by $d^2$ and use $\log(1+a/d)\ge t+t^2/2+t^3/3$ for $t=a/(d+a)$. The result is at most
$$
 -\sum_{i=1}^{h-1}\frac{id}{d+i}+(h-1)w-w^2/2-w^3/(3d),\qquad w=dt\le a\le M .
$$
The sum being subtracted is at least $h(h-1)/4$. For $h\ge7$ this suffices since $M\le h/4$. For $h=5,6$ the sharper sum $\sum_{i=1}^{h-1} ih/(h+i)$ exceeds $(h-1)M-M^2/2$ in each case. For $h=4$ we have $a\le20/9$. On $4\le d\le6$ use $w\le60/37$, so $3w-w^2/2<\sum_{i=1}^3 4i/(4+i)$. On $d\ge6$ use $3M-M^2/2<\sum_{i=1}^3 6i/(6+i)$. For $h=3$ and $d\ge4$ the sum is at least $4/5+8/6>2$. For $3\le d\le4$ it is at least $3/4+6/5$. This exceeds both $3/2$ for $w\le1$ and $2-1/12$ for $w\ge1$, the respective upper bounds on the remaining terms.

**Endpoint in the scaled odds.** Now take $d=h$, $b=(h-1)/(h(h+1))$, $L=1+ba$, $A=h+(a-h+1)L$ on the right side of (2). The expression increases for $0\le a\le M$. Indeed the sign of its logarithmic derivative is that of
$$
 U(a)=h A' L(h+a)-(h-1)b A(h+a)-(2h-1)AL .
$$
We have $U(0)=0$. Writing $c=1-(h-1)b$, the constant term of $U(a)/a$ is $-(h-1)c+hbc+(2h^2-3h+2)b>0$, since even without $hbc$ it is $(h-1)(2h^2-6h+3)/(h(h+1))$. The leading coefficient of this quadratic is $(2-h)b^2<0$. At $a=M$ the logarithmic derivative multiplied by $M$ is
$$
 \frac{4h^2-2h+2}{h(h+1)}-\frac{(2h-1)(h+1)}{h^2-h+2}
 \ \ge\ \frac83-\frac52>0 .
$$
The two comparisons reduce to $(h-3)(2h-1)\ge0$ and $(h-3)(h-4)\ge0$ for integral $h\ge3$. Concavity of $U(a)/a$ proves the assertion.

At $a=M$ we have $L=h/(h-1)$ and $A=ML$. Thus (1) follows if
$$
 E_h=\frac{\prod_{i=0}^{h-1}(1+i/h)}{\binom hj}
      \frac{h}{h-1}\frac{M^h}{(1+M/h)^{2h-1}}\le1 .
$$
For $3\le h\le19$ the maximum is $15/16$ at three. For each such $h$ put $u=h(h+1)$ and $v=(h-1)^2$ and check
$$
 16h^h(2h-1)!\,u^h v^{h-1}
 \ \le\ 15(h-1)!\binom hj(h-1)(hv+u)^{2h-1}.
$$
This is the comparison with $15/16$ after clearing denominators. For $h\ge20$ use the arithmetic-geometric mean for the first product and $\binom hj\ge2^h/(h+1)$. The logarithm of the remaining factor is at most
$$
 \frac1{h-1}+1+\frac{2h}{h-1}-\frac{2h-1}{h+1}<2,
$$
using $\log(1+x)\ge x/(1+x)$ and $M\ge1$ in the denominator. Hence $E_h\le8(h+1)(3/4)^h<1$, first at twenty and then by monotonicity. This proves (1).

**Integrated form.** Put $\alpha=(h-1)/h$. Suppose $0<D\le1$ and $b_*\ge\max(D,(D^{h-1}/C)^{1/h})$. On $0<s\le D$ the bound (1) gives $H(s)\le b_*(s/D)^\alpha$. Integrating $(F(s)/s)'=-H(s)/s^2$ from $rD$ to $D$, for $0<r\le1$, gives
$$
 F(rD)\le r F(D)+h b_*(r^\alpha-r).                             \tag{3}
$$
Use continuity at zero and one.

## Dropping one supply

Consider a finite mixed network with independent Bernoulli unit edges and fixed nonnegative integral capacities. There are $h$ labelled supplies of one unit each, at arbitrary vertices, with one common sink. Multiple labels may be at the same vertex. For $I\subseteq[h]$ let $q_I$ be the probability that all units with labels in $I$ can be delivered simultaneously, with no obligation for the other labels. Write
$$
 D=q_{[h]},\qquad a_i=q_{[h]\setminus\{i\}},\qquad P=\prod_{i=1}^h a_i.
$$

**Product bound.** For every integer $h\ge2$ and $1\le j<h$,
$$
 P\ge D^{h-1}/(j!(h-j)!).                                          \tag{4}
$$
We use the orientation method of [Cao and Xiao](https://doi.org/10.5281/zenodo.25332540), the normalized polynomial theorem of [Branden and Huh](https://arxiv.org/abs/1902.03719) and the van den Berg--Kesten inequality for increasing events. The elementary quadratic proof for the first two ingredients is included above. For the product-measure statement see [Reimer as stated by van den Berg and Jonasson, Theorem 1.1](https://arxiv.org/pdf/1105.3862#page=3). One may encode each dyadic parameter by an increasing threshold on independent fair bits in its own block and then use continuity.

Introduce a private vertex for each supply and one always available unit arc from there to its original location. In the orientation model of the weak comparison, applying all edge derivatives to the normalized polynomial translated by $h e_t$ leaves degree $h$. Retain only the coordinates $z_i$ of the private supply vertices and the coordinate $w$ of the sink, setting all other variables to zero. The resulting polynomial is
$$
 \sum_{I\subseteq[h]} q_I\,\frac{w^{h-|I|}}{(h-|I|)!}\prod_{i\in I}z_i .
$$
Indeed a private vertex cannot deliver two units. The induced demand on each monomial is the sum of the selected private supplies with equal total consumption at the sink. The unused slots at the sink cancel. The reversal identity gives precisely the displayed coefficients. For undirected random edges the orientation representation has the required probability for each demand separately. To check this, add an auxiliary source with one fixed arc to each selected private vertex and test flow of value $|I|$. The single-edge replacement applies to that two-terminal test independently of $I$, so no joint coupling across different supply sets is required.

Suppose $D>0$, the other case being immediate. Substitute $z_i=a_i z$. Write $c_k$ for the coefficient of $z^k w^{h-k}$ divided by $\binom hk$. The sequence is positive and log-concave. Indeed differentiating $k-1$ times in $z$ and $h-k-1$ times in $w$ gives a quadratic with Hessian $h!$ times the symmetric matrix with diagonal $c_{k+1},c_{k-1}$ and off-diagonal $c_k$. All these differentiations correspond to nonnegative directions before restriction. The Hessian has at most one positive eigenvalue, proving the assertion. We have $c_{h-1}=P$, $c_h=DP$ and consequently
$$
 c_k\le P/D^{h-1-k}\quad (0\le k\le h-1)
$$
by comparing successive ratios with the last ratio.

A full delivery exhibits disjoint witnesses in the random edges for the two events associated to $I$ and $I^c$. Use an integral path decomposition, assigning paths to their private first arcs. Deterministic edges need no coordinates in a witness. The van den Berg--Kesten inequality thus gives $q_I q_{I^c}\ge D$. Pair terms indexed by complementary sets in the two normalized coefficients and use Cauchy--Schwarz to obtain
$$
 \frac{DP}{j!(h-j)!}\le c_j c_{h-j}\le \frac{P^2}{D^{h-2}}.
$$
For the first inequality the products inside the paired averages before division by the factorials are $q_I q_{I^c}P\ge DP$. This proves (4).

## Simultaneous thinning of terminal links

**Theorem.** Suppose the only source links are $h\ge3$ outward unit links to the labelled supplies, each retained independently of the rest and of one another, with probabilities $p_i$. Undirected links at the source may be directed outward and incoming arcs removed by simple path decomposition. For any budget $n\ge2h-1$, if the comparison at index $h-1$ holds for these probabilities then it holds at the same budget for the probabilities $\lambda p_i$ for all $0\le\lambda\le1$. This applies at the sink by reversal as well. In particular the comparison for arbitrary positive parameters follows from the subcase with at least one sure terminal link. To obtain that reduction divide each parameter by the largest one and take that largest parameter as $\lambda$.

Here the assertion at a single index means just the two-tail inequality $S_h\le G_{n,h-1}(S_{h-1})$. Write $B$ for survival at $h-1$ and $D'$ for survival at $h$ before thinning. If $D'=0$ the result follows at once. Otherwise let $r=\prod_i p_i$ and $b_i=a_i r/p_i$. The event counted by $b_i$ is delivery of all labels except $i$, with those links actually present, ignoring link $i$. Thus $D'=rD$ and
$$
 b_*=\frac1h\sum_i b_i\ge\left(\prod_i b_i\right)^{1/h}
 =(r^{h-1}P)^{1/h}\ge ((D')^{h-1}/C)^{1/h}.
$$
Also every $b_i\ge D'$. Independently thin the entire family. If no link is deleted by the thinning, the probability of interest is the original one. If just $i$ is deleted we require all other labels. With two or more deletions delivery of $h-1$ units is impossible. Consequently
$$
 S_h(\lambda)=\lambda^h D',\qquad
 S_{h-1}(\lambda)=\lambda^h B+h(\lambda^{h-1}-\lambda^h)b_* .
$$
Since $B\ge F(D')$, inequality (3) with $D'$ in place of $D$ and $\lambda^h$ in place of $r$ proves the assertion. In fact the slack $S_{h-1}(\lambda)-F(S_h(\lambda))$ is at least $\lambda^h(B-F(D'))$ even without the sign hypothesis.

**Countable version.** If the graph is countable and the events are witnessed by finite paths, keep the same $h$ source links throughout an increasing finite exhaustion. Apply the slack bound in each finite graph before passing to the limit. The tails converge by finite witnesses and $F$ is continuous. This gives the same implication even if the unthinned inequality is only known in the limit.

**Limitation.** This argument varies all terminal probabilities by a common multiplier. For nonuniform changes it would be incorrect to bound $\sum_i a_i(1/p_i-1)$ below by $hP^{1/h}(r^{-1/h}-1)$. For three independent branches whose subsequent success probabilities are $1,1,1/64$, the deletion probabilities are $1/64,1/64,1$. Choosing $p_1=1/2$ and $p_2=p_3=1$ gives $1/64$ on the left and $3(2^{1/3}-1)/16$ on the right. The strict inequality goes in the opposite direction. This concerns a proposed proof step, leaving the general fitted comparison undecided.

## A packing with one spare edge and no length condition

Let $m$ be the number of physical unit edges of a finite mixed network, with independent Bernoulli parameters allowing zero and one. There is no other capacity. Let $2\le h\le m$. Suppose each packing of $h$ edge-disjoint simple terminal paths uses at least $m-1$ edges. Then the comparison at index $h-1$ holds with budget $m$. This removes the earlier condition on path lengths. The proof uses the independent-minimum and single Bernoulli addition properties given above.

If no packing exists there is nothing to prove. If all $m$ edges are needed, count intact paths of a fixed packing. This lower variable is a sum of $h$ independent indicators, and reaches $h$ exactly when the true flow does. Monotonicity of $G_{m,h-1}$ and padding suffice. Otherwise let $B$ consist of the edges omissible from a packing of $h$ paths using $m-1$ edges. If there is just one such edge the same fixed-packing proof applies using the other edges.

**Parallel edges and orientations.** For any two different omissions $e,f$ in $B$, the degrees of the two used undirected edge sets agree modulo two at every vertex. Indeed at internal vertices they are even and at both terminals they have parity $h$. Thus the two-edge symmetric difference has even degrees and $e,f$ are parallel. Loops can be discarded in advance, since a single loop would already be a unique omission. In any packing omitting one edge, the $|B|-1$ used links of $B$ all run in the same direction. Opposite flows could be cancelled and the remaining integral flow decomposed into $h$ paths with fewer edges, a contradiction.

The direction also agrees between different such packings. Otherwise take the average of their flows, using signed coordinates for undirected edges. Outside $B$ this is an integral flow on each edge, since both flows use each edge once, possibly with opposite signs. The total net flow on $B$ in the average is zero. Set every link of $B$ to zero. This preserves the balances, leaving an integral flow of value $h$ on at most $m-2$ edges. Decomposing again gives the same contradiction. Every link in $B$ occurs in at least one packing, hence can be used in the common direction.

Take one packing omitting one link. Its $g=|B|-1$ used parallel links lie on distinct simple paths. Let $X$ count intact paths among these $g$ when the parallel link on each is ignored, $Y$ the open links in $B$, and $Z$ the intact paths among the other $h-g$. These are independent counts on disjoint sets of edges. Therefore $J=Z+\min(X,Y)$ has budget $h+1$ by the two closure properties. Assigning available parallel links proves $K\ge J$, and the necessity of every link outside $B$ together with at least $g$ links in $B$ proves equality of the two survival events at $h$. Here $h+1\le m$ since there is a packing of $h$ paths with an edge to spare. This proves the comparison.

## Eleven unit edges with arbitrary parameters

**Theorem.** Let $K$ be the maximum integral flow between distinct terminals in a finite mixed network of $m\le11$ independent Bernoulli unit edges. There are no additional fixed capacities. Then every successive binomial comparison holds with budget $m$. The parameters may differ and may equal zero or one. In particular all the corresponding Poisson comparisons hold.

We use the ten-edge theorem above, including its one-switch and two-switch arguments. Two auxiliary inputs are the [seven-edge theorem](Seven-arcs.md) for gains against a fixed background and the [terminal trial theorem](Terminal.md) for the first comparison. We spell out where the bounds on budgets enter.

**An eight-bit observation.** In a network with arbitrary fixed integral capacities and at most eight independent Bernoulli unit edges, subtract the fixed maximum. Suppose the residual network after an integral fixed optimum has no outgoing deterministic residual capacity at the source and at most two usable random source links. The gain then satisfies all comparisons with budget eight.

Indeed the gain is the residual maximum, by subtraction and addition of feasible flows. It cannot exceed two. With at most seven bits this follows directly from the seven-edge theorem. If a single bit already gives positive gain, condition on it. The two residual gains above their respective minima have budget seven, the minima differ by one and the unrestricted difference on adding the bit is zero or one. The one-switch argument gives budget eight. Otherwise the case with fewer than two usable links is immediate. With exactly two such links use the two-edge cut calculation in Section 3 of the seven-edge paper. For clarity, opening either link alone as the only enabled source link gives success probabilities $a,b$ in the remaining bits. With both links enabled, two paths give disjoint witnesses for the two successes, so their joint two-path probability $D$ is at most $ab$ by the van den Berg--Kesten inequality. Scale the two link probabilities to $\lambda p,\lambda q$ with $\max(p,q)=1$. At $\lambda=1$ at most seven bits remain and enabling the sure link alone has not changed the minimum. Denote the two tails there by $S,T$, so $T=pqD$. At the new parameters the tails are
$$
 S_\lambda=\lambda^2 S+\lambda(1-\lambda)(pa+qb),\qquad T_\lambda=\lambda^2 T .
$$
Here $pa+qb\ge2\sqrt T$. Writing $F_1=G_{8,1}^{-1}$, Section 3 gives
$$
 F_1(\lambda^2T)\le\lambda^2 F_1(T)+2\lambda(1-\lambda)\sqrt T .
$$
In detail, if $v=1-8u^7+7u^8$ then $F_1(v)=1-u^8$ and
$$
 F_1(v)-v F_1'(v)=1-\tfrac17\sum_{\ell=1}^7 u^\ell\le1-u^4\le\sqrt v .
$$
The last inequality follows by squaring, since $8u^3-6u^4$ increases to two. Integrate as in (3). This proves the observation, including the case of zero link probabilities by continuity.

**Initial reductions.** It remains to handle eleven edges. Remove unusable edges and suppress interior vertices of degree at most two as in the ten-edge theorem. Each such reduction leaves a network covered by that theorem. A usable direct edge is handled by one switch. If a two-edge path exists, use its two bits $A,B$. At fixed values denote the flow by $K_{ij}$. We have $K_{11}=K_{00}+1$ on all other assignments since every terminal cut gains exactly one. On a boundary with a link absent, the ten-edge theorem applies. On a boundary with $A=1$ the switch $B$ raises the minimum by one. At $B=0$ the restriction has at most ten physical edges, counting the sure one. At $B=1$ the gain above one equals $K_{00}$. Hence both gains have budget ten and that boundary has budget eleven. Interchange the two bits for the remaining boundary. The corner conditions hold with budget ten. The two-switch lemma proves the claim.

Assume henceforth that all paths have length at least three. Thus $K\le3$. The first comparison can be proved separately. Terminal degree at most one is immediate. Degree two is handled by the two-edge cut calculation just given, with the ten-edge theorem after contracting the sure source link at the scaled endpoint. Specifically contraction preserves the first tail and cannot reduce the second. The inverse-curve calculation for budget eleven uses $1-(u+\cdots+u^{10})/10\le1-u^{11/2}\le\sqrt{1-11u^{10}+10u^{11}}$, with the last step given by $11u^{9/2}-9u^{11/2}\le2$. Reverse the network at the sink. If both terminal degrees are at least three, the sum of interior degrees is at most sixteen. Thus there are at most five interior vertices after the degree reductions. The terminal trial theorem proves the first comparison there.

**The second comparison.** If every packing of three paths uses at least ten edges, use the one-spare-edge result. We may therefore assume there are three edge-disjoint paths of length three. Write $X$ for the neighbors of the source and $Y$ for those of the sink. They are disjoint. There must be at least three interior edges, so the two terminal degrees sum to at most eight.

If both degrees are four, there are exactly three interior edges. They all occur in the packing and run from $X$ to $Y$ there. Every neighbor must occur in one of these edges. Otherwise its terminal links can be discarded. If one terminal has just one neighbor, all four of its links are a parallel bundle in series with a seven-edge network. Both counts are independent and satisfy the comparisons with budget eleven by padding, so their minimum does too.

Otherwise the three interior incidences on the source side split as $2+1$ or $1+1+1$. In either case take a vertex having just one such incidence. Since its degree is at least three, it has at least two parallel source links. Any simple path using one must immediately use the unique interior link. Replace the parallel bundle and that link by a single source link that succeeds when the interior link and at least one member of the bundle are available. No two paths can use the bundle simultaneously and the other edges are independent of this success. Thus the smaller network has the same law of $K$, and the ten-edge theorem applies.

**A sure first link.** In the remaining degree cases one terminal has degree three. Take it to be the source, by reversal if needed. Apply simultaneous thinning with $h=3,n=11$. It suffices to prove the second comparison when at least one of the three source links is sure. If all three parameters vanish the assertion is immediate. Choose a sure link from $s$ to $u$. The three-path packing using nine edges uses all three source links, so it contains a path
$$
 s\longrightarrow u\longrightarrow v\longrightarrow t
$$
starting with the chosen link. Here length nine refers to the total number of edges of the three paths. Usable terminal links can be directed along their paths. If the middle edge is undirected, orient it from $u$ to $v$ for this argument. This can only lower $S_2$, and preserves $S_3$. Indeed a simple path using that edge backwards must reach $v$ from the source and then go from $u$ to the sink. Neither of these two pieces can have length one because $X,Y$ are disjoint. Thus the path has length at least five. Two further paths require at least six more edges, so all eleven edges must be open. In that case the original length-nine packing works with the chosen orientation. This is an eventwise argument, valid also when some parameters are zero.

With the sure link retained, let $A,B$ be the two remaining links on the displayed path. The fixed flow at all other bits zero is one when both are on and zero otherwise. Moreover $K_{11}\le K_{00}+1$ pointwise. The two directed links $u\to v,v\to t$ can never both leave the same cut. In particular every old minimum cut rises by at most one.

The gain $K_{11}-1$ has at most eight random bits and the three sure directed links as fixed background. Send the fixed unit along the displayed path. No outward fixed residual capacity remains at the source. Just two other random source links are possible. The eight-bit observation thus applies to the gain, giving budget eight. The corner $K_{00}$ has budget ten by the ten-edge result. On either boundary with a chosen bit zero, at most ten physical edges remain, including the original sure link. With either bit one, its partner is a one-switch step from a network with at most ten edges to the branch just analyzed, whose minimum is larger by one. Thus both gains have budget ten by padding, and the boundary has budget eleven. The two-switch lemma now applies with $n=11$, keeping the sure link fixed and adjoining one irrelevant bit to the other ten. Equivalently, its proof can be applied directly, since it uses just the two boundary comparisons in each direction, the corner comparisons, the stated inequality between opposite corners and the support bound. This proves the second comparison. Together with the first comparison and $K\le3$ this completes the theorem.

The fitted Poisson consequence follows by padding and taking the binomial limit as above. No assertion is made for unrestricted networks at every threshold.

## The first fitted comparison through sixteen unit edges

Let $S=\Pr(K\ge1)$ and $D=\Pr(K\ge2)$ for the maximum integral flow between two distinct vertices of a finite mixed network. Each unit edge is retained independently, with any parameter in $[0,1]$. A retained undirected edge carries one shared unit. The first comparison at budget $m\ge2$ is $D\le G_m(S)$, where
$$
 G_m(1-u^m)=1-mu^{m-1}+(m-1)u^m,\qquad 0\le u\le1 .
$$
Equivalently, with $Q=1-S>0$ and $R=S-D$, the bound is $R/Q\ge m(Q^{-1/m}-1)$. The right hand side decreases with $m$ and is at least $-\log Q$, by convexity of the exponential. At budget one the bound means $K\le1$.

**Theorem.** The first comparison holds with the original edge count as budget whenever each component of the simple interior graph has at most ten edges. The same holds if this condition is imposed only on the 2-core. In particular, independently of the interior graph, the comparison holds for at most sixteen physical edges. The simple interior graph deletes both terminals, ignores orientations, drops loops and identifies parallel edges. Its 2-core is obtained by repeatedly deleting vertices of degree less than two.

The argument uses the [interior trial paper](Hubs.md) of this entry, including its two-path private rule, its invariant for eligible labels and its tree reduction. We give the additional argument permitting the ten-edge test, then prove a finite-budget terminal reduction. The latter also applies beyond the size bounds of the theorem.

## The ten-edge test

For clarity, recall the trial rules. An active vertex belongs to at least one label's start set. Start sets never shrink. Process arcs from the source first. After this, each interior label starts at one vertex. Give priority to terminal trials, then to fresh trials at shared starts or between different labels. A remaining arc between active vertices joins private vertices of one label. An exit goes from an active vertex to an inactive interior vertex. A private trial at such an arc either deletes it or grows the label into the inactive vertex. Growth preserves connectivity of its start set in the original graph. Two grown labels have disjoint start sets. An exit of a sole label with exits, or the only exit tail of its label, permits a private trial. When no private trial is possible, for each exit $x\to b$ of a label $U$ there must be two arc-disjoint simple paths to the sink. The first starts under another label and uses the exit. The second starts under $U$ and avoids the entire first path up to and including $x$. We call the first path foreign.

Use the eligible-label rule of the interior trial paper before any other private choice. A label is eligible when its start set contains at most one vertex of original interior degree at least three. As proved there, an eligible label with multiple exit tails can be kept with exactly two, joined in its start set by a segment of degree-two internal vertices, with one endpoint of degree at most two. Process an exit of this endpoint. A foreign path would have to traverse the segment backwards from the other endpoint to reach the chosen tail, since it cannot already have visited the exit head. It therefore meets every companion. On growth the chosen endpoint loses all exits, so the segment extends or the number of tails drops. Growth from one tail starts a new segment if needed. Once ineligible, a label never becomes eligible. Choices between singleton labels and choices of arcs at their sole tails remain free.

Suppose the procedure is stuck in a component having at most ten simple edges. There must be at least two grown labels with exits, each ineligible, with at least two distinct exit tails. For each such label count the original simple edges within its start set and between that set and currently inactive vertices. These counts are disjoint across the labels.

If the label has two tails $x,y$, a foreign path using an exit of $x$ must avoid $y$ on its prefix. Indeed the companion must visit one of the two tails before leaving the active set. In the case of just two starts, the predecessor of $x$ is consequently inactive and differs from the exit head. Both starts have at least two distinct inactive neighbors. With their mutual edge this gives at least five edges.

For three or more starts, there are at least three distinct boundary edges to inactive vertices. This is immediate for at least three tails. For two tails, suppose there were just two boundary edges. To enter the start set before taking a specified exit, a foreign path must come from an inactive vertex. It cannot enter along the edge of the other tail, and entry from the specified exit head would repeat a vertex. This proves the boundary claim. Connectivity therefore gives at least five edges, with equality possible only for three starts inducing a tree and exactly three boundary edges.

All ten edges must now be accounted for by precisely two labels, five each. There are no edges between the two labels and no other incident edges in the component. For a three-start label, if some vertex had no inactive neighbor, there would be just two tails. Each then needs a second boundary edge for entry, since the foreign prefix avoids the other tail. This would require four boundary edges. Thus each of the three vertices has exactly one inactive neighbor. With the two tree edges there is at most one vertex of degree three, contradicting ineligibility.

Consequently the only possible obstruction has two private pairs. Each pair induces a single edge. Each of the four vertices has exactly two inactive neighbors, and the inactive vertices form an independent set. No other active vertex is possible in this connected component, since an incident edge at such a vertex would be uncounted. There are no shared starts. The four private starts must have grown from exactly two initial singleton labels with distinct roots $a,c$, one root in each pair. Indeed, births after the initial source trials require shared starts or create them, and sharing is permanent. A single initial label without sharing cannot generate a second label.

## Avoiding both candidate pairs

When the component begins with exactly two such roots, list the possible partitions into private pairs and inactive vertices described above in the original simple graph, with one root in each pair. We call them candidates. The partners of the roots in a candidate are their unique active neighbors. We prove that there are at most two candidates.

Fix one candidate. A different candidate removes at least one partner from the four active vertices. This removed partner has two inactive neighbors in the first candidate. Both must become active in the second, since the new inactive set is independent. This uses both available places, so both old partners are removed. Both must have the same two inactive neighbors. Thus the second candidate is determined, since each root has exactly one neighbor among the two newly active vertices. This proves the assertion.

If there is just one candidate, first process all exits of a root toward the designated inactive set, before any growth toward its partner. As long as the candidate remains possible the label is still a singleton and any such trial is valid. An open trial ruins the candidate permanently. If all these exits are deleted, this root cannot be an exit tail in that candidate. Either outcome rules out the obstruction.

If there are two candidates, let $J$ be their common inactive set. Each root has three neighbors, its two distinct possible partners and one vertex of $J$. Distinctness follows because each partner is removed on passing to the other candidate. Every neighbor of $J$ is a root, since the inactive sets are independent and only the roots are active in both candidates. Before growing either root toward a potential partner, process all exits from both roots into $J$. An open trial rules out both candidates permanently. Otherwise all such arcs are deleted, and no foreign path can reach a vertex of $J$ in the residual component. Indeed only the roots could enter it and no arcs from the source remain. In either candidate a root would then have to exit toward its one remaining inactive neighbor. For a foreign path to use this exit its predecessor at the root would have to be a different inactive neighbor, which could only lie in $J$. This is impossible.

The preliminary choices take place at singleton tails, so they preserve the eligible-label invariant. Once a candidate is excluded, later deletions and activations cannot restore it. The trial argument thus always finishes. Backward induction in the interior trial paper gives the bound with the original physical edge budget. Its tree reduction leaves singleton labels on the core and changes terminal counts to independent terminal capacities. The proof just given only uses the terminal priority and the fact that a successful path visits an exit before reaching a remaining terminal unit. It therefore applies after that reduction as well. As in the trial proof, one may take limits from strictly interior probabilities.

## A degree-two contraction at finite budget

We use the scalar inequality of [the seven-edge argument, Section 3](Seven-arcs.md). Here is the terminal transfer in a form allowing a fixed graph with arbitrary interior. Suppose there are only two usable edges out of $s$ with heads $b,c$ and retention probabilities $p,q$. They may be undirected or have the same head. Assume neither is direct. In the graph with $s$ deleted, let $A,B$ be the probabilities of reaching $t$ from $b,c$ respectively, $W$ the probability of both and $C$ the probability of disjoint witnessing paths, where disjointness refers to edges. All are independent of $p,q$. By the [van den Berg and Kesten disjoint-occurrence inequality](https://sites.math.northwestern.edu/~auffing/papers/vBK.pdf) for increasing events in a product space, $C\le AB$. The same statement is used in the degree-two Poisson argument in this entry. We have
$$
 S=pA+qB-pqW,\qquad D=pqC .
$$
**Transfer.** For any fixed budget $n\ge2$, validity of $D\le G_n(S)$ whenever one terminal probability equals one implies validity throughout the square.

To prove this, put $T=G_n^{-1}$. For $0<y<1$ we claim
$$
 T(y)-yT'(y)\le\sqrt y .
$$
Indeed write $T(y)=1-u^n$. From $G_n'(1-u^n)=(n-1)(1-u)/u$ one obtains
$$
 T(y)-yT'(y)=1-w,\qquad
 w=\frac{u+u^2+\cdots+u^{n-1}}{n-1}.
$$
By the arithmetic-geometric mean inequality $w\ge u^{n/2}$. Furthermore
$$
 2u^{n/2}-u^n\ge nu^{n-1}-(n-1)u^n=1-y,
$$
since $u^{n/2-1}(n-(n-2)u)$ increases weakly to two on $[0,1]$. For $n>2$ its derivative is $n(n-2)u^{n/2-2}(1-u)/2$ and for $n=2$ it is constant. Thus $(1-w)^2\le y$, proving the claim.

Fix $p_0,q_0$ with $\max(p_0,q_0)=1$. Set $p=\lambda p_0$, $q=\lambda q_0$ and write $S=\lambda L-\lambda^2 H$, $D=\lambda^2 J$ along this ray. Then $L=p_0A+q_0B\ge2\sqrt{J}$ by $C\le AB$. If $J=0$ the result is immediate. Otherwise for $0<\lambda<1$ and $y=\lambda^2J$,
$$
 \frac{d}{d\lambda}\frac{S-T(D)}{\lambda^2}
 =\frac{-\lambda L+2T(y)-2yT'(y)}{\lambda^3}\le0 .
$$
The quotient has nonnegative limit at one by the boundary hypothesis. Continuity gives the claim everywhere.

When an edge out of the source is sure, contracting it preserves reachability and can only increase the second tail. A simple path out of the merged vertex lifts by first using the sure edge if necessary. Conversely, contractions of edge-disjoint paths give walks that remain edge-disjoint after cycle removal. This works for a sure directed arc pointing out of the source as well. Thus when both one-edge contractions satisfy the first comparison at budget $n$, so does the original network. Reversing all arcs handles the sink.

## Counting physical edges

Induct on $m\le16$. For at most one edge the claim is immediate. Delete loops and unusable terminal arcs, increasing the budget back to $m$ if necessary. A direct edge adds one independent Bernoulli trial to the smaller flow. For the first index this costs at most one budget unit by the one-switch argument above, which at this index uses only the first comparison for the smaller variable and the support at budget one. With no direct edges and a terminal of degree at most one the second tail vanishes. At degree two contract a sure terminal edge on the boundary of the parameter square, apply induction to the smaller graph and pad its budget to $m$. The transfer proves the full square. In every remaining case there are at least six distinct physical terminal edges, leaving at most ten interior edges. Apply the ten-edge test. This proves the result.

The argument concerns the first comparison. In particular it leaves the higher comparisons for arbitrary networks undecided. The test below concerns the combinatorial candidates and the scalar inequalities only.

Run **python -B sixteen.py** with Python 3.11 or later and assertions enabled, then compare **sixteen.txt**. The graph calculation fixes roots zero and one and their partners two and three in a first candidate. It lists pairs of inactive neighbors for the four vertices, introducing new inactive names in order of first appearance. There are two to eight inactive vertices since all eight boundary edges are counted and each inactive vertex has an incident edge. For each array it finds every compatible partner pair in the full graph and checks the common inactive set when there are two choices. The scalar calculation uses integer arithmetic at $u=j/64$ for $1\le j<64$ and $2\le n\le100$.

## Reproduction

Run **python -B orientation.py**, **python -B strictness.py** and **python -B stability.py** with Python 3.11 or newer and assertions enabled. Compare with the three same-stem text files. The first checks exchange and cuts. The second covers all 531,441 ways of making each directed edge on four vertices absent, present or independently random with its prescribed rational probability. It also checks 2,187 Hessians and 8,748 conditioning identities. The last checks the gap estimate in finite examples. No finite test replaces the proof. Run **python -B two_switch.py** for the path-pair cut identities. The two auxiliary theorems used for the corollaries are proved in the same entry, in [Seven-arcs.md](Seven-arcs.md) and [Terminal.md](Terminal.md). Run **python -B spare.py** for the additional cut tests on three-path packings. The examples include groups of more than two interchangeable parallel links. Run **python -B terminal_cuts.py** for the endpoint constants, the tangent inequality, the supply and thinning identities, the orientation step and the eleven-edge examples. Compare with **terminal_cuts.txt**. Only the short list of endpoint inequalities used in (2) is needed in the proof of the scalar estimate.

## All fitted flow comparisons through twelve unit edges

### Model and result

**Theorem.** In a finite network with distinct terminals $s,t$, let the $m\le12$ edges be independently retained with arbitrary individual probabilities in $[0,1]$. Directed and undirected edges may occur together, parallel edges are allowed, and an undirected edge has one unit of capacity shared between directions. Every retained edge has unit capacity. There is no additional fixed network. If $K$ denotes maximum integral flow and $S_j=\Pr(K\ge j)$, then for $1\le k\le m$
$$
 S_{k+1}\le G_{m,k}(S_k),\qquad
 G_{m,k}\big(\Pr(\operatorname{Bin}(m,p)\ge k)\big)
 =\Pr(\operatorname{Bin}(m,p)\ge k+1).
$$
Consequently the Poisson means fitted to successive survival probabilities are nonincreasing.

This treats a finite class in [Gladkov's Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). The general fitted-mean comparison is separate from the survival log-concavity established by [Cao and Xiao](https://doi.org/10.5281/zenodo.25332540).

We use results proved in the preceding sections on Bernoulli networks. The binomial budget can be increased. The minimum of independent variables with the same budget preserves that budget. The comparisons hold through eleven edges, and the first comparison alone holds through sixteen. If all packings of a given size leave at most one edge unused, the one-spare-edge result applies at the preceding index. We also use the one-switch and two-switch arguments, simultaneous thinning of three terminal links and passage to the Poisson limit.

## Two random edges on an otherwise sure path

A sure edge still counts toward the twelve. Suppose a simple terminal path consists of two consecutive switches $A,B$ directed along the path and otherwise only designated sure edges directed along that path. All edges outside the path, even those of probability one, are treated as bits with arbitrary parameters. Then the comparisons hold with budget twelve.

Indeed let $K_{ij}$ be the flow with switch states $i,j$. Because the head of the first is the tail of the second, the two directed edges can never both leave a cut, so $K_{11}\le K_{00}+1$ pointwise by considering a minimum cut with both edges absent. At the empty assignment of outside bits the value is one in state $11$ and zero otherwise. A zero switch gives a graph of at most eleven edges and hence budget eleven. The gain $K_{11}-1$ is a residual maximum after sending one unit along the path. Subtracting this unit from an optimum gives a feasible residual flow of the difference in values. Conversely adding any residual flow to the path flow gives a feasible original flow. Each path edge now has just the reverse residual capacity. Delete the reverse links entering $s$ and leaving $t$, since neither occurs on a simple terminal path. This leaves at most ten physical unit edges including the fixed reverse interior links. Thus the residual gain also has budget eleven by padding.

With one switch fixed at one, changing the other raises the minimum by one and increases each realized value by at most one. The two gains just bounded have budget eleven, so the one-switch argument gives budget twelve along that boundary. Boundaries with a zero switch already have budget eleven. Both opposite corner gains have budget eleven, and the pointwise inequality gives the two-switch argument. Formally pad the list of random bits by unused positions for each designated sure edge. This also covers the case of a path of length two with no designated sure edges.

## Reduction to three paths

It remains to take $m=12$. Delete unused edges, including loops and wrongly directed terminal arcs, whenever possible and appeal to the eleven-edge result. Direct any undirected terminal links outward at the source and inward at the sink. These changes preserve the flow by simple path decomposition. A direct terminal edge adds one independent Bernoulli bit to a smaller network and the one-switch argument applies. A length-two path gives the preceding reduction.

Thus every terminal path has length at least three and $K\le4$. The first comparison follows from the sixteen-edge result. Any packing of four paths uses all twelve edges, so the one-spare-edge bound handles $k=3$. Only $k=2$ needs consideration. Let $P$ be a three-path packing of minimum total length $L$ with all edges available. If it does not exist the third tail is zero. If $L\ge11$, the one-spare-edge bound applies. Thus $L=9$ or $10$.

Let $X,Y$ be the respective neighbors of $s,t$. They are disjoint. Both terminal degrees are at least three. If one terminal has only one neighbor, its parallel bundle is in series with the rest of the network. The maximum is the minimum of the independent bundle capacity and the maximum on the rest from or to that neighbor. Both have budget twelve by padding the eleven-edge result. We may assume $|X|,|Y|\ge2$.

Call an edge between two nonterminals an interior edge. Remove isolated vertices. A nonterminal of total degree one may be deleted. At degree two a simple path through the vertex needs both incident edges. Suppress the vertex and use a link with probability the product of their two probabilities, retaining exactly the permitted directions. If the neighbors coincide or no direction is permitted, discard the pair. Suppression preserves the law since at most one path uses the pair and the other bits are independent. Likewise, a vertex in $X$ with only one interior incidence can be suppressed regardless of its number of source links. Replace these and its interior edge by a single link usable when that edge permits the traversal, is present and at least one of the source links is present. A simple terminal path using this vertex must start with a source link and then cross that unique edge. The reverse argument applies at $Y$. Vertices with no interior incidence cannot contribute. Each suppression reduces the number of physical edges. Hence we may suppose
$$
 \deg_{\rm int}(v)\ge2\quad(v\in X\cup Y),\qquad
 \deg_{\rm int}(v)\ge3\quad(v\notin X\cup Y\cup\{s,t\}).
$$

## Orienting a minimum packing

To prove the second comparison, we may restrict directions or remove edges if the third survival event is unchanged. Such a change can only decrease $S_2$ and the fitted curve is increasing.

For $L=10$, orient every undirected interior edge of $P$ along $P$. In a state supporting three paths, if $P$ is present it suffices. Otherwise a three-path packing $Q$ in that state has length at most eleven, as some edge of $P$ is missing. If a link were used in opposite directions in $P$ and $Q$, their average, with cancelling opposite flows, would give a fractional three-flow with total cost at most
$$
 (10+11)/2-1<10
$$
in the fully available network, with cost one per directed traversal. This is impossible. Indeed replace each undirected edge by two unit arcs. An integral three-flow of no greater cost can be obtained by adding a fixed return flow of three and rounding a circulation. At any stage the nonintegral arcs have no vertex of degree one in their undirected support by conservation. Perturb along a cycle in the direction of nonincreasing cost until at least one more arc is integral, leaving integral arcs fixed. Repeat, then cancel opposite traversals and remove circulations. This gives three paths contradicting minimality. Thus $Q$ respects every chosen direction.

For $L=9$ each path of $P$ runs from $s$ through one vertex of $X$, then one of $Y$, to $t$. If $P$ is unavailable, choose a three-packing $Q$ of minimum length in the given state. Suppose it uses a middle link $uv$ of $P$ from $v\in Y$ toward $u\in X$. The cut with side $\{s,u\}$ has at least four outgoing links of $Q$ because one link enters. Only three links of $P$ cross this cut and the reversed link is unavailable as an outgoing link. Thus at least two outgoing links are outside $P$. The same reasoning at $\{v,t\}$ requires two incoming links outside $P$. A link counted both ways could only go from $u$ to $v$, since there are no paths of length one or two. Such a link would cancel the reversed traversal, contradicting the minimality of $Q$. Four distinct extra links would be needed but there are only three. Again all interior links of $P$ can be oriented along $P$.

## When a terminal has degree three

Take that terminal as the source by reversal if necessary. Use simultaneous thinning at $h=3,n=12$. To prove the second comparison it suffices to have at least one sure source link. Indeed divide all three probabilities by their maximum, then multiply them back by that same number. A zero maximum gives a zero third tail. If the sink also has degree three, use the same reduction there. The two families are disjoint. The packing $P$ uses every link at a degree-three terminal. If a chosen sure link lies on a length-three path of $P$, that path is directed and its other two edges are consecutive switches. If necessary treat the other terminal's sure link as a bit of probability one. The reduction above applies.

Thus $L=10$ and the chosen sure source link is on the path of length four, say $s,x,w,y,t$. If the sink has degree three its chosen sure link is also on this path, leaving the two middle switches. This proves the claim for that case.

Let the sink now have degree at least four. There are at most five interior edges. Since the four or more vertices of $X\cup Y$ require at least eight interior incidences, no additional vertex can have the required three. If $w\in Y$, we have a directed path $s,x,w,t$, using the orientation of $xw$ proved above. The remaining case is $w\in X$. It has at least one incoming interior link from $x$ in $P$, and the packing saturates every source link to $w$. Hence $w$ needs at least three interior incidences. With at most ten incidences in total this forces $|X|=|Y|=2$. If $x$ also starts a length-three path of $P$ after its source link, we can use the sure parallel link instead, obtaining the required directed path. Otherwise $x$ has exactly one source link and $w$ has two. The packing therefore uses four interior incidences at $w$. This leaves exactly two each at $x$ and the two vertices of $Y$. Only one of the two links at $x$ is used by $P$, and it goes to $w$. The other must meet $Y$, since all four incidences of $w$ are used. It cannot be traversed toward $x$ in any three-packing, because the source link to $x$ must also be used, leaving just one departure for two arrivals. If directed toward $x$ we may discard it and apply the eleven-edge theorem. Otherwise direct it from $x$ to $Y$, obtaining a length-three path with a sure first link. These changes preserve the third survival event, as required.

## The four interior edges

If both terminal degrees are at least four there are at most four interior edges. Our incidence lower bounds force exactly four, both terminal degrees four, two vertices in each of $X,Y$, and two interior incidences at each of these four vertices. A three-packing must use at least one source link at each vertex of $X$, since only two units can depart at the other. The analogous assertion holds at $Y$. Consequently there can be no extra interior passage through a vertex of $X$ or $Y$. It would require at least three interior incidences there. Thus all three paths have length three. Discard interior links that cannot be used from $X$ to $Y$, and orient undirected links from $X$ to $Y$, preserving the third event. A discarded link allows the eleven-edge theorem. Otherwise the interior is a two-regular bipartite multigraph. For two disjoint parallel pairs the two branches are independent and in parallel. Each branch alone has budget its edge count by the eleven-edge theorem. Independent addition with the sum of the budgets, proved in [the entry](proof.md), gives budget twelve.

It remains to treat the four distinct arcs of the complete bipartite graph with parts of size two. There are four terminal bundles. Up to exchanging the sides by reversal and relabeling in each side their sizes are
$$
 (2,2,2,2),\quad (3,1,2,2),\quad (3,1,3,1).
$$

### Why the parameters in each terminal bundle may be taken equal

Maximize $V-G_{12,2}(U)$ over all twelve parameters, with $U=S_2$ and $V=S_3$. At a positive maximum $0<U<1$, since $V\le U$ and the curve has endpoints zero and one. Every terminal probability is interior. A zero gives a smaller graph, and a one gives a sure link on a directed path of length three. The preceding reductions rule out both. The four middle probabilities are unrestricted, including the endpoints.

Fix two parameters $p,q$ in a parallel terminal bundle and hold all others constant. For $\eta=G'_{12,2}(U)$ evaluated at the maximum, $W=V-\eta U$ is symmetric and separately affine in these two parameters. Write $W=a+b(p+q)+cpq$. Stationarity gives $b+cq=b+cp=0$. If $p\ne q$ this forces $W$ constant. The same value of $U$ can be obtained on the boundary of the square, since $U$ is continuous and nondecreasing and one may follow the broken line from $(0,0)$ to $(1,0)$ to $(1,1)$. Then $V$ is unchanged as well, contradicting the exclusion of terminal boundary points. Thus every parallel bundle has equal probabilities internally at any positive maximum. This argument imposes no equality between different bundles.

### A sufficient inequality

Put $T=1-U$, $D=U-V$ and $Y_*=V$. We will verify at the grouped parameters
$$
 D^3+4Y_* D^2 T\ \ge\ 6Y_*^2T^2 .                                      \tag{1}
$$
For fixed $0<Y_*<1$ the left side divided by $Y_*^2T^2$ is strictly increasing in $D$ on $0\le D<1-Y_*$ because $T=1-Y_*-D$. For the binomial with twelve trials at any interior parameter this ratio is strictly less than six. Hence (1) implies that $U$ is at least the binomial second tail when the third tails match, as desired. The endpoint cases $Y_*=0$ or $T=0$ are immediate.

To check the binomial assertion write $z=p/(1-p)$ and
$$
 R(z)=(1+12z)\sum_{i=0}^9\binom{12}{i+3}z^i .
$$
Then $D=66z^2/(1+z)^{12}$ and $Y_*T=z^3R(z)/(1+z)^{24}$. Clearing denominators and removing $z^6$, the assertion is positivity of
$$
 6R(z)^2-66^3(1+z)^{12}-4\cdot66^2 zR(z).
$$
All twenty-one coefficients are strictly positive. The program reports them in ascending degree.

### Exact verification of (1)

Use the four terminal group sizes followed by four ones as $n_1,\ldots,n_8$. Assign odds $z_i=p_i/(1-p_i)$ to group $i$, first taking all probabilities interior. For $0\le b_i\le n_i$ give the state with $b_i$ working edges per group the unnormalized monomial
$$
 \prod_{i=1}^8\binom{n_i}{b_i}z_i^{b_i}.
$$
Sum these monomials into $t,d,y$ according as the minimum capacity over the sixteen terminal cuts is at most one, exactly two or at least three. The groups are directed arcs with endpoint pairs
$$
 (0,1),(0,2),(3,5),(4,5),(1,3),(1,4),(2,3),(2,4).
$$
Here 0 and 5 are the terminals. The normalization is $t+d+y=\prod_i(1+z_i)^{n_i}$. By integral max-flow min-cut the three probabilities are obtained by dividing the corresponding polynomials by this sum. It suffices to prove
$$
 C=d^3(t+d+y)+4ytd^2-6y^2t^2\ge0 .
$$

The program computes the integer coefficients on the box of side lengths $4n_i+1$. For each negative coefficient $-m$ at exponent $a$, choose a nonzero vector $b$ with entries in $\{-1,0,1\}$ and both $a+b,a-b$ inside the box. Take positive integer amounts $r,s$ from the remaining coefficients at these positions, with $4rs\ge m^2$. This removes a nonnegative polynomial, since
$$
 r z^{a+b}+s z^{a-b}\ge 2\sqrt{rs}\,z^a\ge m z^a .
$$
The deterministic search in the program succeeds with the following counts, and all remaining coefficients are nonnegative.

For terminal multiplicities $(2,2,2,2)$ the program treats $4{,}100{,}625$ positions and removes 16 negative coefficients. For $(3,1,2,2)$ it treats $3{,}290{,}625$ positions and removes four. For $(3,1,3,1)$ it treats $2{,}640{,}625$ positions and removes five.

For reproducibility the polynomial multiplication uses only modular integer arithmetic. In each coordinate of length $N=4n_i+1$, evaluate at all powers of a primitive $N$th root modulo each of two primes congruent to one modulo $5\cdot9\cdot13$. The program checks primality by trial division and checks the orders of the roots. The geometric series identity inverts the transform using the reciprocal root and the factor $1/N$. No exponents wrap since the degree in coordinate $i$ is at most $4n_i$. Every absolute coefficient of $C$ is bounded by
$$
 11\prod_i\binom{4n_i}{2n_i}
$$
by domination of each product by $(t+d+y)^4$. The prime product exceeds twice this bound, so the centered Chinese remainder representative is exact. Each one-axis matrix product sums at most thirteen products of residues. All unreduced intermediates fit in signed 64-bit integers by the program's check on twenty times the square of the larger prime. The subsequent coefficient allocation uses ordinary Python integers for products and divisions.

This proves (1) at the grouped parameters. Continuity permits deterministic middle arcs, and the maximum argument now excludes a violation for any parameters. The binomial-to-Poisson limit above completes the proof.

## Reproducing the twelve-edge comparison

Use Python 3.11 or later with NumPy (tested with 2.4.1) and assertions enabled. Run the following command in this directory and compare standard output with **twelve.txt**. No network access or additional inputs are required.

**python -B twelve.py**

For a second calculation run **python -B reconstruct.py** with **twelve.py** in the same directory and compare with **reconstruct.txt**. The reconstruction enumerates the $4096$ binary assignments directly. For each assignment it chooses a maximum-cardinality subset of the working middle arcs subject to the row and column capacities given by the four bundle counts. This is a path packing because the input and output bundles can supply distinct links to exactly those selected arcs. Thus it constructs $t,d,y$ without using the cut calculation.

Use mixed-radix indices with radices $4n_i+1$, first coordinate least significant. No product of up to four monomials from the input polynomials creates a carry. Construct the products $yt$ and $d(t+d+y)$ by direct convolution. Use ordinary integer shifts and additions to form
$$
 d^2\big(d(t+d+y)+4yt\big)-6(yt)^2.
$$
The same binomial coefficient bound used for $C$ bounds the absolute sum contributing at each position even before cancellation. The largest array indices for all three cases are below five million. The reconstruction compares every resulting integer with the transform implementation, including the zero coefficients. Only the latter implementation uses modular transforms.

## An analytic proof for the four distinct interior arcs

This proof concerns the twelve-edge pattern with four distinct interior arcs forming a complete two-by-two bipartite layer. On each end four terminal arcs are distributed between two nonempty parallel bundles. If any fixed sink probability is zero, the eleven-edge theorem and budget monotonicity already give the conclusion. It uses only two univariate polynomial expansions. The interior with two disjoint parallel pairs is already covered by the independent addition argument.

Keep the four sink probabilities fixed and maximize
$$
 V-G_{12,2}(U),\qquad U=\Pr(K\ge2),\quad V=\Pr(K\ge3),
$$
over the source probabilities and the four middle probabilities. Here $G_{12,2}$ maps the second upper tail of a binomial variable with twelve trials to its third upper tail at the same parameter. Suppose the maximum is positive. Choose a maximizer having as many deterministic middle arcs as possible. Necessarily $0<U<1$, since $V\le U$. No parameter under variation is zero, by the eleven-edge theorem and budget monotonicity. No source parameter is one, since the corresponding arc starts a directed path of length three, to which the sure-link reduction with two consecutive switches applies.

Let $\pi$ be the matching binomial parameter and put
$$
 A=U,\quad B=G_{12,2}(U),\quad z=\frac{\pi}{1-\pi},\quad
 \eta=G'_{12,2}(U)=5z,\qquad W=V-\eta U .
$$
In differentiating $W$ keep $\eta$ fixed. In the free coordinates at the maximizer, $W$ is stationary and its Hessian is nonpositive on the kernel of the differential of $U$. Indeed, the second derivative of the objective in any direction differs from that of $W$ only by $-G''_{12,2}(U)$ times the square of the directional derivative of $U$.

### A sure middle arc in a row of size one or two

A row consists of a bundle of $d$ parallel source arcs to a vertex $x$ and the two middle arcs out of $x$. In a source bundle the probabilities coincide. For two of them, $p,q$, symmetry and separate affinity give $W=C+D(p+q)+Epq$. Stationarity at unequal $p,q$ would force $D=E=0$. The same $U$ occurs on the boundary of their square by continuity and monotonicity, following the segments from $(0,0)$ to $(1,0)$ to $(1,1)$. This would preserve $V$ as well and contradict the source boundary exclusion.

Write $p$ for the common parameter, $a=\Pr(\operatorname{Bin}(d,p)\ge1)$ and $b=\Pr(\operatorname{Bin}(d,p)\ge2)$. Write $q,r$ for the two middle probabilities in the row. For constants independent of these parameters,
$$
 W=C+a(Dq+Er+Fqr)+bJqr.                                      \tag{1}
$$
Indeed, a row with no supply has no effect. With at least one unit the effect is separately affine in $q,r$ and is zero relative to $C$ when both are zero. The difference between one unit and two or more units requires both middle arcs to work. This argument also gives the representation with $a,b$ computed for unequal source parameters.

Suppose $q,r$ are both interior. If $d=1$, then $b=0$. The three stationarity equations in $a,q,r$ give $D=E=F=0$, by subtracting the last two equations multiplied by $q,r$ from the first multiplied by $a$. Thus $W$ is constant in $q,r$, and the boundary argument on this square contradicts the choice of maximizer.

If $d=2$, write $a=p(2-p)$, $b=p^2$ and regard $b$ as a function of $a$. Then
$$
 \lambda=\frac{db}{da}=\frac p{1-p},\qquad
 \frac{d^2b}{da^2}=\frac1{2(1-p)^3}.
$$
First $J\ge0$. In fact the coefficient of $a$ in (1) equals $-\lambda Jqr$ by stationarity. Perturb the two source parameters to $p+h,p-h$. This increases $a$ by $h^2$ and decreases $b$ by $h^2$, with first variation of $U$ zero by symmetry. The second derivative test gives $-(1+\lambda)Jqr\le0$. If $J=0$, the same three equations as in the singleton case again force constancy.

For $J>0$, restrict to equal source probabilities and use the three local coordinates $a,q,r$. Put $L=(a\lambda-b)Jqr>0$. Stationarity gives
$$
 aDq=aEr=-(aF+bJ)qr,\qquad aF=(a\lambda-2b)J.
$$
Taking the Hessian of (1) on increments $(a u,q v,r w)$ therefore gives the matrix
$$
 L\begin{pmatrix}m&1&1\\1&0&1\\1&1&0\end{pmatrix},
 \qquad
 m=\frac{a^2(d^2b/da^2)}{a\lambda-b}
   =\frac{(2-p)^2}{2(1-p)^2}>2.
$$
On $v=w$ this form divided by $L$ is $(m-2)u^2+2(u+v)^2$, positive definite. This plane meets the kernel of the differential of $U$ in a nonzero vector, a contradiction. Thus every row whose source bundle has size one or two has a sure middle arc.

### The second and third tails at a maximizer

Label the source bundles so their sizes are $(2,2)$ or $(3,1)$. In the remainder after removing the source let $c_i$ be the maximum flow from the $i$th row vertex alone and $c$ the maximum with both row vertices supplying freely. For working bundle counts $L_1,L_2$,
$$
 K=\min(L_1+L_2,L_2+c_1,L_1+c_2,c).
$$
Indeed, for each subset of the two vertices, require that subset on the source side of a cut in the remainder. The minimum residual cut costs are respectively $0,c_1,c_2,c$. Adding the supply capacities of all vertices outside the prescribed subset gives an upper bound on the minimum full cut, since the minimizing residual cut might contain more vertices. For the exact subset on the source side of a minimum full cut this bound is attained.

Write $a_i=\Pr(L_i\ge1)$, $b_i=\Pr(L_i\ge2)$ and define $E_i=\{c\ge3,c_i\ge2\}$. Set
$$
 \begin{aligned}
 P&=b_1\Pr(c_1\ge2),& Q&=b_2\Pr(c_2\ge2),\\
 R&=a_1a_2\Pr(c\ge2,c_1\ge1,c_2\ge1),\\
 X&=b_1a_2\Pr(E_1),& Y&=b_2a_1\Pr(E_2),\\
 Z&=b_1b_2\Pr(E_1\cap E_2).
 \end{aligned}
$$
A row alone can deliver two units only if each sink bundle has a working link. Whenever $b_i>0$, the opposite row has size one or two and hence a sure middle arc. Consequently $c_i\ge2$ then forces $c_{3-i}\ge1$. This observation ensures that if both supplies are positive and two units can be delivered, one unit can be sent from each row. Since $c_i\le2$, the cut formula and inclusion-exclusion now give
$$
 U=R+(1-a_2)P+(1-a_1)Q,\qquad V=X+Y-Z.                         \tag{2}
$$
These identities hold under all variations of the source probabilities with the middle arcs fixed as above. We also have
$$
 X\le a_2P,\quad Y\le a_1Q,\quad
 Z\le\min\{(b_2/a_2)X,(b_1/a_1)Y\},\quad
 Z\ge XY/(a_1a_2)\ge XY .                                    \tag{3}
$$
For the lower bound, $E_1,E_2$ are increasing events in independent Bernoulli variables. Their covariance is nonnegative by induction on the number of variables. Conditional covariances are nonnegative by induction, while the covariance of the two conditional means on the last bit is its variance times the product of two nonnegative differences.

### Consequences of source stationarity

Put
$$
 H=U-V/\eta,\qquad H_*=A-B/\eta .
$$
For a bundle of size $d\ge2$, holding the rest fixed, write $W=C+D a+E b$. Since $\lambda=db/da=(d-1)p/(1-p)$, stationarity gives $D=-\lambda E$. Perturbing two equal parameters to $p+h,p-h$ changes $a$ by $(1-p)^{d-2}h^2$ and $b$ by $-(1-p)^{d-3}(1-(d-1)p)h^2$, by conditioning on the other $d-2$ trials. Thus the change in $W$ is $-(1-p)^{d-3}Eh^2$. As before this forces $E\ge0$. Put $\rho=b/(\lambda a)$. Then $\rho\le1/2$, since for $k\ge2$ one has $2\binom dk\le(d-1)\binom d{k-1}$ and one may compare the odds expansions of $2b$ and $\lambda a$. Hence $W=C-(\lambda a-b)E\le C$. For a singleton $W$ is constant by stationarity.

Zeroing the first bundle gives $C=-\eta Q$ and zeroing the second gives $C=-\eta P$. Therefore
$$
 0<\max(P,Q)\le H<H_*<1,
$$
where strict positivity follows from (2), (3) and $V>B$. Write $v=V/(\eta H)=U/H-1$. For the first bundle $D a_1=Y-\eta R+\eta a_1 Q$ by (2). Substituting $W=C+(1-\rho_1)D a_1$ gives
$$
 H=Q+(1-\rho_1)(R-Y/\eta-a_1Q).                               \tag{4}
$$
The exchanged identity holds when the second bundle has size two.

If the second bundle is a singleton then $Q=Y=Z=0$, $H=P$, $V=X\le a_2P$. By (4), $H=(1-\rho_1)R$, so
$$
 v=1/(1-\rho_1)-a_2,\qquad \eta v\le a_2,\qquad (1+\eta)v\le2.
$$

Otherwise let $p_i$ denote the two common parameters and $t_i=1-p_i$. Then $a_i=1-t_i^2$ and $1/(1-\rho_i)=1+t_i$. Equation (4) gives $Y/\eta=R-(1+t_1)H+t_1(1+t_1)Q$. Adding its exchanged version and using $(X+Y)/\eta=U-H+Z/\eta$ yields
$$
 R=H+t_1(H-Q)+t_2(H-P)+Z/\eta .
$$
Consequently
$$
 vH=(2-p_1-p_2)H-p_1t_1Q-p_2t_2P+Z/\eta .                   \tag{5}
$$
Add $V=X+Y-Z$ and use (3), $a_i-p_it_i=p_i$ and $P,Q\le H$. For either bundle pattern we conclude
$$
 (1+\eta)v\le 2+(1/\eta-1)Z/H.                               \tag{6}
$$

### Comparing with the binomial tails

Suppose first $0<\eta\le1$. For two bundles of size two put $s=p_1+p_2<2$. The upper bounds on $Z$ in (3) imply
$$
 V\ge(2/p_1+2/p_2-3)Z\ge(8/s-3)Z .
$$
Thus (5) gives $v\le2-s+vs/(8-3s)$, or $v\le2-3s/4$. It follows that
$$
 Z/(\eta H)\le vs/(8-3s)\le s/4\le(2-v)/3 .
$$
For the singleton pattern the same final inequality holds since $Z=0$ and $v\le2$. By (6),
$$
 (1+\eta)v\le 2+(1-\eta)(2-v)/3,\qquad
 v\le\frac{4-\eta}{2+\eta}.
$$
Yet $v>B/(\eta H_*)$, and $6B-\eta(4-\eta)A\ge0$ implies $B/(\eta H_*)\ge(4-\eta)/(2+\eta)$.

Suppose next $\eta\ge1$. Since $X,Y\le H$, (3) gives
$$
 Z\ge XY\ge H(X+Y-H)=H(V+Z-H).
$$
Thus $Z/H\ge(V-H)/(1-H)$. Equation (6) yields
$$
 \frac{(1+\eta)V}{\eta H}+
 \left(1-\frac1\eta\right)\frac{V-H}{1-H}\le2.
$$
The left side strictly decreases when $V$ is lowered to $B$ and $H$ increased to $H_*$, since $V\le1$. But its value at $B,H_*$ is at least two if
$$
 (1+\eta)B-2H_*B+(1+\eta)H_*^2-2\eta H_*\ge0.
$$

For completeness both binomial signs can be verified by ordinary multiplication. With $D=(1+z)^{12}$ put
$$
 A_0=D-1-12z,\quad B_0=A_0-66z^2,\qquad H_0=5A_0-B_0/z .
$$
Then $A=A_0/D$, $B=B_0/D$, $H_*=H_0/(5D)$. The coefficients in ascending order beginning at degree four of
$$
 6B_0-(20z-25z^2)A_0
$$
are
$$
 \begin{gathered}
 220,\ 352,\ 2079,\ 6072,\ 10230,\ 11220,\\
 8371,\ 4252,\ 1416,\ 280,\ 25 .
 \end{gathered}
$$
Those of
$$
 25(1+5z)B_0D-10H_0B_0+(1+5z)H_0^2-50zH_0D
$$
are
$$
 \begin{gathered}
 21725,\ 64625,\ 102135,\ 358875,\ 1576509,\\
 4487241,\ 8593134,\ 11928046,\ 12630159,\ 10570539,\\
 7174141,\ 4015209,\ 1865116,\ 715484,\ 223146,\\
 55154,\ 10396,\ 1404,\ 121,\ 5 .
 \end{gathered}
$$
All omitted coefficients vanish. These polynomials equal $D$ and $25D^2$ times the respective expressions whose signs were required. Both contradictions follow, which proves the comparison.

**Exact check.** Run `python -B analytic.py` and compare with `analytic.txt`. After clearing the denominators both identities have degree at most 25. Agreement at 26 distinct integer arguments proves each polynomial identity.

[Program](analytic.py) / [Output](analytic.txt)

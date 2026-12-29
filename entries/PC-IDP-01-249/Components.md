# Component sizes and three-terminal connectivity bounds

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Entry](README.md) / [Paper](Components.pdf) / [TeX](Components.tex) / [Sources](references.md)

[Program](components.py) / [Output](components.txt)  
[Program](component_cuts.py) / [Output](component_cuts.txt)  
[Program](separating.py) / [Output](separating.txt)  

[Program](resistance.py) / [Output](resistance.txt)  
[Program](links.py) / [Output](links.txt)  
[Program](partners.py) / [Output](partners.txt)  

## The comparison

Let $G$ be a finite undirected graph on $n$ vertices with distinct vertices $o,i,j$. Give an open edge set $A$ mass proportional to $q^{k(A)}\prod_{e\in A}v_e$, with $0<q<1$, $k(A)$ the number of components including isolated vertices and $v_e$ finite and nonnegative. Set $h=1-q$. Loops may be dropped. Parallel edges between the same vertices may be replaced by one edge of activity $\prod_e(1+v_e)-1$ by summing over the nonempty choices. These operations preserve the vertex partition law.

Write $x,y$ for the probabilities of $o\sim i$ and $o\sim j$, and $c$ for the covariance of their indicators. Let $E$ be the event that $i,j$ belong to the same component $T$ and $o$ is outside that component. Put $p=\Pr(E)$. In expectations conditional on $E$ we use $T$ only when $p>0$.

**Theorem.** For $p>0$ one has
$$
 \frac{p-hc}{(1-hx)p}
 \ \ge\ \mathbb E[q^{|T|-1}\mid E]\ \ge\ q^{n-2}.
$$
The same assertion holds with $y$ in place of $x$. A strengthening below uses a weighted count of bridge decisions in place of $|T|-1$.

Take $o,i$ as roots and $j$ as mark. Given that the roots are separate, write $a,b$ for the probabilities of connection of the mark to $o,i$ respectively. Let $m$ be its probability of connection to the single root in the graph formed by identifying $o,i$ and retaining all activities. Set $u=a+b$. For $K=2$ or $4$ consider
$$
 h(m^2-u^2)\le Kqab .
$$
**Corollary.** A sufficient condition is $4(n-2)h+q(n-2)^2h\le K$. In particular $h\le K/(n^2-4)$ suffices. Given the actual graph, exchange the roots if needed so $b\le a$. When $b>0$ one may replace $n-2$ by $\mathbb E[|T|-1\mid E]$ in the first sufficient condition. A sharper test uses the conditional expectation of the power of $q$ directly.

These are bounds for evaluated probabilities. They do not assert nonnegativity of all coefficients in the edge activities or settle the unrestricted coefficient-four question. The four-terminal question of positive connectivity covariance is separate.

## Polynomial for a deleted vertex

We use the site pressure method of [OpenAI, Site pressure and boundary gluing](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex). That work gives the positive expansion, the incident-edge inequality and the target-wiring comparison. Here the expansion is proved in the form needed below. The connected expansion below retains a full connected set, counts a designated site with multiplicity, and compares its weight at two values of the cluster parameter.

Delete $o$ to obtain $H$ with vertex set $V$. For $r\in V$ let $s_r$ be the reciprocal of the product of $1+v_e$ over all links from $o$ to $r$. Use independent edges of odds $v_e$ on $H$ and put
$$
 F_V(z)=\mathbb E\prod_{C}(1-h z_C),\qquad z_C=\prod_{r\in C}z_r ,
$$
where $C$ runs over the open components. Subscripts $U\subseteq V$ on $F$ refer to the induced graph $H[U]$ with the same edge odds. In particular $F_{\emptyset}=1$. Summing over all links from a component to $o$ gives $q$ for no link and $s_C^{-1}-1$ for at least one link. Therefore the partition sum on $G$ is $q F_V(s)\prod_e(1+v_e)$, with the product over all edges of $G$.

For nonempty $S\subseteq V$, write $b_S$ for the probability in the independent law on $H$ that $S$ is one component. With $\gamma_r$ the reciprocal of the product of $1+v_e$ over all edges of $H$ incident to $r$ and $\gamma_S=\prod_{r\in S}\gamma_r$, this is
$$
 b_S=\gamma_S\prod_{e\in E(H[S])}(1+v_e)
       \sum_{A\ {\rm connected\ on}\ S} v_A,\qquad v_A=\prod_{e\in A}v_e.
$$
Here and below connectivity on a set uses all its vertices. This formula enforces a closed boundary and counts internal denominators once. Restoring the links to $o$, the probability under the original random-cluster law that $S$ is a component off $o$ is
$$
 P_S=q\,s_S b_S\,F_{V\setminus S}(s)/F_V(s).
$$
Indeed the exterior edges remain independent in the auxiliary law when $S$ is fixed as a component. The boundary to $o$ must be closed at $S$. In particular $\sum_{S\supseteq\{i,j\}}P_S=p$.

## A connected weight and its dependence on the parameter

For a connected spanning edge set $D$ on $S$, define
$$
 R_D(t)=\sum_{A\subseteq D}(t-1)^{k(S,A)-1}\prod_{e\in A}(1+v_e),
 \qquad
 B_S(t)=\gamma_S\sum_{D\ {\rm connected\ on}\ S}v_D R_D(t).
$$
For a one-vertex edgeless graph $R_D=1$. Deleting a loop contributes the factor $2+v_e$. For a bridge, pairing choices without and with it gives $(t+v_e)R_{D/e}(t)$ since deletion increases the component count by one relative to contraction. A nonloop nonbridge gives
$$
 R_D(t)=R_{D\setminus e}(t)+(1+v_e)R_{D/e}(t).
$$
All children are connected. Thus $R_D$ has nonnegative coefficients in $t$ and degree at most $|S|-1$, also when contraction creates parallel edges or loops. At $t=1$, only connected $A$ contribute. Summing over all $D$ containing such $A$ gives
$$
 B_S(1)=\gamma_S\sum_{A\ {\rm connected\ on}\ S}
 \prod_{e\in A}v_e(1+v_e)\prod_{e\in E(H[S])\setminus A}(1+v_e)=b_S .
$$
Consequently
$$
 q^{|S|-1} b_S\le B_S(q)\le b_S .
$$

To see the role of $B_S(q)$ in $F_V$, expand the product defining $F_V$ by the union $U$ of selected open components. All edges across the boundary of $U$ must be closed and the exterior sums to one. The coefficient of $z_U$ is
$$
 \gamma_U\sum_{A,B\subseteq E(H[U])}v_A v_B(-h)^{k(U,A)} .
$$
The second edge set expands the product of the internal factors $1+v_e$ which correct double counting in $\gamma_U$. Group the pair by the connected components of $D=A\cup B$. For each fixed connected component on $S$, summing the choices of $B$ inside $D$ gives a factor $v_D\prod_{e\in A}(1+v_e)$ before the component weight, because edges of $D$ outside $A$ must occur in $B$. After summing $A$ this component contributes $-h B_S(q)$ including $\gamma_S$ and the sum over its possible $D$. We obtain
$$
 F_V(z)=\sum_{\mathcal C\ {\rm disjoint}}\prod_{S\in\mathcal C}(-w_S),
 \qquad w_S=h z_S B_S(q),
$$
with the empty collection included. Setting to zero all site variables on $S$ in this representation gives $F_{V\setminus S}$ only after an adjustment of the boundary factors. Indeed the remaining $\gamma_r$ still include edges incident to $S$.

Write $F^{[S]}=F_V(z\text{ with }z_r=0\text{ for }r\in S)$. In the induced law on $V\setminus S$ each remaining variable is replaced by
$$
 z'_r=z_r\prod_{e\ {\rm from}\ r\ {\rm to}\ S}(1+v_e)^{-1}.
$$
This follows directly from the coefficient formula for $z_U$ with $U\cap S=\varnothing$. Since $F$ is coordinatewise nonincreasing on the unit cube by its independent-edge product, we have
$$
 F^{[S]}(s)=F_{V\setminus S}(s')\ge F_{V\setminus S}(s).
$$

## Counting two marked occurrences

First regard the $w_S$ as independent formal variables and write $L=-\log F_V$. All coefficients of $L$ are nonnegative. For completeness, in $k$ ordered slots with sets $S_1,\ldots,S_k$, form the graph of intersecting pairs. The disjointness indicator is the sum of $(-1)^{|A|}$ over all subsets of its edges. In the exponential series with prefactor $1/k!$ and weights $\prod_\ell(-w_{S_\ell})$ this gives precisely $F_V$, since repeats intersect. Decomposing each chosen edge set into its connected components shows that $\log F_V$ keeps exactly the connected spanning choices. Expanding the exponential of the connected sums gives the original sums by partitioning the slots, with the factorial cancelling the ordering of the blocks. The connected signed sum has sign $(-1)^{k-1}$ or vanishes. Disconnected graphs give zero, an edgeless singleton gives one, a loop cancels and any other edge gives deletion minus contraction. These rules prove the sign by induction. Including the negative signs of the $k$ weights gives the assertion about $L$.

The series can be used at $z=s$ including boundary coordinates equal to one. After substitution put $z_r=\rho$ for all $r$. The resulting series has nonnegative coefficients and positive radius. If the radius were $R\le1$, the independent-edge product would give $F_V\ge q^{|V|}$ on $[0,R]$, so $L$ extends analytically at $R$. By monotone convergence the limits of each differentiated series at $R$ equal the derivatives of this continuation. Summing its Taylor series at $R$ for a sufficiently small positive increment and expanding by the binomial theorem would give convergence of the original series beyond $R$, a contradiction. Absolute convergence and termwise differentiation of the specialized series on the unit cube now follow by comparison at any slightly larger diagonal point still inside the radius.

Set $D_r=z_r\partial_{z_r}$ and in formal variables put
$$
 J=\sum_{S\supseteq\{i,j\}}w_S\partial_{w_S}L .
$$
In any monomial of the $w$ variables let $m_i,m_j$ count occurrences of sets containing $i,j$ separately and let $k$ count occurrences containing both, with multiplicity. In site variables $D_iD_j$ multiplies the monomial by $m_i m_j$, whereas $D_i J$ counts $m_i k$ times its coefficient in $L$. Since $k\le m_j$ and the coefficients are nonnegative,
$$
 D_iD_j L\ge D_i J.
$$
Differentiating first in the formal weights removes the designated set and allows every disjoint family in its complement. This gives
$$
 J=\sum_{S\supseteq\{i,j\}}\frac{w_S F^{[S]}}{F_V}.
$$
Every numerator contains $z_i$ exactly once, so $D_i J=(1+D_i L)J$. These differentiations also hold as identities of convergent series by the same multiplicity bounds. At $z=s$ the boundary estimate gives
$$
 J\ge \frac{h}{q}\sum_{S\supseteq\{i,j\},\,b_S>0} P_S\frac{B_S(q)}{b_S}.
$$

## Recovering the probability bound

Add two probe links from $o$ to $i,j$ with activities $u_1,u_2$ and differentiate the logarithm of the partition sum at zero. In the site formula replace $s_i,s_j$ by $s_i/(1+u_1),s_j/(1+u_2)$ and multiply by $(1+u_1)(1+u_2)$. Thus the first derivative at the first probe is $1+D_i L$ and the mixed derivative is $-D_iD_j L$. On a fixed open configuration a probe insertion contributes $1$ if its endpoints are connected and $1/q$ otherwise. For two probes their product is correct except on $E$, where the second merge is redundant and the product $1/q^2$ must be decreased by $h/q^2$. Subtracting the product of the two mean insertion factors gives
$$
 1+D_i L=\frac{1-hx}{q},\qquad
 D_iD_j L=\frac{h}{q^2}(p-hc).
$$
Combining the last three displays yields the stronger estimate
$$
 \frac{p-hc}{(1-hx)p}
 \ \ge\ \mathbb E\left[\frac{B_T(q)}{b_T}\ \middle|\ E\right]
 \ \ge\ \mathbb E[q^{|T|-1}\mid E].
$$
The component has at most $n-1$ vertices. Interchange $i,j$ for the other denominator.

For the corollary let $D$ be the probability that all three terminals are in one block. Wiring $o,i$ reduces the component count by one exactly on separation. Hence
$$
 y=(1-x)a+D,\quad p=(1-x)b,\quad
 m=\frac{(1-x)u+qD}{1-hx},\qquad
 m-y=\frac{p-hc}{1-hx}.
$$
If $m\le u$ the claim holds. If $p=0$ then $i,j$ are in different components of the positive support off $o$. The law factors across these components with $o$ restored to each, since the original component count differs from the sum by a constant. Thus $c=0$ and $m=y\le u$. Otherwise assume $m>u$ and $b\le a$, so $a,b>0$. With $z=h(m-u)/(qb)$, direct substitution gives
$$
 1-z=\frac{p-hc}{(1-hx)p},\qquad
 \frac{h(m^2-u^2)}{qab}=2z(1+b/a)+(q/h)(b/a)z^2 .
$$
Thus $0\le z\le1-\mathbb E[q^{|T|-1}\mid E]\le h\mathbb E[|T|-1\mid E]$, using Bernoulli's inequality. For any upper bound $z_*$ on $z$, the test follows from $4z_*+(q/h)z_*^2\le K$. Taking $z_*=h(n-2)$ proves the stated sufficient condition, which follows in turn from $h(n^2-4)\le K$. For $K=4$ the sharper condition is $\mathbb E[q^{|T|-1}\mid E]\ge(1-\sqrt h)/(1+\sqrt h)$ by solving the quadratic.

## A refinement using bridge decisions

For $b_S>0$, choose a connected $D$ with probabilities proportional to $v_D R_D(1)$. Use any fixed rule to pick the next edge in the recurrence for $R_D$. At a nonloop nonbridge choose deletion or contraction in proportion to the two terms at $t=1$. Remove loops and contract bridges. All choices in this process use $t=1$, irrespective of $q$. Dividing the recurrences by their values at one and iterating gives
$$
 \frac{B_S(q)}{b_S}
 =\mathbb E\prod_{e\ {\rm treated\ as\ a\ bridge}}
 \left(1-\frac{h}{1+v_e}\right).
$$
The expected weighted count $L_S$ of these bridges, each counted with weight $1/(1+v_e)$, is $B'_S(1)/b_S$ by differentiation. There are at most $|S|-1$ bridge contractions, so $L_S\le |S|-1$. The product is at least one minus the sum of the subtracted quantities. Consequently $z\le h\mathbb E[L_T\mid E]$, giving the first sufficient test with this smaller count. More precisely the product is at least $q$ raised to the sum of the bridge weights by the arithmetic-geometric mean inequality on each factor. Jensen's inequality then gives $1-z\ge q^{\mathbb E[L_T\mid E]}$.

## Connected cuts and a dense class at every cluster weight

For any connected $H[S]$ in the positive support let $\mathcal B_S$ consist of its unordered bipartitions into two nonempty parts which each induce a connected graph. For $\pi\in\mathcal B_S$ let $\delta\pi$ consist of the edges between its two parts. Put $C(U)=\sum_{A\ {\rm connected\ on}\ U} v_A$. All such sums can discard zero activities. Then
$$
 L_S=\sum_{\pi=\{U,W\}\in\mathcal B_S}
 \frac{C(U)C(W)}{C(S)}
 \left(1-\prod_{e\in\delta\pi}(1+v_e)^{-1}\right)
 \ \le\ \sum_{\pi\in\mathcal B_S}\prod_{e\in\delta\pi}(1+v_e)^{-1}.
$$
Indeed $R'_D(1)$ keeps precisely the sets $A$ with two components. With the two components fixed, summing over $D$ containing $A$ requires at least one cross edge in $D$. All other edges outside $A$ are free. After removing the common product of internal factors $1+v_e$ over $H[S]$ this gives the formula. For any fixed cut, $C(U)C(W)(\prod_{e\in\delta\pi}(1+v_e)-1)$ counts only connected sets, so is at most $C(S)$. Apply this to each summand separately.

**Dense class.** As before take $b\le a$. Suppose the positive support of $H=G\setminus o$ is complete except for a matching of missing edges, possibly empty. If every positive activity there is at least one, the test with $K=4$ holds for all $0<q<1$. If every positive activity there is at least three, the test with $K=2$ holds as well. There is no further condition on the edges incident to $o$. If both choices of a root to delete satisfy the hypothesis, the ordering need not be checked. For instance start with an arbitrarily large complete graph, omit both links from the mark to the roots, and optionally omit a matching on the remaining nonterminal vertices. The two deletions then have the required form.

It suffices to prove $L_S\le1$ for every connected induced subgraph with $l=|S|\ge2$ in the first case. Indeed $4h+qh\le4$. With the stronger activity hypothesis we will get $L_S\le1/2$, and $2h+qh/4\le2$.

With activities at least one, give each cut the upper weight $2^{-|\delta\pi|}$. A smaller part of size $k$ has at least $k(l-k-1)$ outgoing edges. For $l\ge6$ and $2\le k\le l/2$ this is at least $2l-6$ by concavity and the two endpoint values. The sum is therefore at most
$$
 l\,2^{2-l}+2^{l-1}2^{6-2l}=l\,2^{2-l}+2^{5-l}<1 .
$$
Both terms decrease from $l=6$ onwards.

For $l=5$ and at most one missing edge a bound is $2/8+3/16+10/32$. For two missing edges the singleton cuts contribute at most $4/8+1/16$. Among the two-vertex sides, the two missing pairs are disconnected. Four other pairs meet both missing edges and four meet just one. Their contribution is at most $4/16+4/32$, giving a total of $15/16$. For $l=4$ the complete graph gives $4/8+3/16$ and a single missing edge gives $2/4+2/8+2/8=1$. The missing pair cannot be a connected side. For $l=3$ a path gives $2/2$ and a triangle gives $3/4$. For $l=2$ there is one edge.

The remaining graph on four vertices is a cycle. Put $t_e=1/v_e\le1$, $s=\sum_e t_e$. Every pair of edges describes one cut into two connected parts. Since a connected spanning edge set omits at most one edge, the exact formula gives
$$
 (1+s)L_S=\sum_{e<f} t_e t_f
 \left(1-\frac{t_e t_f}{(1+t_e)(1+t_f)}\right).
$$
Here the order on the edges is arbitrary. We have $\sum_{e<f}t_e t_f\le3s/2$ by $2t_e t_f\le t_e+t_f$. For $s\le2$ this already gives the claim. Otherwise writing $w=t_e t_f$ bounds each summand by $w-w^2/4\le w/2+1/4$. Summing gives $3s/4+3/2\le1+s$. This proves the first assertion.

If every retained activity is at least three, each nonempty cut weight in the upper sum decreases by a factor at least two relative to $2^{-|\delta\pi|}$. For the four-cycle directly use $6/16<1/2$, since each of its six connected cuts has two edges. This proves the second assertion.

The argument works on a fixed finite graph. For fixed $q$ and unbounded component sizes the power bound can tend to zero. The cut test only suffices in the stated range or where its numerical inequalities are separately verified. The unrestricted coefficient-four question remains open.

## More than one missing neighbor

Suppose the positive support off $o$ has complement of maximum degree at most $D$, where $D\ge2$. Assume as before that the roots are ordered so that $b\le a$. If the retained activities off $o$ are at least $2D$, the coefficient-four test holds on the entire interval $0<q<1$. At activities at least $4D+1$ the coefficient-two test also holds throughout that interval.

Indeed put $l=|S|$. For $l\le2D+2$ the bridge bound gives $L_S\le(l-1)/(1+v_{\min})$, with $v_{\min}$ the smallest positive activity in the induced graph. This is at most one or one half under the respective assumptions. For $l\ge2D+3$ a cut with smaller side $k$ has at least
$$
 k(l-k-D)\ge l-1-D
$$
edges. By concavity it is enough to check $k=1,l/2$. At $l/2$ the difference is $(l-2)(l-2D-2)/4\ge0$. There are fewer than $2^{l-1}$ unordered bipartitions and each edge contributes at most $1/4$ to the product bound. Thus $L_S\le2^{2D-l+1}\le1/4$, as required.

## The contribution from cuts that separate the two sites

Return to the three terminals $o,i,j$, with $o$ the deleted vertex and $E$ the event that $i,j$ share a component $T$ avoiding $o$. Write $p=\Pr(E)>0$, $h=1-q$, and
$$
 \rho=\frac{p-hc}{(1-hx)p},
 \qquad c=\operatorname{Cov}(\mathbf 1_{o\sim i},\mathbf 1_{o\sim j}),
 \qquad x=\Pr(o\sim i).
$$
We keep the notation $C(S)$ for the connected spanning weight in the graph on $S$ and put $t_e=1/(1+v_e)$. Zero activities may be removed. For disjoint sets $U,W$ put $t(U,W)=\prod_{e\in E(U,W)} t_e$, with $E(U,W)$ all edges between them. Define the following quantity for connected $T$ containing $i,j$:
$$
 L_T^{ij}=\sum_{\substack{U\sqcup W=T\\ j\in U,\ i\in W}}
 \frac{C(U)C(W)}{C(T)}(1-t(U,W)).
$$
A disconnected side has connected weight zero. Each separating cut is counted once. For a realization on $E$, let $J$ be the open edges whose removal separates $i,j$ in $T$.

**Theorem.** With no assumptions on the remaining graph,
$$
 1-\rho\le h\,\mathbb E[L_T^{ij}\mid E]
 \le h\,\mathbb E\left[\sum_{e\in J}t_e\ \middle|\ E\right].
$$
The first bound drops all cuts that do not separate $i,j$ from the preceding connected-cut estimate. The second can be bounded by the maximum of $\sum_{e\in P} t_e$ over simple paths $P$ from $i$ to $j$ in the positive support off $o$. Edges of branches that cannot lie on such a path make no contribution, regardless of their activities.

**Reexpanding the pressure.** This proof uses the site polynomial and the nonnegative logarithmic expansion established above. In the graph $H=G\setminus o$ on $V$, write $s_r$ for the reciprocal product of $1+v_e$ over links to $o$, and $s_S=\prod_{r\in S}s_r$. Use $b_S$ for the probability of the component $S$ under independent edges of odds $v_e$ in $H$. For nonempty $S$ define
$$
 K(S)=C(S)B_S(q)/b_S
$$
when $b_S>0$, and set it to zero otherwise. It depends only on the induced graph on $S$, because both $b_S$ and $B_S$ contain exactly the same vertex factors $\gamma_S$. In particular
$$
 B_S(q)=K(S)\prod_{e\in E(H):\,e\cap S\ne\varnothing}t_e.
$$
For $S\subseteq T\subseteq V$, $S\ne\varnothing$, define
$$
 W(S,T)=K(S)\sum_{\pi\ \text{partition of } T\setminus S}
         \prod_{U\in\pi} h C(U)(1-t(U,S)).
$$
The empty partition has weight one. If this expression is positive, then $T$ is connected. It is independent of the exterior graph.

The pressure summand and its expansion satisfy
$$
 \frac{q s_S B_S(q) F^{[S]}(s)}{F_V(s)}
 =\sum_{T\supseteq S} \frac{q s_T F_{V\setminus T}(s)}{F_V(s)}
 \left(\prod_{e\in E(H):\, e\cap T\ne\varnothing}t_e\right) W(S,T).
$$
Indeed the adjusted exterior factor at an independent open component $U$ off $S$ is
$$
 1-hs_U t(U,S)=(1-hs_U)+h s_U(1-t(U,S)).
$$
Choose the second term at the components of $\pi$ and let their union be $T\setminus S$. In $H-S$ their internal connectivity contributes the factors $C(U)$, all edges between different chosen components or from them to $V\setminus T$ must be closed, and the independent-edge denominators involve exactly the edges touching $T\setminus S$ outside $S$. Together with the denominators of $B_S(q)$ these give exactly the displayed product. The unchosen components give the unadjusted exterior factor.

**Normalization at one site.** For every nonempty $T$ and $i\in T$,
$$
 \sum_{S\subseteq T:\ i\in S} W(S,T)=C(T).
$$
To see this, before specializing the site variables put $D_i=z_i\partial_{z_i}$. Both the disjoint-set expansion and the independent product formula for $F_V$ give $-D_i F_V$, respectively as
$$
 \sum_{S\ni i} h z_S B_S(q) F^{[S]}(z)
 =\sum_{T\ni i} h z_T b_T F_{V\setminus T}(z).
$$
Insert the preceding expansion on the left, undoing the common factor $q/(h F_V)$. Set all variables off $T$ to zero. Induct on $|T|$. By the induction hypothesis all terms grouped at strict subsets of $T$ cancel with their counterparts on the right. What remains has the common nonzero monomial factor $z_T$ times positive constants, since the exterior polynomial at zero equals one. This proves the claim, with the same argument at a singleton without any preceding terms.

**The missing site.** The two-site pressure estimate before bounding $F^{[S]}$ gives
$$
 \rho\ \ge\ \frac{1}{p}\sum_{S\supseteq\{i,j\}}
 \frac{q s_S B_S(q) F^{[S]}(s)}{F_V(s)}
 =\mathbb E\left[\frac{\sum_{S\subseteq T:\ i,j\in S}W(S,T)}{C(T)}
         \ \middle|\ E\right].
$$
The equality follows since the probability that $T$ is a component off $o$ is $q s_T b_T F_{V\setminus T}(s)/F_V(s)$. By normalization it suffices to estimate the omitted weight with $i\in S$ but $j\notin S$. In each omitted term let $U$ be the unique block of $\pi$ containing $j$ and set $W=T\setminus U$. The rest of the term is exactly a summand of $W(S,T\setminus U)$. Here $W$ without arguments denotes the complement and $W(\cdot,\cdot)$ the weight. Since $S\subseteq W$ we have $1-t(U,S)\le 1-t(U,W)$. Hence the total weight for this $U$ is at most
$$
 h C(U)(1-t(U,W))\sum_{S\subseteq W:\ i\in S}W(S,W)
 = h C(U)(1-t(U,W))C(W).
$$
This proves the first assertion.

For the second, use $1-t(U,W)\le\sum_{e\in E(U,W)}v_e t_e$. An open connected spanning configuration on $T$ with a specified bridge separating $i,j$ consists of its two connected sides and exactly that bridge across the cut. Thus the resulting numerator is exactly the connected spanning weight with each configuration counted by the sum of $t_e$ over its separating bridges. Conditional on $T$ the internal law gives mass $v_A/C(T)$ to each connected spanning $A$, proving the assertion. Each separating bridge lies on every open simple $i,j$ path. This gives the path estimate.

## Consequences for the two coefficients

Order the roots so that $b\le a$, where $a,b$ are the probabilities of the mark $j$ reaching $o,i$, respectively, given root separation. Let $m$ be the wired hit probability and $u=a+b$. As before the case $b=0$ or $m\le u$ is immediate. Otherwise write $r=b/a$ and $z=h(m-u)/(qb)=1-\rho$. If $D$ is any upper bound for $\mathbb E[L_T^{ij}\mid E]$, then
$$
 \frac{h(m^2-u^2)}{qab}
 =2(1+r)z+\frac qh r z^2\le 2h(1+r)D+qh rD^2.
$$
In particular $4hD+qhD^2\le K$ suffices for coefficient $K$.

**A single strong link.** Suppose a direct link between $i$ and $j$ has activity $v>0$. For every cut in $L_T^{ij}$ the configuration with the chosen connected sides and just this link across them is connected. Such configurations for different cuts are disjoint since deleting the link recovers the two sides. Hence $v\sum C(U)C(W)\le C(T)$ for these cuts and we may take $D=1/v$. Coefficient four holds at every cluster weight for $v\ge1$, and coefficient two for $v\ge2$. If the link is present to both roots at the required level, the ordering of $a,b$ is immaterial. The rest of the graph can have arbitrary size, rank and activities.

**A path condition.** Either coefficient holds as soon as the maximum weighted simple path length in the theorem is at most $K/4$ for $K=2,4$, since $4hD+qhD^2\le K$ at $D=K/4$. In particular, if every such path has at most $l$ edges and those edges have activities at least $4l/K-1$, this applies without any condition on edges outside these paths. For unrestricted activities the interval $1-q\le K/(4l+l^2)$ also suffices. These conditions concern paths off $o$. Arbitrarily dense subgraphs attached by single cut vertices away from the terminals do not enlarge the maximum length.

These bounds do not settle the two comparisons for unrestricted three-terminal inputs.

## A transfer formula for a direct link

Adding a direct link between $i$ and $j$ permits a further estimate even when the activity $v$ is less than one. Use the same order $b\le a$ after adding the link. For coefficient four a sufficient condition is
$$
 1-q\ge (1+4v+2v^2)^{-2}.
$$
Equivalently, at fixed $q$ it suffices to have
$$
 v\ge\sqrt{\frac{1+\sqrt{1-q}}{2\sqrt{1-q}}}-1 .
$$
This places no other restriction on the positive support or edge weights.

Fix $T$ containing $i,j$ and perform the following computations on the induced graph before adding the link. Use $C=C(T)$, $D=\sum C(U) C(T\setminus U)$, summing over all $U\subseteq T$ containing $j$ and omitting $i$. Write $M=\sum W(S,T)$ over $S$ containing $i$ and omitting $j$. We have $0\le M\le C$ by normalization, including when $T$ is disconnected. After adding the edge the corresponding quantities satisfy
$$
 C_+=(1+v)C+vD,\qquad M_+=\frac{M+hvD}{1+v}.
$$
The first identity separates previously connected sets from those that need the added edge. For the second take $U$ to be the block of the partition containing $j$ in each missing-site term. The new factor in place of $1-t(U,S)$ is
$$
 (1-t(U,S)+v)/(1+v).
$$
No other factor changes. The constant term $v$ here yields $hvD$ in the numerator by the one-site normalization on $T\setminus U$.

For $C_+>0$, dividing the two formulas gives
$$
 \frac{M_+}{C_+}\le\max\{(1+v)^{-2},h/(1+v)\}.
$$
Average over $T$ in the graph with the new link. This bounds $1-\rho$ by the same maximum. For the coefficient-four comparison it suffices that $1-\rho\le2\sqrt h/(1+\sqrt h)$ by substitution into $4z+(q/h)z^2$. The term $h/(1+v)$ always qualifies. The other term qualifies precisely under the stated condition.

## Reproduction

Run **python -B components.py** and **python -B component_cuts.py** with Python 3.11 or later and assertions enabled. The first program checks 7,120 combinations of small graphs, activities and cluster weights. It sums the free and the wired laws separately. On 276 distinct connected-component inputs it verifies deletion and contraction against the direct polynomial sum. The five counts in its output refer to sufficient tests, with only the cases $0<b\le a$ included. The second program imports the first and checks 36 identities for the bridge mean together with 96 larger cut sums. These are finite examples. Compare the outputs with components.txt and **component_cuts.txt**. Run **python -B separating.py** with assertions enabled and compare with **separating.txt** for the separation and bridge formulas.

## An electrical estimate for separating cuts

This section concerns a fixed finite graph on a set $T$ containing $i,j$ with connected positive support, so $C(T)>0$. Write $n_T=|T|$. Remove loops and zero activities. Parallel edges may be kept as distinct edges. Retain the notation $C(T)$ for the sum of the products of activities over connected spanning edge sets. In this section put
$$
 D(T)=\sum_{U\sqcup W=T,\ i\in U,\ j\in W} C(U)C(W).
$$
Every two-component spanning edge set separating the two sites contributes once. We use $R_w(i,j)$ for effective resistance with edge conductances $w_e>0$ on this graph.

**Theorem.** One has
$$
 L_T^{ij}\le \frac{D(T)}{C(T)}\le R_v(i,j).
$$
The second inequality is an equality precisely when there is just one simple path between $i$ and $j$, counting parallel edges separately. A sharper bound for $L_T^{ij}$ uses the following conductances. For each separating cut $\pi=\{U,W\}$ with connected sides put
$$
 \beta_\pi=1-\prod_{e\in\delta\pi}(1+v_e)^{-1},
 \qquad
 H_{\pi,e}=\prod_{f\in\delta\pi\setminus\{e\}} (1+v_f/n_T).
$$
One may take any $w$ such that
$$
 0<w_e\le v_e H_{\pi,e}/\beta_\pi
 \quad\text{for every such cut and every }e\in\delta\pi.
$$
Then $L_T^{ij}\le R_w(i,j)$. In particular taking the minimum of the displayed upper bounds on each constrained edge and taking $v_e$ elsewhere can only improve the estimate with conductances $v$. For a tree this choice gives the exact answer $\sum_{e\in P}1/(1+v_e)$ on the unique path $P$.

**The two determinant laws.** The comparison of projection measures used here is the finite case of [Russell Lyons, Determinantal probability measures, Theorem 6.2](https://www.numdam.org/item/PMIHES_2003__98__167_0/). We give its short exterior algebra argument to specify the measure and the direction of comparison. The additional step below distributes each connected configuration over its spanning trees, including the cost of alternative cross edges.

Orient the edges arbitrarily. Multiply each incidence column by $\sqrt{w_e}$ and delete row $j$ to obtain $B$. Delete row $i$ as well to obtain $B_0$. Their maximal minors have squared absolute values $w_A=\prod_{e\in A}w_e$ precisely on spanning trees and on spanning forests of two trees separating $i,j$, respectively, and vanish elsewhere. Indeed a cycle gives dependent columns, a component containing no deleted vertex gives a row dependence, and in the remaining cases removing nonroot leaves gives determinant of absolute value one before column scaling. Use determinant one for the empty matrix. By Cauchy--Binet, the corresponding total weights $\tau_w,\phi_w$ are $\det(BB^{\mathsf{T}}),\det(B_0B_0^{\mathsf{T}})$. With $j$ grounded the unit-current potential solves $BB^{\mathsf{T}}u=e_i$. Thus
$$
 R_w(i,j)=u_i=\phi_w/\tau_w.
$$

Let $\xi$ be the unit exterior product of orthonormal rows spanning the row space of $B_0$. Extend by a perpendicular unit row $d$ to span the row space of $B$, giving $\eta=\xi\wedge d$. Squared coordinates in the edge subset bases give exactly the two normalized laws above, since a change of row basis multiplies every maximal minor by the same determinant. For any family of forests $\mathcal A$ let $\mathcal B$ consist of the trees containing at least one of them. Write $P$ with a family subscript for the corresponding coordinate projection. Then
$$
 \|P_{\mathcal A}\xi\|^2
 =\langle (P_{\mathcal A}\xi)\wedge d,\eta\rangle
 =\langle (P_{\mathcal A}\xi)\wedge d,P_{\mathcal B}\eta\rangle
 \le\|P_{\mathcal A}\xi\|\,\|P_{\mathcal B}\eta\|.
$$
For the first identity, wedging with $d$ is isometric on products in $d^\perp$ and kills the orthogonal complement of that subspace of the exterior power, as is seen in a basis ending in $d$. The second identity uses containment and the support of $\eta$. Thus whenever nonnegative functions $f$ on the forests and $g$ on the trees satisfy $f(F)\le g(A)$ for all inclusions $F\subset A$, their expectations under the respective normalized laws satisfy the same inequality. Apply the projection inequality to the superlevel sets of $f$ and integrate over positive levels.

**Sharing the weight of a configuration.** For a forest $F$ in either law let $I(F)$ consist of the edges outside $F$ internal to its components. For an edge set $Y$ let $b(Y)$ denote the product of the unweighted numbers of spanning trees of its components. Include isolated vertices with factor one. Put
$$
 J(F)=\frac{v_F}{w_F}\sum_{X\subseteq I(F)}\frac{v_X}{b(F\cup X)} .
$$
Summing $w_F J(F)$ over the two-tree forests gives $D(T)$, and summing it over trees gives $C(T)$. Indeed a configuration $Y$ is represented by exactly $b(Y)$ choices of spanning forest, each giving $v_Y/b(Y)$. A factor depending only on the component partition can be included without changing the counting.

Fix a two-tree forest $F$ with cut $\pi$ and a tree $A=F\cup\{e\}$. For each $X$ in the sum for $F$, adding $e$ leaves the spanning tree count equal to $b(F\cup X)$ because $e$ is a bridge. In a connected graph on $n_T$ vertices adding one further edge multiplies the spanning tree count by at most $n_T$. In fact trees using that edge are counted by the two-tree forests separating its ends. Dividing by the old count gives the unit-conductance resistance, at most $n_T-1$. To see the path bound directly, the oriented current with coordinates $\sqrt{w_e}(B^{\mathsf{T}}u)_e$ has energy $\sum_e I_e^2/w_e=u_i$. Any other unit current differs by a divergence-free vector orthogonal to this current in the energy inner product. Sending one unit on any simple path therefore gives an upper bound by its series resistance.

Allowing every subset of the remaining crossing edges in addition to $X$ now gives
$$
 J(A)\ge \frac{v_e}{w_e}H_{\pi,e}J(F).
$$
These choices are distinct because the cut separates the added edges from $X$. Under the displayed restriction on conductances, apply the expectation comparison with $f(F)=\beta_\pi J(F)$ and $g(A)=J(A)$. This gives $C(T)L_T^{ij}/\phi_w\le C(T)/\tau_w$ as claimed. Taking $\beta_\pi=1$ in this argument and $w=v$ proves the bound on $D(T)/C(T)$.

If a connected separating cut has at least two crossing edges, the last comparison for $D$ is strict. Indeed use $f(F)=J(F)\min_{e\in\delta\pi} H_{\pi,e}$, which is strictly larger than $J(F)$ on every forest with that cut, a family of positive probability. Such a cut exists if two simple paths differ. Extend one path to a spanning tree and remove an edge of this path absent from the other. The resulting cut has the removed edge and at least one more. If the simple path is unique, all its edges are bridges. Every connected spanning set contains them all. Every separating two-component set is obtained by removing exactly one such edge from a connected spanning set, uniquely, since the cut has only one crossing edge. This gives $D(T)/C(T)=\sum_{e\in P}1/v_e$. A unit current must cross every bridge on $P$ with magnitude one, giving equality in the resistance bound.

One may sharpen $H_{\pi,e}$ further. For $f\in\delta\pi$ distinct from $e$, let $n_{ef}$ be the maximum length of a simple cycle containing both, allowing length two for parallel edges. Replace $n_T$ in the factor for $f$ by $n_{ef}$. Indeed, before adding any of the other crossing edges, the connected graph $F\cup X\cup\{e\}$ has a simple path between the endpoints of $f$ crossing the cut at $e$. Appending $f$ gives such a cycle. That same path remains available at every later insertion. Its length is at most $n_{ef}-1$, so the unit-conductance tree count multiplier at the insertion of $f$ is at most $n_{ef}$. This refinement uses no assumptions on the order of insertion.

## A test using only induced paths

Apply the preceding theorem separately to each possible $T$ on the event $E$, always using the graph induced by $T$ in the graph off $o$. Replacing this resistance by that of the whole graph off $o$ would generally give the wrong direction of comparison. Take $b\le a$ as in the separating-cut test. Let $\ell$ be the maximum of $\sum_{e\in P}1/v_e$ over induced $i,j$ paths in the positive support off $o$, after combining parallel edges. If no such path exists, $p=0$ and the earlier argument applies. Otherwise
$$
 1-\rho\le h\,\mathbb E[L_T^{ij}\mid E]
 \le h\,\mathbb E[R_v(i,j;T)\mid E]\le h\ell.
$$
Indeed a shortest path in edge count in the induced graph on $T$ has no chord in the support off $o$. Its series resistance bounds the resistance in $T$. Consequently $4h\ell+qh\ell^2\le K$ suffices. In particular if every induced $i,j$ path has length at most $d$ and every edge of each such path has activity at least $4d/K$, the comparison holds at every cluster weight for which the roots have the stated order. Here $\ell\le K/4$ and $K^2 h/16\le K$ give the assertion.

For example, let the support off $o$ be complete bipartite, with $i,j$ on the same side. Every induced path between them has length two. At activities at least two this proves the coefficient-four test when $b\le a$, without any bound on the part sizes or the activities incident to $o$. Long simple paths can coexist with this condition. In a symmetric example take the whole graph complete bipartite with $o,i,j$ in the same part and all activities equal to two. The maximum length of an induced path stays two and the maximum length of a simple path is unbounded as both parts grow.

The comparison is for evaluated nonnegative activities. The unrestricted claim in this entry would require another argument when neither the resistance bounds nor other sufficient tests apply.

**Reproduction.** Run `python -B resistance.py` with assertions enabled and compare with `resistance.txt`. For the displayed choice with denominator $n_T$, the finite test uses direct enumeration of spanning edge sets and exact grounded Laplacian determinants. It treats the bridge equality case, parallel edges, the cut factors and the optimized conductances separately.

## A sharp test for parallel composition at three terminals

### Modules and partners

Consider a finite undirected multigraph with two distinct roots and a third vertex called the mark. Give each open set $J$ mass $q^{k(J)}\prod_{e\in J}v_e$ with $0<q<1$, finite nonnegative edge activities and isolated vertices counted in the component count $k(J)$. Put $h=1-q$ and $L=1+h$. Conditional on the roots being separate, write $a,b$ for the probabilities of the mark reaching the first and second roots, respectively. Let $m$ be the probability of the mark reaching the identified root when the roots are wired together. Put
$$
 u=a+b,\qquad z=(m-u)/q,\qquad g=a-hz,\qquad k=b-hz .
$$
Here $k$ without an argument is a scalar. We call the triple relaxed if
$$
 g,k,z\ge0,\qquad m=g+k+Lz<1 .
$$
Equivalently the nonnegative attachments satisfy $u\le m<1$ and $h(m-u)\le q\min(a,b)$. For a real $K\ge2$ the comparison of interest is
$$
 h(m^2-u^2)\le Kqab .
$$
Parallel composition identifies corresponding roots and corresponding marks of two otherwise disjoint graphs. We ask when a specified graph guarantees the comparison after composition with every relaxed triple. A guarantee of this kind implies the comparison for every physical partner, including partners whose own comparison is unknown.

## The criterion

Use the following coordinates for the specified graph or relaxed triple:
$$
 A=1+\frac{qa}{1-u},\qquad B=1+\frac{qb}{1-u},\qquad T=1+\frac{qm}{1-m}.
$$
Write $v=A-1$ and $w=B-1$.

**Theorem.** A specified relaxed triple guarantees the comparison under parallel composition with every relaxed triple if and only if it passes the comparison itself and
$$
 K L^2 v w + h(K-2)L(v+w)\ge h[1+(3-K)h].
$$
The algebraic composition on relaxed triples is given below. Necessity here is for all relaxed partners. No assertion is made that extremal partners arise from graphs.

**Direct links.** If the specified graph consists of just a link of activity $v$ from the mark to the first root and one of activity $w$ to the second, the displayed parameters are exactly these activities. A missing link has zero activity. This graph passes its own comparison by the preservation argument below, starting from the empty graph. Consequently the exact regions for the two principal coefficients in the relaxation are
$$
 \begin{aligned}
 K=4:&\qquad (h+2Lv)(h+2Lw)\ge h,\\
 K=2:&\qquad vw\ge h/(2L).
 \end{aligned}
$$
Thus for coefficient four a single link to either root of activity at least $q/(2L)$ suffices. For coefficient two, two links each of activity at least $1/2$ suffice for all $q$. The graph to which the links are added can have any other edges and any rank. The result imposes no ordering of the attachments.

## Graph inputs and coordinates

We use the finite-graph incident-edge sign and target-wiring inequality of [OpenAI, *Site pressure and boundary gluing*](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex). Their proofs are also given in *Tree bounds for three-terminal random-cluster inequalities*, Sections 2 to 4. The parallel operation is the three-terminal composition discussed by Liu and Peng in the entry. We supply the formulas used here.

Write $r$ for the probability of root connection and $d$ for the probability that all three terminals connect in the unwired graph. The empty configuration gives $r<1$ and $m<1$. Wiring lowers the component count by one on separation. Hence $m=((1-r)u+qd)/(1-hr)$ and $z=(d-ru)/(1-hr)$. The unwired hit probability $(1-r)u+d$ exceeds the wired one by $h(1-r)z$. The target-wiring inequality gives $z\ge0$. Let $p=(1-r)a+d$ be the probability of reaching the first root. A probe of activity $l>0$ from the mark to this root has opening odds $l(1-hp)/q$. Differentiating its opening probability in the logarithm of the activity of a second probe joining the roots gives the covariance of their opening indicators. This is nonpositive by the incident-edge sign. Increasing the second activity from zero to infinity thus increases $p$ weakly to $m$ by deletion and contraction. Since $m-p=(1-r)k$, this gives $k\ge0$. The other ordering gives $g\ge0$. Thus every physical triple is relaxed.

For the partner write $x,y,t$ for the same three coordinates as $A,B,T$. The inverse formulas for that partner are
$$
 a=\frac{x-1}{x+y-L},\qquad b=\frac{y-1}{x+y-L},\qquad
 m=\frac{t-1}{t-h}.
$$
The condition $u\le m$ gives $t\ge x+y-1$ and similarly $T\ge A+B-1$. **Parallel composition multiplies the coordinates**, giving $Ax,By,Tt$. To see this, under separation take the mass of no attachment as unit in each graph. The relative mass of first-root attachment is then $(A-1)/q$ in one graph and $(x-1)/q$ in the other. Opposite attachments are forbidden. Two attachments to the same root incur a factor $q$ because one vertex identification is redundant compared with the no-attachment case. Thus the relative mass for the first root becomes
$$
 (A-1)/q+(x-1)/q+q(A-1)(x-1)/q^2=(Ax-1)/q.
$$
The second root works the same way, and so does the wired hit with the two roots identified. This proves the formulas and defines the composition on abstract inputs.

## Preservation when adding a direct link

Suppose a relaxed input passes the comparison. Set $F(a,b)=\sqrt{(a+b)^2+Kqab/h}$, so $F(a,b)\ge m$. Add a direct first-root link of activity $v$ and write
$$
 X=1-m,\quad P=1-hm,\quad R=1-ha-b,\quad
 l=v/q,\quad M=1+lP,\quad S=1+lR .
$$
Then $P-R=qk\ge0$, $R-X=q(g+Lz)\ge0$. The new values, by the link insertion or coordinate multiplication by $(1+v,1,1+v)$, satisfy
$$
 m'=1-X/M,\quad a'=(a+lR)/S,\quad b'=b/S.
$$
Since $a+b/h=m+qk/h$,
$$
 \begin{aligned}
 S^2 F(a',b')^2
 &=F(a,b)^2+2lR(a+b+Kqb/(2h))+(lR)^2\\
 &\ge(m+lR)^2+2lR qk/h .
 \end{aligned}
$$
Also $Sm'=m+lR+Xlqk/M$ and hence
$$
 (Sm')^2-(m+lR)^2\le 2Sm'Xlqk/M\le2Xlqk\le 2lR qk/h .
$$
This proves preservation. Exchanging roots handles the second link.

## Necessity and the upper boundary

The empty partner shows that the specified input must pass the comparison. For $0\le z<1/L$ take a relaxed partner with $g=k=0$ and $m=Lz$. As $z$ increases to $1/L$ its coordinates tend to $x=y=L$ and $t=+\infty$. Then the composed hit probability tends to one. Put $V=Ax-1$ and $W=By-1$. For a hit probability of one the comparison becomes
$$
 K V W\ge h(2V+2W+q)
$$
by clearing the denominator $(q+V+W)^2$. At $x=y=L$ we have $V=h+Lv$, $W=h+Lw$. This gives precisely the stated criterion. Moreover, once this inequality holds it continues to hold when either $V$ or $W$ increases, since it forces $KV>2h$ and $KW>2h$. This proves sufficiency whenever $x,y\ge L$ for any partner hit probability.

## Reduction to two boundary values

Assume both conditions of the theorem. By interchanging both pairs of root names if necessary take $x\ge y$. It remains to treat $1\le y<L$. On this region $k\ge0$ for the partner implies
$$
 t\le \frac{h x}{L-y}.
$$
Indeed $1-hm\ge1-ha-b$ becomes $qt/(t-h)\ge qx/(x+y-L)$. For fixed $x,y$ only the composed hit probability depends on $t$, and it increases with $t$. It suffices to use the upper endpoint, interpreting $y=L$ by a limit.

We shall bound the hit probability by each supporting linear form of $F$. Put $c_0=1+Kq/(2h)$. For each pair $r,s>0$ define
$$
 1+c=\frac{r+c_0s}{F(r,s)},\qquad 1+d=\frac{s+c_0r}{F(r,s)} .
$$
Here $c,d\ge0$ by squaring. The form $(1+c)a+(1+d)b$ majorizes $F(a,b)$ for nonnegative $a,b$. Indeed the difference of the squares after multiplying by $F(r,s)^2$ is $(c_0^2-1)(rb-sa)^2$. Taking $r=a$, $s=b$ gives equality in the positive quadrant, and limits cover the boundary. Thus the infimum of these forms is $F$.

At the upper endpoint for $t$ the condition that the composed hit probability is bounded by one such form becomes $P(x,y)\ge0$, where
$$
 \begin{aligned}
 P(x,y)={}&(cAx+dBy-c-d-q)(Tx+y-L)\\
           &+(q/h)(Ax+By-L)(L-y).
 \end{aligned}
$$
In fact the composed miss probability is $(q/h)(L-y)/(Tx+y-L)$. The positive denominators cleared here are $Ax+By-L$ and $Tx+y-L$, both at least $q$.

On each line $Tx+y$ constant the first term is affine in $y$, and the second has quadratic coefficient $-(q/h)(B-A/T)\le0$ since $T\ge A+B-1\ge A$ and $B\ge1$. The intersection with $1\le y\le L$ and $x\ge y$ is a closed bounded interval when nonempty. It suffices to check the endpoints. At $y=1$ the partner has $t=x$, precisely a direct first-root link of activity $x-1$, already treated by preservation. At $y=L$ the upper boundary was treated above. The remaining possibility is $x=y$.

On this diagonal, for $1\le r\le L$ one has
$$
 \frac{P(r,r)}r=Q r+\text{constant}+\frac{L(c+d-q/h)}{r},\qquad
 Q=(cA+dB)(T+1)-(q/h)(A+B).
$$
If $c+d\le q/h$ this is concave and it suffices to check the two endpoints. Otherwise
$$
 Q\ge(c+d-q/h)(A+B)\ge L(c+d-q/h)
$$
by $A,B\ge1$, $T+1\ge A+B$ and $A+B\ge2>L$. Thus the derivative is nonnegative on the interval, and the first endpoint suffices. Both endpoints are covered by the preceding cases. This proves the linear inequalities and then the theorem by taking their infimum.

## A three-edge star

The test applies to any specified module meeting the rest of the graph only at the three distinguished sites. For example, suppose an additional vertex joins exactly the three sites by one edge each, all three activities equal to $c>0$. The rest of the graph can be arbitrary and no direct links are required. We claim that $c\ge1/2$ suffices for coefficient four and $c\ge3/2$ suffices for coefficient two.

Put $p=c/(q+c)$. The edges of the star alone are independent with this opening probability, since each opening decreases the number of components by one. Thus $a=b=p^2(1-p)/(1-p^2)=p^2/(1+p)$. After wiring, the two root edges form a bundle of activity $2c+c^2$, obtained by summing the three nonempty choices. Consequently
$$
 m=p\frac{2c+c^2}{q+2c+c^2},\qquad
 v=w=\frac{c^2}{q+3c},\qquad
 \frac{m}{u}=1+\frac{cq}{2(q+2c+c^2)}\le1+q/4 .
$$
For all $c>0$ the last estimate gives $h((m/u)^2-1)\le q(1-q)(1/2+q/16)\le q/2$. This gives even the coefficient-two comparison on the star itself since $ab=u^2/4$. Its remaining condition is exactly $v\ge(\sqrt h-h)/(2L)$ for coefficient four or $v\ge\sqrt{h/(2L)}$ for coefficient two. The function $v=c^2/(q+3c)$ is increasing in $c$.

For coefficient four take $c=1/2$ and put $t=\sqrt h$. Clearing positive denominators gives
$$
 (1-2t)(1-3t)+2t^3(1-t)\ge0.
$$
Only $1/3<t<1/2$ needs checking. There the first term is at least $-1/24$ by completing the square, and the second is at least $4/81$ by monotonicity. For coefficient two at $c=3/2$, the corresponding expression is
$$
 162(1+h)-4h(11-2h)^2=(1-h)(162-160h+16h^2)>0 .
$$
The latter threshold is best possible for a uniform guarantee against all relaxed partners, because $v$ tends to $c/3$ as $q$ decreases to zero whereas the required value tends to $1/2$.

The unrestricted comparison for arbitrary three-terminal networks remains separate. In particular the limiting input $g=k=0$, $m=1$ proves necessity in the relaxation only.

## Reproduction

Run `python -B partners.py` with Python 3.10 or later and assertions enabled. Compare the output with `partners.txt`. The test uses exact rational arithmetic and checks the coordinate multiplication on 1,280 compositions by enumerating ordinary and wired configurations independently of the formula. A second test checks 24,816 guaranteed comparisons at six choices of $K$. For all 756 choices of the specified input and parameters failing at least one criterion in this grid, the program also finds a finite relaxed partner violating the comparison. Those witnesses need not be physical graphs.

For an independent check of the two direct-link regions run `python -B links.py` and compare with `links.txt`. Its endpoint checks include the limit $m=1$. The program also tests auxiliary product estimates for two links on a finite sample. The proof of the parallel composition criterion does not depend on those auxiliary estimates.

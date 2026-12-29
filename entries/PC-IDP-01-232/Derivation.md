# The unrestricted upper bound remains open

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-232](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-232)

Write $h=1-q$. On any fixed branch the upper test is $\mathbb E(wJ)-h\mathbb E(wFG)/2\ge0$. The certificate argument below gives $\mathbb E(wJ)\ge q^d\tau$ in the shared-edge case. Thus $h\le2q^d\tau$ suffices for the upper comparison by itself, independently of the first sign. This step is on the entire contracted and deleted coefficient graph. An estimate for a crossing on a single block alone would not prove this inequality for a composition. The theorem makes no assertion for unrestricted recursive input.

## 1. Statement

Let $E$ be the $m\ge2$ labelled edges of a finite undirected multigraph. Write $r(A)=|V|-k(A)$ for graphic rank, $\nu(A)=|A|-r(A)$ and $d=\min(r(E),\nu(E))$. Use the law with unnormalized mass $q^{k(A)}\prod_{e\in A}v_e$ for $0<q\le1$, with partition sum $Z$ and nonnegative finite activities. Write $h=1-q$. Take two pairs of vertices as connection tests. Let $c$ be the covariance of the two indicators. Let $p$ be the probability that both pairs have distinct endpoint components and that the two unordered pairs of components agree.

For $\ell\ge0$ put

$$
 I_\ell=\prod_{i=1}^{\lfloor\ell/2\rfloor}\frac{2i}{2i+1},\qquad
 b=2^{-(m-1)}I_{m-1},\qquad \tau=2^{-m}.
$$

**Theorem.** For $d\ge1$ let $C=\min(q^d+h,q^{d-1}+h/2)$. Both $Z^2c$ and $Z^2(p-hc)$ have nonnegative coefficients in the activities provided

$$
             h\le 2Cb,\qquad h\le2q^d\tau.
$$

For $d=0$ the sign needs no condition and $h\le2\tau$ suffices for the second assertion. In particular, for $d\ge1$ one sufficient explicit condition is

$$
 h\le \min\left\{\frac1{2d},\frac{2b}{1+2(d-1)b},
                           \frac{2\tau}{1+2d\tau}\right\}.
$$

Indeed Bernoulli's inequality then gives $q^{d-1}\ge1/2$, so $C=q^d+h\ge1-(d-1)h$. The two other bounds imply the two tests directly. The theorem concerns a restricted range of the [four-terminal question](https://lefttosolve.com/physics/p/random-cluster-connectivity-positive-correlation).

## 2. Complementary copies and blocks

Expand the two numerators in ordered pairs of configurations. In a specified monomial delete the absent edges and contract the doubled ones, carrying the terminal labels along. Contraction preserves component counts when the contracted edges were present, including for loops. All remaining edges occur in precisely one copy. Write $A$ for the red set, $\bar A$ for its complement and $E'$ for the remaining ground set. Give $A$ the fair product law, independently of the original activities.

With test indicators $X,Y$ put $F=X(A)-X(\bar A)$ and $G=Y(A)-Y(\bar A)$. Let $J$ be the red event defining $p$. Define

$$
 \lambda(A)=r(A)+r(\bar A)-r(E'),\qquad w(A)=q^{d-\lambda(A)}.
$$

The rank excess $\lambda$ lies between zero and both $r(E')$ and $\nu(E')$, by subadditivity and the two bounds $r(A)\le r(E'),|A|$. Neither rank nor nullity increases in a minor, so $q^d\le w\le1$. The two-copy mass is a positive constant times $w$, since the sum of the component counts equals $2|V'|-r(E')-\lambda(A)$. The coefficient of $Z^2c$ is proportional to $\mathbb E(wFG)/2$, by averaging $X(A)G$ with its color swap. The coefficient of $Z^2p$ with the same factor is $\mathbb E(wJ)$.

If either test is constant the signed term vanishes. Otherwise split the graph at articulation vertices, counting bridges as blocks and ignoring loops. Rank adds over these blocks because a cycle cannot pass through an articulation twice in a simple traversal. Thus the weight factors up to a constant. The path of blocks between a test's endpoints gives its connection indicator as a product of local connection indicators. This follows also by successively splitting at a cut vertex and requiring the two subpaths to reach that vertex. On a shared block each edge is relevant to each local test. For a bridge this is immediate. In a two-connected block subdivide the edge and use two internally disjoint paths from the new vertex to the two test endpoints with distinct ends. They exist by the vertex form of Menger's theorem, since removal of one vertex cannot separate the new vertex from both endpoints. Equivalently adjoin a new sink adjacent to both endpoints and apply Menger between the two new vertices. The resulting simple path through the given edge shows relevance. The block on two vertices with parallel edges is immediate.

On an exclusive block the expectations with either choice of color agree by color symmetry. On every shared block it will suffice to compare $\mathbb E[wX(A)Y(A)]$ with $\mathbb E[wX(A)Y(\bar A)]$, using the local sets in that block. Their difference is the local signed coefficient. Products of nonnegative factors preserve these comparisons. No independence of the two colors within a block is being assumed.

## 3. The local rank calculation

In a shared block retain the same bound $d$ on $\lambda$. For an edge $e$ let $\partial_e$ denote the value at one minus the value at zero. When the other colors are fixed, moving $e$ changes $\lambda$ by at most one. Hence $|\partial_e w|\le h$. Both $F,G$ are increasing with values $-1,0,1$.

Suppose first that the endpoints of $e$ differ as an unordered pair from the local test $Y$. If $\partial_eG=2$, let $B,D$ be the two complementary sets without $e$. In each of $B,D$ the endpoints of $Y$ are disconnected, and inserting $e$ connects them. In particular $e$ raises both ranks by one.

Use the binary incidence space in which an edge $uv$ is the vector with ones at $u,v$. Its rank is the graphic rank, since forest edges are independent by removing leaves and every chord lies in the span of its tree path. The spans of $B+e$ and $D+e$ both contain the vector of $e$ and the vector joining the endpoints of $Y$. These two nonzero vectors are distinct and therefore independent over the binary field. Dimension of intersection gives

$$
 r(B+e)+r(D+e)-r(E')\ge2
$$

with $E'$ now the block. Subtracting one on either side gives $\lambda\ge1$ for **both** colors of $e$.

Consequently for this nonparallel edge, when $d\ge1$,

$$
 \partial_e(wG)\ge C\,\partial_eG-h.
$$

For a zero jump use $|\partial_e w|\le h$. For a unit jump the nonzero value contributes at least $q^d$. For a double jump the contribution is at least $2q^{d-1}$. These three estimates give exactly the stated minimum. When $e$ is parallel to the test, its presence connects the red pair and its absence connects the blue pair. Thus $G(1)\ge0\ge G(0)$ and $\partial_e(wG)\ge q^d\partial_eG\ge0$ without an error term. That distinction allows parallel edges throughout.

## 4. Coupling and certificates

Given a fair set $A$, independently keep each color with probability $(1+t)/2$ and reverse it otherwise, obtaining $B_t$. For functions $f,g$ on the cube,

$$
 \frac{d}{dt}\mathbb E[f(A)g(B_t)]
 =\frac14\sum_e\mathbb E[\partial_e f(A)\partial_e g(B_t)].
$$

Indeed each pair of bits has diagonal probabilities $(1+t)/4$ and off-diagonal probabilities $(1-t)/4$. Differentiating its four terms gives the mixed difference, with the other coordinate pairs left unchanged. Integrate with $f=F$, $g=wG$ from zero to one. The starting value is zero by the mean of $F$.

Each fixed assignment on the other bits making $e$ pivotal for $Y$ ensures the corresponding derivative of $Y$ equals one. A certificate is a prescription of $\ell$ of these bits that suffices regardless of the rest. It can always prescribe every other bit using a simple path witnessing relevance. For a fixed $A$ with $a$ agreements the probabilities that $B_t$ and its complement, respectively, realize the prescription sum to

$$
 2^{-\ell}\big((1+t)^a(1-t)^{\ell-a}
                   +(1-t)^a(1+t)^{\ell-a}\big).
$$

This is at least $2^{1-\ell}(1-t^2)^{\lfloor\ell/2\rfloor}$. Factor out the smaller paired exponent and use the even terms of the binomial expansion for the remaining sum. In particular an odd prescription length loses no extra factor of $\sqrt{1-t^2}$. Integration gives $2^{1-\ell}I_\ell$ by integration by parts. Since $\ell\le m-1$, this is at least $2b$. The derivative of $G$ is the sum of the two corresponding pivotal indicators.

For a nonparallel edge, conditioning on $A$ now gives $\int_0^1\mathbb E[\partial_e(wG)(B_t)\mid A]\,dt\ge2Cb-h$. The parallel case is nonnegative pointwise. Multiplying by the nonnegative $\partial_eF(A)$ and summing proves the sign. When $d=0$ the weight is constant and the derivative identity gives the sign directly. Section 2 passes this conclusion to the full coefficient.

## 5. The crossing coefficient and shorter prescriptions

If no edge is relevant to both tests the signed term is zero by block factorization. Otherwise choose simple paths for the two tests through a common relevant edge. There exist two vertex-disjoint paths joining the set of endpoints of the first test to the set of endpoints of the second. In fact, for disjoint endpoint sets a one-vertex separator would put their remaining vertices on opposite sides. Each simple path joining one test's endpoints would then stay on its own side together with the separator, even if one endpoint were the separator. The two paths could not share an edge. This proves the assertion by Menger's theorem. With one common endpoint, use that vertex as a length-zero path. If there were no path between the other endpoints avoiding it, the same separator argument would apply. With two common endpoints use two paths of length zero.

Make only the two disjoint paths red. The exact crossing holds because the two red components are distinct, giving $\mathbb E(wJ)\ge q^d2^{-m}$. Since $wFG\le1$, the second test in Section 1 implies $\mathbb E(wJ)-h\mathbb E(wFG)/2\ge0$. This finishes the coefficient proof.

**Certificate form.** Suppose on each shared block and for every relevant nonparallel edge there is a disjoint family of pivotal certificates of length at most $L$ and total fair probability at least $\rho$. Disjoint here means that the cylinder events are pairwise disjoint. Suppose also the crossing event on the whole reduced problem has fair probability at least $\tau$ whenever there is a common relevant edge. Then the same proof works with $b=\rho I_L$ and this $\tau$, provided $d$ bounds the rank excess both on the entire reduced graph and on each required block. The total excess adds over blocks, so a bound on each summand alone need not control the total. Sum the certificate probabilities separately for each color before integrating. A certificate bound established only on one block does not by itself give the required crossing probability on the whole problem.

**Exact check.** The accompanying program `pivotal_check.py` enumerates assignments off an edge and every vertex-pair test on four small graphs. It tests the double-jump rank claim separately and evaluates the weighted inequalities at three rational parameters. This calculation is supplementary to the proof.

[Manuscript](proof.md) / [References](references.md)

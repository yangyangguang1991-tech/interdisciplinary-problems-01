# Wired-edge responses for the coefficient-four question

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [Entry](README.md) / [Main proof](proof.md) / [Incident-edge theorem](Tree-bounds.md) / [Source](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex)

## A necessary response at every edge of a three-terminal counterexample

Fix $0<q<1$, write $h=1-q$ and distinguish roots $i,j$ and a mark $v$. Use finite positive activities. Let $\mu$ be the law of the ordinary open edges when the roots are identified. On this same sample space retain the original endpoint labels for the event $D$ that the roots are connected by ordinary edges alone. Write $M$ for the event that the mark reaches the wired root. Put $d=\mu(D)$ and $m=\mu(M)$. We also use $D,M$ for their indicators. Given $D=0$, let $a,b$ be the probabilities of reaching $i,j$, respectively. These agree with the unwired conditional probabilities because identification reduces the number of components by exactly one on this event. In particular $d<1$.

Put
$$
 F(a,b)=\sqrt{(a+b)^2+4qab/h},\qquad \delta=m-F(a,b).
$$
The coefficient-four test is $\delta\le0$. More generally one can replace $4$ by any positive constant throughout this argument.

**One edge.** Write $X_e$ for its open indicator, $y=\mu(X_e)$, $x=\mu(X_e\mid D=0)$. Use $d_j,m_j$ for the conditional means of $D,M$ given $X_e=j$ for $j=0,1$, and use $a_j,b_j$ for the two attachment probabilities given both $X_e=j$ and $D=0$. Here the subscript is a binary state, unrelated to the name of the second root. Suppose $e$ does not directly join the two roots, so both joint conditioning events have positive probability. Define $\delta_j=m_j-F(a_j,b_j)$. Then
$$
 \begin{aligned}
 \delta &\le (1-x)\delta_0+x\delta_1+
 \frac{\operatorname{Cov}_\mu(X_e,D)\operatorname{Cov}_\mu(X_e,M)}
 {(1-d)\operatorname{Var}_\mu X_e}.
 \end{aligned}
$$

Indeed $F$ is concave on the nonnegative quadrant. Its polarization on two vectors has nonnegative value and its square exceeds the product of their squared function values by $(4q/h)(1+q/h)$ times their squared two-by-two determinant. This proves superadditivity by squaring, then concavity by homogeneity. The vector $(a,b)$ is the mixture with weights $1-x,x$. The mean $m$ uses weights $1-y,y$ instead. The residual is precisely $(y-x)(m_1-m_0)$, giving the displayed fraction since
$$
 y-x=\operatorname{Cov}_\mu(X_e,D)/(1-d),\qquad
 m_1-m_0=\operatorname{Cov}_\mu(X_e,M)/\operatorname{Var}_\mu X_e .
$$

**Simultaneous restrictions.** If a failure occurs, take a graph with the fewest ordinary edges at this $q$. Loops can be deleted, and parallel edges can be replaced by one of activity equal to the product of one plus their activities, minus one. Neither step changes the relevant partition law. An edge directly joining the roots is immaterial since it is a loop after wiring and necessarily closed given separation. Thus the preceding comparison applies to every edge. The two conditional laws are the deletion and contraction laws, with wiring understood after these operations. This follows by summing configurations with the edge fixed, since its activity contributes only a common factor in the open case. Contraction of an edge from the mark to a root gives $m_1=1$ and $(a_1,b_1)=(1,0)$ or $(0,1)$, so the comparison holds with equality. No other allowed contraction identifies distinguished sites. It follows that $\delta_j\le0$ for both states. In particular $0<d<1$, $0<m<1$ and at this single choice of activities every edge satisfies
$$
 (1-d)\delta\le
 \frac{\operatorname{Cov}_\mu(X_e,D)\operatorname{Cov}_\mu(X_e,M)}
 {\operatorname{Var}_\mu X_e}.
$$
The two covariances must have the same strict sign.

**A bound on each star.** Let $S$ be any set of edges incident to one vertex in the wired graph. Put $c_S=1$ if that vertex is the wired root or the mark, and $c_S=2$ otherwise. Then
$$
 |S|\delta\le c_S\sqrt{\frac{d}{1-d}m(1-m)} .
$$
For a terminal star, $\operatorname{Cov}_\mu(X_e,M)\ge0$ by the incident-edge inequality used in the main text. In detail, add a probe between the wired root and the mark. Its odds are the probe activity times $(1-hm)/q$. Increasing the activity of $e$ cannot increase the probe probability, so $m$ is nondecreasing and its derivative in log activity is the stated covariance. This also works for a parallel probe, since two parallel occupations have nonpositive covariance by the two-edge insertion formula. Summing over the rest gives the four masses proportional to $1,\alpha w_1,\alpha w_2,\alpha w_1w_2$ with $\alpha\ge1$.

Split any other star into groups according to the common sign. In one group put $Z_e=(X_e-y_e)/\sqrt{\operatorname{Var}_\mu X_e}$ and $u_e=\operatorname{Cov}_\mu(Z_e,D)$. By pairwise nonpositive incident-edge covariance, the variance of $\sum u_e Z_e$ is at most $\sum u_e^2$, as all products of coefficients are nonnegative. Its covariance with $D$ is $\sum u_e^2$. Cauchy-Schwarz gives $\sum u_e^2\le d(1-d)$. The same proof with $M$ bounds the second sum of squares by $m(1-m)$. Apply Cauchy-Schwarz to the product in the edge restriction and sum over at most $c_S$ groups. This proves the claim. For the empty star the conclusion holds directly.

The incident-edge theorem is a cited input. No sign theorem for nonincident edges is used. The bound controls possible violations at a common vector of activities. It does not force $\delta\le0$ at every vector.

**Finite illustration.** Run **python -B response.py** with Python 3.11 or later and assertions enabled. The calculation checks the change of mixing probabilities, both terminal signs where applicable, the incident covariances and the two squared bounds in each sign group. It takes all simple graphs of orders four and five without the direct root edge, with one positive integer edge weighting and three cluster weights per graph. It makes no assumption that a violating graph exists and gives no test of existence in larger orders.

[Exact calculation](response.py) / [Output](response.txt)

# A three-terminal inequality through cycle rank four

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-249](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249)

## Statement

Take a finite undirected multigraph with distinct roots $o,i$ and mark $v$. Give a set of open edges $F$ weight $q^{k(F)}\prod_{e\in F}y_e$, where $k$ counts components including isolated vertices, $0<q<1$, and all activities are finite and nonnegative. Let $a,b$ be the probabilities that the mark reaches the first or second root, respectively, conditional on separation of the roots. Put $u=a+b$. Let $m$ be the probability that the mark reaches the identified root in the graph obtained by wiring the roots. Put $h=1-q$ and $z=(m-u)/q$.

**Theorem.** If $|E|-|V|+k(E)\le4$, then
$$
        0\le hz\le\min(a,b),\qquad h(m^2-u^2)\le4qab .
$$
One may replace any ordinary edges by arbitrary two-terminal networks with mutually disjoint fresh interiors containing no query sites. The rank bound applies before replacement. The proof is computational. It checks a cone of coefficient triples on 128 graphs, with two exact implementations. It leaves the general coefficient-four question open.

## Terminal masses and a cone

Let $N,A,B,C,D$ be the unnormalized masses for all three separate, just $ov$ joined, just $iv$ joined, just $oi$ joined, and all joined. Put
$$
 U=A+B,\quad S=N+U,\quad T=S+q(C+D),\quad E_0=DN-CU.
$$
The empty configuration gives $S,T>0$. Wiring multiplies the weight of each root-separated configuration by $1/q$ and leaves the others unchanged. Thus
$$
 a=A/S,\quad b=B/S,\quad m=(U+qD)/T,\quad z=E_0/(ST).
$$
In particular $(a,b,z)$ is a common positive rescaling of $(AT,BT,E_0)$. Write $P,Q,R$ for an arbitrary triple with $P,Q\ge0$. Our test is
$$
 0\le hR\le \min(P,Q),\qquad
             4PQ-hR\{2(P+Q)+qR\}\ge0.                    \tag{1}
$$
For $(a,b,z)$ this is exactly the assertion, by $m=u+qz$. The feasible triples form a convex cone. Indeed with $s=P+Q$, $d=P-Q$, the last comparison is
$$
      \sqrt{d^2+hR^2}\le s-hR.
$$
Both sides are nonnegative under the linear tests, and squaring gives (1) since $h-h^2=hq$. Closure under sums follows from the Euclidean triangle inequality. It therefore suffices to check (1) on each coefficient triple in the activities, for every fixed $q$. We use this stronger property only on the finite list.

## Operations that preserve the inequality

Deleting loops or an edge between the roots preserves $a,b,m$. For a root edge, separation forces it closed and wiring turns it into a loop. A two-terminal network contributes masses $J_0,J_1$ for separation and connection, weighting a state with $k$ components by $q^{k-2}$ or $q^{k-1}$ respectively, times its monomial. The powers count components away from both ends. A joined state acts like a present edge and a separated state like an absent edge. Thus the substitution acts on the external partition law as one edge of activity $J_1/J_0$, with $J_0>0$ by the empty state. This also preserves the wired probability by the formula above. It justifies series and parallel reduction. Two edges from a degree-two unmarked vertex to the same neighbor form a pendant part and can be discarded.

If the three sites are in different connected components of the underlying graph then $m=u$, since the mark can reach at most one root and wiring merely joins components at a vertex. Components disjoint from the three sites cancel. A part attached at one vertex contributes a common factor, since joining two configurations there decreases the component count by one.

**Extending the mark.** Attaching a fresh mark by a single edge to the old mark multiplies $a,b,m$ by that edge's open probability. The edge is a bridge even after wiring and its opening is independent of the other edges. Hence (1) passes to the new triple.

**Extending a root.** Join a new first root to the old one by a bridge with open probability $\alpha$. Write $x$ for the ordinary probability the old roots connect and $d$ for the ordinary probability all three sites connect. Here $x<1$ and $z=(d-xu)/(1-hx)$. Primes refer to the new problem. Independence of the bridge gives
$$
 \begin{aligned}
 x'&=\alpha x,& d'&=\alpha d,\\
 a'&=\frac{\alpha(1-x)a}{1-\alpha x},&
 b'&=\frac{(1-x)b+(1-\alpha)d}{1-\alpha x}.
 \end{aligned}
$$
Indeed when the old roots are joined the new ones can be separate only if the bridge is closed. If $\alpha=0$ then $a'=z'=0$. If $a=0$ the hypothesis forces $z=0$, so $d=xb$ and $a'=z'=0$, $b'=b$.

For $\alpha a>0$ put $c=hz/a$, $w=b/a$, $B_0=q/(2h)$. Condition (1) becomes
$$
 0\le c\le1,\quad w\ge c,\quad
 w\ge F(c)=\frac{c+B_0c^2}{2-c}.
$$
Substituting the displayed probabilities gives
$$
 \begin{aligned}
 d'-x'u'&=\frac{\alpha(1-x)}{1-\alpha x}\{d-x(\alpha a+b)\},\\
 1-c'&=\theta(1-c),\qquad \theta=\frac{1-hx}{1-h\alpha x},\\
 w'-w&=\frac{1-\alpha}{\alpha}\frac{w+x+(1-hx)c/h}{1-x}.
 \end{aligned}
$$
Thus $0\le c\le c'\le1$ and $w'-w\ge(1-\alpha)x/(1-x)\ge c'-c$. For $0\le t<1$,
$$
 (1-t)F'(t)\le\frac{1+2B_0t}{2-t}\le1+2B_0=1/h .
$$
For the first inequality, differentiate the quotient and use $(1-t)(t+B_0t^2)\le t(2-t)(1+2B_0t)$. If $c<1$, integration gives
$$
 F(c')-F(c)\le h^{-1}\log(1/\theta)
 \le\frac{(1-\alpha)x}{1-hx}\le w'-w.
$$
If $c=1$ then $c'=1$. This proves (1) for either root extension.

## Exhaustion of the graph shapes

Reduce by induction on the sum of vertex and edge counts. The preceding rules remove unmarked leaves, unmarked degree-two vertices, loops, parallel copies and root edges. The cycle rank never increases. A leaf among the three sites can be moved to its neighbor by applying induction there and then extending the corresponding site. This applies when the neighbor is not another site.

If the mark is a leaf next to a root, $m=u$ equals the bridge probability. A root leaf attached to the other root is covered by root-edge deletion. For a root leaf attached to the mark, write $\alpha$ for the bridge probability and $\beta$ for the probability the mark reaches the other root in the remaining network. These events are independent. Hence $d=x=\alpha\beta$ and
$$
 a=\frac{\alpha(1-\beta)}{1-x},\quad b=\frac{(1-\alpha)\beta}{1-x},\quad
 z=ab\frac{1-x}{1-hx}\le ab .
$$
Here $z\ge0$ and $2u+qz\le 2+1/4$, proving (1). These arguments also handle a bridge of zero activity. Isolated sites were covered by the component rule.

It remains to treat a connected simple graph with all three sites of degree at least two, all other vertices of degree at least three, and no root edge. Split a site of degree $k>2$ into the same site with one old incident edge and a fresh vertex with the remaining $k-1$ edges. Add an edge between them. Split an unmarked vertex of degree $k>3$ in the same fashion with two old edges on one side and $k-2$ on the other. Each split preserves connectedness, simplicity, rank and the absence of a root edge. The sum of the excesses above the required degrees falls by one. Taking the new activity to infinity recovers the old graph by contraction. Indeed conditioning on the edge being present gives the contracted law and the probability of presence tends to one. The separated mass of the contracted law is positive, so the conditional probabilities converge as well. Wiring commutes with these contractions. The inequalities are closed under the limit.

The resulting degrees are $2,2,2,3,\ldots,3$. At rank $r$ the degree sum gives $n=2r+1$ vertices and $3r$ edges. Rank one would require a triangle, including a root edge. Only $n=5,7,9$ remain. Label the roots $0,1$ and the mark $2$. At vertex $i$ choose all its still missing neighbors among the larger labels with positive remaining degree, forbidding $01$. Each labeled simple graph has exactly one such sequence of choices. Retain connected graphs and remove complete orbits under root exchange and permutations of the unmarked labels. The theorem is symmetric under these operations.

## Exact coefficient test

For a configuration $F$ let $\beta(F)=|F|-n+k(F)$. For one exponent vector $\lambda$ in the products $(AT,BT,DN-CU)$, pair configurations $F,G$ whose two incidence vectors sum to $\lambda$. The common positive factor $q^{2n-|\lambda|}$ can be dropped, leaving $q^{\beta(F)+\beta(G)}$. Denote the resulting coefficient triple by $P,Q,R$. For $P$ take $F$ in class $A$ and all $G$, adding one to the exponent when $G$ joins the roots. Use class $B$ for $Q$. For $R$ take $(D,N)$ with sign one and $(C,A),(C,B)$ with sign minus one. This includes all multiplicities.

The exponents before the extra unit are at most $2r\le8$, since deleting edges cannot increase cycle rank. Thus $\deg P,\deg Q\le9$ and $\deg R\le8$. For each of $R,P-hR,Q-hR$ and the last polynomial in (1), test all coefficients of $(1+t)^{18}f(t/(1+t))$. In degree $k$ the coefficient is
$$
       \sum_{j=0}^k f_j {18-j\choose k-j}.
$$
All are nonnegative. This suffices since $t=q/(1-q)>0$. When $R$ vanishes identically the tests follow from nonnegativity of $P,Q$.

A second calculation chooses the doubled edge set first, then the singles, and assigns each single to one color. It determines connected components by transitive closure. Transform $P,Q$ with degree nine and $R$ with degree eight, writing stars for the transformed polynomials. The linear comparisons follow from $0\le R^*\le P^*,Q^*$ coefficientwise. The last expression transforms to
$$
 4P^*Q^*-R^*\{2(P^*+Q^*)+tR^*\}.
$$
This gives the same degree-eighteen comparison by a different order of operations.

## Counts and reproducibility

In the array below the columns are vertex count, labeled graphs, representatives, exponent vectors and ordered pairs. The last two columns count over representatives.
$$
\begin{array}{r|r|r|r|r}
5&5&2&1458&8192\\
7&432&14&275562&3670016\\
9&110700&112&59521392&1879048192
\end{array}
$$
There are $59{,}798{,}412$ exponent vectors, including zeros. Exactly $9{,}525{,}251$ have $R\ne0$. The two implementations give identical totals in every reported column. To check coverage separately, count all graphs of the required degrees by removing a vertex and decrementing its chosen neighbors. To forbid the root edge, subtract the count with both root degrees decreased by one and add back the count with both decreased by two. Indeed deleting a present root edge leaves that edge forbidden. Repeating once at root degrees one gives the formula. For the connected count subtract the cases of every proper component containing vertex zero, multiplying its connected count by the unrestricted count on its complement. If the other root is outside that component the forbidden edge is already absent. The computed connected counts equal the disjoint orbit totals.

For one exponent there are at most $2^{12}$ ordered assignments. The coefficient absolute sums of $P,Q,R$ are each at most this number. After transformation at degree nine each absolute sum is at most $2^{21}$. Products, their sums and all intermediate binomial contributions in the two implementations are bounded by $16\cdot2^{42}$, below the exact integer limit $2^{53}$. The bound follows by expanding $4PQ-hR(2P+2Q+qR)$ and using the absolute coefficient sum two for $h$. The first program uses checked integer arithmetic, the second uses integer-valued arithmetic within these bounds.

Run the following commands in the directory containing the programs with Python 3.11 or newer, PowerShell 7 and Node.js 24. No external graph data or extension libraries are needed. The first command regenerates the graph list.
$$
\begin{array}{l}
\texttt{python -B forms.py}\\
\texttt{python -B coverage.py}\\
\texttt{pwsh -NoProfile -File cone.ps1}\\
\texttt{node separate.js}
\end{array}
$$
Compare the first two reports with the graph counts and the last two with the same coefficient table in the accompanying directory. This completes the finite proof.

## Context

The coefficient-four comparison arises in composing two three-terminal networks for the connectivity question of [Ciceksiz and Ravichandran, Section 6](https://arxiv.org/html/2610.00549v1#S6). Related work includes [Peng on three-terminal attachments](https://gist.github.com/Magicalliuning/c77dc85412d5c822276663fd6b92236f), [Liu on two ports](https://doi.org/10.5281/zenodo.25149280) and [Peng on two-copy coefficients](https://gist.github.com/Magicalliuning/7494d43594cbc0c518ac2e8901c49529). The root calculation adapts the extension argument in Yang-Guang Yang, [PC-IDP-01-249](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-249), which also gives the separate cactus comparison. No priority claim is made.

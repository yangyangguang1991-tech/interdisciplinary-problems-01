# Eliminating a marked vertex with two neighbors

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-232](README.md) / [Paper](Ear.pdf) / [TeX](Ear.tex) / [Sources](references.md)

## Setting

Fix $0<q<1$, let $h=1-q$, and give each open set $A$ in a finite graph mass $q^{k(A)}\prod_{e\in A}z_e$. For query indicators $X,Y$ let $I$ indicate that the two unordered pairs of endpoint components coincide and have size two. With means $x,y,p$, covariance $c$ and total mass $Z$, the margins at $d=x,y$ are
$$
 L_d=Z^2(c-dp),\qquad H_d=Z^2(2p-h(c+dp)).
$$

Suppose the queries are $av$ and $bc$ with four distinct sites, and $v$ has just two incident edges $vs,vt$ to distinct neighbors, of activities $\alpha,\beta$. In $G-v$ keep $Y=[b\sim c]$. All probabilities in the next formulas use this smaller graph with partition sum $Z_0$. Put
$$
 U=[a\sim s],\quad V=[a\sim t],\quad R=[s\sim t],\quad W=UV.
$$
Write $i,j,o$ for the exact crossings of $Y$ with $U,V,R$, respectively. Let $u,v_0,y,p_s,p_t$ denote the means of $U,V,Y,i,j$. Define
$$
\begin{aligned}
 n&=\mathbb E[(U+V)o], & d_0&=\mathbb E[ij],\\
 C_*&=2\operatorname{Cov}(U+V,Y)-(1+h)\operatorname{Cov}(W,Y)+n,\\
 P_*&=2(p_s+p_t)-(1+h)d_0-n,\\
 A_*&=u p_t+v_0p_s,& B_*&=yP_* .
\end{aligned}
$$
Then the four mixed coefficients in the two new activities are
$$
\begin{aligned}
 {[\alpha\beta]}(L_x,L_y)&=Z_0^2(C_*-A_*,C_*-B_*),\\
 {[\alpha\beta]}(H_x,H_y)&=Z_0^2(2P_*-h(C_*+A_*),2P_*-h(C_*+B_*)).
\end{aligned}
$$
The products by $Z_0^2$ are polynomials. The formulas allow either neighbor to be one of $a,b,c$.

## Verification

With no new edge the detached vertex contributes a factor $q$, has $X=I=0$, and leaves $Y$ unchanged. Either single edge preserves component count and gives the indicators $(U,Y,i)$ or $(V,Y,j)$. When both edges are present the weight multiplier is $K/q$ where $K=1-hR$. The new indicators are $U\vee V,Y+o,I_+$, respectively, with $I_+$ read after identifying $s,t$. Pointwise,
$$
 K(U\vee V)=U+V-(1+h)W,\qquad
 KI_+=i+j-(1+h)ij-(U+V)o .
$$
Indeed for $R=1$, $U=V$, $i=j$ and $o=0$. For $R=0$, the two events $i,j$ are disjoint. A crossing after identification must have had $a$ in one of the $b,c$ components and at least one of $s,t$ in the other. Of these initial crossings the ones destroyed by identification are exactly those where the other neighbor was in the component of $a$. This is the event counted by $(U+V)o$. On $o=1$ at most one of $U,V$ occurs and $K=1$.

The coefficient comes from the ordered pairs of new edge sets $(s,t),(t,s),(\varnothing,st),(st,\varnothing)$, where a neighbor denotes its incident edge. In $Z^2c$ the first two terms supply the covariance of $U+V$ with $Y$, after division by $Z_0^2$. The last two supply the covariance of $K(U\vee V)$ with $Y$, plus $\mathbb E[K(U\vee V)o]=n$. The crossing coefficient similarly gives $p_s+p_t+\mathbb E[KI_+]$. In $Z^2xp$ only the two single-edge states contribute. In $Z^2yp$ the $Y$ factor opposite an $I_+$ is evaluated with both edges absent. This gives the two products $A_*,B_*$ and proves the formulas.

## What remains in an induction

For a missing activity the coefficient is a deletion. For a squared activity it is a contraction in both copies, with each query endpoint taken to its image. Thus in an induction using proper minors it suffices to address the four displayed mixed quantities. This step alone uses no assertion on the sign of a covariance. In particular $W$ is an all-connected event on three sites, not a pair connection. The covariance with $W$ and the overlap of the two crossing events must both be retained.

For a minor-minimal coefficient failure on a partial 2-tree, loops and parallel edges can be removed first by their common factor and the substitution $u+v+uv$, respectively. A nonmarked vertex of degree two can be suppressed with factor $q+\alpha+\beta$ and activity $\alpha\beta/(q+\alpha+\beta)$, which preserves nonnegative coefficients after the squared factor is restored. A single incident edge at a query site gives the pendant extension formula. Distinct queries with a common endpoint reduce to the three-site case. Subject to these smaller cases, the remaining graph has a marked vertex of degree two, because every nonempty partial 2-tree has a vertex of degree at most two. The displayed four tests therefore isolate a necessary family of coefficient checks for the unrestricted partial 2-tree problem. They do not imply its solution.


## The smaller cases

Here are details for the minor argument. An unmarked isolate or leaf gives a common partition factor $q$ or $q+z$ for leaf activity $z$. Its square multiplies each margin. A marked isolate among four distinct endpoints gives zero for both its query and the crossing indicator. A query whose two sites coincide has indicator one and excludes the crossing. All four margins vanish in either case. Repeated queries give $L_x=L_y=0$ and $H_x=H_y=2Z^2(1-x)(1-hx)$. Both factors are nonnegative after multiplying each by $Z$, since $1-hx=1-x+qx$.

If a marked leaf belongs to the first query alone, let primes denote deletion of that leaf with its endpoint transferred to the unique neighbor. Put $r=z/(q+z)$. Then
$$
 Z=(q+z)Z',\qquad (x,y,c,p)=(rx',y',rc',rp').
$$
Indeed, the leaf edge is present independently with probability $r$. In its absence the crossing and first connection are impossible. Hence $L_y,H_y$ equal $r(q+z)^2$ times their primed versions. For $L_x,H_x$ start with the same multiples and add respectively
$$
 qz(Z')^2x'p',\qquad hqz(Z')^2x'p'.
$$
Each added product has nonnegative coefficients since $Z'x'$ and $Z'p'$ are event masses.

For queries $12$ and $13$ use the notation of [Theorem 1](Width-two.md), writing $N$ for the vertex count. With $\mathcal T=Z/q^N=A+b(B_1+B_2+B_3)+b^2 C$, the four masses obtained by multiplying $x,y,p,\mathbb E[XY]$ by $\mathcal T$ are $bB_3+b^2C,bB_2+b^2C,bB_1,b^2C$, respectively. Substitution gives
$$
\begin{aligned}
 q^{-2N}L_x &= b^2(D+B_1B_2),\\
 q^{-2N}H_x &= b\{F_1+B_1(A+2bB_1+bB_2+B_3+bC)\}.
\end{aligned}
$$
Exchange sites two and three to obtain the other two identities. The theorem supplies the required signs for partial 2-trees.


## Reproduction

Run `python -B ear_check.py` with Python 3.11 or later. The [program](ear_check.py) uses the standard library. Compare with the [reference output](ear_check.txt).

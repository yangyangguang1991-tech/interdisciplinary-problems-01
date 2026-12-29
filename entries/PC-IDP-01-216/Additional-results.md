# From the strengthened child test to the exceptional root

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-216](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-216)

For an initial triangle, $D=v_1v_2v_3$ and each $bB_iC$ contains $bD$. For an initial star, $D=bv_1v_2v_3$ and each $AB_i$ contains $bD$. After subtracting $tD$ each $F_i$ therefore retains at least $D$ and the mixed terms $B_iB_j$ for $j\ne i$, coefficient by coefficient. Hence $F_i+F_j-D-B_iB_j$ has nonnegative coefficients. Independent replacements preserve this statement by clearing the squared virtual denominator.

At an intermediate node, the ordinary defect and indexed tests follow on the original input list. For uniform powers use $\Lambda=b^2(1+2t)$ per child since $\Lambda/b$ has nonnegative coefficients. For $P_{12}$ distinguish the omitted terminal $3$ and score the sorted pair of output states with $-(1+2t)$ on $04$, one on $01,02$, $b$ on $14,24$, and $2b$ on each pair of distinct states among $1,2,3$. Other slots have score zero. This adds the scores of $F_1,F_2$ and subtracts those of $D$ and $B_1B_2$. Contract the two colors separately with the same rank correction as for $F_i$. Permuting the distinguished terminal accounts for the other two pair tests.

For the directed tests, the compressed list contains fourteen free inputs and seventeen integral covers. Each of the $116$ additional generators is a nonnegative combination of these. Indeed the $T$-parts of the seven vertex families supply respectively two pair columns, a singleton and its opposite pair in each of the next three cases, and all three singletons in the last three cases. Their unused $S$- and $T$-parts are free columns. Double the half-integral generator first. At any stage an output can have a negative coefficient only if one of its contributing old entries has one. Recompute every candidate from the full sum including positive contributions. The absence of negative coefficients at the last stage verifies the full tensor. The finite premise concerns $130^2+40\cdot130^4$ ordered assignments. No check on the exceptional root with four arbitrary old generators is asserted.

## The two marginal tests for one module
This calculation uses reduced three-terminal masses. Number the shared roots $1,2$ and put the local mark last. For an open set $F$ let $\rho$ be the rank of the induced terminal partition, equal to three minus its number of blocks. Put $b=1/q=1+t$ and sum $b^{n-k(F)-\rho}\prod_{e\in F}z_e$ over each of the five types. Write $A$ for all separated, $B_i$ for just terminal $i$ separated and $C$ for all together. The local polynomials used below are

$$
\begin{aligned}
 D&=AC-B_1B_2-B_1B_3-B_2B_3,&G_{ij}&=D+B_iB_j,\\
 F_i&=B_i(A+\textstyle\sum_{j\ne i}B_j+bC)-tD,&P_{ij}&=F_i+F_j-G_{ij}.
\end{aligned}
$$

Here $D$ denotes the three-terminal defect. The signed four-terminal quantity $p-hc$ will be written $\delta$ to keep it separate. For each side abbreviate

$$
\begin{aligned}
 X&=B_1,\quad Y=B_2,\quad Z=B_3,\quad S=X+Y,\quad Q=X^2+Y^2,\\
 U&=A+bS,\quad V=U+Z+bC,\quad G=G_{12}=AC-ZS,\quad f=F_1+F_2,\\
 \ell&=XV-tG=F_1+bX^2,\qquad k=YV-tG=F_2+bY^2.
\end{aligned}
$$

Thus $SV=f+bQ+2tG$. Use subscripts for sides. Let $r$ and $s$ be connection probabilities of the root pair and mark pair. Put $T=X_1Y_2+Y_1X_2$ and $N=X_1X_2+Y_1Y_2$. Both connections imply that all four terminals meet, since a path joining the marks must meet a root. For the assembled graph on $n$ vertices let $\mathcal Z=b^n Z_G$. The unnormalized root, mark, joint and crossing masses $R,B,J,I$ satisfy

$$
\begin{aligned}
 \mathcal Z&=bV_1V_2-tU_1U_2,& R&=b(V_1V_2-U_1U_2),\\
 J&=b^3[(S_1+C_1)(S_2+C_2)-S_1S_2],&
 B&=J+b^2N,\qquad I=b^2T .
\end{aligned}
$$

In fact $U$ counts configurations with separated roots. Shorting the roots gives $V$, since type $Z$ then adds no rank and type $C$ adds one. Whenever at least one side joins the roots, restore one power of $b$ for that join. This yields $R$, and adding $U_1U_2$ yields $\mathcal Z$. For $J$ each mark must reach a root and at least one side must have type $C$. With separated roots, equal attachments give the extra term in $B$ and different attachments give $I$. This exhausts the five by five possibilities.

Set $h=1-q$, $c=J/\mathcal Z-rs$ and $p=I/\mathcal Z$. Define $L_d=Z_G^2(c-dp)$ and $H_d=Z_G^2[2p-h(c+dp)]$ for $d=r,s$. With

$$
 E_r=b(Q_1G_2+Q_2G_1),\qquad
 E_s=b(Q_1D_2+Q_2D_1)+T(R-J)/b ,
$$

the two expansions are

$$
\begin{aligned}
 b^{2n-3}L_d&=(1+4t)G_1G_2+f_1G_2+f_2G_1+E_d,\\
 b^{2n-2}H_d&=2(\ell_1k_2+k_1\ell_2)+t(f_1G_2+f_2G_1-G_1G_2+E_d).
\end{aligned}
$$

For $d=r$, subtracting the products of masses gives $\mathcal Z^2(c-rp)=JU_1U_2-Rb^2 S_1S_2$. Divide by $b^3$ and substitute $U(S+C)=VS+G$. The result is $G_1G_2+S_1V_1G_2+S_2V_2G_1$. This gives the first formula. For the second, $\mathcal Z-hR=V_1V_2$ gives $2TV_1V_2-t b^{2n-3}L_r$. Replace each $XV,YV$ by $\ell+tG,k+tG$, respectively, and use $\ell+k=f+bQ$. The coefficient of $G_1G_2$ becomes $4t^2-t(1+4t)=-t$. Passing to $s$ adds $T(R-B)/b$ to the first expansion and $t$ times that amount to the second. Expand $TN=Q_1 X_2Y_2+Q_2X_1Y_1$ and use $G=D+XY$ to recover $E_s$. Finally

$$
\begin{aligned}
 (R-J)/b={}&Z_1(A_2+bS_2+bC_2)+Z_2(A_1+bS_1+bC_1)\\
 &+Z_1Z_2+bC_1A_2+bC_2A_1 .
\end{aligned}
$$

In particular this last polynomial has nonnegative coefficients. Each expansion is quadratic in the mass vector of each side. It therefore also acts bilinearly on two symmetric tables of products, with an off-diagonal slot $ij$ representing $W_i W_j$ once. When expanded, $T(R-J)/b$ uses this convention on each side.

## Induction with a common positive multiplier
Use the following recursive inputs. A leaf is a triangle or a three-arm star, allowing missing edges and disjoint two-terminal replacements. A node joins two inputs in parallel or four along distinct triples with every local vertex in at least two triples, retaining three outputs. Count every child-to-parent incidence once. Suppose the three-terminal tests $D,F_i,P_{ij}$ hold coefficientwise after multiplication by $\Lambda^{m_i}$ at the two sides of a module. This is the input tested by the finite recursion. Then $G_i,\ell_i,k_i,f_i-G_i$ are also nonnegative with those multipliers. Both $E$ terms are nonnegative since $D_i$ and $(R-J)/b$ are. Rewrite the upper bracket as $(f_1-G_1)G_2+(f_2-G_2)G_1+G_1G_2+E_d$. The module identities now give both lower and both upper tests with powers $b^{2n-3},b^{2n-2}$, respectively, and the product of the two input multipliers.

For the chain use powers $b^{2n-2},b^{2n-1}$, allowed at length one by multiplication by $b$. Glue chains of orders $a,d$, so the new order is $a+d-2$. Let $\delta=p-hc$, $M_x=p(1-hx)$, hence $Z^2(M_x-\delta)=hL_x$ and $Z^2(M_x+\delta)=H_x$. With left interface probability $u$, right interface probability $v$ and crossing probabilities $p,r$, put $K=1-huv$. The product law gives $K^2\delta'=\delta_A\delta_B$. The margin expansion adds $hprv[1-x-u+w_A-p+q(x-w_A)]$ to $M_{Ax}M_{Bv}$, where $w_A$ is the left joint probability. These follow by weighting a pair of configurations by $1-hUV$ for interface indicators $U,V$ and counting a new exterior connection when the opposite interface joins a crossing.

For detail, put $w_B=\Pr(YV=1)$, where $Y$ is the right exterior test with mean $y$. Write $I_A,I_B$ for the crossing indicators. The two exterior indicators upon gluing are $X+I_AV$ and $Y+I_BU$. Hence
$$
 Kx'=Kx+v\delta_A,\qquad Ky'=Ky+u\delta_B,\qquad Kp'=pr,\qquad
 Kw'=xy-hw_Aw_B+pw_B+rw_A .
$$
Use $I_AU=I_BV=0$ in the expansion. Subtracting the product of the two marginals gives the claimed signed product. Moreover
$$
 K^2M'_x-M_{Ax}M_{Bv}
 =prhv\big((1-u)(1-hx)-\delta_A\big)
 =prhv[1-x-u+w_A-p+q(x-w_A)] .
$$

Since $Z'=b^2 Z_A Z_B K$, the scaled lower product requires $b^{2a+2d-2}$ times the half-sum of $HL,LH$. Each product uses only $2a+2d-3$ powers of $b$. The upper product has $b^{2a+2d-1}$ times the half-sum of $HH,h^2LL$. The first uses $2a+2d-2$ powers and the second uses $2a+2d-4$ plus two to clear $h^2=t^2/b^2$. In the remainder the event numerators for $p,r,v$ have degrees at most $a-2,d-2,d-1$ in $q$. The bracket after clearing its own denominator has degree at most $a$, because $x-w_A$ requires a connection. Their sum is at most $2a+2d-5$, within either budget even after the extra $h$ in the upper test. Every term is a nonnegative event sum. The right exterior is obtained by reversing the chain. No division by an activity polynomial is needed. All incidence multipliers multiply, proving the induction under the stated input tests.

## The two actual interfaces on six vertices
Number the four triples $014,015,234,235$ and measure $01$ against $23$. With disjoint interiors the first two networks meet in $01$, have marks $4,5$ and form a module with tests $01,45$. The last two meet in $23$ and form a module with tests $45,23$. The two modules then share exactly $45$. This identifies both the order of the tests and the intermediate event, without adding an edge $45$ to the random graph.

For module sizes $a,d$ the total is $n=a+d-2$. Use $H=Z^2(M+\delta)$ and $hL=Z^2(M-\delta)$ with $\delta=p-hc$ and $M=p(1-hx)$. With the orientation above the signed defects multiply up to $K^{-2}$, while the difference between $K^2M'$ and the margin product is $hprv[N_A+q(x-w_A)]\ge0$ where $N_A=1-x-u+w_A-p$ is the probability of neither left connection nor crossing. Thus the lower slack times $b^{2n-2}$ contains the scaled products $HL,LH$ with prefactor $b^{2a+2d-2}/2$ and a nonnegative remainder. The two single-module powers needed for each product sum to $(2a-2)+(2d-3)$ or $(2a-3)+(2d-2)$. For the remainder, clearing the two partition sums squared leaves an event product of degree at most $(a-2)+(d-2)+(d-1)+a$ in $q$. This also fits the prefactor. The reverse orientation gives the second lower test. If the total internal incidence count is $M_0$, the root count is $M_0+4$. Multiplying by the extra $\Lambda^4$ is coefficientwise safe. This argument uses the stated recursive side tests.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. Run `python -B run.py test-03` for the bag enumeration and `python -B run.py test-04` for the separate checks. The drivers use `test-03/check.py` and `test-04/check.py` with NumPy. In `coefficient-check/`, use Node.js 24 and `node --max-old-space-size=4096 verify.js bags` for the integer computation. The unrestricted negative controls are expected.

The same bag program is supplied as `transfer/proof40.py`, `test-03/check.py` and `test-04/proof40.py`. Keep the last of these in place for its import from `test-04/check.py`.

In `transfer/`, keep `proof40.py`, `vertices41.py`, `cross41.py`, `formula41.py` and `refine41.py` together. Run `python -B vertices41.py`, `python -B cross41.py` and `python -B formula41.py` before the larger calculation `python -B refine41.py 1`. This uses NumPy. The last argument is the worker count. For the integer calculation in `coefficient-check/`, run `node --max-old-space-size=4096 verify.js transfer` with Node.js 24.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

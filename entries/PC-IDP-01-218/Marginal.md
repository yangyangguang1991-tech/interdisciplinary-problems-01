# Four coefficient bounds with one arbitrary network

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-218](README.md) / [Main argument](proof.md) / [Sources](references.md)

[Program](marginal_check.py) / [Output](marginal_check.txt)

## Four coefficient bounds with one arbitrary network

Fix $0<q<1$, write $b=1/q$ and $t=b-1$. Use the terminal polynomials in the two marginal tests. On the first network require the three $G_{ij}$, the two incident differences $\ell,k$ and $P=f-G$ to have nonnegative activity coefficients. Fix arbitrary nonnegative activities on the second network. Then **both lower and both upper tests have nonnegative coefficients in the first network**. In particular, the upper test for the mark marginal needs no hypothesis on the sign of $f_2$. The order of the two sides is interchangeable. Joint coefficient positivity in both sets of variables is a different question.

For clarity, the five masses on a side, in a common normalization, are $A,bX,bY,bZ,b^2C$ in the order all separate, first and second attachments, root pair only, all together. Put $B_1=X,B_2=Y,B_3=Z$ within a side, and write
$$
\begin{aligned}
 S&=X+Y,\qquad Q=X^2+Y^2,\qquad V=A+bS+Z+bC,\\
 D&=AC-XY-XZ-YZ,\qquad G_{ij}=D+B_iB_j,\qquad G=G_{12},\\
 F_i&=B_i\left(A+\textstyle\sum_{j\ne i}B_j+b C\right)-tD,\qquad f=F_1+F_2,\\
 \ell&=XV-tG=F_1+bX^2,\qquad k=YV-tG=F_2+bY^2.
\end{aligned}
$$

The first-side hypotheses hold on a host with a cover of at most three vertices or a cover of at most four vertices missing at most one of the three sites, including the allowed two-terminal replacements. Indeed the [marked-cover theorem, equation (6)](support/Marked.md) uses five actual masses proportional to $A,bX,bY,bZ,b^2C$ in the order separated, two attachments, root pair only, all together. Under this common rescaling its three-site defect is $b^2G$, its two margins are $b\ell,bk$, and its final slack is
$$
 bSV-b^2Q-(1+h)b^2G=bP.
$$
Permuting the sites gives the other two defects. All three defects and all three incident margins are nonnegative numerically on the second network by the [target-wiring inequality](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex#L488-L500) and the [incident-edge inequality](https://github.com/openai/math/blob/fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/build/sections/01-pressure.tex#L274-L282).

For the two lower tests and the upper root test, $SV-bQ=AS+ZS+bCS+2bXY$ has nonnegative coefficients. Also
$$
 \begin{aligned}
(R-J)/b&=b(Z_1S_2+Z_2S_1)+Z_1Z_2+b(Z_1C_2+Z_2C_1)\\
&\quad+A_1(Z_2+bC_2)+A_2(Z_1+bC_1).
\end{aligned}
$$
In the expression for $E_s$, group $Q_2D_1$ with $TZ_1S_2$. This gives
$$
 Q_2D_1+TZ_1S_2
 =Y_2^2(D_1+X_1Z_1)+X_2^2(D_1+Y_1Z_1)+Z_1S_1X_2Y_2,
$$
which is coefficientwise nonnegative. The exchanged grouping is also nonnegative. Thus $E_s$ and $E_r$ have the required sign. Write the lower expansion as
$$
 G_1G_2+(S_1V_1-bQ_1)G_2+(S_2V_2-bQ_2)G_1+E_d.
$$
For the upper root expansion the bracket multiplying $t$ is
$$
 (P_1+bQ_1)G_2+(\ell_2+k_2)G_1,
$$
and for the upper mark expansion it is $P_1G_2+f_2G_1+E_s$. This proves three signs and also treats the last test when $f_2\ge0$.

**The remaining upper bound.** We now use the incident inequality on the second network in all three orientations. This is essential to the following argument. Within that network, put $a=\min(X,Y,Z)$ and take $j$ with $B_j=a$. The incident inequality after relabeling gives $F_j+ba^2\ge0$. For $i\ne j$ let $l$ be the third index. Subtraction cancels the common defect and the mixed product, leaving
$$
 F_i-F_j=(B_i-B_j)(A+B_l+bC)\ge0.
$$
Consequently $f\ge-2ba^2\ge-bZS$. This step uses only numbers on the fixed side.

Restore the subscripts for the sides. It remains to treat $f_2<0$. As
$$
 f_2=S_2(A_2+Z_2+bC_2)+2X_2Y_2-2tD_2,
$$
we have $D_2>0$. Let $d_2=\ell_2+k_2=f_2+bQ_2$. Then $0\le d_2<bQ_2$, so $Q_2>0$. Define
$$
 L=(R-J)/b-b(Z_1 S_2+Z_2 S_1).
$$
Every coefficient of $L$ is nonnegative by the expansion above. The exact identity
$$
\begin{aligned}
 P_1G_2+f_2G_1+E_s
 &= P_1G_2+bQ_1D_2+TL\\
 &\quad + d_2D_1+bTZ_1S_2\\
 &\quad + (f_2+bZ_2S_2)X_1Y_1\\
 &\quad + bZ_2(Y_2X_1^2+X_2Y_1^2)
\end{aligned}
$$
uses $G_1=D_1+X_1Y_1$ and $TS_1=S_2X_1Y_1+Y_2X_1^2+X_2Y_1^2$. The only line still involving the signed first defect is
$$
 \frac{d_2}{Q_2}(Q_2D_1+TZ_1S_2)
 +\left(b-\frac{d_2}{Q_2}\right)TZ_1S_2.
$$
Both terms have nonnegative coefficients by the earlier grouping. The other lines are nonnegative by the hypotheses and the minimum argument. Adding $2(\ell_1 k_2+k_1\ell_2)$ to $t$ times this bracket proves the last sign. No square of a difference of first-side polynomials was discarded.

**Scope of the incident input.** If the sign corresponding to $Z_2$ is omitted, the other numerical signs alone do not suffice. At $b=4$ take the formal second table
$$
 (A_2,X_2,Y_2,Z_2,C_2)=(1,1/4,1/4,0,3/8).
$$
It has $D_2=5/16$, $\ell_2=k_2=0$ and all three defects $G_{ij}$ positive. On the first side take the two-edge path through the mark with independent variables $u,v$. Its table is $(1,u,v,0,uv)$, so $D_1=0$ and $P_1=(u+v)(1+buv)+uv$. The coefficient of $uv$ in the upper mark bracket is $3/8-1/2=-1/8$. In fact $F_3+b Z_2^2=-15/16$ on the second side. Thus that table cannot come from a physical network. The example separates two sets of algebraic hypotheses.

**Reproduction.** Run `python -B marginal_check.py` with assertions enabled and compare the output with `marginal_check.txt`. The calculation compares the expanded expressions with the original four mass differences and tests the formal obstruction separately. The proof applies beyond these finite examples.

## Joint coefficients with a weaker test on the second side

Use the notation of the marginal calculation, with disjoint sets of activity variables on the two sides and fixed $0<q<1$. Suppose $G_{ij},\ell,k$ have nonnegative coefficients on both sides. Require $P_1=f_1-G_1$ to have nonnegative coefficients. On the second side put $d_2=\ell_2+k_2=f_2+bQ_2$. It suffices that the two polynomials
$$
 f_2+bZ_2S_2+G_2,\qquad
 (1+2t)(f_2+bZ_2S_2)+d_2
$$
have nonnegative coefficients. Then all four cleared marginal tests hold coefficientwise in the joint activity variables. In particular the result applies when both sides satisfy the marked-cover hypotheses, because then $f_2=P_2+G_2$ has nonnegative coefficients. The additional tests above also allow some negative coefficients of $f_2$.

Fix one monomial on each side. All expressions of degree two in the masses of a single side now denote their coefficients at the corresponding monomial. For example $X_1Y_1$ means the coefficient of that product. No separate coefficients of its factors are multiplied. Since the variables on the two sides are disjoint, a product of expressions on different sides has coefficient equal to the product of their coefficients.

The two lower tests and the upper root test follow from the same nonnegative groupings as for a fixed numerical second side. For the upper mark test, only the case $f_2<0$ needs attention. Here $D_2>0$ by the formula for $f_2$, and $0\le d_2<bQ_2$. The bracket multiplying $t$ is at least
$$
 P_1G_2+d_2D_1+bTZ_1S_2+(f_2+bZ_2S_2)X_1Y_1,
$$
because $bQ_1D_2$ is nonnegative and
$TZ_2S_1-Z_2S_2 X_1Y_1=Z_2(Y_2 X_1^2+X_2 Y_1^2)$.

Let $v=\min(G_2,d_2/(1+2t))$. Direct expansion gives
$$
 P_1+(1+2t)D_1
 =S_1(A_1+Z_1+bC_1)+X_1Y_1\ge X_1Y_1 .
$$
If $D_1\ge0$ this implies $P_1G_2+d_2D_1\ge vX_1Y_1$. If $D_1<0$, then $P_1\ge X_1Y_1$ and
$$
 d_2D_1+bTZ_1S_2
 =\frac{d_2}{Q_2}(Q_2D_1+TZ_1S_2)
   +\left(b-\frac{d_2}{Q_2}\right)TZ_1S_2\ge0
$$
by the nonnegative grouping for the lower mark test. In either case the bracket is at least $(v+f_2+bZ_2S_2)X_1Y_1\ge0$, as required.

The extra flexibility of the tests is algebraic. For example, set $b=5/4$ and take a symmetric table of mass products on the second side with $AC=X^2=Y^2=Z^2=1$ and all other slots zero. Its three $G_{ij}$ equal one, $\ell=k=1$, $f=-1/2$, and the two displayed test values are $1/2$ and $5/4$. This example illustrates the difference between the tests on tables. No graph realization of the table is assumed.

### Chains

The coefficient conclusion persists along a chain of these modules, provided each join identifies only the two vertices of the common query pair and the edge sets remain disjoint. The same conclusion holds in the remaining variables if some sides have fixed nonnegative activities and each module has the four coefficient signs in its remaining variables.

In the notation of the two-port calculation write $D_i=p_i-hc_i$ and $M_{ia}=p_i(1-ha)$ for a local marginal $a$. The four local tests imply coefficientwise nonnegativity of $Z_i^2(M_{ia}\pm D_i)$, since the minus sign gives $h$ times the lower test and the plus sign gives the upper test. With $A=M_{1x}$, $B=M_{2v}$ use
$$
 AB\pm D_1D_2
 =\tfrac12\big((A+D_1)(B\pm D_2)+(A-D_1)(B\mp D_2)\big).
$$
After multiplication by $Z_1^2Z_2^2$ each term has nonnegative coefficients. The remainder $hp_1p_2v\{n_1+q(x-w_1)\}$ in the margin identity has the same property because $Z_1n_1$, $Z_1(x-w_1)$, $Z_1p_1$, $Z_2p_2$ and $Z_2v$ are event masses. The new partition function is $q^{-2}KZ_1Z_2$ by the gluing rule. Thus the margin identity and $K^2D'=D_1D_2$ give both signs with the new first marginal. Exchange the modules for the second marginal and iterate.

# Adding adjacent probes

**PC-IDP-01-208** / Yang-Guang Yang

## Exact determinant for two adjacent probes

Take a graph with three distinct terminals $i,j,k$, edge activities $v_e\ge0$, and $0<q<1$. Remove probes $ij,ik$ of positive activities $u,v$ before computing the terminal table. Write $b=1/q$, $t=b-1$. In an ordinary set $A'$ let $r$ be the number of vertices minus its component count and let $\rho$ be three minus its number of terminal components. Sum $b^{r-\rho}\prod_{e\in A'} v_e$ into $A$ for separation, $B_\ell$ for the pair opposite $\ell$ alone joined, and $C$ for all joined. Put $S=A+B_i+B_j+B_k+C$,
$$
 D=AC-B_iB_j-B_iB_k-B_jB_k,\qquad
 F_i=B_i(A+B_j+B_k+bC)-tD.
$$
The precise input for the argument is $F_i\ge0$ at the table in question. The implication below does not assume a sign for an arbitrary five-tuple of masses.

Divide the full partition sum by $q^{|V|}$, writing the result as $K_{00}+uK_{10}+vK_{01}+uvK_{11}$. Inserting a probe raises rank by one if its endpoints are separated. Inserting both probes leaves one terminal component. Reading the five states therefore gives
$$
\begin{aligned}
 K_{00}&=S+t(B_i+B_j+B_k)+(2t+t^2)C,\\
 K_{10}&=b(S+t(B_i+B_j+C)),\\
 K_{01}&=b(S+t(B_i+B_k+C)),\qquad K_{11}=b^2S .
\end{aligned}
$$
On forming $\Delta=K_{10}K_{01}-K_{00}K_{11}$ the constant products $S^2$ cancel. After division by $b^2t$ the remainder is
$$
\begin{aligned}
 S B_i+t\big((B_i+C+B_j)(B_i+C+B_k)-SC\big)
 &=SB_i+t(B_i^2+B_iC-D)\\
 &=F_i+bB_i^2 .
\end{aligned}
$$
If $B_i>0$, the stated input gives strict positivity. A set counted with positive mass by $B_i$ contains a path from $j$ to $k$ off $i$. Conversely such a path in the positive support graph, taken alone, gives positive mass. When no such path exists, split the ordinary graph at $i$ according to the components off $i$, with $j$ and $k$ in separate groups. Restore each probe on its own side. The component count adds with one subtracted, so the two probes are independent. This also covers an isolated $i$.

Directly multiplying the two marginal numerators and subtracting from the joint probability gives covariance $-uv\Delta/(K_{00}+uK_{10}+vK_{01}+uvK_{11})^2$. This proves the strictness equivalence under the indicated table inequality. Finally, removing the adjacent probes from a common simple cycle leaves just the required simple path, and adjoining them to any such path closes a cycle. The equivalence concerns the positive support graph.

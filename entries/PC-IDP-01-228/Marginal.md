# A coefficient version with a restricted host

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-228](README.md) / [Main argument](proof.md) / [Sources](references.md)

## A coefficient version with a restricted host

The numerical comparisons above use the target-wiring and incident-edge results. A separate finite transfer yields more information on a restricted class. Suppose the host has a vertex cover of size at most three, or a vertex cover of size at most four containing at least two of the three sites. Allow each host edge to be replaced by a two-terminal network with fresh disjoint interior and keep the sites on the host. Then the three $G_{ij}$, both $\ell,k$ and $P_{12}$ have nonnegative coefficients at every fixed $0<q<1$.

Indeed use the [marked-cover theorem, equation (6)](support/Marked.md). Its actual partition sums, scaled by $b^n$ on an $n$-vertex graph, are $A,bX,bY,bZ,b^2C$, choosing the attachment order accordingly. The scaled tilted partition sum is $V=A+b(X+Y)+Z+bC$. The scaled defect is $b^2(AC-ZS)=b^2G$. The two margins are $bXV-hb^2G=b\ell$ and $bYV-hb^2G=bk$ because $bh=t$. Its final inequality has slack
$$
 bSV-b^2(X^2+Y^2)-(1+h)b^2G
 =b(f-G)=bP_{12}.
$$
The equality uses $b(1+h)=1+2t$. All changes of scale are positive constants independent of activities. Permuting the three sites gives the other two $G_{ij}$. This extra conclusion uses the marked-cover calculation and does not follow from the numerical signs alone.

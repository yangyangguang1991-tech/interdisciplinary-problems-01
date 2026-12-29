# A sound relaxation of the second matching equations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-155](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-155)

## Fixing the common slope when possible

For $i,j\in\{0,1,2\}$ and $e\in\{0,1\}$ let a two-element multiset of horizontal entries be $X_{iej}=U_{ie}\sqcup V_{ij}$ with $|U_{ie}|=r_i$ and $|V_{ij}|=2-r_i$. Let heights $Y_{ej}$ have three gaps $Y_{0j}-Y_{1j}$ of equal finite binary valuation. Define $L=\sum_j(Y_{0j}-Y_{1j})$ and $M=\sum_i(\sum U_{i0}-\sum U_{i1})$. Since $L$ is a sum of three odd units after scaling, $L\ne0$. The second projection equates two eighteen-term multisets of $x-\lambda Y_{ej}$. Its sum cancels every $V_{ij}$ and counts each $U_{ie}$ three times, so $3M=6\lambda L$.

On a first-stage rational solution space on which $M=cL$, the slope is forced to $c/2$. Otherwise introduce six variables $Z_{ej}$ with $M=2\sum_j(Z_{0j}-Z_{1j})$. Every true solution occurs with $Z=\lambda Y$. A homogeneous linear relation on the heights alone that holds throughout the relaxed space can therefore also be imposed on $Z$ and $Z-Y$. The converse transfers are valid for homogeneous relations when $\lambda\ne0,1$. For $AY=b$ one has $AZ=\lambda b$ and $A(Z-Y)=(\lambda-1)b$. Dividing the first homogeneous relation back requires $\lambda\ne0$ and dividing the second requires $\lambda\ne1$. Test these two slopes separately in the original equations. After substitution, cancel identical forms across the two projected lists. Every actual equality of the remaining multisets matches the first term on one side with a term on the other. Branch on those equalities, counting identical choices once. An equality between distinct restricted linear forms drops the dimension by one, so this branching terminates.

Empty relaxed branches exclude true solutions. Surviving branches need proportionality checked on actual candidates by $Y_aZ_b=Y_bZ_a$ for all indices, since $L\ne0$ ensures $Y\ne0$. The reported first-stage counts $344+575+650+403+354+84=2410$ are numerically consistent. Their completeness and the reported second-stage exhaustion require execution of the enumerator with all geometric and residue filters. The argument here proves the transfer and branching rules only.

[Sources and related work](references.md)

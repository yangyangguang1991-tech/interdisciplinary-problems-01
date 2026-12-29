# Conditioning on balanced red sizes

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-356](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-356)

## A direct entropy estimate for the residual counts

After all nonisolated components have been colored, suppose a class has $I$ uncolored isolates and needs $j$ more red vertices. At fixed red probability $q\in(0,1)$ the residual probability is $\binom Ij q^j(1-q)^{I-j}$. If $I$ is proportional to the class population $M$ and $j=qI+o(M)$, Stirling's formula gives log probability $-I D(j/I\Vert q)+O(\log I)=o(M)$, with $D(u\Vert q)=u\log(u/q)+(1-u)\log((1-u)/(1-q))$. This estimate is uniform on deterministic error intervals of width $o(M)$. For two classes the conditional draws are independent, so the logarithmic costs add. The joint typical event for the graph and the partially colored counts must itself have probability at least $\exp(-o(M))$. An arbitrary conditioning event need not have this property.

[Complete argument](proof.md) / [Sources and related work](references.md) / [Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

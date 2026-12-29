# Sprinkling and the second component

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-355](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-355)

## Choosing the sprinkling cutoff

Let $M$ be the population per class. After a first independent exposure suppose all candidate components have at least $K$ vertices. If the final split has at least $\epsilon M$ candidates in each part and at least $\gamma M$ candidates on each side in total, then the crossing count is at least $\min(\epsilon,\gamma)^2M^2/4$. Indeed a class of one part holds at least $\epsilon M/2$ vertices. Either the opposite class of the other part has at least $\min(\epsilon,\gamma)M/2$, or the other two class counts both do. For a second opening probability at least $\beta/M$, the union bound over $2^{2M/K}$ possible splits now decays like $\exp(-\delta M)$ for any $0<\delta\le\beta\min(\epsilon,\gamma)^2/4-2\log(2)/K$. In particular one must choose $K$ before increasing $M$, or separately control the resulting approximation of the finite component mass.

[Complete argument](proof.md) / [Sources and related work](references.md) / [Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

# Finite component frequencies

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-353](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-353)

## Extracting the finite-tree coefficients

Write $\theta$ for the positive solution of $e^{-c\theta}=(1-\theta)/(1-(1-q)\theta)$ when $c>q$, and zero otherwise, with $0<q<1$. Put $\rho=q/(1-(1-q)\theta)$ and $a=c/\rho$. A branching tree with Poisson offspring of mean $a$ has finite-progeny generating function $T=z\exp(a(T-1))$ by independence. To compute its coefficients without introducing another tree series, substitute $z=t\exp(-a(t-1))$ into the coefficient residue. This gives $[z^k]T=[t^{k-1}]\,(1-at)\exp(ak(t-1))$. At $k=1$ the answer is $e^{-a}$. At $k\ge2$ the two terms differ by the factor $1-(k-1)/k$, giving $e^{-ak}(ak)^{k-1}/k!$. In a bipartite exploration the class alternates but the offspring count is unchanged. Retention of a bounded component with probability $q$ and scaling by the retained population fraction $\rho$ multiply these frequencies by $q/\rho$.

[Complete argument](proof.md) / [Sources and related work](references.md) / [Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

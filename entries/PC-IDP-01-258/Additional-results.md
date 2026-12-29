# A weaker incidence hypothesis

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-258](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-258)

The effective network and the partition of its largest components have the same limits when the maximum total incidence of links at any vertex is $K_d=o(d)$, with $D$ fixed and all other clique and link-count assumptions unchanged. Indeed the internal reference laws are unchanged. Conditional on the largest sizes the variance bound for each usable-link count is $(1+2K_d)n_{ij}=o(d^2)$. Division by $d^2$ still proves convergence in probability to the required fraction.

There are $O(d)$ links in all. At most $2K_d$ other links share a vertex with any given link. Hence $O(dK_d)=o(d^2)$ ordered pairs can meet at an endpoint. The total weight of subsets containing a prescribed pair is at most $(c/(qd))^2\exp(c\sum n_{ij}/(qd))=O(d^{-2})$ relative to the internal weights. Their total contribution vanishes. For all other pairs the probability of sharing a smaller component is $o(1)$ uniformly by exchangeability and the second-largest-size estimate. Multiplication by the same weight bound and summation over $O(d^2)$ pairs again gives $o(1)$. The remaining factors depend on the totals $n_{ij}$ and usable counts only, so summing and normalizing gives the stated activities $\exp(cb_{ij}\theta^2)-1$. A graph with $K_d$ unbounded and fixed $D$ need not have maximum degree $d$. The extension concerns effective activities, without such an additional degree constraint.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

# A uniform estimate for closing added links

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-250](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-250)

At the contracted stage let $P$ be a connected ordinary multigraph on $m$ vertices with a fixed spanning tree $T$ whose edge activities are at least $a>0$. Other ordinary activities can be arbitrary positive numbers. Let there be $l$ extra edges with activities at most $\eta$, and use weights $q^{k-1}$ times edge monomials with $0\le q\le Q$ and $0^0=1$. Then the probability of any added edge being open is at most
$$
 \left(\frac{2\max(1,Q)}{\min(1,a)}\right)^{m-1}
 \left((1+\eta)^l-1\right).
$$

Indeed, map a configuration with ordinary subset $B$ and nonempty extra subset $F$ to the connected configuration with ordinary subset $B\cup T$ and all extra edges closed. The source weight is at most the image weight times $\eta^{|F|}\max(1,Q)^{m-1}\min(1,a)^{1-m}$. For fixed $F$ each image has at most $2^{m-1}$ preimages since only membership on $T$ is lost. Sum over $F$ and divide by the total partition sum, at least the weight sum of the images. This argument still works at $q=0$ since the images are connected.

For $l=m$ and $\eta=2d^{-\gamma}$ this cost is $O_{m,Q,a}(d^{-\gamma})$, independently of the number of parallel ordinary links. Conditional on no extra edge being open the ordinary law is unchanged from the model on $P$ alone. Together with the cost of conditioning on good main blocks, this bounds total variation of the joint observable comprising the labeled edge indicators and the partition of representatives. The uniformity concerns the closing step only. The graph construction has its own degree and size requirements.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

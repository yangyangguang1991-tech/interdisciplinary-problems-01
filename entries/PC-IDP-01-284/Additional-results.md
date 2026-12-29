# Comparing the effective link with the vacant interval

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-284](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-284)

Let $m\ge1$ bound the number of ordinary edges. Take $0<a\le1$ and $\epsilon=\lambda a^{5m}$ where $\lambda=(q^5/4)^{m+1}q^{4m}/(6\cdot8^m)$. Then
$$
 m\epsilon\le \frac{m}{6\cdot8^m}a\le a/48 .
$$
The second inequality holds at one and the successive ratios $(m+1)/(8m)$ are below one. Define weak by $w=z/q\le\epsilon$. Write $\alpha$ for the remote connection probability. If every path uses a weak edge then $\alpha\le m\epsilon$, since conditional opening probabilities on weak edges are at most $w/(1+w)$.

The effective scaled activity is $w_*=\alpha/(1-\alpha)$ and the effective ordinary activity is $z_*=qw_*$. Thus $w_*>a$ gives $\alpha>a/(1+a)\ge a/2$, so there is a path avoiding every weak edge. Exposing that path one edge at a time gives
$$
 \frac{z_*}{1+z_*}=\frac{q\alpha}{1-(1-q)\alpha}
 \ \ge\ q\prod_{e\text{ remote and nonweak}}\frac{z_e}{1+z_e}.
$$
The product over all nonweak edges is no larger than the path product. The extra $q$ is absorbed by a reduction of at least one in the edge count since $q^{m'+1}\ge q^m$ for $m'\le m-1$.

The weaker numerical condition $w_*>\epsilon$ alone would not suffice. Two parallel links of scaled weight $\epsilon$ have effective scaled activity $2\epsilon+q\epsilon^2$ and every path uses a weak link. In an essential decomposition a different sufficient condition is the absence of designated weak links in a connected remote side. That condition is inherited from the combinatorial designation, independently of the numerical value of $w_*$.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

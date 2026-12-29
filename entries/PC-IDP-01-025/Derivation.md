# Folding onto an odd quotient

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-025](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-025)

Multiplicities on the odd factor restrict the positions of omitted classes.

Project from $N=RM$, with $R$ a power of two and $M=2^k+p$ odd, using the two coordinates modulo $M$ and modulo $R$. For a list of $k+\log_2 R$ items write $c(x)$ for the number of subsets with first coordinate $x$. Let $Y(x)$ be the multiset of their second coordinates. By the Chinese remainder theorem injectivity is equivalent to having no repeat in any $Y(x)$. For an injective list the projected holes have multiplicity
$$
 h(x)=R-c(x)\ge0,\qquad \sum_xh(x)=RM-R2^k=Rp.
$$
If $S$ is the sum of all weights, complementation gives $h(x)=h(S-x)$ and takes $Y(x)$ to $S-Y(x)$ in the complementary row. At $2x=S$ in the odd group the subsets pair without fixed points, so $c(x)$ is even.

If $b$ projected letters vanish, every entry of $c$ is multiplied by $2^b$ compared with the shorter list. Thus $2^b\mid h(x)$ whenever $2^b\mid R$. For four holes set $R=4$, $p=1$. The unique central row has deficiency zero, two or four. All other deficiencies occur in equal pairs. Thus the centered multiset is $\{x,-x,y,-y\}$ allowing zero or equal entries. To compute the projection before assigning labels, initialize $c(0)=1$ and all other entries zero, then for each projected letter $u$ replace $c(x)$ simultaneously by $c(x)+c(x-u)$. These are precisely the two choices of the new bit. A prefix exceeding four in any row cannot be extended, since setting every subsequent bit to zero retains that row.

[Source notes and prior work](references.md)

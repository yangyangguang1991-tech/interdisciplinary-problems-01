# A labeling reduction at shift eight

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-062](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-062)

Project to $M=2^k+1$ and assign one label modulo eight to each projected weight.

Project from $N=RM$, with $R$ a power of two and $M=2^k+p$ odd, using the two coordinates modulo $M$ and modulo $R$. For a list of $k+\log_2 R$ items write $c(x)$ for the number of subsets with first coordinate $x$. Let $Y(x)$ be the multiset of their second coordinates. By the Chinese remainder theorem injectivity is equivalent to having no repeat in any $Y(x)$. For an injective list the projected holes have multiplicity
$$
 h(x)=R-c(x)\ge0,\qquad \sum_xh(x)=RM-R2^k=Rp.
$$
If $S$ is the sum of all weights, complementation gives $h(x)=h(S-x)$ and takes $Y(x)$ to $S-Y(x)$ in the complementary row. At $2x=S$ in the odd group the subsets pair without fixed points, so $c(x)$ is even.

Take $R=8$, $p=1$, and use indexed first coordinates $u_i$, even when they repeat. Enumerate $b_i=0,\ldots,7$ as their second coordinates. Initialize $Y(0)=\{0\}$ and the other rows empty. At step $i$, use the simultaneous update
$$
 Y'(x)=Y(x)\ \uplus\ (b_i+Y(x-u_i)).
$$
Any repeat persists at later stages by choosing all remaining bits zero. Conversely a collision at the end creates a repeat at some stage. Therefore this test accepts exactly the lifts. To recover actual weights, choose $a_i=u_i+M((b_i-u_i)M^{-1}\bmod8)$ with $0\le u_i<M$. This lies in $[0,8M)$ and is unique. Permutations among equal projections can be removed by requiring strictly increasing labels there.

[Source notes and prior work](references.md)

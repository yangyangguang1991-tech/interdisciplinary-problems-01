# The two roles of the separator

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-273](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-273)

Suppose both formal probes lie in a host and the remaining network meets it exactly in $a,b$, with at least one $a$ to $b$ path in that network. Assume a common probe cycle exists. Deleting a remote edge cannot destroy a cycle wholly in the host. If deletion destroys every common cycle, all these cycles use a remote path. Replacing that path by any other available remote path preserves the cycle, since the two sides share only $a,b$. Thus the deleted edge is necessary for every remote path. Even an exact crossing using only host connections would survive deletion. Every crossing therefore requires the remote join.

Contraction has a different effect. If the two attachments of the host remain distinct, a host cycle survives unchanged. A cycle using the remote path also survives after replacement by a simple path between the still distinct attachments, obtained by shortening the contracted walk. Thus essential contraction must identify $a,b$ directly. Any crossing with a remote join would survive that identification because $a,b$ are already in the same open component. Therefore every crossing forbids the remote join in this case. In particular both kinds of essential operation cannot occur on the same remote side.

With $\alpha$ the remote connection probability before attachment, the effective activity is $q\alpha/(1-\alpha)$. For an essential weak edge of scaled weight $w=z/q$, conditioning on the other edges gives $\alpha\le w/(1+w)$. The effective activity is thus at most $qw=z$. For an essential strong edge of activity $z$, the direct connection has probability at least $z/(1+z)$, so the effective activity is at least $qz$. Both limiting statements follow with $q$ bounded away from zero.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

# Three odd weights at even shift

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-051](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-051)

For fixed even $t\ge12$ there are proposed examples with three odd weights and no half-modulus.

[Johnson's even-shift construction](https://zenodo.org/records/24755784) gives the obstruction for fixed even shifts at least twelve. The following direct verification works already for even $t\ge4$. Put $n\ge3$, $L=2^{n-3}$ and $N=8L+t=2M$. Use the even powers $2,4,\ldots,L$ (none if $L=1$) and the three odd weights $-1,2L+1,4L+1$, interpreted modulo $N$.

To have even sum, choose none or two of the three odd weights. Their possible contributions after dividing by two are $0,L,2L,3L+1$. The remaining divided bits give $[0,L-1]$ once each. The resulting intervals are pairwise disjoint, ending at $4L<M$. Since the total sum is odd, complementation maps odd subsets bijectively to the even layer and sends equal sums to equal sums. Thus neither layer contains a collision. The positive representative of $-1$ is $N-1>M$, while $4L+1<M$. No weight equals the half-modulus. The list therefore avoids both elementary branches.

[Source notes and prior work](references.md)

# The dimensional bijection in sorted coordinates

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-001](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-001)

Let $m=4+\lceil\log_2\max(1,h)\rceil$, $n\ge m+h+1$ and write a classified set as a block of $m$ low weights, the ordinary powers $2^m,\ldots,2^{b-1}$, and $k=n-b$ final weights
$$
 2^{b+j-1}+d_j,\qquad 1\le j\le k,\qquad d_j>0 .
$$
To pass to dimension $n+1$, leave the block and ordinary powers unchanged, append the ordinary power $2^b$ and replace the $j$th tail weight by $2^{b+j}+d_j$. This changes the total by
$$
 2^b+\sum_{j=1}^k2^{b+j-1}=2^n,
$$
as required for the same excess. The sequence of displacement tests is unchanged. In fact after a prefix of size $r$ and total $2^r-1+z$, adding $2^r+d$ is legal precisely when $z-1-d$ is absent from the double sumset of the prefix, by complementing the larger of two sums differing by the new weight. This target is less than $h$ and hence uses only the low block. The ordinary powers themselves preserve completeness of the residues modulo the next power of two.

For the inverse, read the positive displacement segment from the end using sorted positions. Its length is at most $h$ because the displacement sum is at most $h$. Thus the longer set has at least two ordinary powers following the low block. Remove the last ordinary power and halve the binary part of each later weight, retaining its displacement. The low block lies below $2^m$ and $h<2^m$, so order across the cut and among tail positions is preserved in both directions. These maps include a tail of length zero and are mutual inverses. Deleting an ordinary power without moving the later binary parts would generally give a different excess.

[Local manuscript](proof.md)

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

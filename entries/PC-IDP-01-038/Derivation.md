# Near injectivity at one quarter

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-038](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-038)

For fixed integer $t$, $N=2^n+t$, there are $n$ distinct positive weights with $\max A/N\le 1/4+O((\log n)^2/n)$ and at least $2^n(1-O(n^{-4}))$ occupied residues.

## Almost full coverage at one quarter

For every fixed integer $t$ and all sufficiently large $n$, let $N=2^n+t$. There is a set of $n$ distinct positive integers below $N$ with

$$
 \frac{\max A}{N}\le\frac14+O\left(\frac{(\log n)^2}{n}\right),
 \qquad \#\{\text{subset sums modulo }N\}\ge 2^n(1-O(n^{-4})).
$$

This concerns the fraction of occupied residues. It does not give bounded absolute discrepancy. In particular the hypothesis on $\Delta$ in the sampled-product estimate is substantive.

### An auxiliary box.

Take $B=2^k\ge16$, $q=B-1$, $r\ge3$ odd, and put

$$
 D=B^r,\quad Q=(q-2)q^{r-1},\quad M=D+Q .
$$

Use $q_1=q-2$, $q_i=q$ for $2\le i\le r$, reading indices cyclically. Solve

$$
                B d_i+q_{i+1}d_{i+1}=M\qquad(1\le i\le r).
$$

The cyclic matrix has determinant $B^r+Q=M$ since only the diagonal and the full cycle contribute, the latter with positive sign. Cramer's rule gives integral $d_i$. Elimination, or substitution starting at the last row, gives

$$
         d_1=\sum_{j=0}^{r-1}(-q)^j B^{r-1-j}=\frac{B^r+q^r}{B+q}.
$$

It is odd, coprime to $q$ and coprime to $M$, since $M=(B+q)d_1-2q^{r-1}$. The $q_i$ and $B$ are units modulo $M$. Thus the $d_i$ are units too.

For clarity, the sums $\sum_i u_i d_i$, $0\le u_i<B$, give $D$ different residues modulo $M$. Negating alternate $d_i$ only translates the box, by reversing the corresponding digits. With $b_i=(-1)^{i-1}d_i$ we have $B b_i=q_{i+1}b_{i+1}$ modulo $M$ except for $B b_r=-q_1 b_1$. Write $U_a(X)=\sum_{j=0}^{a-1}X^j$. At a nonidentity $M$-th root $X$, the geometric series give

$$
 \prod_i U_B(X^{b_i})=-X^{-q_1 b_1}\prod_i U_{q_i}(X^{b_i}).
$$

Indeed the factors $1-X^{b_i}$ are nonzero and the last numerator reverses sign and contributes the displayed monomial. At $X=1$ the two boxes have total size $M$. Fourier inversion gives multiplicity one at every residue for their translated union. Nonnegativity proves the assertion for the first box.

### Sizes of the representatives.

Put $z_i=Bd_i/M$ and $c=B/(B+q)$. Then

$$
 0<z_1-c=\frac{2Bq^{r-1}}{M(B+q)}\le\frac2B,\qquad
 z_r-c=-\frac qB(z_1-c)+\frac{2z_1}B .
$$

Since $0<z_1<1$, both terms in the difference defining $z_r-c$ have magnitude at most $2/B$. For $i<r$ use $z_i-c=-(q/B)(z_{i+1}-c)$. Hence $|z_i-c|\le2/B$ for all $i$, and $0<z_i<1$. All binary weights in block $i$ are at most $B d_i/2$. Dividing by $M$ gives at most $1/4+2/B$.

### Changing to the prescribed modulus.

Set $L=\lceil\log_2 n\rceil$ and $k=\lfloor\log_2(n/(16L^2))\rfloor$. Take the largest odd $r\le(n-6L)/k$, and let $\ell=n-rk$, $F=2^\ell$. For large $n$ we have $B\ge16$, $B>n/(32L^2)$, $r\ge n/(2L)$ and $F\ge n^6$. In particular

$$
             Q/D\le (1-1/B)^r\le e^{-r/B}\le e^{-8L}\le n^{-8}.
$$

Here $DF=2^n$. Round $Nd_i/M$ to a nearest integer $a_i$. Use the $k$ weights $2^j a_i$ for $0\le j<k$ in each block and also the $\ell$ ordinary weights $2^j$ for $0\le j<\ell$. They are positive for large $n$ because $z_i\ge c-2/B$ and $N/M$ grows at least as fast as $F/2$. Their maximum divided by $N$ is at most

$$
                  \max\{1/4+2/B+B/(4N),\,F/(2N)\}.
$$

For the first $rk$ weights, the $D$ ideal sums scaled by $N/M$ are separated on the circle of circumference $N$ by at least $N/M$. Rounding moves each by at most $r(B-1)/2$. Thus distinct rounded starting residues have circular separation at least $N/M-r(B-1)$. Each is followed by an interval of $F$ consecutive residues, using the ordinary weights. The first

$$
             m=\min\{F,\lfloor N/M-r(B-1)\rfloor\}
$$

residues of every such interval form disjoint sets. Indeed the forward gap to each next start, including across zero, is at least $m$. Furthermore

$$
             1-m/F\le Q/D+\frac{r(B-1)+1}{F}+\frac{|t|}{MF}=O(n^{-4}).
$$

This proves the count $Dm$. If two weights coincided, interchanging their two bits would identify at least $2^{n-2}$ disjoint pairs of subsets. This contradicts $Dm>3\cdot 2^{n-2}$ for large $n$ and proves that the list is a set.

To verify the order of the two error terms explicitly, the maximal odd choice satisfies $r>(n-6L)/k-2$. Thus $6L\le\ell<6L+2k$, $F<2^{6L+2k}=O(n^8)$ and $F/(2N)$ is exponentially small. Also $B\le n$, $r\le n$ and $F\ge n^6$, so $(r(B-1)+1)/F=O(n^{-4})$. The positivity bound uses $M=D+Q<2D$ and $Q/D\to0$, giving $N/M\sim F$ even for negative fixed $t$.

[Source notes and prior work](references.md)

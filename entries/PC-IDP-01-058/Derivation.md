# From odd counts to a leading coefficient

**PC-IDP-01-058** / Yang-Guang Yang

## The leading constant and the exact role of the exceptional term

For a fixed positive odd integer $p$ and $k\ge1$ put $M=2^k+p$. At level $j$ count unordered sets of $k+j$ distinct residues modulo $2^j M$ whose subset sums are all different. Denote the count before any identification by units or signs by $F_j$. The initial count $F_0$ is positive, since the usual $k$ binary weights work. Write $B_j=2^{k+j-1}$ and $U_j=2^{j-1}M$ for $j\ge1$.

The sets containing the residue $U_j$ are counted by $B_jF_{j-1}$. Indeed the remaining sums must be distinct modulo $U_j$, since a collision modulo $U_j$ would give a collision before or after adding $U_j$ to one side. Conversely each smaller set has two lifts of each weight. They remain distinct and avoid zero and $U_j$ since each projected weight is nonzero. The extra choice of using $U_j$ distinguishes the two sums with the same projected subset. This is a bijection with $2^{k+j-1}$ lift choices per smaller set.

The sets with exactly one odd residue are counted by $U_jF_{j-1}$. Dividing the other residues by two gives the smaller problem, and parity prevents any collision involving the odd weight on just one side. There are $U_j$ possible odd residues. For $j=1$ the residue $U_1$ is itself odd and the intersection has size $F_0$. For $j\ge2$ it is even. Dividing the even part by two leaves the previous half-modulus in the smaller set. The intersection thus has size $U_j B_{j-1}F_{j-2}$. Let $E_j$ count sets in neither class.

Normalize by $H_j=2^{j(j-1)/2}M^jF_0$, and put $a_j=F_j/H_j$, $e_j=E_j/H_j$, $r=2^k/M$. Since $H_j/H_{j-1}=U_j$ and $B_j/U_j=r$, inclusion and exclusion give
$$
 a_0=1,\quad a_1=1+r-1/M+e_1,\quad
 a_j-a_{j-1}=r(a_{j-1}-a_{j-2})+e_j .
$$
Iterate first differences then sum them. For $s\ge1$ the exact result is
$$
 a_s=1+(r-1/M)\sum_{v=0}^{s-1}r^v+
             \sum_{j=1}^s e_j\sum_{v=0}^{s-j}r^v .
$$
With $s,p$ fixed the first two terms tend to $s+1$. Every inner sum in the last term lies in $[1,s]$. All residuals are nonnegative. Thus $F_s\sim(s+1)H_s$ holds exactly when every $E_j=o(M^jF_0)$ for $1\le j\le s$. This proves the conditional statement and its converse concerning the errors. It does not assume a uniform estimate in $s$.

## Uniform weights when the number of levels varies

Keep the odd part $p$ fixed and let $k$ tend to infinity. The number $s=s(k)$ of levels can now be any positive integer. Set $M=2^k+p$. Write $F_j$ for the number of admissible sets of $k+j$ weights modulo $2^j M$. Admissibility means that all subset sums are distinct modulo the indicated modulus. For $j\ge1$ let $E_j$ count those that do not contain the half-modulus and do not have exactly one odd weight. Use $N_j=2^{\binom j2}M^jF_0$, $r=2^k/M$, $e_j=E_j/N_j$ and $a_s=F_s/N_s$. Put $\delta=1-r=p/M$ and define
$$
 S_m=\sum_{v=0}^{m-1}r^v,\qquad
 B_s=1+(r-1/M)S_s,\qquad
 W_s=\sum_{j=1}^s e_j\min\{s-j+1,M/p\}.
$$
The following bounds have absolute constants, independent of the number of levels.
$$
 (1-\exp(-1))W_s\ \le\ a_s-B_s\ \le\ W_s.
$$
Indeed $S_m=(1-r^m)/\delta\le\min\{m,1/\delta\}$. Since $r^m\le\exp(-m\delta)$, concavity on $[0,1]$ and monotonicity on $[1,\infty)$ give
$$
 1-r^m\ge(1-\exp(-1))\min\{m\delta,1\}.
$$
Multiplying the two estimates by $e_j\ge0$ with $m=s-j+1$ and summing proves the bounds, since the exact recurrence for the differences gives $a_s-B_s=\sum_{j=1}^s e_j S_{s-j+1}$. In particular $a_s-B_s=o(s+1)$ if and only if $W_s=o(s+1)$.

This also identifies the contribution of nonstandard terminal sets in the separate fixed-shift derivation. At a positive terminal level $j$, choosing one weight of each binary valuation gives $2^{j(j-1)/2}(M-1)M^{j-1}F_0$ choices after excluding the half-modulus. Each further inverse halving has normalized weight $r$. A terminal at level zero contributes $r^s$, so the total standard contribution is
$$
 r^s+(1-1/M)S_s=1+(r-1/M)S_s=B_s.
$$
Thus $a_s-B_s$ is the number with a nonstandard terminal divided by $N_s$.

If $s\delta\to0$, then $B_s/(s+1)\to1$. Indeed $0\le s-S_s\le\delta s(s-1)/2$ by the geometric sum. In this range $F_s\sim(s+1)N_s$ is equivalent to
$$
 \sum_{j=1}^s(s-j+1)e_j=o(s+1).
$$
If $s\delta\to c$ with $0<c<\infty$, then $s\to\infty$ and $s\log r\to-c$, since $\log(1-\delta)=-\delta+O(\delta^2)$. The ratio $B_s/(s+1)$ tends to $(1-\exp(-c))/c$. When $s\delta\to\infty$, the bound $S_s\le1/\delta$ makes this ratio tend to zero. These limits concern the standard contribution only. The same limits for $a_s/(s+1)$ require exactly the weighted negligibility just proved.

Pointwise convergence of the individual errors is too weak a condition on an abstract recurrence. For instance, take $s=k$, set $e_s=s+1$ and set all earlier errors to zero. Each fixed error eventually vanishes, yet $(a_s-B_s)/(s+1)=1$. This example is a recurrence with nonnegative real inputs. It asserts nothing about the realization of these inputs by sets with distinct subset sums.

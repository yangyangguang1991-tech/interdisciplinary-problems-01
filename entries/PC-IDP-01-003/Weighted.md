# A weighted bound for real subset sums

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-003](README.md) / [Argument](proof.md) / [Sources](references.md)

Let $0<a_1<\cdots<a_n$ be real and suppose sums of distinct subsets differ by at least one. Set $h_j=1+\sum_{k\le j}a_k-2^j$ and $h=h_n$. For every $i$ with $2^i\ge8h$ one has
$$
 0\le 2^{n-i}(a_i-2^{i-1})\le h .
$$
For integer weights [Jamar Johnson, *Dyadic rigidity and stable counts for distinct subset sums of small total*](https://github.com/alchemist2014/left-to-solve-research/blob/85b9417b3cb2579cd313af9d62d7ce49e630bb34/additive/dyadic-defect/dyadic-defect.tex) proves this estimate under $2^i\ge10h$ by a residue-pairing lemma and induction over prefixes. We adapt the pairing to real intervals and use the circular packing estimate to reach the stated cutoff. No claim of priority is needed.

**Prefix control.** For a prefix of length $j$, put $a=a_j$ and $L=2^j+h_j$. Thicken its subset sums to disjoint half-open intervals of length one in $[0,L)$. In particular $h_j\ge0$. If $a<2^{j-1}$, the earlier sums in $[0,2a-1]$ remain one-separated modulo $a$. Indeed every positive difference $d$ there has $d\ge1$, $|a-d|\ge1$ and $2a-d\ge1$. The middle condition follows by adjoining $a$ to the smaller sum. A circle of circumference $a$ cannot fit all $2^{j-1}$ earlier sums, so the largest exceeds $2a-1$. Hence $L>3a$.

The integral of $\exp(2\pi\mathrm i x/L)$ over the occupied intervals has modulus at most the missing length $h_j$, since the whole interval gives zero. Evaluating it and using the chord $\log_2(2\cos(\pi x))\ge1-3x$ on $[0,1/3]$ by concavity yields
$$
 h_j\ge \frac{\sin(\pi/L)}{\pi/L}\prod_{k\le j} 2\cos(\pi a_k/L)
 \ge \frac{\sin(\pi/L)}{\pi/L}2^{j-3+3/L}>2^{j-3}.
$$
For the last inequality use $L\ge2$ and $\sin(\pi/L)/(\pi/L)\ge1-\pi^2/(6L^2)>1-1/L\ge2^{-3/L}$, the last bound following by the chord of the convex function $2^{-3x}$ on $[0,1/2]$. Descending from $n$ to $i$, the contrapositive gives $a_j\ge2^{j-1}$ and $0\le h_{j-1}=h_j-(a_j-2^{j-1})\le h_j\le h$. In particular $d_i=a_i-2^{i-1}$ lies in $[0,h]$.

**Pairing on real fibers.** Fix $i$ and a prefix $j\ge i$, now putting $a=a_i$ and $L=2^j+h_j$. For each $r\in[0,a)$ consider the lattice $r+a\mathbb Z$. Its occupied points occur in pairs, since each thickened interval for a subset omitting $i$ translates by $a$ to its disjoint partner. If the number of available points in $[0,L)$ on that lattice is odd, at least one point is missing. Integrating the missing counts over $r$ gives exactly $h_j$, by partitioning the real axis into intervals of length $a$.

Write $L=2ma+b$, $0\le b<2a$. The measure of the parameters with odd available count is $b$ for $b\le a$ and $2a-b$ otherwise, by counting the last interval of length $b$. Thus $\operatorname{dist}(L,2a\mathbb Z)\le h_j$. Equivalently some integer multiple of $a$ belongs to $[2^{j-1},2^{j-1}+h_j]$.

**Induction.** Write $j=i+t$. We prove $2^t d_i\le h_j$. At $t=0$ this follows from $h_{i-1}\ge0$. For the step, $2^t d_i\le2h<a_i$ since $2^i\ge8h$ and $a_i>0$. Therefore
$$
 (2^t-1)a_i<2^{j-1},\qquad
 (2^t+1)a_i>2^{j-1}+h_j.
$$
The forced multiple must be $2^t a_i$. Its upper bound proves the claim. Taking $j=n$ gives the result, also for $h=0$.

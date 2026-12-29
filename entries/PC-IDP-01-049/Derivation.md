# A recurrence for prime templates

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-049](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-049)

At $p=3,5,7,11,13$ the target numbers of classes are $1,3,7,25,43$.

Use modulus $N=2^n+p$, $p$ a fixed odd prime. Compare the normal form with [Johnson's odd-shift classification](https://zenodo.org/records/24755355) in sufficiently large dimension. The normal form proved in the accompanying prefix argument states that each class under signs and a common unit has a unique reduced prefix, of length $h\le1+\lceil\log_2(p^2)\rceil$, with odd digits $1\le d_i\le p$. The prefix has weights $2^id_i$ for $0\le i<h$, then come the ordinary powers through $2^{n-1}$. A reduced nonempty form has first digit different from $p$ and last digit different from one. The prefix may be empty.

For $m=2^h$ the prefix sums give every residue modulo $m$ exactly once. Indeed at the first differing bit $i$ the difference has valuation exactly $i$. Write $b_r$ for the ordinary sum in residue $r$. The exact eventual test is
$$
 b_{r+p}\le b_r+p\quad\text{for all residues }r\bmod m .
$$
If it holds, a positive full difference $jN$ would have low difference at most $jp$ by iterating the test, and high difference at most $2^n-m$, a contradiction. A zero ordinary difference requires equal low sums modulo $m$, hence the same low subset and then identical high bits. If the test fails put $d=b_{r+p}-b_r-p\ge m$. This is a multiple of $m$. Once $2^n\ge d$, append tail sum $2^n-d$ to the larger low sum, and zero to the other. The resulting difference is $N$. This proves necessity, with a uniform threshold for the finitely many prefixes.

Start at the empty word with table $[0]$. At depth $i$, $m=2^i$, extend by each odd digit $d\in[1,p]$, except $p$ at depth zero. Place both $b_r$ and $b_r+md$ at their residues modulo $2m$. A failed test prunes the whole branch. Indeed the old offending $b_r$ persists at its exact residue in every longer table, while each extension aimed at its translate by $p$ has a nonnegative high part and low part $b_{r+p}$. Record each surviving word that is empty or ends in a digit different from one, but continue through internal ones. Stop at depth $1+\operatorname{bitlength}(p^2-1)$. Each word has a unique last deletion, so this recurrence omits and duplicates no reduced word.

With the bound and test specified above, the following independent array recurrence is executable in Python. The table is in residue order. Its entries determine the possible extensions, so different words giving equal tables must be counted with multiplicity.

~~~python
def count(p):
    stop = 1 + (p*p - 1).bit_length()
    def visit(i, b, last):
        total = int(last != 1)
        if i == stop:
            return total
        m = 1 << i
        for d in range(1, p + 1, 2):
            if i == 0 and d == p:
                continue
            a = [None] * (2*m)
            for x in b:
                for y in (x, x + m*d):
                    a[y % (2*m)] = y
            if all(a[(r+p) % (2*m)] <= y+p for r,y in enumerate(a)):
                total += visit(i+1, a, d)
        return total
    return visit(0, [0], None)

assert [count(p) for p in [3, 5, 7, 11, 13]] == [1, 3, 7, 25, 43]
~~~

These are counts of words. Their interpretation as eventual orbit counts uses the classification, including uniqueness.

[Source notes and prior work](references.md)

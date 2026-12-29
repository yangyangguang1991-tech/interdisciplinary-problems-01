# Two odd weights above a prime shift

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-052](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-052)

At shift $2p$ two odd weights without the half-modulus give a pair of solutions at shift $p$ sharing the other weights after division.

Take $N=2M$, $M=2^{n-1}+p$ odd, and write the $n$ weights as $2e_i$ together with odd $u,v$. Division by two maps the even residue subgroup isomorphically to the group modulo $M$, since changing an integer representative by $2M$ changes the quotient by $M$. The even-sum subsets use either neither or both odd weights. After division they give exactly the subset sums of
$$
 (e_1,\ldots,e_{n-2},(u+v)/2).
$$
For an odd-sum subset subtract $v$ before dividing. The choices $v,u$ respectively give the new bit zero or one for the list
$$
 (e_1,\ldots,e_{n-2},(u-v)/2).
$$
Therefore full injectivity is equivalent to injectivity of both lists. The two extra weights must avoid zero and the same holds for every $e_i$.

Conversely let the two extra weights be $a,b$ modulo $M$. Choose representatives of opposite parity, possible because $M$ is odd, and use $u=a+b,v=a-b$. Both are odd. Changing either extra representative by $2M$ has no effect. If $a=\pm b\bmod M$, one resulting odd weight equals $M$, exactly the forbidden half-modulus. Otherwise neither equals $M$, and the two lower injections imply the desired upper injection by the two parity tests.

[Source notes and prior work](references.md)

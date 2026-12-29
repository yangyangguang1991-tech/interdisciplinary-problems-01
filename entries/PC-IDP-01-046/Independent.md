# Independent polynomial sieve

Yang-Guang Yang / [PC-IDP-01-046](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-046)

## A second certificate for the bounded sieve

The bound in the main argument leaves $1\le a<b<c\le186$. After the primitivity and modulo-seven filters, use the prime $383$. Its totient $382$ exceeds $2c$. If an order $m$ divisible by $383$ occurred, then $\varphi(m)\ge382$ by the prime-power formula for $\varphi$. This contradicts the degree bound. Thus raising to the power $383$ preserves each possible cyclotomic orbit, with multiplicity. Consequently the necessary divisibility
$$
        F(-3)\mid F((-3)^{383})
$$
follows from monic polynomial division. The leading term of even degree dominates the sum of all lower powers in absolute value, so the modulus is positive and greater than one.

The [second sieve](masks.py) uses this modulus for each of the 126,399 primitive triples with distinct residues. It recovers exactly the nine triples in the table. To avoid any assumption that the modular test suffices, it constructs $\Phi_m$ successively by dividing $X^m-1$ by all previously constructed factors indexed by proper divisors. It then divides each survivor by the indicated monic factors over the integers and verifies that the final quotient is one. The order limit 30 used in this last step is sufficient because all nine divisions finish. It is never used to reject a candidate.

Run the following command in this directory with Python 3.12 and assertions enabled. Compare every line with the [factor table and counts](masks.txt).

~~~sh
python -B masks.py
~~~

This calculation checks the finite sieve. The preceding degree bound and the separate realizability argument are essential for the two conclusions of the entry.

[Entry](README.md) / [Full argument](proof.md) / [References](references.md)

# Independent field calculation

Yang-Guang Yang / [PC-IDP-01-086](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-086)

## An independent calculation in dimension 27

Work in the quotient by $X^3+X^2+2$ over $\mathbb F_3$. Its values at $0,1,2$ are $2,1,2$ in the field, so the cubic is irreducible. Encode $(x_0,x_1,x_2)$ by $x_0+3x_1+9x_2$ with digits from zero through two. Multiplication reduces by $X^3=1-X^2$. Use $x+x^3+x^9$ for the trace and $x^{13}$ for the norm. Enumerate the 81 monic centered words from the main argument. Fifteen have weight fourteen.

On each retained support let $L$ have as rows the constant one and the six coefficient functions of $x,x^2$. The trace pairing is nondegenerate, so the row space is exactly the space of allowed phases. Put $M=L\operatorname{diag}(s)$ for the centered sign word restricted to the support. The first moment constraints require $Me=0$ for a phase vector $e$. Direct elimination verifies $\operatorname{rank}L=\operatorname{rank}M=7$ and $ML^{\mathsf T}=0$ in each case. The kernel of $M$ and the row space of $L$ have dimension seven and one contains the other. Thus every feasible phase is equivalent to zero. This checks the phase quotient without choosing any pivot coordinates on the support.

At frequency $(a,y)$ accumulate signed counts $u_0,u_1,u_2$ by the residue of $\operatorname{Tr}(ax^2+yx)$. The sum of the three squared pairwise differences of the counts equals twice the squared modulus of the character sum. Indeed the cross terms in the latter have coefficient $2\cos(2\pi/3)=-1$. For each fixed $a$ orthogonality gives a sum of squared moduli $27\cdot14$. Thus if all values of the doubled norm are zero or 54, precisely fourteen of the 27 outcomes at that $a$ are nonzero. Equivalently the complete histogram consists of $27\cdot13$ zeros and $27\cdot14$ copies of 54. All $15\cdot27^2=10,935$ evaluations are performed.

The passing set is exactly the thirteen pairs $(b,0)$ with norm of $b$ equal to one. Restoring the 27 translations and the $3^6$ phases modulo constants gives $13\cdot27\cdot3^6=255,879$ rays. The rank check proves freeness for the phases, and the unique centering of the cubic proves freeness for translations.

Run the [cubic census](cubic.py) with Python 3.12 and assertions enabled. Compare with the [expected list](cubic.txt).

~~~sh
python -B cubic.py
~~~

[Entry](README.md) / [Full argument](proof.md) / [Sources](references.md)

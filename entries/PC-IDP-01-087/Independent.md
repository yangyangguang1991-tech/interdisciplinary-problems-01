# Independent field calculation

Yang-Guang Yang / [PC-IDP-01-087](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-087)

## A second calculation over a different field model

Use $\mathbb F_3[X]/(1+X+X^2+X^3+X^4)$. A primitive fifth root has Frobenius orbit length four since three has order four modulo five, so this quotient is a field. Label a coefficient vector $(x_0,x_1,x_2,x_3)$ by $\sum_{i=0}^3 3^i x_i$ with digits in $\{0,1,2\}$. Cyclic convolution of length five is valid because $X^5=1$ in the field. Eliminate the fourth power by subtracting its coefficient from each of the first four entries.

The [independent program](rays.py) constructs all $81^2\cdot9\cdot3$ centered words from the displayed quartic formula. It uses the coordinate functions of $x$ and $x^2$ and the constant function as a phase basis. These span the same space as the trace forms because the trace pairing is nondegenerate. Each of the 1,050 supports of size 41 has phase rank nine. Right-to-left elimination selects nine coordinates where restriction is an isomorphism. Adding a unique phase sets those nine coordinates to zero. Stack these nine equations on top of the signed moment equations, which use all products of two basis functions. The resulting kernels have dimensions zero, one and two with counts 1,008, 40 and 2. Enumerating their elements gives 1,146 representatives.

For a primitive cube root $\omega=(-1+\sqrt{-3})/2$, encode twice the phase $\omega^j$ by $(2,0),(-1,1),(-1,-1)$ for $j=0,1,2$. If the signed phase vector has these components $X,Y$ weighted by the sign, and the frequency has components $u,v$, the signed character sum is
$$
 \frac{(Xu-3Yv)+(Xv+Yu)\sqrt{-3}}4,
$$
where juxtaposition denotes a dot product. Its squared modulus times sixteen is the sum of the square of the first integer and three times the square of the second. Each of the two integers has absolute value at most $7\cdot41$ by the triangle inequality, well within the signed 64-bit calculation even after squaring and addition. Test for zero or $16\cdot81$ at all 6,561 frequencies, including those after an earlier failure.

The 7,518,906 exact evaluations leave forty words, all with $b=d=0$ and zero normalized phase. The program checks set equality with the pairs $(a,c)=(z^9,z^{10}+z^{30})$ for $z^{40}=-1$. The second component is in $\mathbb F_3$ since $z^{90}=z^{10}$. Unique centering gives 81 translations. Rank nine gives $3^8$ phases after quotienting by constants. Distinct signs in monic normalization cannot differ by a cube-root phase on their common support, since $-1$ is not a cube root of unity. This gives $40\cdot81\cdot3^8=21,257,640$ rays using the sign reduction of the main argument.

Run the following command with Python 3.12 and NumPy 2.3.5 in this directory. The [expected parameter list](rays.txt) uses the digit convention above.

~~~sh
python -B rays.py
~~~

[Entry](README.md) / [Full argument](proof.md) / [References](references.md)

# Discounted translates and the two boundary strips

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-139](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-139)

## Finite duality

On $\mathbb Z/N\mathbb Z$ fix a symmetric set $S$ of nonzero frequencies. Suppose every probability measure annihilating $S$ has atom at zero at most $A^{-1}$ for some $A>1$. Maximize that atom subject to normalization, zero real and imaginary Fourier coefficients on $S$, and nonnegativity. Uniform measure is feasible, and the feasible simplex section is compact. By finite linear programming duality the optimal value $c\in[1/N,1/A]$ is the constant coefficient of a real polynomial with frequencies in $\{0\}\cup S$ dominating the indicator of zero. Dividing by $c$ gives $\Phi\ge0$ of mean one and $\Phi(0)\ge A$. A sufficient atom estimate follows when the law of a weighted sum of $r$ independent copies has at most $M$ nonzero Fourier coefficients. Inversion bounds its zero atom by $M/N$, while choosing all inputs zero gives a lower bound equal to the $r$th power of the original atom.

## Two finite discounts

At a center appearing first at level $t$, suppose the initial signed coefficient lies between $-1$ and $N$ and subsequent ones are $\Phi(0)-1$. With discount $\beta^{-j}$ and $1<\beta<A$, the sum through $H$ is at least
$$
 \beta^{-t}\left(-1+(A-1)\frac{1-\beta^{-(H-t)}}{\beta-1}\right).
$$
Choose fixed $C$ with $(A-1)(1-\beta^{-C})>\beta-1$. Then only the final $C$ layers can be negative. All coefficients have absolute value $O_N(\beta^{-t}/(1-\beta^{-1}))$ by nonnegativity and mean one. For two such axes with aggregate normalized mass at levels $t,v$ bounded by $C' N_1^{\theta t}N_2^{\theta v}$, set $q_i=N_i^\theta/\beta_i<1$. The sum of absolute negative contributions is at most a constant times
$$
 \frac{q_1^{H-C_1}+q_2^{H-C_2}}{(1-q_1)(1-q_2)}
$$
for large $H$. This is exponential decay at fixed discounts. To bound a central atom by these strips additionally requires a vanishing convolution and a positive central coefficient. Duality alone gives neither.

[Sources and related work](references.md)

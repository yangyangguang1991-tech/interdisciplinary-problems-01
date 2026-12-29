# The positive root of the giant equation

The equation $e^{-c\theta}=(1-\theta)/(1-(1-q)\theta)$ has a unique root in $(0,1)$ exactly for $c>q$.

Express the logarithmic quotient divided by $\theta$ as an integral with a strictly increasing integrand. The conditioning parameters are given below.

## Setting

What cut control transfers a mean-field transition and what can fail at individual vertices? Cut estimates are uniform over partitions but permit exceptional individual vertices.

## Uniqueness and the critical slope

Fix $0<q<1$ and $c\ge0$. The undivided equation always has the root zero. For $0<x<1$, taking logarithms and dividing by $x$ gives the equivalent equation $c=F(x)$, where $F(x)=\int_{1-q}^1(1-sx)^{-1}\,ds$. This function starts at $q$, is strictly increasing because its integrand increases for $s>0$, and diverges at one by the explicit logarithmic primitive. This gives the positive root exactly when $c>q$.

Set $\theta$ equal to this positive root when it exists and zero otherwise. Write $A=q(2-q)/2$ and $B=(1-(1-q)^3)/3$. Integration of the geometric series gives $F(x)=q+Ax+Bx^2+R(x)$ with $0\le R(x)\le qx^3/(1-x)$. For $d=c-q>0$, all nonconstant coefficients are at most $A$, so $d/(A+d)\le\theta\le d/A$. In particular $\theta=d/A+O_q(d^2)$ and substitution yields $\theta=d/A-Bd^2/A^3+O_q(d^3)$.

The conditioning parameters $\rho=q/(1-(1-q)\theta)$ and $a=c/\rho$ satisfy $1-\rho\theta=(1-\theta)/(1-(1-q)\theta)=e^{-a\rho\theta}$. When $\theta>0$, the function $t\mapsto e^{a(t-1)}-t$ is strictly convex and has the two roots $1-\rho\theta$ and one. The smaller is the extinction probability of a Poisson branching process of mean $a$, obtained by iterating the generating function from zero. At $\theta=0$ one has $a\le1$ and extinction is certain.

[Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

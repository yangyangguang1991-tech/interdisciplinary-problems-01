# Derivative bounds for paths of fixed bundles

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-315](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-315)

## Bundle and path identities

For a network on two terminals with private internal vertices, divide separated weights $q^k$ by $q^2$ and connected weights by $q$, retaining all edge factors. The ratio of the reduced connected sum to the reduced separated sum is its effective activity. This follows by gluing to an arbitrary configuration at the terminals and counting the components removed by identification. The connected case removes one component if both external terminals already communicate, and two otherwise. The separated case removes two. The reduced sums are polynomials with positive constant terms for a connected network, so replacement extends to zero.

A bundle of $m$ parallel edges of activity $v>0$ has effective activity $(1+v)^m-1$, by summing all nonempty subsets. For a chain of effective edges of reciprocal activities $x_i$, all edges present give connection. Omitting $j\ge1$ edges gives $j+1$ components and reduced exponent $j-1$, so the reciprocal effective activity is
$$
 X(q)=\frac{\prod_i(1+q x_i)-1}{q}=\sum_{j\ge1}e_j(x)q^{j-1}.
$$
Here $e_j$ is the elementary symmetric polynomial and $X(0)=\sum_i x_i$.

## The derivative of a series chain

For fixed positive $x_i$ all coefficients of $X$ are nonnegative, so $X'\ge0$. In $X^2$ the coefficient of $q^{j-2}$ includes a contribution $(2^j-2)e_j$ from all ways of splitting a $j$-element subset into two ordered nonempty disjoint parts. The remaining products have nonnegative coefficients. Since $2^j-2\ge2(j-1)$ for $j\ge2$, this proves $2X'\le X^2$ coefficientwise. Equivalently for joining subchains $X,Y$, the reciprocal is $Z=X+Y+qXY$. The inequalities on $X,Y$ imply $Z'\ge0$ and
$$
 Z^2-2Z'\ge qXY(X+Y)+q^2X^2Y^2\ge0.
$$
The argument covers constant parallel bundles as the individual segments.

The inequalities are valid at zero by polynomial evaluation. For a single segment $X$ is constant. For two segments $2X'=2x_1x_2\le(x_1+x_2)^2$, illustrating the disjoint-subset count. A varying segment activity would introduce additional chain-rule terms unless its own reciprocal satisfies the same bounds.

[Sources and related work](references.md)

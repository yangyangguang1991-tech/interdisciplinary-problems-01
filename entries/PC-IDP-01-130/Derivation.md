# An angular criterion for Newtonian saturation

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-130](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-130)

## A sufficient reflection condition

Let $u(x)=|x|_2^{-1}v(x/|x|_2)$ for $x\ne0$, with continuous $v$ on the sphere. Suppose for each unit normal $n$ from a dense subset of the sphere the section through the origin satisfies
$$
 u(y+tn)=u(y-tn)\qquad(y\perp n,\ t\in\mathbb R,\ |y|+|t|>0).
$$
For each such $n$ substitute $t=x\cdot n$ and $y=x-tn$. This is invariance under the orthogonal reflection $x\mapsto x-2(x\cdot n)n$. By continuity the equality extends to every normal. For any two distinct unit vectors $x,z$ take $n=(x-z)/|x-z|_2$. Then $2x\cdot n=|x-z|_2$, so the reflection sends $x$ to $z$. Thus $v$ is constant and $u=c/|x|_2$.

A weaker local condition suffices at differentiability points if $v$ is $C^1$. Vanishing of $\partial_n u(y)$ on each such plane extends to all planes by approximating $n$ and projecting $y$ onto the approximating planes. These directions exhaust the tangent plane at every point of the sphere. The tangential gradient vanishes everywhere, forcing constancy by path connectedness. Coordinate reflections alone fail even for $v(\theta)=1+\sum_i\theta_i^4$, which is invariant under signed permutations and takes distinct values at an axis and the normalized diagonal. Neither the dense reflection condition nor its normal derivative version has been deduced here from saturation. This remains a conditional route.

[Sources and related work](references.md)

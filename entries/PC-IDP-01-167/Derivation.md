# A high-noise crossing for symmetric Tsallis information

**PC-IDP-01-167** / Yang-Guang Yang

## Local comparison and the sign of the displacement

On the uniform sign cube let $T_\rho$ independently flip each sign with probability $(1-\rho)/2$. For $q>3$ put
$$
 K(t)=\frac{(1+t)^q+(1-t)^q-2}{2q(q-1)},\qquad
 J(f)=\mathbb E K(T_\rho f)-K(\mathbb E f).
$$
Let $D=x_1$ and $A=(1+x_1+x_2-x_1x_2)/2$. Coordinate permutations, input sign changes and a global sign change preserve $J$, since the channel commutes with the input symmetries and $K$ is even. Write $a=q-2$ and $B(t)=K''(t)=((1+t)^a+(1-t)^a)/2$.

For $D$, the noisy value is $\rho x_1$. For $A$, subtract its mean $1/2$. The centered value is $\rho(x_1+x_2)/2-\rho^2x_1x_2/2$, taking $\rho-\rho^2/2,-\rho-\rho^2/2,\rho^2/2$ with probabilities $1/4,1/4,1/2$. Its second, third and fourth moments are $\rho^2/2+\rho^4/4,-3\rho^4/4,\rho^4/2+O(\rho^6)$. Both expectations are even analytic functions of $\rho$ for small $\rho$ and $q$ near the crossing, since replacing both signs by their negatives reverses $\rho$ in the formula. Taylor expansion about each mean gives
$$
\begin{aligned}
 J(A)-J(D)&=\rho^2 H(a)+\rho^4 L(a)+O(\rho^6),\\
 H(a)&=((3/2)^a+(1/2)^a-4)/8,\\
 L(a)&=(B(1/2)-B'(1/2))/8+(B''(1/2)-2B''(0))/48.
\end{aligned}
$$
Here the slopes on $B$ are derivatives in its argument. The sum of powers is strictly convex, has positive derivative at one because $(3/2)^3>2$, and takes $7/2$ and $41/8$ at three and four. Thus it equals four at a unique $a_*\in(3,4)$ for $a>1$, with $H'(a_*)>0$.

At this root $B(1/2)=2$ and $B'(1/2)>3$ since $a_*>3$ and $(3/2)^{a_*-1}-(1/2)^{a_*-1}>2$. Moreover $B''(1/2)/B''(0)<(9/4+1/2)/2<2$. Both summands of $L(a_*)$ are strictly negative. Dividing by $\rho^2$ and applying the analytic implicit function theorem in $\rho^2$ gives
$$
 Q(|\rho|)=2+a_*-\frac{L(a_*)}{H'(a_*)}\rho^2+O(\rho^4).
$$
This proves the limiting crossing and the positive displacement for the two specified orbits. A classification of all functions would require an additional argument.

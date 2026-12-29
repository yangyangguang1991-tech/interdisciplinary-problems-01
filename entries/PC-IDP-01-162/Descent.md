# A finite descent test on exceptional matching curves

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-162](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-162)

## Criterion for two free slopes

For a fixed labeled pattern let $s,t$ denote its two rational slopes. Suppose elimination of the linear position equations has isolated an irreducible exceptional component $F(s,t)=0$ over $\mathbb Q$. Assume the feasibility test at any fixed rational pair of slopes is decidable. There is a finite decision on this component if there exist rational functions $U,V,W$ with nonzero denominators modulo $F$, with $U,V$ nonzero modulo $F$, satisfying
$$
 U^4+V^4=W^2 \qquad\text{in }\operatorname{Frac}(\mathbb Q[s,t]/(F)).
$$
One can verify the hypothesis by clearing denominators and testing polynomial division. These identities need only hold modulo $F$. A search over triples of rational functions in increasing degree and coefficient height terminates on any component satisfying the criterion.

## Descent

We use Fermat's classical descent, as in [Conrad, Proofs by Descent, Section 3](https://kconrad.math.uconn.edu/ross2007/descent.pdf#page=5). Suppose $u^4+v^4=w^2$ for rational nonzero $u,v$. Scaling $(u,v,w)$ by $(D,D,D^2)$ with a common denominator $D$ gives integers. Take absolute values and minimize positive $w$. A common prime of $u,v$ would divide $w$ twice, allowing descent by division, so $u,v$ are coprime. Exactly one is odd by reduction modulo four. Name it $u$.

The primitive right triangle with legs $u^2,v^2$ gives coprime $m>n>0$ of opposite parity with $u^2=m^2-n^2$, $v^2=2mn$, $w=m^2+n^2$. Indeed $(w+u^2)/2$ and $(w-u^2)/2$ are coprime positive integers with product $(v^2/2)^2$ and hence squares. Reduction modulo four makes $m$ odd. Since $m$ and $2n$ are coprime, $m=r^2$, $n=2d^2$.

The second primitive triangle has legs $u,n$ and hypotenuse $m$. A common prime of the legs would divide $m$ and $n$, impossible. The same parametrization gives $n=2ab$, $m=a^2+b^2$ with $a,b$ coprime and positive. Thus $ab=d^2$, so $a=x^2$, $b=y^2$. Now $x^4+y^4=r^2$ and $0<r\le m<w$, contradicting minimality.

## Recovering all candidates, including poles

Let $H$ be the product of all three denominators and both numerators of $U,V$. As $F$ is irreducible, $F\nmid H$. Any rational point of $F$ off $H=0$ would specialize to the impossible rational solution in the descent. Hence every allowable parameter pair lies in the finite intersection $F=H=0$. A constant nonzero $H$ ends the test immediately. Otherwise choose a rational linear change so both leading coefficients in the second variable are nonzero constants. This is possible by choosing a direction where neither highest homogeneous part vanishes. The resultant in that variable is nonzero by coprimality. List its rational roots by clearing denominators and applying the rational-root test, handling zero separately. At each root compute the univariate gcd of the specialized polynomials, list its rational roots, and invert the change of variables. Run the original fixed-slope test on all resulting pairs, including poles of the auxiliary functions. This last check prevents extraneous resultant roots or cleared denominators from yielding false feasibility.

For example the affine curve $t^2=1+s^4$ has the certificate $(U,V,W)=(1,s,t)$. It is irreducible even over the algebraic closure since $1+s^4$ has simple zeros and cannot be a rational square. Its two rational affine points are $(0,\pm1)$. Both survive every local solvability test on the curve. More generally $t^2=1+s^{4k}$ for integer $k\ge1$ admits $(1,s^k,t)$ and the same conclusion. These examples illustrate the decision criterion only. No claim is made that this certificate occurs on any particular rank locus. The general arity-thirty-six classification remains open here.

[Sources and related work](references.md)

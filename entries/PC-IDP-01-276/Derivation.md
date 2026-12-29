# No cancellation in the first crossing term

**PC-IDP-01-276** / Yang-Guang Yang

## The first term after reversing the large activities

Let $W,S,I$ be disjoint edge classes whose union is the edge set of a finite graph. Use activities $u_e$ on $W$, $1/u_e$ on $S$ and fixed positive $v_e$ on $I$. Fix $0<q<1$ and two terminal pairs. A crossing means that the two unordered pairs of endpoint components coincide and have size two. Suppose at least one crossing exists, deletion of any single edge of $W$ destroys every crossing, and contraction of any single edge of $S$ destroys every crossing, with endpoints carried along by contraction.

For any event $B$ let $Z(B)$ sum $q^{k(A)}$ times the product of present activities over $A\in B$. Multiply each such mass by $\prod_{e\in S}u_e$ and denote the result by $\widehat Z(B)$. In the term of $A$ precisely the small variables indexed by $(A\cap W)\cup(S\setminus A)$ occur, with exponent one. This representation applies also to the full sum $\widehat Z$.

If a crossing missed an edge of $W$ it would survive its deletion. If it contained an edge of $S$ it would survive its contraction, since contracting a present edge preserves the endpoint partition. Hence every crossing has exactly $W$ as its exterior present set. Writing $J$ for the crossing event gives
$$
 \widehat Z(J)=\left(\prod_{e\in W\cup S}u_e\right)
 \sum_{\substack{B\subseteq I\\ W\cup B\in J}}
      q^{k(W\cup B)}\prod_{e\in B} v_e .
$$
The sum is positive by the witness assumption. The constant term of $\widehat Z$ in the small variables is $\sum_{B\subseteq I}q^{k(S\cup B)}\prod_{e\in B}v_e>0$, including $B=\varnothing$. After division of $\widehat Z(J)\widehat Z$ by the displayed monomial the constant coefficient is the product of these two sums. This proves positivity and the precise exponent one at each coordinate. An analogous assertion about a signed covariance numerator would require controlling cancellations separately.

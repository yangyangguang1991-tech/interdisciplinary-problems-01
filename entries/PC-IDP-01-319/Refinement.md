# A larger activity box and an eight-digit refinement

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-319](README.md) / [Argument](proof.md) / [Sources](references.md)

The same rational point and the same derivative certificate give a larger box and a narrower bracket. Use the locally normalized determinant difference $P$, the reference point $(c_1,\ldots,c_5,q_0)$ and the relative coordinates $(x,y)$ from the local maximum proof. Then the transition has a unique maximizer on the closed box $\|x\|_\infty\le 10^{-11}$. This maximizer has $\|x\|_2<4\cdot10^{-43}$ and its transition value satisfies
$$
 N<10^{58}q_{\rm loc}<N+1.
$$

$$
 N=112075547213831378495218471069196803495334553395661681 .
$$
This is the same maximum as on the smaller box. Nothing is asserted about larger perturbations.

To check the enlarged box, its distance from the coarse center is at most $(10^{-11}+10^{-14})/(1-10^{-14})<10^{-10}$ in relative coordinates. Thus each of its fixed activity vectors has a single transition. Set $a=3\cdot10^{-54}$ and allow $|y|\le a$. For $0\le u\le10^{-11}$, the binomial theorem gives
$$
 (1+u)^{44}-1\le\sum_{j\ge1}(44u)^j
 =44u/(1-44u)\le45u .
$$
The absolute center weights of the two products, summed before subtraction and divided by the reference normalization, total one. The activity multiplicities in a product are at most two and the cluster-parameter multiplicity is at most fourteen. Therefore each entry of $P_{xx}$ changes from its center value by at most $4\cdot45\cdot10^{-11}$. Multiplying by fifteen bounds the operator norm change by $2.7\cdot10^{-8}$. The center certificate gives $P_{xx}\succeq10^{-8}I$ throughout the enlarged box. Likewise $P_y>3\cdot10^{-7}$ since the change is at most $14\cdot45\cdot10^{-11}$. At $x=0$ this last estimate improves to $P_y(0,y)>3.9\cdot10^{-7}$ by replacing $10^{-11}$ with $a$. Also
$$
 \|P_x(0,y)\|_2\le\sqrt{15}\,(10^{-60}+2\cdot45a)<2\cdot10^{-51}.
$$

For each $y$, strict convexity gives a unique minimizer, and Taylor's inequality gives
$$
 P(x,y)\ge P(0,y)-2\cdot10^{-51}\|x\|_2
                 +5\cdot10^{-9}\|x\|_2^2 .
$$
The strict gradient estimate shows that this minimizer has norm below $4\cdot10^{-43}$, and the possible decrease from $P(0,y)$ is at most $2\cdot10^{-94}$. At $y=\pm a$ the center values have the respective signs and magnitude greater than $1.7\cdot10^{-61}$ since $|P(0,0)|<10^{-60}$. The same signs hold for the minima. Their value is continuous and strictly increasing in $y$ by compactness and the uniform lower bound on $P_y$. At its unique zero only the minimizer attains the corresponding transition. Every other vector has positive $P$ there and has already crossed its unique transition. This proves the optimization claim, including the boundary. Finally $10^{58}q_0=N+0.56$ exactly, and $10^{58}q_0a<0.34$ by the given integer numerator. Both endpoints lie strictly between $N$ and $N+1$.

### Reproduction

Run `python Thresholds.py` with Python 3.11 or newer and assertions enabled. The script computes the four rows by transitive closure on all base edge sets. For each group-count vector and component exponent, it retains the masks before summing coefficients. The number of masks containing an edge gives its relative first derivative after weighting. For two distinct edges, the number containing both gives the mixed derivative. Pure second derivatives of each separate row vanish by multiaffinity. The script differentiates the two products, then checks positivity of the shifted Hessian by exact fraction-free elimination and verifies the endpoint inequalities with integer arithmetic.

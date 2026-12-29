# Coupling the four projected heights in a six-label test

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-143](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-143)

## Matching equations on common labels

For six labels a perfect matching has $5\cdot3\cdot1=15$ possibilities, by matching the least unused label. If two perfect matchings are imposed, retain both edges in case of coincidence. Their union is a disjoint union of alternating even cycles, including cycles of length two. For prescribed oriented increments $d_{ij}=-d_{ji}$ the equations $x_j-x_i=d_{ij}$ are consistent precisely when the signed sum around each cycle is zero. Necessity follows by telescoping. For sufficiency choose one base value per component and propagate along all but the closing edge. The cycle sum enforces that last edge. Increments depending linearly on common parameters thus yield exact linear closure equations in those parameters.

## Rectangular consistency

Suppose four projected lists are indexed by $(e,f)\in\{0,1\}^2$ with heights $Y_{ef}$. For a common label with abscissa $x_i$, projected values $z_{ief}=x_i-\lambda Y_{ef}$ must satisfy $z_{ief}+\lambda Y_{ef}=z_{i00}+\lambda Y_{00}$ at every corner. Conversely these equalities recover one $x_i$. If a translation pairs labels from corners $(e,f)$ and $(g,h)$ at equal projected value it contributes the signed increment $\lambda(Y_{gh}-Y_{ef})$. Stack every such constraint before testing cycles. For fixed $\lambda$ this is linear. A variable $\lambda$ requires its own proportionality conditions if the $Y$ are variables too.

Two matching colors require at most $15^2$ matching pairs on named labels before assigning orientations and corners. Independent relabeling of corners would change which equations telescope. For example constraints $x_2-x_1=1$ and $x_2-x_1=2$ each admit a solution separately, while their two-edge cycle has nonzero sum. The closure procedure tests a specified matching system. A complete exclusion at arity twenty-four still requires all admissible corner assignments and the upstream reduction to these equations.

[Sources and related work](references.md)

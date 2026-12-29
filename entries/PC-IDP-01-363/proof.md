# A row estimate uniform over partitions

The sum over rows of the Euclidean lengths of the block-sum discrepancy vectors is at most $4\sqrt3$ times the cut discrepancy.

Random signs on the columns and a fourth-moment bound give a lower estimate for the expected absolute row sum. Maximize over row signs.

## Setting

What cut control transfers a mean-field transition and what can fail at individual vertices? Cut estimates are uniform over partitions but permit exceptional individual vertices.

## A bound for the total row error

For a partition into blocks $A$ put $v_{iA}=\sum_{j\in A}D_{ij}$ and $\Delta=\max_{S,T}|\sum_{i\in S,j\in T}D_{ij}|$. With independent symmetric signs $\epsilon_A$ let $Y_i=\sum_Av_{iA}\epsilon_A$. Expansion gives $\mathbb E Y_i^2=\|v_i\|_2^2$ and $\mathbb E Y_i^4=3\|v_i\|_2^4-2\sum_Av_{iA}^4$. By Holder's inequality $\mathbb E|Y_i|^2\le(\mathbb E|Y_i|)^{2/3}(\mathbb E|Y_i|^4)^{1/3}$. Hence $\|v_i\|_2\le\sqrt3\,\mathbb E|Y_i|$, including zero rows.

Choose each row sign according to the realized $Y_i$ and use the same block signs on columns for every row. The signed bilinear form is $\sum_i |Y_i|$. Splitting the two sign sets into four rectangles bounds it by $4\Delta$. Summing and averaging gives $\sum_i\|v_i\|_2\le4\sqrt3\Delta$. In particular at most $4\sqrt3\Delta/\epsilon$ rows can have discrepancy exceeding $\epsilon$ into any one or more blocks of this partition. This upper bound holds for each partition separately.

[Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

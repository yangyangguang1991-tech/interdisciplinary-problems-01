# Exponential concentration for truncated sizes

Changing one edge alters the vertex count in components of a fixed size $k$ by at most $2k$.

For independent edge revelation the conditional variance is at most $4k^2p_e(1-p_e)$ per edge. The sum is linear in the number of vertices at bounded mean degree.

## Setting

What cut control transfers a mean-field transition and what can fail at individual vertices? Cut estimates are uniform over partitions but permit exceptional individual vertices.

## Changing one edge and exposing the graph

Write $N_k$ for the number of vertices in components of size $k$. Adding an edge inside a component does not change $N_k$. Merging sizes $r,s$ changes it by $(r+s){\bf1}_{r+s=k}-r{\bf1}_{r=k}-s{\bf1}_{s=k}$. A positive term excludes either negative term. Thus the absolute change is at most $2k$, with equality when two size-$k$ components merge. Deletion reverses these possibilities. A restriction to one vertex class obeys the same bound. For a statistic counting rooted types of order at most $K$, internal changes can affect up to $K$ vertices, and a merge can affect at most $2K$.

Now expose independent Bernoulli edge variables of probabilities $p_e$ with $\sum_e p_e\le Cn$. Couple the remaining variables identically in the two branches of the current exposure. The Doob increment is $Y=(X_e-p_e)(g_1-g_0)$, where the conditional expectations in the two branches satisfy $|g_1-g_0|\le 2K$. The conditional variance is at most $4K^2p_e(1-p_e)$. For $|t|\le1/(2K)$, use $e^u\le1+u+2u^2$ on $[-1,1]$ and conditional centering to bound the conditional moment by $\exp(8t^2K^2p_e)$. Multiplication and exponential Markov give a two-sided deviation bound $2\exp((-t\epsilon+8t^2K^2C)n)$ at tolerance $\epsilon n$. Taking $t>0$ sufficiently small proves exponential concentration. This direct exposure argument assumes independent edges.

[Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

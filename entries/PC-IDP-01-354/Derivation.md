# Exponential concentration for truncated sizes

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-354](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-354)

## An explicit tail bound at changing cutoffs

Suppose a vertex statistic changes by at most $2K$ per edge flip on a graph with independent Bernoulli edge probabilities $p_e$. Exposing a single edge changes the conditional expectation by $(X_e-p_e)(g_1-g_0)$, where $|g_1-g_0|\le2K$ by identical coupling of the remaining edges. Thus a variance budget is $V=4K^2\sum_e p_e(1-p_e)$. The centered exponential moment at either sign of $0<t\le1/(2K)$ is at most $e^{2t^2V}$ by conditional Taylor expansion, since $e^u\le1+u+2u^2$ for $|u|\le1$. At deviation $s>0$, take $t=\min(s/(4V),1/(2K))$. Then $2t^2V\le ts/2$ and the two-sided probability is at most $2\exp(-\min(s^2/(8V),s/(4K)))$. If $V=0$ the statistic is deterministic. This version allows a cutoff that varies with graph size whenever the exponent still diverges.

[Complete argument](proof.md) / [Sources and related work](references.md) / [Related study PC-IDP-01-A015](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015)

# Why the support must retain reachability

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-294](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-294)

Use probes $AB,CD$ and take just the two ordinary edges $AC,BD$, both designated weak. The support consisting of both ordinary edges is minimal for a common cycle. Opening both gives an exact crossing, yet neither test can ever succeed. Consequently $p>0$, $c=0$ and $R=1$. The leading crossing term is positive and the entire covariance numerator vanishes. Thus the quantitative covariance conclusion requires reachability in addition to the common circuit condition.

In a support retained for the quantitative comparison, suppose both tests are reachable and every designated operation destroys all common circuits. Write $x_J$ for the product of the retained weak weights and inverted strong weights. In the normalized crossing polynomial $P$, each crossing uses every weak edge and avoids every strong edge. Its partner can take exactly the strong edges, so the coefficient of $x_J$ is at least $q^{2m}a^{2m}$. In the normalized covariance numerator $N$, setting any retained exterior variable to zero removes every common circuit, so the covariance is zero on that coordinate face by block factorization. Hence $N$ is also divisible by $x_J$.

For positive exterior parameters, the essential comparison under the finite core hypotheses gives
$$
 \frac NP=\frac{1-R}{1-q}\ge\frac{1-|R|}{1-q}
 \ge q^m\prod_{e\text{ nonweak}}\frac{z_e}{1+z_e}
 \ge q^m(qa/2)^m .
$$
Reachability is used in the second inequality. Divide both polynomials by $x_J$ before passing to the common origin. The denominator there is positive, so the leading coefficient in $N$ is at least $q^{4m}a^{3m}/2^m$. Multiplication by $(q^5/4)^{m+1}\le1$ is permissible. If a weak deletion keeps the circuit but destroys reachability then a separate linear joint-event argument is required.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `ten-vertices/` run `python -B replay45.py`. In `eleven-vertices/` run `python -B replay46.py`. These high-cost enumerations each require 64-bit little-endian Python, PowerShell 7 with .NET 8 or later and permission for Add-Type. Compare with `observed.txt` in each directory. The smaller core base uses `python -B run.py --full` in `interfaces/` with NumPy, the same PowerShell requirements and temporary space for binary tables.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

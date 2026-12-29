# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-196](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-196)

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. Run `python -B run.py test-02` for the probe-deleted example. The driver takes `test-02/check.py` as input. In `interfaces/`, `python -B run.py` also checks `attenuation39.py` with NumPy. The finite chain computation tests the stated input only.

The deleted probes leave fifteen ordinary edge indicators, so one block uses $2^{15}$ open sets. The short chains test composition at finitely many lengths. The uniform assertion requires induction on the exact gluing identity.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

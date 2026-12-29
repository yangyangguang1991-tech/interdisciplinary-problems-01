# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-195](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-195)

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. Run `python -B run.py test-02` for the probe-deleted example. The driver takes `test-02/check.py` as input. In `interfaces/`, `python -B run.py` also checks `attenuation39.py` with NumPy. The finite chain computation tests the stated input only.

The attenuation check separates the normalized bound from the raw factor $1/K$. In particular a computation at a fixed number of copies cannot imply a uniform estimate in the length.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

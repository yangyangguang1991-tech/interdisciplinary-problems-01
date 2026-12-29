# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-247](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-247)

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. Run `python -B run.py test-08` and `python -B run.py test-09` for the identities and graph pairs. The local inputs are `test-08/check.py` and `test-09/check.py`. Compare `test-08/observed.txt` and `test-09/observed.txt` respectively. These sample calculations impose no sign condition off their finite lists.

The seeded graph sampler draws two graphs on every iteration, replacing the second by the first at indices divisible by four. There are fifteen such indices from 0 through 59 and five cluster values, hence 75 deliberate self-pairs. The other 225 are independently drawn pairs and need not be different. The four classes defined by positive crossing and the order of the two marginals have respective counts $113,33,102,52$ for $(0,0),(0,1),(1,0),(1,1)$.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)

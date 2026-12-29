# Rigidity from a single support

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-091 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Quantum information |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Statement and scope

An equality state sharing one labeled support with a member of the trace family belongs to that family. The support need not determine the ray.

## Argument and limitations

At the given support the sign polynomial is fixed. A phase moment condition, followed by elimination in balanced ternary digits or the small-field rank certificate, leaves only quadratic and linear trace phases. The conclusion is membership of the family, without uniqueness of the ray.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
All nine quadratic bases have five equally probable outcomes.
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Rigidity from a single support*, [PC-IDP-01-091](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-091), v1.0.0. Associated study [ PC-IDP-01-A004 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

The complete measurement family is the finite-field construction. Distinguish a ray and its orbit from a normalized representative. A complete search under a reflection assumption cannot certify exhaustion without that assumption.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Local calculation

Run **python -B phase_rank.py** from this directory with Python 3.11 or newer. Compare the [program](phase_rank.py) with its [recorded output](phase_rank.txt). This is the study calculation for phase rank.

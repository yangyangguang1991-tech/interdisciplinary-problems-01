# Excluding two-coordinate global minima

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-089 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Quantum information |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Statement and scope

For odd prime powers $q\ge7$ the proposed global entropy minimum cannot have support two in a standard basis.

## Argument and limitations

For extension fields compare a difference of coset states, using the explicit equality state at order nine. At large primes compare the Haar average. The remaining five primes have a four-coordinate competitor with an exact interval certificate.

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

Yang-Guang Yang, *Excluding two-coordinate global minima*, [PC-IDP-01-089](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-089), v1.0.0. Associated study [ PC-IDP-01-A004 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

The complete measurement family is the finite-field construction. Distinguish a ray and its orbit from a normalized representative. A complete search under a reflection assumption cannot certify exhaustion without that assumption.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Local calculation

Run **python -B four_site.py** from this directory with Python 3.11 or newer. Compare the [program](four_site.py) with its [recorded output](four_site.txt). This is the study calculation for four site.

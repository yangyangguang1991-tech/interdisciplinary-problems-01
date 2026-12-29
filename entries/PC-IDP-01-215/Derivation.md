# Formal statements and evidence of proof

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-215](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-215)

## Statement

The statement patches in submissions 295169, 294634 and 285790 do not certify a completed formal proof of the unrestricted connectivity assertion.



## Separating a statement patch from a proof
An interface declaration of a proposition $P$ can be sufficient to type-check a consequence $P\Rightarrow Q$ while providing no closed proof of $P$. To establish $Q$ without this premise, one must inspect the specific declaration body and the assumptions of its transitive dependencies. In particular, an admitted witness would allow the same workflow even for an arbitrary false proposition. The scope of this observation is the cited statement patches. It gives no verdict on unrelated later proof terms.

## Dependence on the inputs

A declaration with an admitted proof establishes that the statement can be recorded with the given types. It supplies no derivation of the proposition. The three patch identifiers determine which declarations are under discussion. A later replacement would require a new check of the proof body and its dependencies.

## Derivation for the stated claim

For a formal declaration of type $P$, the typing of $P$ and the construction of a term of type $P$ are distinct checks. If the submitted body is a placeholder admitting any proposition, the same mechanism types a declaration of falsehood. Replacing it requires a proof term and a check of its transitive axiom dependencies. Thus a patch exhibiting only a statement can fix the precise problem formulation but supplies no proof of the instance. The conclusion concerns the three specified patches only.


[Sources and related work](references.md)

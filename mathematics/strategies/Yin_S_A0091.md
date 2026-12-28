---
author: Yin
---

# Central extension of the rank of a simple complete regular ring

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Test whether the central spectral data of a complete regular ring have the same extension properties as the data of its ground field, in all characteristics. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Every polynomial rank on the center extends uniquely, and the complete regular extension is compatible with every tower of fields. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0089](Yin_S_A0089.md#route) | Derived directly from completed parent step Yin_S_A0089 under umbrella root Yin_S_A0050. |
| feedback | [S90](Yin_S_A0090.md#route) | The single-group application needs a theorem that can be iterated over fields of definition. |
| feedback | [S81](Yin_S_A0081.md#route) | Test the combination of two ranks over a common subring when one side has been completed. |

## Breakthrough Target and Mechanism

[Jaikin-Zapirain and López-Álvarez, Question 1](../audits/literature/JL20/readme.md#the-extension-question) asks for extension and uniqueness on a central polynomial ring.
[Jaikin-Zapirain, Question 8.7](../audits/literature/JZ19b/readme.md#two-questions-on-scalar-extension) singles out its generic point.
Try to retain the increasing and decreasing subspaces of [C1015](../claims/Yin_C_A1015_v1.md#a-pencil-on-arbitrary-left-modules) in a regular ring without any involution.
A single endomorphism should then decide the comparison.
[Density of simply matricial elements](../audits/literature/BS24/Yin_U001.md#bs24-u001) becomes available at exactly this stage.

## Central Obstruction and Key Open Points

Individual approximation gives no joint approximation of the coefficients.
Completeness of the original ring need not survive a change of fields.
An auxiliary completion may introduce new central elements and create more than one extension at the next variable.
A purely inseparable extension can also destroy regularity in a tensor product over a proper subfield of the center.

## Next Discriminating Step and Decision Conditions

[L154](../ledger/Yin_L_A0154_v1.md) gives the answers to the two questions, the proof of the center assertion and the universal extension to arbitrary fields.
[S90](Yin_S_A0090.md#route) applies the comparison to individual tracial ranks.
The result for field extensions uses the full center.
It does not classify ranks after adjoining several commuting variables with arbitrary joint relations.

## Evidence Pointers

[JL21](../audits/literature/JL21/readme.md#comparison-for-field-extensions) provides an extension for general fields.
The issue here is rigidity of all competing ranks.

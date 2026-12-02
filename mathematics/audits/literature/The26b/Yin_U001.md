---
author: Yin
---

# The26b-U001: Local normal-domain and valuation interfaces

## Source and inspection

[Source and edition notes](readme.md).

Source edition: Official Stacks Project stable-tag online passages, read 2026-09-11; no pinned whole-project revision or downloaded artifact was recorded for these passages.

Passages: Tags 034X,00PD,00GY at their original displayed numbers and exact use below.

Inspection: Original 2026-09-11 statements/applicability and specified proof interfaces read; underlying Krull-Akizuki and regular-local foundations were not re-audited.


<a id="the26b-u001"></a>
<a id="local-valuation-interface"></a>
## Original selected source reading

Date and reader: 2026-09-11, the coordinating agent.
Scope: exact source statements and applicability for [Yin_C_F0090](../../../claims/Yin_C_F0090_v1.md#yin_c_f0090), not a full source-proof audit.
The source is the continuously updated public Stacks Project; [references.bib](../../../literature/references.bib) owns its bibliographic identity.
Stable tags identify the passages; displayed numbers may change.
No downloaded artifact or pinned whole-project revision is claimed.

- [Tag 034X, Lemma 10.120.17](https://stacks.math.columbia.edu/tag/034X): a Noetherian normal domain of dimension at most one has discrete valuation local rings at its nonzero maximal ideals.
  Statement and relevant proof interface read; the field exception is retained.
- [Tag 00PD, Lemma 10.119.7](https://stacks.math.columbia.edu/tag/00PD): a Noetherian normal local domain of dimension one is a discrete valuation ring.
  The inspected statement/proof supplies unit-times-uniformizer factorization and the valuation on the fraction field.
  Yin_C_F0090 uses its negative-valuation case.
  Underlying Krull-Akizuki and regular-local results were not re-audited.
- [Tag 00GY, Lemma 10.37.5](https://stacks.math.columbia.edu/tag/00GY): localization preserves normality; its short denominator-clearing proof was read.
  The applications localize at complements of prime ideals and never invert zero.

These established inputs are accepted at the stated scope.
Yin_C_F0090 separately proves the essential-bound and positive-denominator steps; those conclusions are not attributed to The26b.
Normal domain and discrete valuation are abstract-ring notions here.
The whole ring may be a field under tag 034X, and Yin_C_F0090 handles that case through complex-valued evaluation.


<a id="finite-extension-valuation"></a>
## Valuation extension with the base normalization

The official online statements and displayed proofs of [Tag 00IA, Lemma 10.50.2](https://stacks.math.columbia.edu/tag/00IA), and [Tag 0ASH, Lemma 15.125.2](https://stacks.math.columbia.edu/tag/0ASH), were read on 2 December 2026.
No pinned whole-project revision is asserted for this online reading.

Tag 00IA supplies a valuation ring with the specified ambient fraction field dominating any given local subring.
Apply it to the valuation ring \(\mathcal O_v\) of a discrete valuation v on K, viewed inside a finite algebraic extension L/K.
The resulting valuation ring V has fraction field L and \(V\cap K=\mathcal O_v\).
Indeed, if \(x\in K\setminus\mathcal O_v\), then \(x^{-1}\) lies in the maximal ideal of \(\mathcal O_v\), hence in that of V, so x cannot belong to V.
The displayed proof uses a maximal dominating local ring, with Zorn's lemma and the standard lying-over theorem; those foundational inputs were accepted, not separately re-audited.

Tag 0ASH gives finite index of the base value group in the extension value group for any finite fraction-field extension, without assuming separability.
Its full displayed linear-independence proof was read.
When the base value group is \(\mathbb Z\), this identifies the larger ordered value group with a subgroup of \(\mathbb Q\) extending the original integer normalization: for a value \(\gamma\), choose a positive integer m with \(m\gamma\in\mathbb Z\) and send it to \((m\gamma)/m\).
Finite index guarantees such m, and torsion-freeness of an ordered group makes the definition independent of m and order preserving.

Consequently every discrete valuation v of K admits an extension \(w:L^\times\to\mathbb Q\) with \(w|_{K^\times}=v\) for every finite algebraic L/K.
These source statements are accepted only for this existence and normalization interface.
No uniqueness, unramifiedness, equality in the fundamental inequality, or separability assertion is used.
The derived height identities and their actual group application require the separate project argument.
This bounded source reading is not an independent review of that argument or of the Stacks Project foundations.

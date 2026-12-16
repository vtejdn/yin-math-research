---
author: Yin
---

# Effective Pi-0-1 compactness, determinant versus sofic radicals, and Turing-complexity separation

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Compare the recursion-theoretic complexity of the determinant marked-group locus $\mathcal G_{\mathrm{det}}(F_d)$ against the sofic marked-group locus $\mathcal G_{\mathrm{sof}}(F_d)$ via effective $\Pi^0_1$ compactness and the enumerability of quotient radicals on finitely presented groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | none (completed via C495 separation of the sofic and determinant radicals on finite presentations) |

## Current question and mechanism

For a finite set \(R\) of relations in a free group, this route compares the intersection of kernels of homomorphisms killing \(R\) into groups satisfying Lück's integral determinant bound against the corresponding intersection for homomorphisms into sofic groups.
The [finite tests and radical comparison in C466](../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) establish that membership in the determinant radical on pairs of finite relator lists and words is computably enumerable, and prove that equality of the determinant and sofic radicals across all finite presentations is equivalent to the converse implication in [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract).

## Verified inputs and earlier Nielsen-group reductions

The [layered permutation models of L101](../ledger/Yin_L_A0101_v1.md#why-this-leaves-soundness-open) realized the forward passage from a finite witness to word-detecting permutation approximations while leaving whole-orbit soundness and the [computable model-size equivalence of C466](../claims/Yin_C_A0466_v1.md#statement) open.
Before the finite-coloring resolution below, intermediate investigations examined the [existential Nielsen quotient of C483](../claims/Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient), which satisfies \(D\) at every rank with coordinate image \(K\) and central quotient \(K/Z(K)\) admitting no local finite embeddings and becoming Kazhdan for \(m\ge 46\).
Comparing commuting coordinate components against the [centralizer obstruction of Alekseev and Thom](../literature/pdf/AT26.pdf#page=2) excluded bounded intersections under controlled diagonal sizes ([C484](../claims/Yin_C_A0484_v1.md#decision-reviewed-bounded-colors)), forced large coordinate-pair intersections on a density at least \(1/4-\varepsilon\) ([C486](../claims/Yin_C_A0486_v1.md#decision-reviewed-intersection-density)), extended common-kernel bounds to finite-index central quotients ([C487](../claims/Yin_C_A0487_v1.md#decision-reviewed-coordinate-kernels)), and established asymptotic freeness of unused coordinates in minimal detecting sofic quotients ([C490](../claims/Yin_C_A0490_v1.md#decision-reviewed-component-actions)), while [L105](../ledger/Yin_L_A0105_v1.md#orbit-sizes-after-quotienting-by-additional-coordinates) showed that counting and infinite-index subgroup passage alone did not exclude intermediate component sizes.

## Separation by finite coloring models

Switching from existential Nielsen quotients to explicit coloring presentations closed the route.
The [finite presentations in C492](../claims/Yin_C_A0492_v1.md#decision-reviewed-local-coloring) convert exact finite coloring models into word detection in a sofic quotient and back to arbitrarily accurate sofic approximations, while [L106](../ledger/Yin_L_A0106_v1.md#what-this-excludes) explains why regular trace values alone need not fix the pattern distribution.
Next, the [finite groupoid argument in C493](../claims/Yin_C_A0493_v1.md#decision-reviewed-row-separation) recovers point stabilizers via spectral-gap row separation, and the [binary table construction in C494](../claims/Yin_C_A0494_v1.md#decision-reviewed-binary-table) supplies the one-forbidden-loop rows without requiring a bound on displacement counts.

Combining these inputs with the [BCV24 nonhalting threshold](../audits/literature/BCV24/Yin_U001.md#bcv24-u001), the [halting reduction and effective \(\Pi^0_1\) compactness argument in C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation) proves that the sofic radical is not computably enumerable whereas the determinant radical remains computably enumerable even when \(D\) is imposed on all finite direct powers.
The independent reviews [R437](../audits/reviews/Yin_R_A0437_v1.md#finding) and [R440](../audits/reviews/Yin_R_A0440_v1.md#finding) audit the [completed negative decision on A0007 v1](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails).
Downstream strengthenings carry this effective-compactness coloring separation to finitely presented torsion-free nonsofic groups with simultaneous all-power determinant bounds and integral complex ranks in [Yin_S_A0032](Yin_S_A0032.md#route) ([C590](../claims/Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation)) and to finitely presented torsion-free hyperlinear nonsofic groups in [Yin_S_A0043](Yin_S_A0043.md#route) ([C700](../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family)).

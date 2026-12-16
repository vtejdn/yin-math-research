---
author: Yin
---

# Continuous-spectrum Galois conjugation rigidity and Diophantine spectral obstructions

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Obtain the arithmetic, field-automorphism, and complex base-change rank consequences of Lück's integral determinant bound $D(G)$ on one fixed group. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | none (completed) |

## Current question and mechanism

For any discrete group \(G\), write \(U_G=L^0(\mathcal N(G))\) for its affiliated \(*\)-regular algebra and \(D_{\mathbb Q}(G)\subseteq U_G\) for the rational division closure of \(\mathbb QG\).
Number-field embedding invariance of regular ranks under Lück's integral determinant bound \(D(G)\) was established in [C352](../claims/Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings) across arbitrary operator norms and continuous spectrum at zero, and [C469](../claims/Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) independently proved algebraic integrality of all eigenvalues of integral group-ring matrices under \(D(G)\).
This route's deliverable for [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) was to determine whether the soficity hypothesis in the [Jaikin-Zapirain complex base-change theorem](../audits/literature/JZ19/Yin_U001.md#base-change-proof) can be replaced purely by the single-group determinant bound \(D(G)\), extending field-automorphism rank invariance across \(\mathbb C\) and evaluated rational expressions over \(D_{\mathbb Q}(G)\).

## Verified resolution and downstream routes

Because arbitrary field automorphisms of \(\mathbb C\) need not commute with complex conjugation, adjoining conjugates naively can inflate number-field degrees in the [metric change-of-basis bound of C347 v7](../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) (just as partial character averages lose mass on cyclotomic models in [C467](../claims/Yin_C_A0467_v1.md#selected-characters)).
The [variable-adjoint height bound in C471](../claims/Yin_C_A0471_v1.md#decision-reviewed-height-bound), the [summed-embedding proximity estimate in C472](../claims/Yin_C_A0472_v1.md#decision-reviewed-summed-proximity), and the [weighted lattice bound in C475](../claims/Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) resolved both uniformity obstacles.
As a result, the [complex coefficient theorem C476](../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) proves full \(\operatorname{Aut}(\mathbb C)\)-invariance of complex group-ring and rational-closure ranks under \(D(G)\) on a single group \(G\) (covering rational expressions with coefficients in \(D_{\mathbb Q}(G)\) and complex rank convergence along marked limits under a common lower bound), completing this route's arithmetic deliverable while [C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation) settled [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) negatively.

All downstream extensions under `A0006 v2`, `A0007 v4`, and `A0008 v2` proceed in dedicated active routes: central-extension sign and invariance tests on explicit hyperlinear nonsofic groups in [Yin_S_A0022](Yin_S_A0022.md#route), algebraic-to-complex scalar-field and weaker determinant-class rank transfers in [Yin_S_A0024](Yin_S_A0024.md#route), CM-field \(S\)-unitary microstate bounds in [Yin_S_A0034](Yin_S_A0034.md#route), and single-group \(D(G)\) abelian-subgroup lattice permanence in [Yin_S_A0045](Yin_S_A0045.md#route).

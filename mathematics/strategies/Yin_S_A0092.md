---
author: Yin
---

# Ranks at a marked limit from integral tests on two free factors

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Compare convergence of the full complex rank data with integral measurements of two independent copies. |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | Preserve torsion-freeness in the coefficient comparison and test a prescribed closed lattice at a limit. |
| [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Track the exact group cost of replacing complex parameters in the computability test. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Keep finite presentations of both groups when passing to their free product. |
| [A0005](../tasks/Yin_T_A0005_v1.md#contract) | Keep the same common bound on torsion orders, including a prescribed divisibility bound. |
| [A0006](../tasks/Yin_T_A0006_v2.md#contract) | Compare integral lower bounds on the two-factor tests to complex rank convergence. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Two free factors give an equivalence for marked convergence. Individual numerical recovery uses a fixed enlargement without direct powers of the input. |
| parent | [Yin_S_A0024](Yin_S_A0024.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0090](Yin_S_A0090.md#route) | Derived directly from completed parent step Yin_S_A0090 under umbrella root Yin_S_A0024. |
| feedback | [S24](Yin_S_A0024.md#route) | [C458](../claims/Yin_C_A0458_v1.md#statement) uses spatial products of a number of models depending on the scalar parameters. |
| feedback | [S81](Yin_S_A0081.md#route) | Use the equality of vertex and graph computations in the reverse implication. |

## Breakthrough Target and Mechanism

For a fixed factorization of parameters over the minimal field use the graph of an actual scalar expression on an auxiliary free group extension.
In a product of the moving and fixed groups two copies of the fixed group can be separated by any surviving nontrivial word from the moving side.
This could transfer all ranks over the minimal field.
Then test arbitrary coefficients by finite interpolation on their locus over that field.
In the reverse direction, the free rank calculation involves a minimum over varying scalar subspaces.
Use [C972](../claims/Yin_C_A0972_v1.md#a-pointwise-criterion) to control the minimum.

## Central Obstruction and Key Open Points

A scalar expression from the limit, evaluated in the models, need not still have a scalar value.
A sequence of distinct real transcendental scalars approaching a transcendental limit already has convergent ranks at rational tests but fails at a fixed complex test.
It is necessary to distinguish a genuinely fixed scalar copy from a moving copy with the same limiting moments.
A comparison for pairs of indices cannot be replaced without proof by comparing each index with itself.

## Next Discriminating Step and Decision Conditions

[L156](../ledger/Yin_L_A0156_v1.md) records the maximality criterion, both mixed free product tests, the restricted spatial comparison and a fixed group for integral recovery.
The extra factor in the convergence theorem can be removed if the rank field of the limit is algebraic.
[C1164](../claims/Yin_C_A1164_v1.md#decision-reviewed-generic-ranks) gives a different conclusion when the approximants share a rank denominator.
One sequence of substitutions, converging pointwise to the identity and fixing algebraic numbers, transfers every complex test eventually.
The proof uses integral tests after adjoining two free generators, or on the original groups in the ICC case.
It gives the prescribed denominator at a generic marked limit, including torsion-free Tarski monsters with direct finiteness failing at every positive characteristic.
Convergence for all fixed transcendental coefficients still requires a separate argument.
The arithmetic alternative of [S24](Yin_S_A0024.md#route) and the need for the degree multiplier in numerical recovery remain open.

## Evidence Pointers

[C1025](../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) gives a finite expression for each scalar on two copies of the same nontrivial group.
[C476](../claims/Yin_C_A0476_v1.md#uniform-interpolation-and-marked-limits) uses uniform interpolation when all groups have the requisite rank invariance.

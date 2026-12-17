---
author: Yin
---
# Trace observations after omitting irregular Wigner entries

## Task associations

| Task | Scope |
| --- | --- |
| [Finite-variance Brown convergence](../tasks/Yin_T_F0012_v3.md#contract) | Full-sequence weak limits when each strict upper law has a positive absolutely continuous part and diagonals have finite variance. |
| [Matrix pencils](../tasks/Yin_T_F0013_v1.md#contract) | Ordinary affine determinant limsups, including singular drift, along multiples of an invertible witness size. |
| [Scalar polynomial determinants](../tasks/Yin_T_F0014_v1.md#contract) | Prescribed-shift limsups, including the value of the polynomial at zero. |

## Route

| Field | Value |
| --- | --- |
| parent | [Ordinary spectral shifts of cyclic linearizations of scalar polynomials](Yin_S_F0035.md#route) |
| disposition | completed |
| priority | Completed erased-entry observation substrategy establishing all three Wigner limits whenever every strict upper law has a fixed positive absolutely continuous component and diagonals have finite variance (Yin_C_F0186_v45). |

<a id="positive-continuous-components-and-arbitrary-diagonals"></a>
## Breakthrough Target and Mechanism

As the continuous-component child of [Yin_S_F0035](Yin_S_F0035.md#route), this substrategy omits irregular upper entries and arbitrary finite-variance diagonals while retaining a macroscopic set of marked strict upper edges drawn from a fixed positive absolutely continuous component in each upper law ([Yin_L_F0070 v1](../ledger/Yin_L_F0070_v1.md#erased)).
Using grouped witnesses allowing singular drift ([Yin_C_F0186_v44](../claims/Yin_C_F0186_v44.md#witness)), observed-gradient bounds restricted to retained upper edges ([Yin_C_F0186_v44](../claims/Yin_C_F0186_v44.md#floor)), disjoint anchor extraction ([Yin_C_F0186_v45](../claims/Yin_C_F0186_v45.md#robust)), and rank-descent peeling of exceptional sites ([Yin_C_F0186_v45](../claims/Yin_C_F0186_v45.md#peel)), [Yin_C_F0186_v45](../claims/Yin_C_F0186_v45.md#statement) establishes full-sequence almost-sure Brown convergence (`F0012`) and the affine-pencil and scalar-polynomial determinant upper limits (`F0013`, `F0014`) for arbitrary finite-variance diagonals whenever every strict upper law has positive absolutely continuous mass.

## Central Obstruction and Key Open Points

Purely discrete upper laws (such as Bernoulli/Rademacher signs) leave zero absolutely continuous marked edges, and single-site vector mass does not control projection onto the span of physical near-kernel components in two-channel diagonal-preserving repairs ([Yin_L_F0061 v6](../ledger/Yin_L_F0061_v6.md#obstruction)).
The complementary purely atomic/singular upper-law regime was subsequently closed by [Yin_S_F0036](Yin_S_F0036.md#route) ([Yin_C_F0186_v47](../claims/Yin_C_F0186_v47.md#statement)) and [Yin_S_F0032](Yin_S_F0032.md#route) ([Yin_C_F0385_v15](../claims/Yin_C_F0385_v15.md#statement)).

## Next Discriminating Step and Decision Conditions

No further obligation remains on this completed substrategy.
Reopen only upon a concrete challenge to [Yin_C_F0186_v45](../claims/Yin_C_F0186_v45.md#statement).

## Evidence Pointers

- Positive continuous-component Wigner theorem, anchor extraction, and rank-descent peeling: [Yin_C_F0186_v43](../claims/Yin_C_F0186_v43.md#statement), [Yin_C_F0186_v44](../claims/Yin_C_F0186_v44.md#witness), [Yin_C_F0186_v45](../claims/Yin_C_F0186_v45.md#statement), [Yin_L_F0061 v6](../ledger/Yin_L_F0061_v6.md#repair), and [Yin_L_F0070 v1](../ledger/Yin_L_F0070_v1.md#erased).

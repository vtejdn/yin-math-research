---
author: Yin
---

# Uniformity from fixed rank and metric tests by polynomial interpolation

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Determine whether pointwise comparison to a given tuple on all ranks and all positive scales already controls arbitrary moving coefficients. Include tracial algebras with relations, and test the consequences for finite approximations of the canonical trace. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Polynomial sections give uniform comparison to an actual affiliated target from two fixed measurements on each pencil. |
| parent | [S50](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S78](Yin_S_A0078.md#route) | [C965](../claims/Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) normalizes scalar expressions when full free pivots are invertible. A general tuple may have arbitrarily small nonzero ranks. |
| feedback | [S76](Yin_S_A0076.md#route) | The [two circle partitions](../claims/Yin_C_A0957_v1.md#two-partitions-of-the-circle) agree on fixed tests with one another but lose a rank at the joint limit. Comparison to the actual limit needs to be imposed separately. |
| feedback | [S50](Yin_S_A0050.md#route) | [C832](../claims/Yin_C_A0832_v1.md#all-finite-orders) takes initial coefficients of polynomial vector solutions along one path. [C128](../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) uses finite-dimensional spaces of commuting parameters to compare ranks. |

## Breakthrough Target and Mechanism

Treat all coefficient entries of a moving pencil as scalar parameters.
Map a vector of polynomial sections to the pair formed by that vector and its image under the pencil.
Order a basis of scalar polynomials by the relative sizes of its values on the sequence.
In the resulting vector of coefficients the first surviving slot gives a subspace that should lie asymptotically in the moving graph.
The sum of these dimensions is the full dimension of the initial section space.
Its dimension relative to the space after multiplication approaches the input width.

## Central Obstruction and Key Open Points

A large projected coefficient may require an unbounded lift.
The fixed rank comparison controls the kernel of the preceding slots, while a spectral cutoff on a compressed projection can avoid choosing a bounded lift.
A rank bound on finitely many fixed channel sizes would give an explicit error in testing all coefficients, even when higher ranks are unknown.

## Next Discriminating Step and Decision Conditions

[L142](../ledger/Yin_L_A0142_v1.md) gives the equivalence, the bound on sizes of needed rank tests and compactness of the projections.
It also gives one local observation radius at each accuracy over all sofic marked groups of a fixed generator count, with a rounding conclusion when the ranks lie in a fixed discrete group.
The proof gives no effective radius.
[S80](Yin_S_A0080.md#route) tests which ranks can appear on new letters while a prescribed rank closure stays fixed.

## Evidence Pointers

[C964](../claims/Yin_C_A0964_v1.md#projection-to-retained-coordinates) controls fixed projected systems.
[C958](../claims/Yin_C_A0958_v1.md#a-uniform-test) specifies the coefficient comparison and its interpretation.

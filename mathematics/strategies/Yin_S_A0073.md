---
author: Yin
---
# Recovering a spectral resolution from the area distribution of an inverse

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Test whether the singular values of the affiliated resolvent throughout the complex plane determine when the operator admits a spectral integral after an affiliated change of metric. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Test integrability of the constrained right inverses in the [equation on joint orbits](../claims/Yin_C_A0936_v1.md#finite-rank-boundaries) for a hypothetical failure. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused (with child S74 and grandchild S76 completed and child S75 paused) after L132–L135 settled the two-chart affiliated-similarity criterion, triangular free sharpness, single-scale normality tests, and scale-zero eigenvalue limit classification; reopen only if S72 or S69 reduces an A0004 joint-orbit right inverse (C936) to planar area integrability. |
| parent | [S50](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S72](Yin_S_A0072.md#route) | Two independent copies of a full row in [C936](../claims/Yin_C_A0936_v1.md#two-gaussian-fields) give an affine pencil when mixed by a complex parameter. The ratio of two linear rows is measurable. Determine what forces it to be constant. |
| feedback | [S59](Yin_S_A0059.md#route) | A continuous algebra map from continuous functions into the measurable operators can be made star preserving by one similarity. Recover this map from the inverse. |
| feedback | [S56](Yin_S_A0056.md#route) | [C852](../claims/Yin_C_A0852_v1.md#contour-formula) uses a contour of bounded inverses. Here almost every parameter may lie in the ordinary spectrum. |

## Breakthrough Target and Mechanism

Treat the antiholomorphic derivative of the affiliated resolvent as an operator-valued distribution.
Integrating a smooth function against it should produce an operator with a controlled range.
Rows obtained from disjoint small disks have separate polynomial moments.
Can the rank budget of all those rows control their total trace norm even when the pointwise inverses have no bounded norm?

## Central Obstruction and Key Open Points

Multiplication on the affiliated algebra need not commute with a Banach space integral.
The left and right regularizing weights need not commute with the given operator.
For a normal scalar pole the area of the set above height \(t\) is \(\pi/t^2\).
A two-dimensional Jordan block gives a second-order pole, already outside local planar \(L^1\).
A diffuse example is needed to test the intermediate exponents.

## Next Discriminating Step and Decision Conditions

[L132](../ledger/Yin_L_A0132_v1.md) gives the two-chart equivalence, the weighted recovery formula and the sharp comparison on triangular free examples.
[L133](../ledger/Yin_L_A0133_v1.md) applies the derivative estimate to Gaussian ratios.
[L134](../ledger/Yin_L_A0134_v1.md) gives the unweighted single-scale tests, including their rigidity.
[S74](Yin_S_A0074.md#route) asks which losses of continuity on approximating models can be realized.
Compute the limiting weighted measures above the critical height for bounded multipliers around a normal resolvent.
Determine whether unbounded similarities admit the same description from finite diagonal overlaps and whether equality of a limiting lower bound suffices for normality.

## Evidence Pointers

[C896](../claims/Yin_C_A0896_v1.md#two-completions) supplies the representation criterion.
[C881](../claims/Yin_C_A0881_v1.md#scalar-continuity) identifies the resulting spectral integral.
[C936](../claims/Yin_C_A0936_v1.md#the-same-tuple-on-every-orbit) supplies the finite-tensor constraint.

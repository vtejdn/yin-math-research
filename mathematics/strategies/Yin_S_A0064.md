---
author: Yin
---
# The first compressed derivative at a minimal loss of rank

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Determine when the entire logarithmic order is already visible on the first derivative from kernel to cokernel, and identify its metric and singular law via the upper-triangular defect $\Delta_{\mathcal V}$ (L163). |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Test the first derivative for a hypothetical smallest matrix with fractional rank at the canonical trace. Determine what specific additional condition would rule it out. |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | Supply annihilating-row and compressed-derivative constraints on hypothetical minimal fractional witnesses over finitely generated torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups, feeding diagonal-product tests in Yin_S_A0072. |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded under Yin_S_A0050 via absorption into direct sibling Yin_S_A0072: after L119, L124, C889, and C890 settled the `A0009 v1` leading kernel-to-cokernel compressed-derivative order, all surviving `A0001`/`A0004` minimal-fractional-witness annihilating-row, projected-translate, and diagonal-shift obligations (C910, C912, C932, C936, and C943; Touchstone `T4`) are consolidated in Yin_S_A0072 alongside Yin_S_A0099. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [S63](Yin_S_A0063.md#route) | Completed positive-time and initial-time free-perturbation singular-value analysis isolating the leading kernel-to-cokernel compression block. |
| feedback | [S35](Yin_S_A0035.md#route) | The Brownian perturbation has an explicit initial derivative in the analytic parameter. Yin authorized using relevant strategies on a possible substantial advance. The question here is whether the leading order imposes extra restrictions at a canonical trace. |
| feedback | [S54](Yin_S_A0054.md#route) | Require a comparison with realizations having a faithful fractional tracial rank. Avoid interpreting an identity valid at both kinds of trace as quantization. |
| feedback | [S99](Yin_S_A0099.md#route) | Couples kernel-to-cokernel upper-triangular defects $\Delta_{\mathcal V}$ (L163 Proposition 2) with C840 comultiplication balance and C1057 rank-preserving boundary approximations. |

## Breakthrough Target and Mechanism

For a pencil \(B\) let \(P,Q\) be its right and left kernel projections.
The first derivative under independent free perturbations acts from \(P\) to \(Q\).
Test the expected supports of these projections against scalar subspaces.
Use the finite-dimensional partial traces of positive elements in the two corners to scale the derivative.
If the two conditional second moments can be made the respective identities, all alternating moments follow from free pairings.
A first-order obstruction would then have a singular law and a metric cost independent of the higher Taylor coefficients.

## Central Obstruction and Key Open Points

An injective angle between a projection and a constant subspace can have determinant zero.
Equality of the dimensions in a subspace test may require a triangular splitting, and an unused scalar direction may need a separate angle factor.
An estimate using only low-order trace data could apply just as well to a noncanonical fractional witness.
Torsion-freeness and the regular representation must enter any claimed exclusion at their actual logical use.

## Next Discriminating Step and Decision Conditions

[L124](../ledger/Yin_L_A0124_v1.md) gives the finite support obstruction, the uniform Gram bound for a single projection and the distinction between the regular and substituted representations.
A matrix of smallest size at least two must satisfy [C910](../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows) for all annihilating rows.
For a scalar projection [C912](../claims/Yin_C_A0912_v1.md#decision-reviewed-translate-bounds) already holds without group-ring equations.
Determine whether additional use of the same equation at many sites can rule out a finite support pattern left open by these two tests.
Any exclusion must retain the difference between independent tensor coordinates and the common shift on the diagonal.
[L127](../ledger/Yin_L_A0127_v1.md#what-this-imposes-on-the-presentation) supplies a simultaneous constraint in the actual regular closure on the product group.
Test what the [conditional operator](../claims/Yin_C_A0932_v1.md#conditional-dimensions) can detect for a tensor of projections over the diagonal subgroup.
[S72](Yin_S_A0072.md#route) gives an exact product dimension bound and the use of torsion-freeness on all common orbits in [L131](../ledger/Yin_L_A0131_v1.md).
The [finite tensor restriction](../claims/Yin_C_A0936_v1.md#finite-rank-boundaries) survives on the original subgroup after [the free directions are removed](../claims/Yin_C_A0943_v1.md#the-equation-left-on-the-original-group).
Do not reopen this superseded route separately; all surviving `A0001` and `A0004` multi-site annihilating-row (`C910`), projected-translate (`C912`), conditional diagonal-tensor (`C932`), and common-orbit rank-one boundary obligations proceed in direct successor [Yin_S_A0072](Yin_S_A0072.md#route) together with [Yin_S_A0099](Yin_S_A0099.md#route).

## Evidence Pointers

[C889](../claims/Yin_C_A0889_v1.md#decision-reviewed-flag-formula) identifies the first excess after the original kernel.
[C890](../claims/Yin_C_A0890_v1.md#decision-reviewed-stable-constant) gives the initial constant when there is no further excess.
[C874 v2](../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) supplies the tensor covariance comparison.

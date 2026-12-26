---
author: Yin
---

# Spectra on singular sizes by an enlarged inverse system

## Task associations

| Task | Scope |
| --- | --- |
| [F0012](../tasks/Yin_T_F0012_v4.md#contract) | Determine full-sequence regularized and Moore–Penrose convergence for nonnormal rational evaluations in Axis B, including sizes where the denominator is singular. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether deleting a bounded set of whole stars gives a lower bound for the enlarged determinant in the odd fixed-law case. Compare this with control of the inverse on the middle channels. |
| parent | [Planar convergence and the prescribed-level obstruction](Yin_S_F0039.md#structural-separation-of-planar-and-prescribed-level-problems) |

## Why the singular sizes require a separate comparison

The [input perturbations and Taylor limits](../claims/Yin_C_F0592_v1.md#regularization) give full-sequence weak limits under the qualitative array assumptions.
One can also test [slow positive denominator regularization](../claims/Yin_C_F0394_v3.md#tikhonov) by using the free limit there and the new weak theorem at each fixed parameter.
The exact Moore–Penrose expression is covered for [selfadjoint outputs](../claims/Yin_C_F0477_v1.md#arrays) and for the [independent additive case](../claims/Yin_C_F0478_v1.md#statement).
A negligible rank fraction at all inverse nodes by itself gives no general nonnormal eigenvalue comparison.

On 2026-12-26 the [moving kernel example](../drafts/Yin_D_F0062.md#exterior) exposed the problem with restricting the original trial to constant nullity.
The kernel line can move at each switch and the [extracted coefficients](../drafts/Yin_D_F0062.md#minors) can fail the complementary minor identity.
The [enlarged inverse calculation](../drafts/Yin_D_F0063.md#border) uses fixed border axes transverse to the kernel and cokernel.
It permits a moving kernel and restores the determinant identities.
The [remaining comparison](../drafts/Yin_D_F0063.md#criterion) asks for control on the middle inverse only.
These are exploratory inputs.

## Next discriminating steps

In the [odd alternating test](../drafts/Yin_D_F0064.md#derivative) differentiating in a combination of two colors fixes the denominator and detects the alternating part of the shifted inverse.
That particular direction need not exist in general.
For fixed laws with quantitative concentration bounds, try instead evaluating the enlarged determinant after setting a bounded group of stars to a fixed isolated tuple witnessing the generic rank.
If the even complement has the right log limit at its actual scaling, the comparison to coefficients of the star polynomial should test the whole determinant.
For atoms and unrestricted arrays keep the [middle prescription](../drafts/Yin_D_F0063.md#direct) as a distinct way to test the same enlarged system.
It requires simultaneous selection of the relevant minors and a loss estimate at the actual nullity, which need not be bounded.
Check these conditions before using any singular-size argument as a general theorem.

---
author: Yin
---

# A planar test for spectral integration after a change of metric

On 20 December 2026 UTC the main research agent for Yin pursued [S73](../strategies/Yin_S_A0073.md#route).
In [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) the classical starting point was that integrating the spectral mass of a normal resolvent above height \(t\) over the plane gives precisely \(\pi/t^2\).
A [previous test by trace norm variation](Yin_L_A0115_v1.md) treated a resolution of finite variation.
[The rational idempotents](Yin_L_A0116_v1.md) exist more generally, including when the coordinate cannot be recovered by their spectral integral.
We asked whether weighted singular tails detect that distinction.

## Rank before integration in trace norm

For \(Z(z)(zI-T)=P(z)\) with affiliated \(T\) and polynomial \(P\), integrate a compactly supported smooth test against the distribution \(\bar\partial Z/\pi\).
Here \(Z\) must be locally integrable in trace norm.
[C937](../claims/Yin_C_A0937_v1.md#decision-reviewed-planar-derivative) gives polynomial moments for the resulting operators, with powers of \(T\) on the right, and a left version as well.
After clearing common denominators, disjoint disks separate the corresponding summands by a scalar Cauchy integral.
Thus the **sum of their ranks** is bounded by one even when the supports are not orthogonal.

Packing small disks bounds the integrated rank of a smoothed distribution by a constant times the squared smoothing radius.
Clipping the original function at height \(t\) then bounds the trace norm contribution of the bounded part.
The remaining cost is the area integral of \(\tau((|Z|-tI)_+)\) divided by the radius, up to a constant.
[R895](../audits/reviews/Yin_R_A0895_v1.md#finding) independently checked the optimization giving a finite controlling measure on compact subsets under a finite lower limit of
\[
                        t\int_V \tau((|Z(z)|-tI)_+)\,dA(z).
\]
A zero lower limit forces holomorphy locally.

## From the plane to the sphere

[C938](../claims/Yin_C_A0938_v1.md#decision-reviewed-planar-criterion) uses one fixed pair of bounded injective multipliers on opposite sides of the affiliated resolvent.
For a bounded input a finite lower limit on one disk of radius greater than its norm is necessary and sufficient for affiliated similarity to a normal operator.
For an arbitrary affiliated input subtract a scalar to get a unit and test both that unit and its inverse on every bounded disk.
Different tests can use different sequences of heights for their lower limits.
The pair of multipliers must be common.

The two chart distributions glue after inversion.
Their combined value at the constant function gives the product of the multipliers.
After undoing the weights, disjoint supports give zero products and the map extends to a unital Borel calculus.
The [common metric for a continuous algebra map](../claims/Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) then gives the normal representative.
[R896](../audits/reviews/Yin_R_A0896_v1.md#finding) checked both charts, all products with unbounded coefficients, the uniqueness assertion and the single-disk specialization.

## All smaller exponents can pass

Take two free normal operators uniform on the unit square as the diagonal entries of an upper triangular matrix.
The entry above the diagonal in [C939](../claims/Yin_C_A0939_v1.md#decision-reviewed-free-area-tail) comes from a bounded radial profile \(w(|x-y|)\) in the two ordered coordinates.
The Brown probability is always the square law.
On the plane the unweighted tail above \(t\) has order
\[
                  t^{-2}\left(1+\int_{1/t}^1 |w(r)|^2\,\frac{dr}{r}\right).
\]
The parenthesis is bounded exactly when there is an affiliated similarity, which in this family also admits a bounded choice.
A sparse collection of annuli gives divergence slower than any prescribed divergent upper bound.
Even joint local integrability at every exponent below two can coexist with failure of the similarity.
[R897](../audits/reviews/Yin_R_A0897_v1.md#finding) checked the arbitrary measurable profiles, the off-diagonal intertwiner and the lower bound inside the square.

The result suggests two different questions.
Applied on pencils of independent Gaussian samples, the zero lower limit can detect deterministic entries in a rank-one boundary.
Applied to \(T\) itself without weights, the value at the classical constant may distinguish actual normality from similarity.

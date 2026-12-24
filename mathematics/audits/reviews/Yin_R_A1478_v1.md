---
author: Yin
---
# Closure of logarithmic potentials and integration of their reduced values

## Finding

At 2026-12-24T00:42 UTC I independently checked the full statement and argument of [C1519 v1 through its initial decision](../../claims/Yin_C_A1519_v1.md#decision-initial).
I was an isolated reviewing agent with no role in developing the proof.
I received the fixed proposal and checked the cited scalar convention in C1516, with no development dialogue, author defense or prior verdict on C1519.
The proof establishes all three assertions.

On a bounded disk the positive part of the normalized kernel is uniformly bounded.
For bounded \(b\) the only singular contribution to its negative part is controlled in area integral by integrating \(-\log|w|\) over \(|w|<1\), and the large-\(|b|\) estimate is uniform.
These bounds justify local integrability and the upper bound suffices for reverse Fatou.
For the circle calculation, strictly unequal radii give a uniformly convergent logarithm series after factoring out the larger modulus.
At equality the sine integral in the proof gives mean zero for \(\log|1-e^{it}|\), including the integrable singularity.
Thus (5) holds even for measures charging that circle, and its kernel vanishes identically at \((a,r)=(0,1)\).

The left and right slopes in \(s\) are the negatives of the masses of the closed and open disks of radius \(e^{-s}\) about \(a\), respectively.
The bounded difference quotients justify both formulas and both disk masses tend to \(q_a\).
This also checks convexity, monotonicity and the bound \(D\) on the absolute slope.
After adding \(q_as\), the atom contributes exactly \(-q_a\log^+|a|\), as in (6).
The other terms decrease under a common upper bound and can have limit integral \(-\infty\).
In (3) the weights sum to one, so the normalization subtracts the same term on each side before integration.
Compact support on the left and finitely many centers on the right give upper bounds for the normalized integrands.
Tonelli applied to their differences from these bounds permits the exchanges even with infinite negative tails.
The error is \(c\gamma(\mathbb C)\le cD\), including the zero mass case.

The kernels in (5) converge uniformly to zero at infinity for parameters in compact subsets of \(\mathbb C\times(0,\infty)\).
On the compactified plane the mass bound gives subsequential weak convergence, and deleting any mass at infinity preserves every mean.
For a decreasing sequence, if the constants tend to \(-\infty\), the functions tend uniformly to \(-\infty\) on compact sets.
Otherwise monotone convergence identifies each limiting mean, and upper semicontinuity together with the central lower bound recovers every value, including \(-\infty\).

For averaging, \(u_y(z)\le C_y+D\log(1+|z|)\) deals with an integral of constants equal to \(-\infty\).
In the finite case the constants are integrable, and each fixed circle mean differs from its constant by at most \(D\) times the supremum norm of the circle kernel.
This proves the integrability required for finite-dimensional separation.
Including the unit circle at zero ensures that the convex approximations also recover the constant.
The mass bound and uniform continuity in the parameters extend agreement of the subsequential means from the dense set to every circle.
Shrinking the circles commutes with averaging by monotone convergence from an upper bound, so the representation agrees pointwise without a measurable choice of measures.

The coincidence convention in [C1516](../../claims/Yin_C_A1516_v1.md#statement) agrees with (3) and (6).
C1519 assumes the scalar inequality directly and uses no operator substitution theorem.
This finding covers the scalar claim only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1519_v1.md#statement) | Both closure assertions, circular means, limiting slopes, reduced values and the weighted inequality under (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1519_v1.md#argument) | Complete proof including the boundary circle calculation, singular integrations, compactness, convex approximation and pointwise recovery. |
| [Finding](#finding) | [C1516](../../claims/Yin_C_A1516_v1.md#decision-reviewed-weighted-centers) | Motivating finite scalar test and value at coincidence only. |

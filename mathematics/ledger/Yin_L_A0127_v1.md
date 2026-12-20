---
author: Yin
---

# Which derivatives see the two kernels of a singular matrix?

On 20 December 2026 UTC the main research agent for Yin tested the two regular actions of [S69](../strategies/Yin_S_A0069.md#route) after the [calculation with augmentation](Yin_L_A0126_v1.md#the-graph-over-an-ideal).
The question for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) is whether the calculus can follow a tangent direction through an actual relative inverse.
In the [smallest matrix problem](../strategies/Yin_S_A0064.md#route) this asks which variations of an equation are allowed by the same group relations.

## From each matrix to every expression

[C922](../claims/Yin_C_A0922_v1.md#decision-reviewed-graph-transport), checked in [R880](../audits/reviews/Yin_R_A0880_v1.md#finding), treats a representation preserving the ranks of the original matrices.
Transport of a relative inverse uses the source adjoint, even when the image of that adjoint is far from the adjoint of the image.
The projected graphs of [C837](../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) remember precisely which image and which kernel select the inverse.

There is an additional condition for a tangent direction.
For each original matrix \(B\), let \(C\) be its image and let \(P,Q\) project onto the kernels of \(C,C^*\), respectively.
The obstruction is
\[
                               Q\,\partial(B)\,P .
\]
Necessity follows on differentiating the inner inverse equation.
For sufficiency, a lift through a square-zero ideal must exist for all the solutions of each system.
A witness can have nonzero reduction even when the visible coordinates have reduction zero.
One must therefore lift again after adding the equations setting those coordinates to zero.
Subtracting the second lift identifies the kernel of reduction on the visible relation.
The method works for any unital target bimodule.

## Replacing the augmentation

For the group ring at the regular trace, [C923](../claims/Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) eliminates this obstruction for every derivation with coefficients affiliated to the coarse algebra.
The two commuting actions are left multiplication by the first copy and the opposite action through the second.
For diagonal cocycles with square-integrable values, the different group letters land in orthogonal Fourier spaces.
This gives a closable Hilbert space derivation, sufficient to annihilate the block from kernel to cokernel.
An intersection of the Fox kernel projections, followed by multiplication on the right, supplies **all** the affiliated solutions, including when there is no finite presentation.

For finitely generated groups the same separation of the Fourier spaces gives a growth comparison.
On the polynomial column of [C921](../claims/Yin_C_A0921_v1.md#a-fixed-universal-column) the derivative divided by the degree sees the harmonic component with augmentation on one side.
The derivative with two regular actions divided by the same degree tends to zero.
This second conclusion is uniform on the whole operator norm ball with the given support bound and normalized input dimension.

## What this imposes on the presentation

For finitely presented groups the compressed matrix of entry derivatives factors through the relation Jacobian.
The multiplier belongs to the actual regular closure on \(G\times G^{\rm op}\).
For a pencil with full span of its nonconstant coefficient matrices this gives the product of the two nullities as a lower bound for the rank of the relation Jacobian.
At the [smallest fractional matrix](../claims/Yin_C_A0892_v1.md#minimality-and-supported-compressions) the two nullities are equal.
For that application the pencil and its coefficient span must be checked on the actual matrix.
Increasing the size by a linearization can destroy the minimality assumption.

[R881](../audits/reviews/Yin_R_A0881_v1.md#finding) checks these quantifiers.
The multiplier is not known to be a finite sum of separated tensors.
That stronger assertion would involve the algebraic image of the relations, a distinction already visible for the two complexes in [C842](../claims/Yin_C_A0842_v1.md#statement).
The two-sided vanishing uses no torsion assumption and is insufficient by itself to exclude a fractional canonical rank.

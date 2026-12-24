---
author: Yin
---
# Conditional column distances and exterior moments of the sampled inverse

## Finding

At 2026-12-24T11:38 UTC an independent agent reviewed the full [initial proposal](../../claims/Yin_C_A1644_v1.md#decision-initial) of 2026-12-24T11:36 UTC and found the proof valid as stated.
The reviewer had no part in development and received the fixed proposal and necessary inputs in isolation, without prior findings, proposer discussions or defenses.
The review checked the invoked arguments of C1643 directly through its initial decision of 2026-12-24T11:35 UTC.

**Conditional probabilities.**
The finite pattern determinant in C1631 gives the principal minor weights of C1643 since multiplication by \(1+B_F\) turns every omitted column into an identity column.
A positive weight for some extension implies strict positivity of the selected exterior principal block by compression.
Eliminating \(F^c\) with the penalty in (4) and then the selected exterior coordinates therefore gives exactly the Schur complement whose principal minors normalize by \(\det(1+R_C^F)\).
Finite combinations of selected columns give the upper limit.
For the lower limit, the penalty bounds \(u\) uniformly, so its escaping support gives weak convergence to zero.
Projection removes the entire \(Tw\) term before taking the weak lower limit.
This proves convergence of the forms and hence of the finite matrices by polarization.
The bounded probability ratios have the same limit as the increasing conditional projections in \(L^2\), including with the background adjoined.
For this convergence step the projection argument of C1631 applies independently of its strict regularization.

**Inverse and defect.**
Full inclusion has conditional weight zero whenever \(R_C\) is singular.
On full inclusion, taking the distance infimum over exterior combinations in the defining supremum therefore gives \(Z[C]=R_C^{-1}\) almost surely.
An omitted site has zero row and column.
The full inclusion determinant thus cancels the inverse determinant exactly where the former is positive.
Subtracting from the empty pattern probability gives (2), including unit empty minors and the full defect for \(T=0\) on a nonempty block.

**Stationarity and injectivity.**
In C1643 the finite determinant expansion gives the mixed minors by coefficient comparison.
Positive regularization bounds the contribution from nonsingular patterns, and the order \(B_F\le A[F,F]\) gives the required inverse inequality on selected coordinates.
The increasing finite inverse forms and their finite exterior powers therefore give the conditional bounds by monotone convergence.
In degree one the summed root bound is \(n-d\).
Polar decomposition transfers this finite inverse trace to \(B=TE T^*\) on \(Q_E\).
The resolvent estimate follows by cycling the bounded factors between the two root traces and using \(TT^*\le L^2 1\).
Monotone convergence and stationarity put every \(Q_E T e_i\) simultaneously in the domain of the supported inverse square root.
This domain equals \(\operatorname{ran} B^{1/2}=\operatorname{ran}(TE)\) even for nonclosed range.

On omission, subtracting the selected preimage gives the required relation, and restricting a relation to \(C\) gives the converse.
For injective \(T\) the defect thus vanishes.
The strictly positive conditional omission probability excludes singularity on any exterior event of positive measure.
Full support on each conditional finite space gives equivalence under finite flips.
For each degree the difference in C1643 (1) is positive semidefinite and has zero diagonal by C1644 (2), hence vanishes entrywise.
Positivity bounds the absolute mixed minors by the mean of the corresponding principal minors, ensuring integrability, and permutations supply the signs for arbitrary list orders.

**Scope.**
The recorded Georgii and Yoo comparison concerns conditional intensities and supplies no premise of the proof.
The inspection covered its stated role only and did not audit the external paper or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1644_v1.md#statement) | All countable and stationary assertions, including singular blocks, simultaneous image and relation statements, finite flips and mixed minors. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1644_v1.md#argument) | Entire proof from finite elimination through the exterior conditional limit, inverse defect, trace estimate and equality in every degree. |
| [Finding](#finding) | [C1643](../../claims/Yin_C_A1643_v1.md#decision-initial) | Inverse forms, finite effective matrices, exterior inequality (1) and upper inverse trace bound in (4), including their derivations. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite patterns and marginals, omission probability and convergence of conditional projections on increasing coordinate fields. |
| [Finding](#finding) | [C1638](../../claims/Yin_C_A1638_v1.md#statement) | Stationary background and expected root trace conventions used in C1643. |
| [Finding](#finding) | [Georgii and Yoo](../literature/GY05/readme.md#yin) | Contextual role of Theorems 3.6 and 3.7 in the recorded comparison. |

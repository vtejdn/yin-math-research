---
author: Yin
---

# Uniform tests for rank and transfer to moving complex parameters

## Finding

At 2026-12-23T02:24 UTC I independently reviewed for Yin the entire statement and argument of [C1348 v1](../../claims/Yin_C_A1348_v1.md#statement) registered at 2026-12-23T02:21 UTC.
I was a separate agent outside proof development.
For this initial review I received the fixed claim, its mathematical inputs and the rules, without development dialogue, a defense or a prior review of this claim.
I checked the argument and its inputs before consulting the [earlier independent finding on C128 v1](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) for its coverage of interpolation.
I find the proof complete at the stated scope, including (3) for unbounded sequences of parameters.

For \(n\) columns the trace measure of the singular values including zero has mass \(n\).
A local norm bound \(M\ge1\) bounds the positive log integral by \(n\log M\).
On one zero pattern a local upper bound \(K\) for \(H_{\mathcal B}\) thus gives the error bound \((n\log M+C_jK)/|\log u|\) for the continuous rank approximation.
The kernel contributes zero to that approximation.
This proves relative continuity separately for every \(j\).

C128 applies to \(X_j(z)\) itself with the same matrix trace and holomorphic dependence.
I checked that the lowest nonzero Taylor term at a smooth point of higher rank survives multiplication on its initial space.
Evaluation on a basis of scalar evaluation functionals from the dense subset then gives the dimension inequality in C128, and the Hilbert function ratio tends to one.
This proves closedness at each real threshold by taking irreducible components of the closure.
A nonconstant rank on a connected part would give strictly decreasing attained thresholds, each witnessed by a point lost from the next sublevel.
This contradicts Noetherianity.
There are finitely many real zero patterns, each semialgebraic with finitely many components independent of \(j\).
Every sublevel is a union of these components, giving simultaneous finiteness even when the \(C_j\) vary.

The real coordinates outside a transcendence basis generate a finite separable extension in characteristic zero.
The simple real root used in the proof stays unique in the chosen interval, and compactness forces every convergent subsequence of roots over nearby bases tending to the original base to have the original root as its limit.
Divisibility in the rational function field preserves all vanishings after specialization away from the finitely many denominators, including those in the quotients.
The continuous image of a smaller ball stays in the same component, so rational specializations supply algebraic points even on a component of lower dimension.
An empty basis already gives algebraic coordinates.
For each sublevel, the finite matrix of independent evaluation rows in a degree bound covering defining equations has algebraic entries.
Its kernel over \(\mathbb C\) is spanned by algebraic vectors and contains the original equations by density.
Those vectors define precisely the sublevel, including the empty and full cases.
Taking all the lists preserves membership at every threshold and hence determines the rank for each \(j\).

The field embedding preserves the finite list of vanishing and nonvanishing tests on one common set in \(\omega\).
This identifies the two site ranks before applying any analytic estimate at \(w=\iota z_\omega\).
At that fixed parameter, joint star moments and the uniform norm bound give weak convergence of the singular measures by polynomial approximation on a compact interval for the squared singular values.
The rank approximation error above is now uniform in \(j\) by the common \(C\).
Taking the ultralimit first and then letting \(u\) decrease to zero gives (3) by bounded convergence for the limiting measure.
No conjugation of the moving parameters is transported by the embedding.
A common denominator leaves only finitely many site ranks in \([0,n]\), so one value occurs on a set in \(\omega\) and equals the limit.

I checked the cited textbook statements and their applicability against the retained editions and accept them at the scopes below.
I did not audit the complete source proofs.
C1272 supplies a comparison only.
This finding addresses the implication from (1) and leaves verification of (1) for any proposed family and the Task decision outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1348 v1 statement](../../claims/Yin_C_A1348_v1.md#statement) | Both assertions, all thresholds and indices, variable constants for the finite list, common constant for (3), and exact equality under a common denominator. |
| [Finding](#finding) | [C1348 v1 argument](../../claims/Yin_C_A1348_v1.md#argument) | Whole proof from the log estimate through continuity, finiteness, algebraic points, field of definition and transfer along the ultrafilter. |
| [Finding](#finding) | [C128 v1 interpolation](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Complex Zariski closedness of each rank sublevel for rectangular polynomial matrices with bounded coefficients. |
| [Finding](#finding) | [Coste, October 2002](../literature/Cos00/readme.md#components-of-a-semialgebraic-set) | Theorem 2.23, printed p. 40, for finitely many components of each semialgebraic set. |
| [Finding](#finding) | [The Stacks Project on Noetherianity](../literature/The26b/readme.md#yin-on-countably-generated-algebras) | Commutative Algebra, version ed88ff78, Lemmas 31.1 and 31.3, pp. 63–64, including Tag 00FO for finite type algebras over a field. |
| [Finding](#finding) | [The Stacks Project on primitive elements](../literature/The26b/readme.md#yin-on-finite-field-extensions) | Tag 030N, Lemma 9.19.1, selection of 20 December 2026, for the finite separable coordinate extension. |
| [Finding](#finding) | [C1272 v1 comparison](../../claims/Yin_C_A1272_v1.md#a-finite-list-for-all-low-ranks) | Separation at a fixed positive rank gap for rational and algebraic tuples, used only to compare statements. |

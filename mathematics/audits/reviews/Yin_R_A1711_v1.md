---
author: Yin
---

# Independent review of uniform powers for free products over a finite-dimensional algebra

## Finding

At 2026-12-24T19:25 UTC I independently checked the full statement and argument of [C1751 at its initial decision](../../claims/Yin_C_A1751_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I received the fixed proposal and checked its cited mathematical inputs in isolation, without development dialogue, author defenses or prior findings on the proposal.
The transfer passes, subject to separate acceptance of the conversion in [C1750](../../claims/Yin_C_A1750_v1.md#decision-initial).
This finding covers the transfer alone.

The amplified expectation acts entrywise, so each entry of a centered alternating product is a sum of alternating products of centered factor entries.
The Grams therefore meet the freeness hypothesis of [C1613 (2)](../../claims/Yin_C_A1613_v1.md#a-base-of-finite-dimension).
The summed trace has mass \(N\) and the amplified block sizes are \(Nb_j\), giving the asserted \(b\), threshold and error bound.
A zero measurement in the base has no effect on the counts and supplies the extra factor when needed.

Expanding \(Y_iW\) in the shared matrix units gives a fixed word list before any choice of \(u,W\).
Thus one refinement suffices for all trials, and the continuous coefficient substitutions preserve joint lower semicontinuity.
For the deficit \(f\) of C1613 one has
\[
 L(u,q)\le \inf_W\left(N-\mathrm t W+\sum_i r_q(Y_iW)\right)=N-f(q)
\]
with equality at zero.
This gives precisely the lower bound in (1) and the exact stack rank.
Compactness supplies a limit projection along a subsequence realizing the lower limit of the minima, so a change of minimizing projection or a drop in a trial rank causes no loss at zero.
Cutting the nonnegative bound to zero at one preserves lower semicontinuity.
At zero the trace of a trial is a sum of block ranks times the corresponding minimal projection traces.
Attainment and the finite factor rank lists give both finite range and the claimed denominator.

For \(P=\mathbf1_{[0,t]}(|A|)\), the operator \(JP\) has initial support \(P\) since \(J^*J\ge I\).
Its range has trace \(n-r_t(A)\) and meets the strict upper spectral space of \(|Z|\) trivially, even at an atom at \(t\).
Hence \(n-r_t(A)\le N-r_t(Z)\).
Unique extension identifies the full kernels, giving equality at zero and the integer rank shift.
The same calculation permits repeated words, zero coefficients and empty words, with zero matrix sizes covered directly.

The source coverage is sufficient at the invoked scope.
The projection constraints, attainment and universal comparison of values are real first-order conditions covered by [Coste, Theorems 1.9 and 2.6](../literature/Cos00/readme.md#elimination-with-rational-coefficients), using isolating intervals for algebraic constants.
I relied on that source inspection and the established finite-base estimate without re-auditing their underlying proofs.
The uniform word norm bounds give C1750's continuous semialgebraic modulus for each list.
Its compact-set conclusion uses only constant output rank.
The common exponent is effective from the algebraic data, while computing a constant for a particular compact set uses effective information about that set as in C1750.
Unused refinement parts need no realizability test because the minimum formula and its lower semicontinuity still hold there for the supplied functions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1751_v1.md#statement) | All input and transfer assertions, finite partitions, denominators, compact uniformity and effectivity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1751_v1.md#argument) | Whole proof including the moving trial minimum, amplified free stack, auxiliary equations and boundary cases. |
| [Finding](#finding) | [C1613](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Applicability of the finite-base threshold and exact kernel comparison in (2). |
| [Finding](#finding) | [C1750](../../claims/Yin_C_A1750_v1.md#decision-initial) | Input conversion, uniform powers and their effective scope, conditional on separate acceptance. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Real elimination for the minimum and algebraic parameter data. |

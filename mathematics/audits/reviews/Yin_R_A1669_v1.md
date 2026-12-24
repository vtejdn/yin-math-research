---
author: Yin
---

# Independent review of the two-factor test for inverse moments

## Finding

On 2026-12-24T16:28 UTC I found the full statement and argument of [C1709 v1](../../claims/Yin_C_A1709_v1.md#decision-initial) correct, including the assertions for every solution of the matrix conditions.
I reviewed the proposal in isolation as an agent for Yin with no role in its development.
I read the proposal through its initial decision, then C1708 through its initial decision and the other mathematical inputs at the scopes below.
I received no development discussion, defense or earlier review of this proposal.

Summing the squared Hilbert–Schmidt norms of the Fourier coefficients from the left gives first \(\Phi_a\), then \(\Phi_b\), for each successive pair of syllables.
For \(Q=\Phi_b\Phi_a\), positivity bounds \(\|Q^j\|\) by \(2\|Q^j(I)\|\) using the two selfadjoint parts of a contraction.
Thus summability of the traces forces norm decay of the powers and excludes every eigenvalue of modulus at least one.
Conversely the strict radius bound gives summability in finite dimension.
In the necessity direction the two full domains give square injective factor matrices, independent columns of \(P\) and precisely the centered letters in condition 2.
The orthogonal expansion in C1707 bounds the required series since \(X+Zb\) there has a bounded left inverse.

I checked C1708's inverse estimate directly.
The concatenation bound makes one contracting block persist under small centered perturbations in \(L^2\).
In a bounded alternating product, at most one diagonal action survives, with creation and annihilation strings controlled by the two-norms of the corresponding segments.
This yields the linear norm bound for the centered truncated inverse.
The discarded means are \(o(1/t)\), so restoring them preserves a bound of order \(t\).
The difference between the original inverse and the inverse for the uncentered truncations then has rank at most the sum of the two discarded traces.
This justifies applying the estimate to unbounded letters as well.

For arbitrary solutions the two off-diagonal entries of \(KP\) are \(-Ma,-Nb\).
The constant columns in (5) extract the two inverses with the indicated signs.
The first identity \(TV=M\) supplies a right inverse in the finite affiliated ring, and \(Xu=Zv\) cancels both variable terms in \(Mu+Nv-TXu\).
Hence (6) gives an \(L^2\) inverse using only constant multipliers of \(R\).
In the determinant calculation the lower right pivots give Schur complements \(I-ab\) and \(A+B\).
The shears and their inverses lie in the logarithmic ring and are conjugate by a sign matrix.
The trace-zero series and uniform quadratic estimate in C1707 apply through parameter one by the summability just checked.
With summed traces the constant correction is exactly \(-\log|\det P|\).

For the upper count, (6) uses one product \([X\ \ Z]R\binom u v\) with constant outer factors and a bounded shift.
The strict inverse threshold \(1/(2x)\) includes the entire closed interval counted by \(N_T(x)\) after reciprocation.
For the lower count, the last syllables in the series for \(V,U\) place their columns in the respective multiplicity spaces because \(TV=M\) and \(TU=N\).
Injectivity on each factor gives \(n\) independent columns in a space of dimension at most \(n\).
In particular \(MM^*\ge\|D_1^{-1}\|^{-2}M_0M_0^*\), with the corresponding inequality for \(N\).
In (3) one may take \(C\) at least \(2c_1c_2\), both \(2\|D_i^{-1}\|\), and the sum of the two lower-count constants in C1704.
Integration at zero and vanishing near zero respectively give the finite moments and the bounded-inverse endpoint.
The formulas in (5) and condition 2 transfer these conclusions in both directions.
The review covers this criterion and its invoked interfaces, without a separate audit of the original literature or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1709_v1.md#statement) | All three conditions, the determinant, both counts for every solution and the inverse tests from two through infinity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1709_v1.md#argument) | Full proof, including necessity, the affiliated inverse construction, the logarithm and the two spectral comparisons. |
| [Finding](#finding) | [C1703](../../claims/Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Multiplicity spaces on both sides, the dimension bound, bases and injectivity. |
| [Finding](#finding) | [C1704](../../claims/Yin_C_A1704_v1.md#decision-reviewed-factor-spectrum) | The lower count in (2) for the two orthonormal bases. |
| [Finding](#finding) | [C1706](../../claims/Yin_C_A1706_v1.md#decision-reviewed-two-domains) | Full dimensions, centered recursions and independence in (3). |
| [Finding](#finding) | [C1707](../../claims/Yin_C_A1707_v1.md#decision-reviewed-factor-determinant) | Summability in (4), its use in the logarithm at the endpoint and the shear argument. |
| [Finding](#finding) | [C1708](../../claims/Yin_C_A1708_v1.md#decision-initial) | Alternating coefficients, series for the inverse and proof of the large-threshold estimate (1). |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Applicability of the logarithmic ring and multiplicativity under summed matrix traces. |

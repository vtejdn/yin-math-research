---
author: Yin
---

# Simultaneous specialization of subspaces in C3041 v1

## Finding

At 2027-01-02T06:59 UTC I independently checked the full statement and argument of C3041 v1 for Yin.
I was an isolated reviewing agent with no role in the development.
I read the fixed claim and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), then the specified mathematical inputs, without consulting assessments, prior reviews, development discussions or defenses of C3041.
I find the proof valid for (1)–(3), including preservation of inclusions, with the upstream results at the scopes given below.

### Division rings and row bases

Every finitely generated subgroup of \(G\) with finite abelianization maps trivially to \(Q\), since a nontrivial image would admit an epimorphism onto \(\mathbb Z\).
Thus [C513 v1, parts 1 and 2](../../claims/Yin_C_A0513_v1.md#statement) apply separately for the division assertion and, with the extra hypothesis, logarithmic integrability.
Right cosets preserve spectral laws and reflect affiliated units, so these conclusions restrict to the required subgroups.
A common left multiplier making finitely many coefficients bounded preserves their linear relation and detects zero coefficients by disjoint Fourier supports.
This verifies the crossed product and the independence of the powers of the cyclic lift.

The [fraction argument in C158 v3](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) uses left denominators over complex coefficients.
Here, after the initial shifts, left multiplication by each of two nonzero denominators is injective and right \(D_K\)-linear on polynomials of degree at most \(h\).
The dimension count gives a common right multiple, which also tests equality of right fractions in the series ring.
Only the division and conjugation properties already obtained are needed.

Successive pivots over \(D_{\widetilde S}\) give a unit lower triangular pivot matrix before reordering, so the normalized basis has nonnegative valuations.
For every row basis \(J\) after reduction, the constant matrix of \(B_I[J]\) is invertible.
The formal inverse of \(B_I[J]\) therefore has nonnegative valuation entrywise, and Gaussian elimination reflects invertibility back to the fractions.
Consequently \(B_J=B_I(B_I[J])^{-1}\) reduces to the normalized basis for \(J\).
No new row basis or nonzero entry in its corresponding matrix can appear.

The [restriction argument](../../claims/Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels) and [homogeneous term bound](../../claims/Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term) of C1431 v1 apply with coefficient ring \(D_N\), subgroup \(S\) of \(Q\) and kernel division ring \(D_K\).
The term at degree zero is already the whole homogeneous term.
Surjectivity forces a nonzero degree among the generating labels, so at least one positive tree disappears or strictly decreases, and every other surviving entry has a weakly smaller tree.
Since tree addition is strictly increasing in each argument, the well-order gives finite descent even if the next labels leave the kernel.
The entire descent can be chosen before specifying any tests.

### Rank and volume

Shifting a common right denominator to valuation zero leaves every cleared entry polynomial because its original valuation was nonnegative.
The constant right factor is invertible.
Polar isometries of these matrices can replace the prescribed ones by block unitary changes on the inputs, including repeated occurrences.
For rank, a single affiliated unit on the left bounds all coefficients without changing either rank.
In the triangular compression the closure of the first component of the kernel lies in the diagonal kernel, and the kernel of that component is the kernel on the remaining blocks.
Dimension additivity gives the lower bound \(d\,r(L_0)\).
If \(E\) projects onto the \(d+h\) output heights and \(P\) onto the full range closure, the range projection from the restricted inputs lies under both, hence under \(EPE\).
Right translation gives the same diagonal trace at every height, yielding \(d\,r(L_0)\le(d+h)r(L)\) for each fixed test.
The complementary projection test subtracts the meet dimension from \(b_i\), and the two identity blocks detect inclusion by equality of the sum rank with the larger dimension.

For volume, a left inverse of \(A_i\) times its polar isometry gives \(H_i^{-1}\) in the logarithmic ring, and the same holds at zero.
Polar decomposition reduces right multiplication on an injective rectangle to square multiplicativity, including when its logarithm is \(-\infty\).
A kernel persists under right units.
For a left contraction \(J\), the input subspace where \(|L|\le u\) meets the spectral subspace where \(|JL|>u\) trivially, by the norm inequality on the former subspace.
This orders the singular counts and the extended logarithms.
When \(\lambda(L_0)\) is finite, the adjoint polar isometry gives a square polynomial with logarithmic unit constant term \(|L_0|\), exactly the hypothesis of [C513 v1, equation (2)](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Subtracting the finite polar logarithms costs at most the positive part of \(\lambda(H_i)-\lambda(H_{i,0})\) per occurrence per step.
Summing over the descent for each fixed \(i\) gives \(C_i\) independent of test sizes and repetitions.
An infinite negative right side gives the trivial bound, and zero-column blocks contribute zero.

### Sources and limits

I found the source identifications sufficient for these uses.
The [JZLA20 inspection, §4, pp. 19–25](../literature/JZLA20/Yin_U001.md#rational-complexity) supplies the tree conventions and order properties.
The estimate for written expressions with formal label sets is the local C1431 argument.
[C1443 v1](../../claims/Yin_C_A1443_v1.md#statement) and [C1444 v1](../../claims/Yin_C_A1444_v1.md#statement) concern filtration maximizers and enter only for comparison.
I checked applicability of the specified inputs without independently auditing their full proofs, the original literature or the search history.
The estimate counts zero on the full input space and supplies no omitted-zero comparison when the specialized map has a kernel.
This review does not establish a uniform bound in the A0006 parameters or completion of that Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3041 v1 statement](../../claims/Yin_C_A3041_v1.md#statement) | All hypotheses and conclusions, simultaneous tests with repetitions, inclusions and full input logarithms. |
| [Finding](#finding) | [C3041 v1 argument](../../claims/Yin_C_A3041_v1.md#argument) | Entire construction, termination, rank and volume comparisons, constants and applicability of the stated inputs. |

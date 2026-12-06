---
author: Yin
---
# Projective tensor symmetry: the corrected scope

## LSW24b-U001

## Source and inspection

[Source and edition notes](readme.md).

Source edition: [LSW24b, arXiv:2301.07235v3](../../../literature/pdf/LSW24b--arxiv-v3.pdf), 30 April 2024.

Passages: Introduction, Theorem 1.1, p.3; Example 1.2, p.4; Theorem 7.6, p.24; Corollary 7.7, p.25.
Printed and PDF page numbers coincide.

Inspection: Root directly read these passages on 2026-10-15.
The classification is accepted at exact-statement/applicability depth; the example's displayed calculation and the local proof of Theorem 7.6 were read.
Its earlier tensor-product machinery and external foundations were not re-audited.
No formal verification.


## Accepted statement and correction

For C*-algebras A and B, their Banach-space projective tensor product is symmetric if and only if at least one factor is type I.
Symmetry means that the spectrum of every element of the form a* a is nonnegative.

The introduction explicitly corrects the universal symmetry assertion in [KR12](../../../literature/pdf/KR12--arxiv-v1.pdf), cited there as reference 35.
Example 1.2 embeds the nonsymmetric algebra l1(F2) isometrically as the diagonal closed star subalgebra of the projective tensor square of the reduced free-group C*-algebra.
Its norm calculation was checked; nonsymmetry of l1(F2) and inheritance by closed star subalgebras remain the source's accepted standard inputs.

## Effect on the nonlinear exploration

The [continuing nonlinear test](../../../ledger/Yin_L_F0076_v1.md) cannot use universal projective symmetry to lift the affiliated inverse of Q+i to a Banach projective inverse.
This disposes of that proposed general justification.
It does not decide invertibility of this particular Q+i, nor the actual vacuum or bounded-vector domain questions.
[C_F0142](../../../claims/Yin_C_F0142_v1.md#statement) has no dependency on the invalid universal assertion.

The consequential search started from the precise left-ideal concern recorded at [KR12](../KR12/readme.md).
Queries combined projective tensor symmetry, Kumar, Rajpal, correction and error.
Author-hosted Wiersma slides led to this primary paper; the retained paper supplies the correction and exact replacement statement.
The search stopped once that scope was verified.
No journal/preprint textual comparison or priority claim is made.

---
author: Yin
---
# Rank and determinant estimates for polynomials in a signed pair

## Finding

At 2026-12-24T00:37 UTC I independently reviewed the whole [C1518 proposal](../../claims/Yin_C_A1518_v1.md#decision-initial) dated 2026-12-24T00:36 UTC.
I worked in a separate context and took no part in developing the proof.
I read the fixed statement and argument, then the mathematical inputs at their invoked scope, without proposer discussions, defenses or prior findings on this submission.
All four assertions and the examples pass.

The three alternatives agree with C1517, including the exclusion for the marked index-five cover and the quantifier over all nontrivial subgroups on at most two generators.
For every sign choice its finite set lies in the Gaussian integers, and its potential estimate has cost \(\log 2\) even at the test points.
Both \(T\) and the cyclic Haar unitary are bounded with atomless Brown law.
The regular representation of each direct product gives independent tensor positions with product trace, so C1512 gives (1) with the same scalar maximum for both evaluations.
Zero maximum forces all coefficients to vanish by scalar interpolation.
For \(d=0\) the evaluations agree, and the determinant hypothesis where imposed gives the nonnegativity needed for (2) and (3).

I checked cyclic permanence in C1515, including convergence of kernel masses by the bounded rank error from folding the high coefficients.
Padding changes only zero singular mass.
For the integral block representation of \(R+iS\), diagonalizing the scalar rotation gives two summands interchanged by conjugation in the group basis.
Conjugation fixes the basis vectors computing the regular trace, so the two positive singular laws agree and the summed logarithm doubles.
This proves the required Gaussian integral inequality over both groups.

For \(A=P(u)\), the central substitution \(u\) gives \(A^*AA^*\) of rank \(\rho\).
The universal rank bound of C1512 and the factorization through \(A^*\) thus force the scalar maximum of \(A^*P(z)A^*\) to be exactly \(\rho\).
At each test point \(a\), binomial expansion uses only Gaussian integers, and all finite sections remain Gaussian integral over \(H\times\mathbb Z\).
Hence C1516 (4) applies with every \(l_a=0\), even if a section has kernel.
The positive singular mass of \(A\) is \(\rho\) and its norm is bounded by the total absolute coefficient sum, giving the second inequality of (2).

For (3) the partial permutation identifies the chosen square submatrix up to zero padding and permutations and has all positive singular values equal to one.
The division ring hypothesis supplies this submatrix by C1515, with the determinant hypothesis on \(H\) retained.
For the trivial group that inequality follows also from the product of nonzero squared singular values being the absolute value of a nonzero integer coefficient of the Gram characteristic polynomial.

In the stated one-point cases C1517 gives \(c_0(T)\le\log 2\).
By (1) the mass tested in C1513 (2) at zero is exactly the positive singular mass of \(P(T)\), including for bounded coefficients.
This proves (4), trivially so for a right side of negative infinity.
A constant identity gives full rank, hence zero kernel by faithfulness, and has logarithm zero.
Right cosets give copies of the subgroup representation, with the identity vector in the subgroup copy, preserving the spectral law under ambient inclusion.

The cited project inputs cover the substantive steps.
C1515 records the source for cyclic permanence and proves the instance used here directly.
I found no missing source for the additional calculations.
This review uses the accepted prerequisites at the interfaces below and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1518_v1.md#statement) | All group and coefficient hypotheses, (1) through (4), special cases and ambient inclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1518_v1.md#argument) | Whole proof, including rank, Gaussian integrality, both rectangular tests and the constant coefficient comparison. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Diffuse one-variable evaluation and universal rank bound. |
| [Finding](#finding) | [C1513](../../claims/Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Tested singular integral at zero and the one-point cost. |
| [Finding](#finding) | [C1515](../../claims/Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence, Haar and partial permutation tests, rational specialization. |
| [Finding](#finding) | [C1516](../../claims/Yin_C_A1516_v1.md#decision-reviewed-weighted-centers) | Finite-point hypothesis and rectangular bound from shifted sections. |
| [Finding](#finding) | [C1517](../../claims/Yin_C_A1517_v1.md#decision-reviewed-signed-points) | Signed scalar potential, atomlessness and cases admitting the zero test alone. |
| [Finding](#finding) | [C1498](../../claims/Yin_C_A1498_v1.md#statement) | First selection in the planar case. |
| [Finding](#finding) | [C1501](../../claims/Yin_C_A1501_v1.md#statement) | Marking and exceptional character lines in degree five. |
| [Finding](#finding) | [C1503](../../claims/Yin_C_A1503_v1.md#statement) | Local alternative of ordered right cosets or a small cover. |

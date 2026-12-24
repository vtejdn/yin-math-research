---
author: Yin
---
# Independent review of polynomial substitution for weighted pairs

## Finding

At 2026-12-24T01:04 UTC I checked the full [C1528 proposal](../../claims/Yin_C_A1528_v1.md#decision-initial) dated 2026-12-24T01:02 UTC as an isolated agent for Yin with no role in its development.
I read the statement and argument, then the cited mathematical inputs at their uses, without proposer discussion, defenses or prior findings on this proposal.
I find the proof valid given the stated [C1527 extension](../../claims/Yin_C_A1527_v1.md#decision-initial).
That premise was open in the supplied revision.
I checked its application only, so acceptance of the full result still requires resolution of that premise.

### Fixed probabilities and blocks

I read the index five condition with the nonzero real character and all changes of marking in C1501.
Its selection permits nonnormal covers in C1526, while the subgroup alternative is exactly the second hypothesis of C1526.
The planar selection of C1498 either supplies the first hypothesis or gives the specific sixfold cover below.
Multiplication by the inverse of the group lift recovers the bounded coefficient without changing its singular law.
Thus C513 applies to that coefficient over the kernel.
For blocks of size \(r\), the logarithm of \(-wI\) is \(r\log|w|\) for \(w\ne0\).
Dividing C1526 (1) by \(r\) leaves the same probability at zero for every shift.
At zero, factoring out \(X\) leaves \(I+X^{-1}Y\) with the second term of infinite order degree \(x^{-1}y\).
C1499 (6) therefore gives the larger of the two individual logarithms as a lower bound, including when the test list is empty.
Scalar weights of modulus at least one satisfy the block condition in size one.

### Sixfold cover

The fixed translation preserves the singular law and gives the two matchings with identity return.
The matching factor \(|A^2B^2C^2|\) times \(|1-B^2/(AC)|\) gives precisely the product in C1528 (2) at nonzero shifts off cancellation.
At cancellation, C1495 (3) and its logarithm calculation give \(\log|A|+2\log\max(1,|B/A|)\), the largest coefficient logarithm since \(|C|=|B|^2/|A|\).
This uses the actual relation in C1498.

For \(B=-w\), subtracting the two tests from the bound off the roots leaves \(\log|\alpha\beta|/6\ge0\).
At zero that same number is the full test value and is bounded by the larger constant logarithm.
At either quadratic root only \(\log|w|/3\) remains, with \(|w|^2=|\alpha\beta|\ge1\).
For constant \(B=\delta\), the corresponding remainder is \(\log(|\delta|^2|\gamma|)/6\ge0\).
The polynomial \(\gamma w+\delta^2\) has Gaussian integer coefficients, nonzero constant and degree one below \(m=2\).
At zero the tests give \(\log|\delta|/3\).
At its unique root the prescribed value in C1527 gives a combined \(\log|w|/2\), bounded by the largest coefficient logarithm even when \(|w|<1\).
The total weights are \(2/3\) and \(1/2\), respectively.

### Joint substitution and sources

The [HS07 source record](../literature/HS07/Yin_U002.md#hs07-u002) identifies Theorem 2.7 on pp. 7–8 for the full logarithm in a tracial state.
Boundedness gives its positive integrability hypothesis and an upper bound at each shift.
The finite lower bounds thus exclude atoms.
The single operator projections belong to their respective factors, so their meet is their product and its trace factors.
C1510 (1) now gives the product law on rectangles.
C1525 with the stated extension applies to mixed lists at zero cost, preserving the outer summed trace, including for rectangular polynomials of generic rank zero.
Restriction to right cosets preserves the matrix spectral traces in an ambient group.
The signed pairs of [C1523](../../claims/Yin_C_A1523_v1.md#statement) have the same group hypotheses through [C1522](../../claims/Yin_C_A1522_v1.md#group-inputs) and [C1517](../../claims/Yin_C_A1517_v1.md#statement), so the claimed removal of the degree loss holds.
I found no missing source for these steps.
I used the recorded source inspection and the established project inputs at their indicated scope without reauditing their entire proofs or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1528 statement](../../claims/Yin_C_A1528_v1.md#statement) | All group hypotheses, Gaussian weights, block replacements, rank, omitted logarithm and ambient assertion. |
| [Finding](#finding) | [C1528 argument](../../claims/Yin_C_A1528_v1.md#argument) | Entire proof including the test values at exceptional shifts, subject to the supplied C1527 premise. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic inverse criterion and multiplicativity for square blocks. |
| [Finding](#finding) | [C1495](../../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Two matchings and the common power identity at cancellation. |
| [Finding](#finding) | [C1498](../../claims/Yin_C_A1498_v1.md#decision-reviewed-planar-images) | Planar selection and sixfold relation after translation. |
| [Finding](#finding) | [C1499](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Infinite order binomial bound at zero. |
| [Finding](#finding) | [C1501](../../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Small covers including the nonexceptional degree five condition. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Projections on rectangles for independent tensor factors. |
| [Finding](#finding) | [C1525](../../claims/Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) | Monic tests and rectangular transfer with all costs zero. |
| [Finding](#finding) | [C1526](../../claims/Yin_C_A1526_v1.md#decision-reviewed-fixed-weights) | Fixed probabilities for three homogeneous logarithmic units. |
| [Finding](#finding) | [C1527](../../claims/Yin_C_A1527_v1.md#decision-initial) | Statement only, including the linear test with \(m=2\), its value at a root and the mixed transfer. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Full logarithmic potential formula in the normalized input traces. |

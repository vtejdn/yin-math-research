---
author: Yin
---

# Independent review of the sharp norm threshold and prescribed sizes

## Finding

At 2026-12-24T20:21 UTC an isolated agent who had no part in developing the proof checked the whole statement and argument of [C1765 v1 at its initial decision](../../claims/Yin_C_A1765_v1.md#decision-initial).
The agent received the fixed proposal and its mathematical prerequisites without proposer discussion, defenses or prior findings on the submission.
The inspection included the construction and testing argument of [C1764 v1 through its initial decision](../../claims/Yin_C_A1764_v1.md#decision-initial) and the other inputs at the uses identified below.

**Mathematical finding.** The proof establishes (1)–(3), the tests and examples under (4)–(5), and the stated consequences with the cited inputs.
No correction is needed.

* After collecting integral coefficients, every surviving coefficient has modulus at least one, as required by [C1762](../../claims/Yin_C_A1762_v1.md#arbitrary-groups).
  For a square matrix of size \(N\) with negative logarithm put \(d=2N\) and \(u=2^{-4N-14}\).
  The regular excess exceeds \(u/(\sqrt{9/2+u}+\lambda)>u/8\), and the full norm dominates the regular norm.
  This lower bound therefore applies to both infima.
* For the square copy and sum construction I count \(M_0=2s-M\) and \(5s-4M\) signed occurrences, including the \(2(s-M)\) copy incidences and the same number of partial sum incidences.
  The extra pair guarantees an interior copy even for \(M=1\) and a zero input.
  Flipping its column toggles three signs, hence the parity of the sum of the half-length parameters required for positive labels.
  Either preliminary size is at most \(8s+N/4<N\), so the remaining even increment fits on one path.
  All parameters stay between \(r\) and \(N\).
* For \(x=N/s\ge100\), the estimate in [C1763](../../claims/Yin_C_A1763_v1.md#norm) applies to every unitary representation and gives excess at most \(3\cdot2^{-x/20}\le 2^{-x/60}\).
  Each path has length at least \(2r+1\ge x/10-1\).
  A cycle traverses at least two paths, and passage between branch vertices requires a whole path.
  The disjoint interiors ensure simplicity, and the identity trees and added generator pairs connect the cover since the sign changes preserve every underlying group label.
* The copy pivot and subdivision pivot both preserve the two nullities and lift the input spectral subspaces without decreasing vector norms.
  The parity change is unitary.
  The first squared graph metric is bounded by \(1+9(s+s^2)^2\) on each side, and the second by \(1+3N\) by [C1763](../../claims/Yin_C_A1763_v1.md#the-logarithm).
  Thus the two corrections add with the stated bound and vanish for square injective inputs, including at negative divergence.
* With the two generators of [C1620](../../claims/Yin_C_A1620_v1.md#statement), \(s\le7M+4\), and no inverse generator label is required.
  The inverse of the copy pivot has two scalar chain inverses and an off-diagonal product containing just one labeled partial permutation.
  Subdivision has scalar chain inverses even on the extended path.
  Hence the shears, pivots, signs and their inverses cost only a fixed power of \(N\) in each weighted coefficient sum.
  Submultiplicativity bounds the inverse sum by \(C_\rho N^k(\|B^{-1}\|_\rho+N)\) for some fixed \(k\).
  The transferred positive singular mass forces the lower bound on the regular inverse norm, which each weighted sum dominates.
  The exponents in (3) agree with [C1620 (2)](../../claims/Yin_C_A1620_v1.md#size-depth-and-inverse-norm), and decreasing \(c\) only enlarges the counting interval.
  A fixed large \(M\) gives (2) for every large \(N\), while \(M=\lfloor N^{1-\beta}\rfloor\) gives \(N/M\ge N^\beta\) and \((1-\beta)(1+\gamma)>1\) in the claimed range.
* At a fixed maximal occurrence count, (4) makes the strict allowance exceed the exponential estimate along an unbounded sequence.
  The same size works for all smaller counts and every formal evaluation, and both kernel traces are at most \(M\), so subtracting the bounded correction transfers uniform lower bounds.
  Comparing the rational lower allowance with the dyadic bound terminates even without monotonicity.
  The [finite direct power argument](../../claims/Yin_C_A1764_v1.md#passing-to-the-restricted-tests) stays in each torsion-free class and needs only one admissible size per integral witness.
  Padding preserves rank and adjoining identities adds an integer, so nonintegrality survives.
  Adding generator pairs before choosing that size also applies to the square injective inputs of [C1114](../../claims/Yin_C_A1114_v1.md#statement) and, conditionally, [C1396 at \(k=1\)](../../claims/Yin_C_A1396_v1.md#statement).
  Their logarithms remain \(-\infty\) along the unbounded sequence.

**Sources and limits.** The cited project results supply the hypotheses and estimates used here.
I found no missing substantive source in the new argument.
This review checks those interfaces and the adaptations above, without a fresh audit of the earlier proof chains or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1765_v1.md#statement) | All quantifiers, norm bounds, graphs, weighted inverses, finiteness and rank tests, and divergent examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1765_v1.md#argument) | Whole proof including exact sizes, parity, constants, spectral and weighted estimates, and uniform and effective transfer. |
| [Finding](#finding) | [C1764 statement](../../claims/Yin_C_A1764_v1.md#statement) | Reduction, correction and testing hypotheses as used in C1765. |
| [Finding](#finding) | [C1764 argument](../../claims/Yin_C_A1764_v1.md#argument) | Copy chains, elimination, cover connectivity, uniform bounds and direct power argument at the uses in C1765. |

---
author: Yin
---

# Review of the precision and order bounds in C2886

## Precision finding

On 2027-01-01 at 06:24 UTC an isolated agent for Yin, uninvolved in proof development, checked the full statement and argument of C2886 v1 against the fixed inputs below.
No prior findings, discussions or defenses were supplied.
The argument establishes both oscillation assertions and the entrywise converse, taking the cited project inputs as given.

The fixed prefix in C2885 (4) preserves finite propagation, so there are finitely many polynomial tests at each fixed order, including all translates.
For a nonzero test on the rotation slots, the two independent circle parameters of C2881 each have exponent at least \(d_F\).
Inserting the conjugating matrices attains \(2d_F\) on the diagonal.
The signed permutation averages of the tangent \(D_0/\sqrt{15}\), up to orientation, isolate every elementary skew direction.
Taking a basis independently at each ordinary factor gives a smooth map with invertible derivative in equal dimensions.
The inverse function theorem therefore gives the open product needed for the nonzero analytic leading coefficient to survive as a Laurent polynomial.
This reasoning applies separately to every test, without any simultaneous generic choice for growing orders.
Powers reducing to the identity modulo the fixed odd modulus preserve the original congruences, including the losses from rational coefficients.
The finite subcover argument works for each required multiple because the rotation still has infinite order.

Put \(\delta=1/(m+1)\).
The cleared row sums in both embeddings bound each order \(j\) coefficient by an exponential in \(j\), so the nonzero integer norm bounds its valuation by \(O(j)\), also after undoing the clearing.
For the first differing weight \(w\) the smaller weights cost \(O(jw n^{-\delta})\), and the valuations cost \(O(j)\).
Both are \(o(w)\) uniformly through \(j\le n^{\delta/2}\), since \(w\ge n^\delta\).
Thus there is a unique least term, and terms differing in the main exponent lose at least \(n-o(n)\) digits.
All terms at the least main exponent agree at both signs by parity.
With fixed factors the corresponding gap is \(n-O(j)\) and the leading sign may reverse, except on the prescribed fixed tests.
Identically zero tests vanish on both sides.

Entry comparisons give common \(D=O(n)\).
For separated means, bounded \(D\) on a subsequence would force eventual equality on the fixed support by the growing entry precision and bounded real numerators.
Thus \(D\to\infty\), giving \(j(D)\le n^{\delta/2}\) eventually in the first case and \(j(D)+h(D)=o(n)\) in the second.
Equal target lists admit identical words.
The approximation preserves strict ratio margins before taking suprema over multiplicities, so C2885 (1)–(3) transfer even for unbounded oscillation.
Conversely the numerator difference divisible by \(2^{D+2}\) has magnitude at most \(2^{D+1}\), forcing equality, including \(D=0\).

The cited project passages supply the interfaces used.
The ordinary finite-dimensional inverse function theorem is named and applies as checked above, though no bibliographic locator for it was verified.
This review does not certify the underlying sources of the supplied Claims or resolve either lower-bound question of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Precision](#precision-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Precision](#precision-finding) | [C2886 v1](../../claims/Yin_C_A2886_v1.md#statement) | Both growth regimes and converse. |
| [Precision](#precision-finding) | [Proof](../../claims/Yin_C_A2886_v1.md#argument) | Whole argument and direct uses. |
| [Precision](#precision-finding) | [C2881 v1](../../claims/Yin_C_A2881_v1.md#statement) | Translated arrays and fixed prescriptions. |
| [Precision](#precision-finding) | [Construction](../../claims/Yin_C_A2881_v1.md#argument) | Circle, parity, congruences and coefficient estimates. |
| [Precision](#precision-finding) | [C2870 v2](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) | Averaging skew directions. |
| [Precision](#precision-finding) | [C2885 v1](../../claims/Yin_C_A2885_v1.md#statement) | Matched pairs and oscillations. |
| [Precision](#precision-finding) | [Extrema](../../claims/Yin_C_A2885_v1.md#argument) | Prefix, continuity and order of suprema. |
| [Precision](#precision-finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |

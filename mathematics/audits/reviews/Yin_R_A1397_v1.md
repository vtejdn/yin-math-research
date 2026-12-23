---
author: Yin
---
# A cyclic denominator after two projection cuts

## Finding

On 2026-12-23T16:19 UTC an isolated agent for Yin independently checked the full statement, argument and examples of [C1441 v1 at its initial decision](../../claims/Yin_C_A1441_v1.md#decision-initial).
The reviewer had no part in development and received the proposal and its cited inputs without prior findings on the submission, development discussions or defenses.
The proof establishes (1)–(3), the freeness and vanishing assertions, and the stated limits of the test.

The origin inclusion preserves trace, and the extra circle cuts the left spectral projection to trace \(1/N\) even if the original spectral distribution has atoms.
Distinct lamp coordinates give independent marks.
The two nearest marks, with zero assigned to the upper side, determine both \(k\) and \(n\), so all translated ranges in \(V\) are disjoint.
The \(n\) equal squared weights sum to one on \(P_n\).
Summing the return probabilities gives \(e^{-1}(1-e^{-1})/N\le d'\le1/N\), including \(N=2\).
In \(VV^*\) the initial projections eliminate unequal lengths and either partial trace eliminates unequal shifts.
The remaining first marginal has orthogonal terms of weight at most \(1/N\), and the second is \(d'1\).
These bounds survive translation and give the discarded squared norm in (4) even for projections unrelated to the lamps.

At the two ends of the telescoping sum, the previous and next marks respectively give orthogonality within each family.
Both families lie under \(r_0\), so the inverse bound uses \(|s^*|\) on the correct side.
The Haar law makes \((1-u)^{-1}\) affiliated with finite positive logarithm.
For finite \(m\ge2N\) the two shift intervals in the second factor are disjoint even at equality.
The cut leaves squared norm at least \(7d'/4\) on initial support of trace at most \(d'\).
Subtracting \(d'/4\) for singular values at most \(1/2\) and dividing by four gives mass at least \(3d'/8\) above the threshold.
For \(LV\) the analogous bound is \(11d'/16\).
The product thresholds \(a\sqrt N/4\) and \(2/(a\sqrt N)\) therefore suffice for the claimed \(d/64\).
When \(0<d\) and \(m<2N\), \(md<4\), and zero mass needs no construction.
Integration at a fixed cut loses at most \(\log4\) in the shift of threshold, also for \(R<\log4\).
Equal product thresholds give the reverse bound with \(C=2(\log2+J_\infty((1-u)^{-1}))\), independent of the group.

For a finite sum in \(S_{\max}A\), the two meets of low left projections give one admissible cut for all depths, so monotone convergence applies in (2).
The reverse order of multiplication allows the displayed factorization for every \(s\).
The inclusions \(A\subseteq SA\subseteq S_{\max}A\) then give the precise kernel on \(E\).
The right resolution by \(1-z\) gives (3), and when \(SA=A\) the inverse multiplier acts on the quotient.
For freeness, the second factor's shift characters act on affiliated operators by unitary conjugation.
Taking roots of unity of order exceeding the span of the exponents isolates each coefficient, which verifies independence for the rational basis of \(B\).

At \(m=\lceil R\rceil+4\) the error stays bounded for independently chosen admissible cuts.
With fixed dimensions, coordinate restrictions and reassembly preserve uniform bounds by C1311, and reciprocal positive singular values give the omitted-zero negative integral.
On the circle the intervals on either side of \(1/R\) contribute \(1\) and \(\log R\) for \(R\ge1\).
Thus unrestricted coefficients yield a nonzero invariant class even modulo \(S_{\max}A\), while C513 and C516 exclude this obstruction for the rational regular closure of the infinite cyclic group.

The cited inputs apply at the scopes below.
The logarithmic ring property uses the finite faithful normal product trace and the recorded inspection of HS07, Propositions 2.5–2.6.
The review found no missing source for a substantive step and did not repeat the primary-source audit or certify the underlying Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1441_v1.md#statement) | All groups, cuts, lengths, depths, ordered products, rational algebras and determinant-class specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1441_v1.md#argument) | Complete return and singular-value estimates, module argument, matrix application and cyclic example. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tails and (4) for fixed matrix sizes with sum trace. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Equivalence of conditions 1 and 3 for the rational regular closure, with denominators cleared. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Closure under products and sums for finite tracial algebras. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The locally indicable case applied to integral matrices over the infinite cyclic group. |
| [Finding](#finding) | [C735](../../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First-return comparison only. The new argument uses independent sites on the line. |
| [Finding](#finding) | [C1308](../../claims/Yin_C_A1308_v1.md#decision-reviewed-slice-tails) | Comparison with subtraction of separated operators only. |
| [Finding](#finding) | [C1433](../../claims/Yin_C_A1433_v1.md#decision-reviewed-diagonal-flatness) | Comparison with algebraic flatness of a diagonal action only. |

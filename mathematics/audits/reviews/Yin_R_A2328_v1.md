---
author: Yin
---

# Independent review of cyclic denominator cancellation on finitely many cosets

## Finding

At 2026-12-29T15:15 UTC an isolated agent for Yin independently checked the whole statement and proof of [C2358 v1, initial decision](../../claims/Yin_C_A2358_v1.md#decision-initial).
The reviewer had no part in proof development and received the fixed proposal and necessary inputs without development discussion, author defenses or prior review conclusions.
The proof establishes (2), recovery in (4) under (3), and the converse about a bounded product.

The spectral splitting in C2348 applies in any of the finite tracial algebras here.
A bounded summand of norm at most \(t\) forces the spectral subspace above \(t\) to intersect the kernel of the remaining summand trivially.
The latter kernel has codimension in trace equal to the range trace by polar decomposition.
For the normalized row in (2), the left and right supports of \(PB\) likewise have equal trace, at most \(\tau(P)\).
Disjoint cosets give \(\|PB\|_2^2=\tau(P)\), of which at most \(\tau(P)/4\) comes from singular values at most \(1/2\).
The bound \(\|B\|^2\le k\) and \(tPB=(tPA^\dagger)T\) give the stated constant.
This includes singular \(A\), gives uniqueness by applying (2) to zero, and the regularized row multiplier in the converse has an affiliated inverse.

The subgroup copies and regular trace in C764 preserve the counts on \(J\).
Haar measure gives both invertibility of \(1-u\) in \(U_J\) and the \(O(1/t)\) bound from the arc \(|1-z|<1/t\).
Applying (2) to \(DY\) passes the liminf condition to each \(J\)-coset.
For a nonzero residue, right normalization preserves nonvanishing and bounds every \(h_jR\).
The left spectral cut of \(D^{-1}\) makes \(PV\) a bounded multiple on both sides of \(DY\) plus a bounded term.

The meet defining \(P_n\) ensures \(P_nu^nP=P_nu^n\) and costs less than \(2\delta\) in trace.
Each orthogonal summand loses at most \(2\delta\|f\|^2\) in squared \(L^2\) norm.
In (7) the two high parts need only have bounded difference, which follows by subtracting the low contributions from \(Z_n\).
Their difference has rank at most \(2d_{PV}(t)\), while the low contributions cost \(O(t)\) in squared \(L^2\) norm by the integrated tail bound.
Writing \(a=t d_{PV}(t)\), the chosen integer satisfies
\[
  t/n\le\sqrt{a+1/t},\qquad n d_{PV}(t)\le\sqrt a+d_{PV}(t).
\]
Thus (7) divided by \(n\) tends to zero along the single chosen sequence, contradicting (6).

For a term of exponent \(j\) in (5), each signed monomial \(u^r\) in the quotient contributes the corresponding signed translate \(\alpha^{r-j}s^{r-j}f_i x_i\) after restoring the representative.
This includes negative exponents.
Since \(s\) normalizes \(M\), all the conjugates \(s^j D^{-1}s^{-j}\) belong to \(U_M\), so one common left multiplier reduces the polynomial step to bounded multiples of the same \(DY\).
Iteration therefore preserves the coefficient ring even for repeated phases.

The cited interfaces suffice, including the [affiliated operations](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [right coset decomposition](../../claims/Yin_C_A0709_v1.md#comparing-groups-on-the-same-abelian-subgroup) used in C764.
I found no missing source for this use.
This review accepts the foundational operator calculus and does not re-audit its original construction, the other results of the cited Claims or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2358_v1.md#statement) | All hypotheses, coset bounds, uniqueness, finite recovery with the phase ring, and converse. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2358_v1.md#argument) | Whole proof through (7) and the induction, including both dependency interfaces. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated operations, regular trace, subgroup inclusions and Haar spectral law. |
| [Finding](#finding) | [C2348](../../claims/Yin_C_A2348_v1.md#columns-with-coefficients-on-a-quotient) | Spectral counts from norm and rank bounds and their behavior under contractions. |

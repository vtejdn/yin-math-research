---
author: Yin
---

# Prime factors in the four-term tests near the first signed norm threshold

## Finding

On 2026-12-24T22:06 UTC I independently checked the full statement and argument of [C1781 v1](../../claims/Yin_C_A1781_v1.md#decision-initial) as submitted at 22:04 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and inspected its cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on this submission.
The argument passes conditional on the [statement of C1780 v1](../../claims/Yin_C_A1780_v1.md#statement).
I checked its application only and found no further mathematical gap or missing source at the inspected interfaces.

Along a sequence of failures with \(6t-d\to\infty\), the size and depth hypotheses of C1775 and C1777 eventually hold.
Both matching choices in each table have nonzero determinants.
Alternation therefore forces every vertex up to each mark to be present, since at a first omission one choice would require the missing edge.
Deleting the forced prefixes preserves the absolute determinants and leaves complementary terminal choices, paired by side balance exactly as in C1779.
Its component and cut vertex factorizations use only this balance and matching expansion.
They discard common nonzero factors or multiply the two smaller ratios with possible inversion.

The internal labels are trivial and each exceptional label is nonidentity because together they generate a noncyclic group.
Thus the two ports reached from one internal copy lie on different squares.
Repeated lifts of the same initial stretch at different sheets are disjoint, and the four disjoint degree-two stretches extend beyond the truncation depth \(h-1\).
In a split at a cut vertex the shortest continuation lies in the discarded side except at that vertex.
Consequently the extensions remain induced, meet the retained piece only at their terminals and use no repeated internal vertex even after projection.

The open path inverse at \(\lambda\) has norm at most \((\lambda-2)^{-1}\), uniformly bounding the minimizing extensions.
Replacing the finite path by a ray increases the subtracted diagonal by
\[
                 \frac{(1-s^2)s^{2h-1}}{1-s^{2h}}.
\]
Completing the square and using bipartite symmetry gives the claimed two-sided norm estimate.
Its error times \(2^{n/2}\) tends uniformly to zero since \(n\le d-4h\) and \(d/2-3h=1530-(6t-d)/2\).

For the two single contacts, \(2s(s^{-1}-s)=1\) gives the unit source at each contact and \(2s(1+s^2)=\lambda\) gives the two off-path equations.
The two off-path vertices are on the same side and have no edges to the extensions.
Truncation gives exactly the two boundary products in (6).
For either choice of starting port the square vector of C1774 v2 has value one there and zero opposite, with geometric tails giving form error \(O(2^{-h})\).
Only \(P_0,P_1\) contribute to (7), with \(f_1=s^{-1}f_0\) and \(f_0=\lambda s^i\) before truncation.
The positive shifted form bounds this interaction by \(O(2^{-h})\), including the shift on the uniformly bounded vectors.
Since \(h=t-510\), the two ends force \(i,D-i-2\ge 2t-O(1)\), incompatible with \(D\le d-2t+1000\).

Thus every block with at least three vertices meets the hypotheses of C1780, and a single edge has ratio one.
After division by each pair's gcd, the ratio excludes all primes above three from both entries.
The four products \(p_iq_j\) have gcd one, so the exceptional entry \(-2\) can leave at most a common factor two.
Each factor is bounded by the height of a coefficient containing it.
Positive scaling preserves rank and adds \(\rho(T_0)\log g\) to the omitted-zero logarithm, also when the logarithm is \(-\infty\).
For an injective scalar the rank is one, giving the stated equality from C1777.
Finally \(2\lambda+1<8\) justifies the proposed integer depth for square size \(N\), with \(6t-2N\to\infty\) for each fixed \(\alpha>1/3\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1781 statement](../../claims/Yin_C_A1781_v1.md#statement) | Both tables, primitivity, heights, rank and logarithms, injective equality and square specialization. |
| [Finding](#finding) | [C1781 argument](../../claims/Yin_C_A1781_v1.md#argument) | Whole deduction including the induced extensions, uniform two-ray estimate and interaction at both squares, conditional on C1780. |
| [Finding](#finding) | [C1777](../../claims/Yin_C_A1777_v1.md#decision-reviewed-two-ratios) | Central minor, label placement, signed factors, height and spectral comparison. |
| [Finding](#finding) | [C1775](../../claims/Yin_C_A1775_v1.md#decision-reviewed-two-returns) | Lift, attachment sizes and four disjoint degree-two stretches. |
| [Finding](#finding) | [C1779](../../claims/Yin_C_A1779_v1.md#decision-reviewed-two-primes) | Terminal states and norm-independent determinant factorizations. |
| [Finding](#finding) | [C1780 statement](../../claims/Yin_C_A1780_v1.md#statement) | Conditional block ratios after checking the norm and shortest-path hypotheses. |
| [Finding](#finding) | [C1774 v2](../../claims/Yin_C_A1774_v2.md#decision-reviewed-four-ports) | Square eigenvector with prescribed port value and signed geometric tails. |

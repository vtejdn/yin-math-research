---
author: Yin
---

# Independent review of coefficient lattices and the growth of modular multipliers

## Finding

At 2026-12-29T12:34 UTC I independently checked the full statement and proof of [C2328 v1](../../claims/Yin_C_A2328_v1.md#decision-initial) for Yin.
I had no role in the development and worked in an isolated context from the proposal and its declared mathematical input, without prior findings or author discussion.
The argument establishes all four parts at their stated scopes.

Each power replacement adds an incident edge and preserves every existing edge, giving \(e_v m_v\le L^N\) when vertices occur.
For an incompatible pair consisting of a clique and a tested vertex, fixing all shifts except one incompatible shift leaves at most one bad choice.
Two hits in the same left coset would put the quotient of the points, a nonzero signed power of exponent at most \(L-1\) in absolute value, in the tested centralizer.
Commutation inside the clique makes this quotient independent of the other shifts.
The probability bound \(N2^N/L<1\) gives (8) simultaneously, including the exclusion of new memberships.

Support in the original cosets implies membership in the enlarged cosets for the powers.
Thus for each contributing clique \(C\), (8) puts \(J_i\) in \(I\) and makes every vertex of \(C\setminus J_i\) commute with all of \(J_i\).
All subsets of \(J_i\) therefore extend \(C\setminus J_i\) to cliques, with the same shifts throughout the sum.
Right multiplication by \(u_v^{-\sigma_v m_v}\) samples the coefficient at the shift \(u_v^{\sigma_v m_v}\).
Factoring off the original differences therefore costs at most \(L^{Nk_i}\) in each of at most \(2^N\) groups of terms.
The empty clique gives the original row, and with no vertices this alone proves the bound.
For generation, the universal vertices generate an abelian group whose listed generators have nonzero images in its free part.
The chosen signs give strict increase of a single character for every nonempty clique of these vertices at the fixed incidence set.
Every nonempty clique containing a nonuniversal vertex strictly decreases incidence by (8).
Finite support ensures the required maximum among exceptional points, so the extremal row argument proves integral generation and hence equivalence for arbitrary abelian weights.

For (3) the noncommuting pairs form disjoint blocks commuting with one another.
Equality of two products puts the discrepancy of any one pair in the centralizer of both its letters.
Commutation with the second forces the first exponent difference to give a power central in the whole generated group.
The allowed interval forces that difference to vanish, also when there is no positive central exponent.
The same conclusion follows for the second letter, and each unpaired letter has interval length one after differencing.
Only differences within each interval matter, so the shifted boxes remain injective even when different boxes overlap.
Their number is at most \(2^d\), including the singleton case.

For (4) the integer expansion maps preserve generation at each output entry and give the entry bound \(BH\).
A rational row factorization would preserve the kernel on stacking.
Inconsistency over the rationals yields a nonzero augmented minor of order \(\operatorname{rank} A+1\le p+1\), including order one when \(A=0\).
Subtracting the lifted modular combination from its last column makes the determinant divisible by \(q\), even for composite \(q\).
The determinant expansion gives (5).
For (6) the fixed weight list gives at most \((1+2h(2\lfloor B\rfloor+1))^s\) possible entries by padding with zeros.
Only boundedly many distinct minor values can occur across all systems at these fixed parameters, so the product of their nonzero absolute values gives the asserted polynomial bound.
Moving translations left preserves the two permitted formats since a pair is unrestricted and a single common conjugation preserves commutation.

For (7) the geometric matrix sum leaves the error \((I-V)^a\), divisible by \(b^a\).
Extending a kernel vector by zero to any overgroup preserves both the kernel equation and a chosen nonzero coordinate, since left convolution by the original group preserves each right coset.
This fixes a single target row outside the rational row span for all the moduli and overgroups.
With \(p\) product terms the fixed matrix gives bounded \(H,k,D\) and \(N=O(p+1)\), so \(\log L=O(p+1)\) and \(\log B=O((p+1)^2)\).
Taking logarithms in (5) gives \(a\log b=O((p+1)^3)\), yielding the claimed eventual lower bound on \(p\).
The bound concerns the multiplier row alone.

[C2013 (1)](../../claims/Yin_C_A2013_v1.md#statement) supplies the indicated integral matrix of size two and regular rank one with identity augmentation and congruence on a finitely presented torsion-free group for each \(b\ge2\).
I checked this use at the accepted decision below.
I found no missing direct input and did not re-audit the construction, external sources or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2328_v1.md#statement) | All four parts, including the uniform bounds, both example formats and the fixed row in every overgroup. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2328_v1.md#argument) | Whole proof from the simultaneous coset tests and integral generation through central powers, minors, the least common multiple and multiplier growth. |
| [Finding](#finding) | [C2013](../../claims/Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | Applicability of (1) for the asserted examples at every modulus. |

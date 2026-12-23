---
author: Yin
---
# The Chebyshev criterion for sections on the line

## Finding

At 2026-12-23T21:14 UTC I found the full statement and argument of [C1481 v1 through its initial decision](../../claims/Yin_C_A1481_v1.md#decision-initial) correct, including the scalar examples.
I reviewed the proposal for Yin as a separate agent uninvolved in its development.
I read the fixed submission, then the cited mathematical interfaces and standard identities, without proposer dialogue, author defenses or prior findings on the submission.
This inspection covers the applications of the cited claims and makes no assessment of Task completion.

### The logarithmic estimates

The sets \(E_q\) are disjoint by reduction of the angle in \((0,\pi)\).
Under the common denominator hypothesis the atom at \(\lambda\) has mass \(d-\operatorname{rank}_K(A-\lambda I)\), so only finitely many can occur.
The sine basis gives the specialization sum with the stated diagonal trace.
At each simple zero of \(D_n\) the omitted factor leaves the product of the other factors equal in absolute value to \((n+1)/(2\sin^2\theta)\).
The correction is additive, bounded by \(3d\log(n+1)\) even in the presence of atoms, and preserves divergence to \(-\infty\).
The norm estimate then yields (5).

For a line minor, unequal least indices force a unique partner or a zero row or column.
A maximal common consecutive prefix otherwise leaves one zero off-diagonal block, so the total length of the determinant factors is at most the minor size.
Polynomial Gram traces identify finite measures on a common compact interval, which justifies passage to Borel functions and monotone truncation of the negative logarithm with value zero at zero.
Off the exceptional sets one fixed maximal minor and (5) bound the integral against \(\nu\) of the negative part of the scalar log product by \(C_0r\).
At a point of \(E_q\) the rank can fall, but every factor of a nonzero minor of the actual rank has absolute value at least \(2/q\).
The empty minor works at rank zero.
Condition (1) integrates the resulting loss \(r\log q\) for generic rank \(r\).
Adding the positive part, at most \(dr\log(\|A\|+2)\), controls the entire negative logarithm uniformly in both site sets.

### Sections and limits

In the site coordinates of C1474 the displacements are \(-2,1,4\) for \(B\), so the three residue blocks of the exterior matrix have exactly the required line form.
The identity in \(X\) gives rank \(d\) and a gap, and the reached column count is \(|P|+o(|P|)\) along every Følner sequence.
C1477 therefore gives the stated top mass limit and the upper bound.
Applying the product tail inequality in C1311 to the elimination matrix and its inverse costs at most \(\log(1+\|B\|)\) per unit of mass in either direction.
The excess mass equals the rank of \(C_P\), so only that much loss has to be compared with the direct sum of \(I\) and \(C_P\).
The exterior site estimate gives sufficiency.
On intervals of length at least six the left and right exterior rows are disjoint, with identity pivots and at most one additional block \(-A\), giving the asserted uniform inverse bound independently of (3).

For \(F_n\) the two filled columns remove just the end neighbors of the \(n\)-site block.
The two extra rows have private identity columns at \(-1\) and \(3n+8\), even when \(n=1\).
The resulting comparison with \(J_n\) costs \(O(n+1)\) and preserves an infinite loss.
A single infinite loss survives separated translation beside any interval.
In the remaining failure case the proposed lengths give \(J_n/m\to a-\gamma\) for finite \(a<\gamma\) or \(J_n/m\to-\infty\), always with \((n+2)/m\to0\).
The direct sums have finite integrals in this case.
Intervals alone attain \(\gamma\), and increasing the indices allows each centered interval to absorb the entire preceding set without affecting the limits.
This proves necessity even for increasing exhaustive sequences.

### Scalar examples and source checks

The shift from \(n\) to \(m=n+1\) and the constant \(\log\sin\theta\) leave (4) equivalent to (3) after omitting exact zeros.
In degree \(b\) the nonzero algebraic values satisfy \(|D_n(A)|\ge c^{-n}H^{-n(b-1)}\) by the field norm.
Every open interval of angles contains zeros at arbitrarily large indices, and the corresponding strict inequalities permit nested closed intervals avoiding successive rational multiples of \(\pi\).
The same \(\theta\) with \(\theta/\pi\) irrational works for every target since the interval lengths for finite \(a<\gamma\) eventually exceed \(h_n\), while length \(h_n\) itself gives divergence.
Monotonicity of \(f\) supplies the required count and \(h_n\ge(n+2)^2\) makes that count negligible.
In the indicated row coordinates compression gives \(Y_PY_P^*\), doubling the signed integral per site, and \(X^*X\ge I\) gives the global gap by polar decomposition.

I checked the normalization \(D_n(x)=U_n(x/2)\) against [NIST DLMF (18.5.2)](https://dlmf.nist.gov/18.5#E2) for the identity derived from the recurrence.
For the Cauchy–Binet step I checked [Knill, Cauchy-Binet for Pseudo-Determinants, Corollary 5](https://arxiv.org/abs/1306.0062).
The real rectangular scalar matrix has squared product of positive singular values equal to the sum of squares of all minors of its actual rank, which gives the exact inequality used.
These checks concern the statements and their applicability.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1481 statement](../../claims/Yin_C_A1481_v1.md#statement) | All four conditions under (1), the attainable limits, scalar criterion, algebraic case and dense examples for each prescribed function. |
| [Finding](#finding) | [C1481 argument](../../claims/Yin_C_A1481_v1.md#argument) | Whole proof including exact zeros, rank changes, integration, exterior estimates, detecting sets, limiting sequences and ordinary compressions. |
| [Finding](#finding) | [C1474](../../claims/Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Formula (1) and the row compression coordinates for bounded coefficients over the normal factor. |
| [Finding](#finding) | [C1477](../../claims/Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Predicted mass limit and bottom mass criterion with fixed bounded column of rank \(d\). |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tail inequality applied in both directions to bounded triangular elimination. |
| [Finding](#finding) | [C1478](../../claims/Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Comparison with the filled columns and separated translates construction, whose use on the line is proved directly in C1481. |

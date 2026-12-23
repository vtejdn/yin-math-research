---
author: Yin
---
# Independent review of the boundary criterion for uncut logarithms

## Finding

At 2026-12-23T21:03 UTC I found the full statement and argument of [C1479 v1 through its initial decision](../../claims/Yin_C_A1479_v1.md#decision-initial) correct.
I reviewed the proposal for Yin as a separate agent who took no part in its development.
I read the fixed proposal, then the mathematical inputs at their cited uses and the relevant elementary conventions.
I received no development discussion, author defense or prior verdict on this submission.

### Sections and logarithmic tails

Taking the adjoint in C1474 puts the input sites in \(P\) and the outputs in \(PS^{-1}\).
For normal \(K\), simultaneous left cutoffs of the collected coefficients preserve the distinct coset supports.
An identically zero sum then has each bounded coefficient zero, and convergence in measure recovers the original coefficients.
This justifies applying the block product rule to identities in \(U_G\) after including every intermediate site.
The ratio of the enlarged size to \(p\) tends to one by the finite union bound, and the added sites change each translate defect by \(o(p)\).

The projection estimates of C1311 bound the singular tails before integration, so their use in (4) introduces no constant depending on matrix size.
Polar decomposition preserves the positive singular measure under adjoints and reciprocates its variable for the relative inverse.
Thus (5) holds even for a section of infinite negative logarithm.
For fixed \(a\), the first two terms on its right divided by \(p\) converge by C1474 and C1477.
Under (1) the remaining normalized inverse term converges to the global inverse term, which tends to zero by integrability.
Conversely the estimate at \(2a\) bounds the upper limit of that term by \(\limsup_P F(Z_P^\dagger,a)/p+e^{-2a}r_Z/2\).
As \(a\) increases, (4) makes this bound tend to zero.
Equation (5) then forces the lower and upper limits of the normalized section logarithms to equal the global value, including at zero rank.

### Transfer and boundary

The kernel equalities give \([QT^\dagger,I]L=I\).
The outside projections in \(A^\dagger=(A^\dagger A)V(AA^\dagger)\) for \(AVA=A\) transfer positive logarithmic control to \(L^\dagger\) and make both idempotent inverses contractions.
For \(L^*\) the lower section rank bound exhausts the row count, so C1477 gives convergence and \(L_{P'}^\dagger L_{P'}=I\).
With \(D=L_{P'}Q_P\), one has \(DD^\dagger D=D\), hence \(Q_PD^\dagger L_{P'}Q_P=Q_P\) by left cancellation.
In the other direction \(Q_P^\dagger L_{P'}^\dagger\) inverts \(D\) on its range.
Zero padding preserves all positive singular values in these comparisons.

For \(z=Q_Px\), the correction \(u\) matches the exterior part, leaving \(z-Qu\) supported inside and fixed by \(Q\).
The same calculation uses \(-B_P\) for the complement.
Conversely \(Qy=Q_P(x-w)\) and \(Cy=-C_Pw\) for \(y=B_Px\), with \(C=I-Q\).
Subtracting the two inverse images recovers \(x\) modulo \(\ker B_P\), since both discarded kernel components lie there.
The factors acting on exterior sites are restrictions of enlarged sections, so (4) transfers in both constructions.
The rank bound \(n|P'\setminus P|=o(p)\) absorbs the fixed cutoff \(a\) before \(a\) increases.
Necessity uses both convergences.

### Rational case and sources

Coset translations preserve integrality after denominators are cleared.
Scaling by \(d\) adds exactly \(r_{B_P}\log d\) to the logarithmic integral, and compression bounds the positive part by \(r_{B_P}\log^+\|Q\|\).
For an ordinary integral matrix \(A\) of rank \(r\), the coefficient of \(t^r\) in \(\det(I+tA^*A)\) is the product of its positive squared singular values.
Expanding the principal minors by Cauchy–Binet gives the sum of the squares of its \(r\)-minors, at least one, including the empty minor for \(r=0\).
This uses the same [elementary coefficient calculation](../literature/Gur04/Yin_U002.md#reconstruction-of-the-capacity-argument) with the identity and the rank-one summands of \(A^*A\).
The [Følner convention](../literature/Bar19/Yin_U001.md#amenability-and-finite-support-conventions) gives right translates by inversion.
Adjoint symmetry gives the row versions.

I found no missing substantive source input.
In the two-level illustration of C1478 the identity rows at level one cover \(U\), leaving the block on \(C\) exposed to the rows at level zero.
This explains the boundary comparison without using the construction as a premise.
The review covers the cited interfaces and the entire new argument, without a fresh audit of the earlier results or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1479_v1.md#statement) | All hypotheses, both equivalences, rational splittings, the trivial subgroup and adjoint versions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1479_v1.md#argument) | Whole proof including (4) and (5), the injective stack, both boundary constructions and the determinant estimate. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Singular tail inequalities and finite positive logarithms under arithmetic. |
| [Finding](#finding) | [C1474](../../claims/Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Site blocks, simultaneous row cutoffs and the two regularized logarithm bounds. |
| [Finding](#finding) | [C1477](../../claims/Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) | Section rank squeeze and the full row rank case applied to adjoints. |
| [Finding](#finding) | [C1478](../../claims/Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Two adjacent levels as motivation only. |

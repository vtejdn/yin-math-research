---
author: Yin
---

# Independent review of the strict Gram inequality and the finite binary tree test

## Finding

At 2026-12-29T13:53 UTC I found the full statement and argument of [C2341 through its initial decision](../../claims/Yin_C_A2341_v1.md#decision-initial) valid at Git blob `a11793777205d9b13b2479f25e44f282586fffab`.
I reviewed the proposal for Yin as a separate agent with no role in developing the proof.
I read the fixed proposal first, then the cited mathematical passages at the scopes below and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I received no proposer discussion, defense or earlier review finding.

### Strictness and the two commutation assertions

For \(Z=U^*V\), cyclicity gives \(\tau(Z^*Z)=\tau(UU^*VV^*)\) and \(\tau(Z^2)=\tau((VU^*)^2)\).
Since \(UV^*=VU^*\), the latter trace equals \(\|UV^*\|_2^2\).
Thus the squared norm in (2) gives the claimed difference with the factor \(1/2\), and a nonpositive difference forces \(Z=Z^*\) by faithfulness.
Substituting \(V^*U=U^*V\) in the middle of \((UV^*)^2\) gives (7), including commutation by selfadjointness.

The specialization preserves all required identities at once.
The successive power bases are independent over the preceding fraction fields, so after clearing the finitely many denominators in the transcendence basis the successive monic quotients embed in the original field.
Evaluation therefore respects all real coordinate identities, including the real and imaginary parts of the complex equations with conjugates.
Simple real roots persist under the successive approximations, and closeness retains nonvanishing of \(A\) and \(r>1\).
Only the two identities for \(X\) and the unitarities are needed after (7).
With \(X\) counted as two factors the length recurrence for \(Y_j\) is \(L_0=2,\ L_j=2L_{j-1}+4\), hence \(L_j=6\cdot2^j-4\).
The outer conjugations account for the four factors, and the group automorphisms only relabel the inner factors.
In (8) the scalar exponent satisfies \(a_0=0,\ a_j=2^j+2a_{j-1}=j2^j\).

For length \(L\) a common denominator \(d\) of the multiplication matrices gives denominator \(d^L\) even after summing all paths at one label.
Their number is at most exponential in \(L\), independently of the group.
In fixed field degree the determinant of a nonzero coefficient's multiplication matrix is consequently bounded below in modulus by an inverse exponential, and the cofactors are at most exponential.
Applying the inverse bound to the eigenvalue in the chosen embedding gives the claimed lower bound on that coefficient.
The nonzero positive matrix \(X\) has nonzero powers, so a corresponding pair of nonzero coefficients in (8) has ratio at most \(\exp(O(2^j))\), contradicting \(r^{j2^j}\).
No injectivity enters this argument.

For injective \(A\), equality of the traces of the two support projections in a finite algebra gives full support on both sides, also for \(U,V\) by (1).
If \(U^*U,V^*V\) commute, the modulus of \(RHKT^*\) is \(THKT^*\), with full support.
If \(UU^*,VV^*\) commute, the closed affiliated product \(H^{-1}UV^*H^{-1}\) equals \(Z_1^*Z_1\) for \(Z_1=(UV^*)^{1/2}H^{-1}\).
Its expression \(RT^*(KH^{-1})\) has a positive factor of full support since the joint spectral ratio is finite and strictly positive almost everywhere.
Thus each polar unitary \(RT^*\) must be the identity, even when the inverse of \(H\) is unbounded.
In the respective cases \(U^*V=HK\) or \(U^*V=R^*HKR\) is selfadjoint, contradicting (2).

For \(B=SA\), right multiplication by \(S\) gives the second factor before adjunction as \(S^*\beta(S)\beta(A)\).
Nonzero \(AA^*\) excludes \(\lambda=0\), and the equal factor norms give \(\|A\|_2^2\le|\lambda|\|A\|_2^2\).
For \(S=I\) the difference of the squared distances in (4), right minus left, is twice the trace difference in (6) by invariance under the automorphisms and \(\tau(X^2)=\tau(D^2)\).
This proves the stated normality exclusion for identical initial factors.

### Infinite trees and effective bounds

In the exact limiting tree the normalized trace of \(UV^*\) is a sum of at most \(k^2m^2\) products divided by \(k\), allowing repeated labels.
It determines \(r_w\) by reciprocation, so only finitely many strict inequalities \(r_w>1\) need preservation in a single specialization of the common coefficient ring.
At depth \(l\) the \(2^l\) exponents \(2^{j-l}\) contribute total exponent \(2^j\).
Each expansion keeps the two children in their parent's position, requiring only sibling commutation.
The two products compared in (9) each have length \(2^{j+1}\) in the original matrices and adjoints, giving the same contradiction with the specialized minimum multiplier.
For normal children cyclicity equates the two squared norms defining \(h_w\) independently of the equation error.

The finite constraints define nested closed conditions on a common countable product.
Any true finite instance supplies word answers even for unused generators by extending its labeling arbitrarily.
Conversely a simultaneous solution determines a quotient group and an exact infinite tree, since the finite tests eventually impose every normal subgroup axiom and drive the error bounds to zero at each vertex.
Repeated slots cause no difficulty since the arithmetic count already allows them.
At an infeasible stage each of the finitely many discrete choices leaves a compact box with no solution to its polynomial constraints.
Unrejected boxes of vanishing mesh would have a subsequence of centers converging to a solution by convergence of the interval bounds.
Searching over both indices therefore finds a certificate and the stated positive bound, with an empty multiplier interval vacuous.

For (6) the subgroup generated by all translates of the collected labels is invariant in both directions.
Left shifts on the free group indices realize the prescribed compositions, and invariance of the kernel under each shift and its inverse gives genuine quotient automorphisms.
The normalization gives \(\sum_{i,j,g}|(A_g)_{ij}|^2=k\) for \(A=\sum_g A_g g\), justifying the box independently of the group.
The closed annulus and the signed upper bound on the second expression in (6) give an impossible exact limit by (4).
This verifies computability without a numerical size estimate or a bound beyond the prescribed annulus.

### Sources and limits

The five cited passages support the uses listed below.
Taking the second factor in C2015 to be \(A^*\) gives the product convention of (3).
The equal initial factors in C2339 are smooth multiplication operators outside the finite Fourier support setting.
The arithmetic and compactness arguments are supplied locally, and the affiliated inverse convention in C2319 applies unchanged under trace normalization.
I found no missing substantive source input in this proof.
I checked those interfaces only and did not reassess the other results of the cited claims.
The review leaves the general nonnormal case of (3), independent factors and the determinant questions in A0006 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2341_v1.md#statement) | All hypotheses and conclusions in (1)–(6), including both commutation assertions and uniform parameter ranges. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2341_v1.md#argument) | Complete proof through (7)–(9), both polar decompositions, automorphic applications and both effective searches. |
| [Finding](#finding) | [C2015](../../claims/Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Ordinary product proposal and the choice of adjointed second factor. |
| [Finding](#finding) | [C2339](../../claims/Yin_C_A2339_v1.md#decision-reviewed-critical-angles) | Equal positive factors in the smooth example and distinction from finite support. |
| [Finding](#finding) | [C1334](../../claims/Yin_C_A1334_v1.md#decision-reviewed-balanced-products) | Comparison of arithmetic growth with product length. |
| [Finding](#finding) | [C2319](../../claims/Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Full support and affiliated inverses for finite square matrices. |
| [Finding](#finding) | [C2293](../../claims/Yin_C_A2293_v1.md#decision-reviewed-cyclic-rank-gap) | Finite word constraints and rational interval tests on compact parameter sets. |

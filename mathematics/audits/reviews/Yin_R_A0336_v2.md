---
author: Yin
---

# Independent review of finite rows annihilating the matrix band

## Whole-proof finding

On 2026-12-12T20:02 UTC, a separately assigned Codex reviewer for Yin checked the complete working-tree statement and argument of [C_A0394 v2](../../claims/Yin_C_A0394_v2.md#decision-finite-band-rows).
I took no part in developing or repairing the proof.
I received the fixed candidate and the review instructions, with no draft, development discussion, author defense or prior verdict on v2.
I formed my findings from the candidate, the finite test in v1, the cited sources and the original Task contract before consulting the [earlier review](Yin_R_A0336_v1.md#whole-proof-finding) for context.
No earlier verdict supplies a step of this review.

The general equivalence and the compression formula hold under all the stated hypotheses.
Assuming the specified construction and estimates of Ope26e, the argument also excludes eigenvalues in the original upper band and rules out the proposed finite test there.
I found no remaining gap in either deduction.

### From a finite row to a holomorphic relation

Left multiplication by \(H\) preserves the terminal condition, including a product in \(H\) that becomes the identity.
Multiplication by \(u\) changes membership only at the identity, since \(u^{-1}\) and its image both lie outside.
Taking adjoints gives the negative sign in (2).
The product rule translates finitely many identity-fiber outputs to finite sets, also for rectangular rows.
The [MSY23 deletion calculation](../literature/MSY23/Yin_U005.md#msy23-u005) motivates the choice of terminal letter only.

On each active block the complementary spectrum is disjoint from the entire compact \(\Sigma_V\).
If \(p_V\) is the identity, the row already vanishes.
Otherwise injectivity of (3) at even one point would give a uniform lower bound nearby by compactness of the unit sphere in \(\mathbb C^{2r}\) and norm continuity.
For windows in this neighborhood, \(Q_K bPE=Q_K PbE=0\) and \(bR(s)(s-T)=b\).
By (2) the image of the pair \((J^*E,J^*X^*E)\) under (3) equals \(-Q_K b R(s)P(s-T)E\).
Its norm is at most \(\|b\|\|R(s)\|\varepsilon\), uniformly of order \(\varepsilon\) on the smaller closed interval.
The first component alone then gives
\[
 \operatorname{Tr}_r(J^*EJ)
 =\operatorname{Tr}_r\big((J^*E)(J^*E)^*\big)
 \le r\|J^*E\|^2=O(r\varepsilon^2).
\]
Subadditivity over \(O(\varepsilon^{-1})\) windows and faithfulness force zero projection on a neighborhood of the spectral point, which is impossible.
This argument also covers isolated points and endpoints.

The infinite compact set on each active block has a limit point inside the connected complementary resolvent domain.
The scalar full minors therefore vanish identically, and rescaling the two column groups at \(s=1/z\) preserves this vanishing for (4).
A maximal nonzero minor of size \(j\) gives a relation with its determinant as one component.
Each further row evaluates on that relation to a signed minor of size \(j+1\), hence to zero.
All rows are holomorphic on a common disk by the norm series, so there is no countability condition on \(H\).
The zero matrix case admits a constant relation.
Dividing out the common zero at the origin leaves a nonzero constant pair, and \(bp=0\) removes the complementary cut after multiplication by \(b\).
The series gives exactly (5), with only its first two terms capable of using \(k\) factors.

### Word comparisons and compressions

The spans obtained from a nonzero row using all products of lengths at least any fixed threshold are nonzero and invariant under further right multiplication.
Taking adjoints and using finite-dimensional unitarity gives common reducing subspaces, hence the full spaces by irreducibility.
This works separately for each choice of the weights or their adjoints and requires no assertion at a single fixed length.

At length \(m+k\) every \(u^{\pm1}\) survives, so all signs after the first \(m\) such letters are visible.
If a maximal prefix does not end in \(u\), the negative extension in (6) recovers the prefix by cutting immediately before the first appended negative letter.
Identity \(H\)-values record adjacent letters inside a power and cause no ambiguity, even for \(m=0\).
Only the term with \(-w_0\) occurs, forcing \(w_0=0\).
In (7) the negative-to-positive junction is nontrivial and determines the ordered pair.
The row \(b_gc_i^*c_j\) is nonzero, so the positive tails force \(v_0=0\).

If every maximal prefix ends in \(u\), the cut immediately after letter \(m\) in the all-positive extension recovers that prefix and forces \(v_0=w_0\).
For a prefix of length \(m-1\) not ending in \(u\), the all-negative extension cannot coincide with any extension of a maximal prefix by \(k\) factors because cancellations remove pairs.
With \(k-1\) factors a maximal prefix would have to extend without cancellation, necessarily by positive factors only, giving a different ending for \(k\ge2\).
Shorter prefixes cannot reach the required length.
Thus (6) at the lower level forces \(w_0=0\), including when \(m=1\).

Otherwise right multiplication by \(u^{-1}\) strips both top levels wherever present.
Even if a shorter word gains one letter and ties for the new maximum, a stripped maximal word attains \(m-1\) and cannot end in \(u^{-1}\).
The transformation preserves nonvanishing of the row and conjugates the spectral projection along with the operator.
Inversion of all \(a_i\) exchanges the two difference conditions, and adjoint weights have the same reducing subspaces.
The first case therefore applies afresh, without using the previous kernel pair for the new operator.

Restriction to each active summand gives coefficientwise vanishing on \(W\), which conversely suffices since the range of \(p\) lies in \(\ell^2(\Gamma)\otimes W\).
The quadratic form of \(C_F\) tests the zero extension \(b^*\delta_1\) for the row on \(F^{-1}\).
Right translation of the identity vector detects the whole column \(pb^*\).
This yields the stated kernel for every finite \(F\), including the empty set.
For \(1\in F\) the support on the identity fiber has ordinary trace \(\dim W\), positive by separation and nonemptiness.

### Source applicability and the upper band

I checked the 23 September 2026 [Ope26e preprint](../../literature/pdf/Ope26e.pdf#page=1) directly at the passages below.
In §§4.3 and 7.1 (pp. 11–12 and 26–27), the cover preserves the two orientations and (7.3) uses exactly closed walks.
Rotating to start on side \(A\) eliminates \(u\) from every relator under the invertible substitution \(\sigma=a_\sigma u\), leaving the free cyclic factor even for a label of zero weight.
The generator loop gives a diagram with all sides fixed in the second minimization of §7.2 (pp. 28–30).
For \(m\le4\), (7.5) gives \(14J_0\le18\).
One face would require twenty incidences on at most twelve arcs with no repeated face on the two sides of an arc by Lemma 7.2.
Thus length-two and length-four relations are freely trivial, giving distinct labels and both ordered difference injections after the indicated conjugation.
Formula (8.18) and §9.6 (pp. 47 and 58) give scalar multiples of unitaries even after rounding.
With fixed \(\eta\) the maximum normalized norm tends to zero by pp. 7 and 68–69, whereas one nonzero label would give \(\|T\|\le2\max_\sigma\|c_\sigma\|\), incompatible with (10.20) and nonemptiness.

Inversion on pp. 6 and 68 preserves the matrix basis.
The positive term reads \(B\) at an \(A\) vertex, giving \(X_D^*=P_BT_D\).
The domain cuts commute with the degree unitaries, so averaging against \(\bar z\) bounds the norm of the positive part of the error by (10.23).
With (10.20) this gives \(4\alpha\) for the error of \(T_D\) from the identity on the upper space and \(5\alpha\) for \(X^*-P_B\).
The unassigned part contributes at most \(4\alpha\) in norm.

Theorem 7.1, (9.6)–(9.7) and the identification of \(T_Q\) on p. 68 allow a separate full model for each assigned domain.
Disjointness gives \(\|L\|\le1\), and zero extension onto survivors makes the total quadratic form error at most \(\eta\|L\xi\|^2\).
Lemma 9.1 (pp. 50–51) then gives \(\chi\|(1-\widehat E_*)L\xi\|^2\le4\alpha+\eta\).
In (9.3) each side contributes half of the same transverse matrix form, even when \(M\) does not preserve the transverse projection.
Subtracting those forms and estimating the replacement in each slot proves (10) for every constant contraction.
No equivariance of the domain assignment is required.

On an eigenspace, compression of (2) gives \(Y^*U=U^*Y\) since \(RU=U\).
Surjectivity onto the finite-dimensional coordinate range gives \(\ker U\subseteq\ker Y\), and then \(U^*(C^*-C)U=0\) forces \(C=C^*\) there.
Right translations transport the factorization to every coordinate, giving \(RX^*e=Ce\) and \(R\xi=\xi\).
Thus \(\|(C-P_B)\xi\|\le5\alpha\).
The two spectral subspaces of \(P_B\) reduce \(C\), so the scalar rounding bound applies also at \(1/2\).
For \(M=2D_0-I_N\) it gives an error of \(20\alpha\) relative to \(2P_B-I\) on \(\xi\).
Including the unassigned part, the absolute form in (10) is at least \(1-24\alpha\) because \(M^2=I_N\).
By (10.6)–(10.7) and \(0<\chi\le1/4\) this is at least \(0.994\), exceeding \(2\sqrt{4.5/1000}\).
This contradiction excludes all upper eigenvalues.

The cited inputs suffice for the conditional application.
I did not audit the entire geometric construction or the sampling proof.
The nonempty separated upper spectrum on any active block must be infinite, since a finite such spectrum gives an eigenvalue.
Every finite stack of group-ring rows killing \(p_0\) therefore has kernel containing \(\ell^2(\Gamma)\otimes W\) and analytic rank at most \(N-\dim W\) with the unnormalized matrix trace.
This excludes \(d_F<1\) for this band, leaving the [general matrix question](../../tasks/Yin_T_A0001_v1.md#contract) unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#whole-proof-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#whole-proof-finding) | [Statement](../../claims/Yin_C_A0394_v2.md#statement) | All free product hypotheses, finite rows and compressions, and the conditional application to the original matrix band. |
| [Whole-proof finding](#whole-proof-finding) | [Argument](../../claims/Yin_C_A0394_v2.md#argument) | Entire proof from the terminal projection through the resolvent and word cases, the geometric substitution, the two model sides, the eigenvalue exclusion and the rank bound. |
| [Whole-proof finding](#whole-proof-finding) | [Geometry](../../literature/pdf/Ope26e.pdf#page=26) | Orientation in §4.3, presentation (7.3), Theorem 7.1 and the minimum diagram estimates of Lemmas 7.2 and 7.3 as assumed. |
| [Whole-proof finding](#whole-proof-finding) | [Operators](../../literature/pdf/Ope26e.pdf#page=50) | Formulas (8.18) and §9.6, Lemma 9.1, Theorem 9.2, (10.6)–(10.7), (10.17) and (10.20)–(10.23) at the stated conditional scope. |
| [Whole-proof finding](#whole-proof-finding) | [Finite test](../../claims/Yin_C_A0394_v1.md#a-test-on-the-matrix-before-scalar-compression) | Definition of the identity-fiber quantity and interpretation of the threshold. |

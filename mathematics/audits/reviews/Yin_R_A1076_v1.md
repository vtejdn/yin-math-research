---
author: Yin
---

# Independent review of conditioning under unitary twists

## Finding

At 2026-12-21T17:17 UTC I found that the [argument of C1123 v1](../../claims/Yin_C_A1123_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1123_v1.md#statement) in the working file with Git blob hash `2b5326ad2ad5de781bf63c993ac33e20bcaccec8`.
I reviewed the fixed proof for Yin in a separate agent context with no role in its development or repair.
I received the objective, scope and fixed input without proposer dialogue or defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting assessment outcomes or previous reviews.
The application to graphs still assumes the intersection equality in (3) at each incidence.
This finding gives no Task completion verdict.

### Keeping a uniform rank estimate

Regularity of \(B\) and the positive definite involution inherited from \(U\) give \(*\)-regularity in all matrix sizes.
Images, kernels and finite lattice operations therefore stay over \(B\), and the trace difference gives the rank distance along nested projections.
This gives arbitrary joins and meets by rank closedness, including the least cover \(H_0\).
The fiberwise unitary in C1102 preserves polar and spectral data and multiplies the summed trace by the representation dimension.
Starting with the group algebra, preservation of relative inverses and then rank continuity give the asserted stability of \(R_G\) and \(E_G\).

For \(Q_\lambda\) the trace lost by intersecting with \(H_0-p\) is at most \(\lambda\dim Q_\lambda\), by comparison with zero.
Its decreasing limit thus lies in \(H_0-p\), and removing that limit from \(H_0\) would still cover \(p\).
Minimality forces the limit to vanish.
The intersections with \(Q_\lambda\) and with \(L\) in (4) are orthogonal and both lie in the intersection with their sum.
Optimality bounds the gain by \((1-\lambda)\dim L\), giving (4) by the kernel on \(L\).

For a summand \(A\) of dimension \(b\), the evaluation row intertwines the joint action on \(A\otimes A^*\) with the trivial action.
The inserted column occupies the last two positions in \(A\otimes A^*\otimes A\).
It is invariant, and evaluating the first two positions after insertion gives the identity on \(A\).
Thus \(W\le\Phi_A(L)\), so \(\dim W\le b\dim L\).
Evaluation after the dual twist bounds \(\operatorname{rk}(pL)\) by \(b\operatorname{rk}(\Phi_A(p)W)\), accounting for both factors of \(b\) in (5).
The degree \(k\) monomials bound each orbit span, hence also the successive orthogonal increments by unitarity.
For inputs with earlier coordinates zero the same output coordinates vanish.
Each successive output image therefore contains the diagonal image of the corresponding input quotient, so summation gives (6) uniformly over all finite multiplicities.

### Rank transfer and both extremizers

A strict violation fixes \(0<c<t\le r\) and a nonzero \(p\) independently of \(k\).
The intersection defining \(Y\) loses at most \(r\dim Q_\lambda\) from a space of dimension at least \(t\dim H_0\).
This allows a fixed positive \(\lambda\) in (7) with \(t'>c\).
Since \(\Phi(p)\Phi(H_0)=\Phi(p)\), the image of \(Y\) under \(\Phi(p)\) is contained in \(Z^0\).
This containment suffices even if truncation makes the image smaller.

Projecting \(Z^0\) off \(\Phi(q)\) leaves dimension \(u(p-q)\).
The comparison with \(p-q\) therefore makes the full corner optimal at \(c\), so its largest spectral cut in C1106 is the corner identity.
Dividing both traces by \(\dim p\) preserves the adjoint, which takes \(\Phi(p)\)-supported inputs to \(p\)-supported outputs by the pairing.
The convex test \(x\mapsto(x-c)_+\) has infimum zero, permitting the stated error after undoing the normalization and dividing by \(r\).

In C1120 the centered Fourier block at a singleton position pairs with \(\rho_V(g^{-1})\) by cyclicity.
This kills that word, leaving \(O_s(k^s)\) words of absolute normalized trace at most \(a\).
The estimate holds uniformly for the varying rescalings because the centered factors are differences of positive contractions.
Testing the two positive parts against the same \(L\) and using \(m/k>c/r+2\eta\) gives (8) without a commutation assumption.
The finite tracial substitution formula bounds an infimum, and the extra \(k^{1-s}\) per copy permits approximation at each fixed \(k\).

In trace \(\mathrm t_k\) each \(Y_i\) has dimension \(\dim Y/r\) and each output coordinate has dimension at most \(\dim H_\lambda\).
The common twisted multiplier commutes with the scalar blocks and sends the second kernel into the first.
Its rank there equals the rank of the twisted \(p\) by invertibility on the corner.
Cancelling the multiplicity in the two kernel estimates would give
\[
           \lambda\eta\dim H_\lambda\, k^s\le (C+1)M_k^2,
\]
which fails for the chosen \(s\), also for \(r=1\).

For an optimizer \(e\) over \(B\), adding \(q\) tests the kernel of projection onto \(\Phi(e)\).
Removing \(q\) tests the complementary image at price \(r-t\), with rank \(r\dim q-u(e)+u(e-q)\).
Both tests are over \(B\), so transfer and the meet and join inequality give global optimality.
The nested extreme cuts differ only at countably many prices by faithfulness and the bounded trace.
Taking limits from either side through unique cuts gives both extremes, including endpoint atoms.
The zero corner is immediate.

### Conditioning and subgroup support

Complementation reverses the order of optimizers, so the smallest optimizer of (1) at \(rv\) gives the largest \(L_v\).
The target trace divided by \(r\) makes the twist rank preserving in every size.
For the event \(X\), C984 gives a contraction since the value above one vanishes.
Restoring the trace gives the factor \(r\) in both integral formulas.
The intersection dimensions are measurable by one-sided monotone approximation in the two levels, and the nonnegative integrals are bounded using integrability of \(Y\) and trace scaling.
This justifies (9).
The twisted trial attains equality by preservation of meets and spectral projections.
At ties the limits from below and above recover respectively the largest and smallest upper cuts.
The positive closed cuts determine the affiliated operator including its zero space.

The scalar sign on the fixed-vector summand preserves the trial ring and fixes the largest optimizer.
The two diagonal objectives then separate, giving the original cut on that summand.
The coefficient identity holds for every fixed vector separately, excluding each \(g\notin J'\).
The subgroup expectation acts on trace \(L^2\) by orthogonal projection onto the closed span of the subgroup elements, so it fixes every entry of the cut.
Spectral affiliation follows for the conditional operator.
When \(J'=J\), the intersection equality puts the largest ambient cut in the smaller trial set, forcing equality there at every positive level.
On projections this implies the almost everywhere agreement of C417.
Conversely C417 part 1 gives the intersection equality from that agreement.
Part 2 applies once agreement holds at every incidence.
Its conclusions about the original regular rings and nullity groups require each edge regular closure to be closed in rank.

### Evidence used

I checked the cited arguments at these uses against [R1074](Yin_R_A1074_v1.md#finding), [R1060](Yin_R_A1060_v1.md#finding), [R1063](Yin_R_A1063_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations) and [R942](Yin_R_A0942_v1.md#finding).
For the first three, restoring the initial selectors and omitting subsequent decisions in memory reproduced the reviewed hashes.
I used the finite tracial substitution argument and tensor estimates directly, without invoking the division ring descent conclusion.
I reused the existing evidence for [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [tracial spectral calculus](../literature/AP18/readme.md#central-spectral-variables) without a new audit of external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1123_v1.md#statement) | Both extreme cuts, conditioning in both orders, subgroup support, equivalence and graph applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1123_v1.md#argument) | Whole argument through (1)–(9), including fixed truncation, dual contraction, transfer, spectral integration and Fourier support. |
| [Finding](#finding) | [C1120](../../claims/Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Finite tracial substitutions and intersection bound, monomial count, concentration argument and complementary tests. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Normal twists on affiliated matrices, intertwiners, trace scaling, adjoint and Fourier formula. |
| [Finding](#finding) | [C1106](../../claims/Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Extreme spectral cuts and convex trace infimum on a normalized nonzero corner. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank closure, lattice operations, maximization, subgroup necessity and both graph coefficient regimes. |
| [Finding](#finding) | [C984](../../claims/Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Conditional cuts, trace identity, integrated trial inequality and one-sided limits for integrable inputs. |

---
author: Yin
---

# Separate input spaces and the obstruction from individual angles

## Finding

At 2027-01-01T20:23 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A2952_v1.md#statement) and [argument](../../claims/Yin_C_A2952_v1.md#argument) of C2952 v1.
The reviewer had no role in the construction or proof and received the fixed mathematics, the A0006 v2 contract and the indicated upstream inputs without prior findings, assessments or development discussion.
The argument establishes both assertions at the stated quantifiers.
The upstream checks below concern applicability, and the task contract serves only to delimit the conclusion.

### Joint approximation and the output projection

Take the word \(Q\) from [C2919 v1](../../claims/Yin_C_A2919_v1.md#recovering-two-costs-simultaneously) with \(kd\) even and at least six.
Its subgroup embeds in the indicated free product with trace preserved.
The identity coefficient \(D_d\) is a compression of \(Q^*ZQ\), with the same order bounds.
For powers of degree \(p\) the normalized trace discrepancy is at most \(p\) times the normalized trace square distance by telescoping contractions.

In the finite ball, inverse letters also follow every prescribed edge in reverse, so each nonempty reduced word of length at most \(R\) moves the identity.
The regular action of the finite image then gives zero normalized trace for each such word.
Writing \(P=\lambda_R(a)^{-1}\), the lower left block of the conjugate of \(q(a)Z\) is \(P^*\otimes Q^*ZQ/2\), since \(a\) commutes with \(Z\).
Thus the lower left permutation is \(\lambda_R(a)\).
The shift on the left of \(W_s\) cancels the conjugation in \(C_s\), leaving \(\rho(s)^*A_e\rho(s)\) with permutation \(\lambda_R(s^{-1}as)\).
This gives \(b^jab^{-j}\) at \(s=b^{-j}\).
The two successive left shifts multiply as \(t^{-1}s^{-1}\), while the right permutations multiply as \(\rho(st)\).
All are allowed word operations and preserve orthogonality of the full family of right translates.

Expanding a fixed product over the two block indices gives finitely many terms with free words and powers of \(D_d\) on separate factors.
Letting both \(R,d\) tend to infinity recovers the original product trace for every such product along one sequence.
A sum of \(h\) terms has spectrum in \([h\delta,h]\), which justifies taking normalized logarithms at fixed precision.

In the full conjugation the error from \(Q^*ZQ-D_d\) is tensored with a projection of normalized trace \(1/2\).
The extra copies and block permutation preserve this normalized trace square norm.
Polynomial approximation on \([\delta,1]\) transfers its convergence to the square roots.
Restriction to all identity columns converts this norm to the ordinary Hilbert–Schmidt norm divided by \(\sqrt D\).
Right multiplication by \(M^{-1/2}\) costs at most \(\delta^{-1/2}\).
The resulting orthonormal image array is therefore within \(o(\sqrt D)\) of \(VW_e\).
The real partial isometry obtained by composing \(V\) with the input word has initial and final projections of summed trace \(D\) in size \(2D\).
The complements have equal trace in the free product factor, so [real comparison](../../claims/Yin_C_A2870_v2.md#spectral-intervals-of-trace-one) and [full word approximation](../../claims/Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation) apply.
The shift and permutation preserve the error on the first \(D\) output columns for every \(s\).
Consequently their squared projection onto \(P_s\) sums to at least \(D-o(D)\).
For all \(2D\) columns, [C2933 v1 (7)](../../claims/Yin_C_A2933_v1.md#what-the-full-translation-equations-supply) gives \(\|\pi_s Z_s\|_{\rm HS}^2=D\) by traciality.
This identity requires only the bounded projection and the output word, even for the padded dyadic block.
Since \(P_s\le\pi_s\), subtraction proves (2).
The factor \(M^{-1/2}\) may mix columns, so this estimate supplies no individual angle bound in the original bases.

### Relative tests

Faithfulness and \(0\le A\le I/4\) give \(z_*>0\) for \(T\ne0\), and \(Z\ge A-A^2\) by functional calculus at every allowed precision.
The [tree argument](../../claims/Yin_C_A2919_v1.md#the-normalization-and-the-trees) applies also to indices \(1,\ldots,n\), with signs dominated coordinatewise in absolute value by the unsigned action on absolute values.
Thus \(\bar C\ge I/4\), and in a sign direction the identity terms cancel, giving \(\|D_\omega(C)\|\le\sqrt{n-1}\).
Congruence costs at most four.
For distinct paired indices \(p,q\), the two mixed products in \((U_p-U_q)^2\) have vanishing trace even after multiplication by \(Z^2\).
This yields \(\sigma\big((C_p-C_q)^2\big)=\mathrm t(Z^2)/(2k)\ge z_*/2\).
The difference is a contraction and multiplication on both sides by \(\bar C^{1/2}\) contracts the trace norm, proving (8).

Projecting the individual images onto the paired orthonormal output vectors gives a contraction with diagonal Gram matrix and normalized squared column error at most \(\theta_j\).
The two Gram matrices differ by at most \(2\sqrt{\theta_j}\) in normalized Hilbert–Schmidt norm.
Orthogonal projection onto diagonal matrices thus gives (9) in the common column coordinates.
Scalar Jensen in those coordinates bounds the average negative logarithm of the diagonal mean by \(K_0\).
Continuous truncations pass this bound to a joint subsequential law on the compact cube, ruling out zero mean almost surely.

For either matrix mean or diagonal mean, the spectral fraction below \(\alpha\) is at most \(K_0/\log(1/\alpha)\).
Capping the inverse square root multiplies \(R_\omega\) on both sides by a contraction equal to the identity off this subspace.
The rank fraction of the change is at most twice that bound, and both norms are at most \(n\) by the order bounds on \(D_\omega\).
Telescoping therefore bounds the change in normalized moment \(p\ge1\) by \(4pn^pK_0/\log(1/\alpha)\).
At fixed \(\alpha\), polynomial approximation and (9) identify the two capped limits.
Removing the cap is justified by this uniform estimate and bounded convergence for the scalar ratios.
All the resulting directions use one joint scalar law.

For \(|t|<1\) the middle factor \(I+(t/n)R_\omega\) is bounded below by \(1-|t|\).
Congruence by \(\bar B^{1/2}\) therefore permits [C513 v1 multiplicativity](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) for bounded invertibles after dividing the summed trace by the matrix size.
No uniform inverse bound for \(\bar A\) is needed in this identity.
The rational weights are positive with equal total on both sides, so clearing denominators adds the same logarithmic term to both volumes.

Failure of finite separation produces a sequence matching every rational test in the limit with all angles tending to zero.
One further subsequence suffices for the finitely many true directional laws on \([-n,n]\), even with varying precision.
The locally uniform logarithm series identifies every positive moment from the rational tests, and unit mass gives the constant moment.
Compact support identifies the laws.
Intersecting the finitely many sign bounds forces \(\sum_i|r_i|\le4\sqrt{n-1}\) almost surely, whereas the coordinate tests force its expectation to be at least \(nz_*/4\).
This contradicts (3) and gives one finite list and tolerance for fixed \(T,n,K_0\).
At fixed \(m\), \(K_0=\log m\) suffices.
Neither assertion settles the original determinant lower bounds.

### Source scope

The cited project arguments supply the required interfaces.
I found no missing mathematical premise and did not re-audit their external sources.
The finite ball argument proves the needed instance of residual finiteness of free groups directly.
I found no attribution for that established result in the supplied mathematical sections and did not inspect bibliography or assessment sections outside the assignment.
The remaining source check is to confirm a matching reference for this attribution in the responsible material.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2952 v1 statement](../../claims/Yin_C_A2952_v1.md#statement) | Both assertions, common indices, separate subspaces, fixed and uniform precision quantifiers. |
| [Finding](#finding) | [C2952 v1 argument](../../claims/Yin_C_A2952_v1.md#argument) | Entire proof, including all new constructions, estimates, limit passages and cited interfaces. |
| [Finding](#finding) | [C2919 v1 statement](../../claims/Yin_C_A2919_v1.md#statement) | Polynomial block, trace conventions, word selections and distinction from a common compression. |
| [Finding](#finding) | [C2919 v1 argument](../../claims/Yin_C_A2919_v1.md#argument) | Individual tree action, real word density and constant coefficient approximation on the subgroup. |
| [Finding](#finding) | [C2870 v2 comparison](../../claims/Yin_C_A2870_v2.md#spectral-intervals-of-trace-one) | Equal real complements in the enlarged factor. |
| [Finding](#finding) | [C2933 v1 argument](../../claims/Yin_C_A2933_v1.md#argument) | Trace identity (7) and real orthogonal extension for the output test. |
| [Finding](#finding) | [C513 v1 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Bounded invertible factors and trace normalization only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, with no completion finding. |

---
author: Yin
---
# Independent review of the valuation at a loss of rank

## Finding

At 2026-12-22T01:13 UTC I found that the [argument of C1191 v1](../../claims/Yin_C_A1191_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1191_v1.md#statement).
I checked Git blob `204d1882f8a8e93eed838360224ed35f67481d35`.
This finding concerns the Claim alone.

I reviewed the proof for Yin in a separate agent context and took no part in its development or repair.
I received the objective, fixed input, scope and applicable rules without proposer dialogue, author defenses or prior verdicts.
I formed my initial findings from the statement, argument and mathematical inputs before consulting assessment tables or reviews of the inputs.

### Scalar tests and graph equations

For an integrable real variable \(Z\), the increase in absolute deviation as a center moves to the right of a median is the integral of \(2\Pr(Z\le t)-1\) over that interval.
The analogous left comparison and the triangle inequality give the asserted minimization and factor two, including when a median is an atom.
Finiteness at one real center already gives integrability.
The bound by \(\log 2\) holds also at zero.
Polar decomposition puts the two nonnegative logarithms for \(x,x^\dagger\) on the same singular variable with equal zero masses, so half the difference of the two centers suffices in the reverse implication.

For a rectangular \(Y\) the image of \(Y^*\) on affiliated columns is the initial support module of \(Y\).
The kernel of \(Y^*\) is the complementary module to the final support of \(Y\).
The two equations for \(w\) therefore prescribe \(Yw=YY^\dagger z\) and select the unique solution on the initial support.
This verifies the extension of C516 to relative inverses of matrices and affiliated inputs, including zero maps.
The independent witnesses make every prescribed right side in (6) attainable.
Clearing denominators in \(D\) preserves the kernel and leaves the selector rows integral.
Thus each needed scalar test really occurs as an entry, also for expressions involving nested relative inverses.
In (7) the kernel of the stack is exactly the kernel of the output map restricted to \(\ker D\).
The difference of the kernel dimensions is the rank of that restriction by polar decomposition, with no injectivity assumption on the auxiliary coordinates.

### Laws and bounded centers

The rank inequalities control each entry by the matrix rank and the matrix rank by the sum of the entry ranks.
They give a two-sided star ideal of negligible errors.
The four relative inverse identities pass to this quotient, where uniqueness follows by comparing the two selfadjoint image idempotents and the two initial ones.

I used uniform tightness for each generator across the family, automatic under a common norm bound for that generator.
Tightness along the ultrafilter suffices for the additional coordinates.
Continuous cutoffs at \(1\) exclude an endpoint atom in each limiting contraction law.
C1077 allows arbitrary index sets, so all these coordinates have one realization without intersecting infinitely many sets in the ultrafilter.
Polynomial substitution preserves the quadratic tests.
In particular the [spectral measures in C1074](../../claims/Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) use the full column count for a rectangle, and taking square roots gives weak convergence of its singular laws.
Errors vanishing in measure then have zero limiting operator by faithfulness.

For (8) the excluded dimension in each input coordinate is at most the sum of the excluded entry dimensions in that column.
On the remaining direct sum each single-entry operator has norm at most \(s/h\).
Integration adds at most \(\log h\) to each entry's positive logarithmic moment, and the relative inverse exchanges the two logarithmic tails off the kernel even for rectangular matrices.
With bounded centers this gives tightness and bounds the positive mass below \(e^{-T}\) by a constant times \(1/T\).
Cutoffs at zero recover the kernel trace, while the relative inverse identities identify every limit evaluation.
Thus the kernel of evaluation is exactly the negligible rank ideal and all matrix ranks agree.

### Moving centers and the valuation

An unbounded center along the ultrafilter escapes with a fixed sign, reversed if needed by taking the relative inverse.
For a scalar projection expression \(p\) of limiting trace less than one, the rank of \(yp\) stays bounded away from one, so (9) bounds its center and (1) bounds its positive logarithmic moment.
Intersecting the high space of \(|y|\) with the range of \(p\) gives the lower norm bound for \(yp\), first with a finite upper cutoff.
The integral of the discarded mass in (10) costs \(M_j\) on the zero atom and at most \(|\ell(s)-M_j|\) at each positive singular value \(s\).
This proves (10) with the stated zero convention.
Taking \(p=x^\dagger x\) forces any limiting scalar rank below one to vanish.
Both supports of every remaining scalar are full in the quotient, so its relative inverse is two-sided.
Elimination now computes the limiting matrix rank over the division ring.

For a nonzero class, the centered logarithmic tail bound and the vanishing kernel mass give intervals of fixed positive lower and finite upper endpoints after rescaling.
For two representatives the two good spaces and the kernel of their difference have positive common dimension, excluding separation of their centers by an unbounded amount.
For products the cost of requiring the right image to lie in the left good space is bounded by the discarded target dimension.
The product bounds on the resulting space and the bounds for the independently centered product overlap for sufficiently small discarded traces.
This gives additivity modulo bounded centers.
For a nonzero sum the same comparison needs only upper bounds on the summands.
The sign in (2) consequently gives the valuation inequality, adjoints preserve the center, and the escaping center gives a nontrivial value.
Tightness of a generator rules out escape to positive infinity of its center.

### Leading coefficients and detection of rank loss

The bounded subgroup is a rational vector subspace, so a rational linear complement gives the required additive section.
When \(v(x)=\gamma\) the shift \(m(x_j)+\sigma(\gamma)_j\) is bounded along the ultrafilter, so the shifted logarithm on the nonzero part has bounded absolute integral by (1).
The kernel mass tends to zero, so each fixed continuous truncation of the absolute logarithm incurs vanishing error there.
Monotone convergence gives the claimed integrability and the zero kernel gives affiliated invertibility.
At strictly higher value the rescaled variable vanishes in measure, also for a zero class since scaling preserves rank.
For each fixed sum, product or adjoint the section identities and negligible rank errors pass to the common realization.
The resulting maps have precisely the strictly higher filtration pieces as kernels.
Distinct formal degrees separate their images, and degree zero preserves the unit and the generator law.

For a minimal pivot \(a\), an entry \(b\) below it and an entry \(c\) to its right, the left and right elimination coefficients use \(ba^{-1}\) and \(a^{-1}c\), respectively.
Both have nonnegative value and the correction \(ba^{-1}c\) has value at least \(v(a)\).
The multipliers and their inverses therefore reduce over the residue ring, giving exactly the two counts in (4).
Full column and row factors over the generated division subring keep their one-sided inverses in the ambient ring.
The Gram ranks then give invertibility of the square Gram matrices, which descends by elimination.
The displayed relative inverse has selfadjoint support products and satisfies both inverse identities.
This works also in the residue realization and covers the zero matrix separately.

If polynomial ranks all agreed, (7) would transfer their equality to every regular expression evaluated with the same syntax.
At each scalar inversion in a division expression the preceding nonzero operand would then have nonzero residue, hence value zero.
The induction would put the entire division ring in \(O\), contradicting nontriviality.
For marked groups, word tests identify the limit and a nonzero element of its group algebra over \(k\) acts nontrivially on the identity vector.
It thus has nonzero residue and value zero.
All matrix ranks over that algebra in the second case are integral, so a nonintegral rank excludes that case even after passage to a subsequence approaching the same marking.

### Source coverage

I checked the relevant graph construction against [R459](Yin_R_A0459_v1.md#finding), the bounded transforms against [R1034](Yin_R_A1034_v1.md#finding) and rectangular spectral recovery against [R1031](Yin_R_A1031_v1.md#finding).
Restoring each initial selector and omitting the later decision reproduced the corresponding reviewed blob for C516, C1077 and C1074.
I found no unresolved source dependency at this scope.
I used the recorded inspections of [relative inverses and regular closure](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [affiliated operations by closure](../literature/Miy26/Yin_U004.md#miy26-u004), [support traces](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness), [product ranks](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) and [product compactness](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) without a new audit of the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1191 statement](../../claims/Yin_C_A1191_v1.md#statement) | Both scalar tests, the dichotomy, all matrix and marked group conclusions and the graded realization. |
| [Finding](#finding) | [C1191 argument](../../claims/Yin_C_A1191_v1.md#argument) | Whole argument through (10), valuation, joint realization, elimination, detection of rank loss and subsequence consequences. |
| [Finding](#finding) | [C1077](../../claims/Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Joint affiliated realization on arbitrary coordinate sets, tightness at the endpoint and continuity for polynomial singular laws. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph equations on right affiliated columns and the scope of their use for the selectors and rank difference. |

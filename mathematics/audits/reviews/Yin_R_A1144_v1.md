---
author: Yin
---
# Independent review of the affine pencil test for logarithmic dispersion

## Finding

At 2026-12-22T01:22 UTC I found that the [argument of C1193 v1](../../claims/Yin_C_A1193_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1193_v1.md#statement).
This includes independence of the pivot values under arbitrary diagonalizations over the valuation ring.
Rank continuity for torsion-free groups remains a separate question.
I make no Task completion judgment.

I reviewed the mathematics for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the objective, applicable rules and fixed inputs without development dialogue, author defenses or prior verdicts.
I checked C1193 at Git blob `f00aa0b324e357a65ad091fe0922f4f11c277b2c` and C1192 at `6d3069fe181426935c223b1d401ce279ac79bbed`.
I formed my initial findings from the statements, proofs and mathematical inputs before consulting assessment tables and previous reviews.

### The ray and the logarithmic tails

In C1078 (2) the empty background and cyclicity of the rectangular trace give the integrand in \(f_M\) after division by two.
Its increasing limit counts precisely the positive singular mass.
For a singular value \(s>0\), integrating the absolute discrepancy on either side of \(t=-\log s\) costs \((\log 2)/2\) on each half-line.
The kernel contributes nothing, so restriction to \(t\ge0\) costs at most \(n\log 2\).
The off-diagonal selfadjoint dilation doubles the positive singular mass even for rectangles, which verifies both factors of one half before taking distance.

The upper tail \(A\) of the real logarithms includes the kernel exactly for \(t<0\), giving \(A(t)=n-b_M(e^t)\) there.
Rounding a decreasing right continuous tail down at ties preserves right continuity, including at a half-integer plateau.
The integer endpoints give a list of exactly \(n\) real atoms with multiplicities.
The area identity in C1192 therefore proves (3) even for infinite cost.
Adding identity blocks shifts the tail by an integer on the negative axis, and a fixed positive scaling moves only the support logarithms by a fixed amount.
This proves the clearing of rational denominators.
The positive part costs at most \(n\log^+\|M\|\) for nonzero \(M\), uniformly for each polynomial template at a fixed tuple length.

For products the extra codimension on the low space of the right factor is at most the trace of the discarded target projection.
Integrating at threshold \(\sqrt s\) thus costs at most twice the sum of the two positive logarithmic moments.
For an \(h\)-term sum the shift by \(\log h\) costs at most the total input widths times \(\log h\).
The restrictions are bounded on these spaces, so the closed operations agree there with the indicated sums and compositions.
Both signs of a block shear obey the resulting bounds, giving the absolute logarithmic cost required in C1192 (3) by passage to the inverse.
Each enlargement of a product term decreases the total excess length and uses bounded polynomial shear coefficients.
The identity pivot then costs zero in C1193 (3), proving the equivalence of the affine and polynomial tests.

### Loss of rank

The fixed norm bound permits diagonal extraction on words and the tracial realization of C1077 after rescaling.
For a fixed matrix, polynomial approximation on a common compact interval for \(M^*M\) gives weak convergence of the singular measures with the full column mass.
On a unit interval whose median \(c_j\) escapes below \(-T\), the mass at or above \(-T\) is at most the total error divided by \(-T-c_j\).
On the other intervals the mass below \(-T\) is bounded by the stated estimate for bounded medians.
Thus at continuity thresholds one may add the mass at or above \(e^{-T}\), then let \(T\) increase to obtain (4).
The kernel never enters the escaping mass.
With no escape the negative integral stays bounded, and the converse tail estimate \(L_-/T\) gives rank continuity when the negative integrals are uniformly bounded.

In this bounded case C1191 (6) applies separately to \(x\) and \(x^\dagger\).
Coordinate compression cannot increase the high mass, and the positive logarithmic moment of a polynomial relative inverse is the omitted-zero negative logarithmic moment of the polynomial.
This controls both scalar moments.

In the other case take a subsequence with loss \(l>0\).
The tensor law has product support traces and its moments converge to those of the product with the fixed factors.
For each fixed \(h\), further extraction leaves the already determined loss \(lb^h\) unchanged.
Integrality for \(h=1\) forces rational \(b\), and every power of its reduced denominator must divide \(l\).
This includes \(b=0\) and proves integrality throughout the family.
Applying (4) along a sequence approaching any limit gives integrality there as well.
The argument requires the tests at all concatenated lengths, with no bound uniform in \(h\).

### The small scalar and the two eliminations

C1191 (7) transfers integrality to regular expressions before any use of the scalar dispersion hypothesis.
Every nonzero scalar then has both supports full, so elimination over the actual division ring computes affiliated rank.
The limit minor \(Q\) stays full eventually by lower semicontinuity and integrality.
A subsequence on which \(L_+(Q_j^{-1})\) diverged would force a rank loss by (4).
The empty minor has zero cost.
One fixed nonzero complementary entry survives on a subsequence, giving a full border of size \(r+1\) with limit rank \(r\).
The two shears compare its law to the direct sum with the scalar complement.
Subtracting the tail of \(Q\) in the area identity costs at most its absolute logarithmic moment against \(r\) zeros.
This proves (5), which also bounds the distance of the scalar mean from the escaping center.

The full rank factorization and Gram formula of C1191 work on every pivot branch, including the zero rank case treated separately.
The finite elimination gives finitely many rational expressions with defined inverses.
Exchanging input and output in the auxiliary system preserves unique solvability precisely on an invertible branch.
This justifies (6) without any uniform estimate on \(H^{-1}\).
The polynomial realization of (7) uses only \(Q_j\) and identities as diagonal blocks.
Triangular substitution bounds the positive logarithmic moment of the inverse uniformly by fixed sums and products, and the auxiliary block itself is norm bounded.
The shear estimate and removal of its logarithms at bounded cost thus control \(w(W_j)\) uniformly.

For the second elimination keep \(Y\) fixed.
The finite value of \(w(H)\) at that tuple gives integrability about the chosen medians, hence \(L_+(H^{-1})<\infty\).
The commuting tensor factors give the product singular law on the support of \(a_j Z\).
The positive part is 1-Lipschitz, so (5) costs at most \(C\operatorname{rk}Z\) in (8).
The first integral tends to zero by domination by the positive logarithm for all sufficiently large \(j\).
Only the upper limit must be bounded independently of \(Y\).

The Schur complement is \(a_j^2x\) because the two factors commute across the tensor product.
Twice applying C1192 (3) with \(e^{-c_j}a_j\) costs at most \(2C\), also for nonnormal \(a_j\).
For \(x\ne0\) the translated law has mass one and no kernel correction.
At \(2c_j+u\) the other tail tends to the integer width of \(H\).
The distance integrand is bounded by \(1/2\) on every finite interval in \(u\), so bounded convergence there followed by monotone exhaustion gives the common bound for \(w(x)\).
The finite list of templates, the zero scalar and the factor two from median to mean give condition 3.
C1192 supplies the equivalence with condition 4, which includes polynomial matrices.

### Pivot values and group scope

The strict inequalities define a right submodule because coefficients in \(O\) have nonnegative value.
Left multipliers and their inverses preserve the target inequalities, while right multipliers induce residue automorphisms.
For a diagonal entry of value at most \(\gamma\), the corresponding coordinate must have strictly positive value.
Every residue vector vanishing in those coordinates lifts by choosing exact zeros there.
Thus the codimension counts precisely the finite values at most \(\gamma\), including ties and negative values.
These counts determine the multiset, and equality of values gives bounded differences of the corresponding centers along the ultrafilter.
This extends the comparison from the pivot algorithm without assuming invertible lifts of arbitrary multipliers.

The concatenated regular markings generate the direct product and its identity vector gives the product trace.
Torsion-freeness is preserved.
Integral word templates have uniformly bounded norm, and zero padding preserves the positive singular law for a rectangular template.
This verifies the stated specialization to the uniform question.
For one-dimensional scalar tuples the ordered logarithms form a step function constant on each unit interval, while a positive scalar decreasing to zero loses rank.

### Source coverage

I checked the relevant portions of [R1143](Yin_R_A1143_v1.md#finding), [R1142](Yin_R_A1142_v1.md#finding), [R1034](Yin_R_A1034_v1.md#finding) and [R1035](Yin_R_A1035_v1.md#finding).
For each of C1192, C1191, C1077 and C1078, restoring the initial selector and omitting the later decision reproduced the corresponding reviewed blob.
For the choice of diagonalization I used C1192 only for its pivot procedure, with the additional independence argument checked above.
I used the recorded inspections of [affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004), [support traces](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness), [product ranks](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) and [relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) without a new audit of the originals.
For attribution, the elementary enlargement is [Higman's trick in Coh06, Section 5.8, printed p. 311](../literature/Coh06/Yin_U002.md#coh06-u002).
Its two shear identities survive evaluation with adjoints and relations.
C1193 proves the reduction directly and supplies its own logarithmic estimates.
I found no unresolved source dependency in this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1193 statement](../../claims/Yin_C_A1193_v1.md#statement) | All four tests, variants, determinant criterion, failure consequences, pivot invariance and group specialization. |
| [Finding](#finding) | [C1193 argument](../../claims/Yin_C_A1193_v1.md#argument) | Whole argument through (8), including the order of limits, uniformity, tensor powers, both eliminations and residue codimensions. |
| [Finding](#finding) | [C1192 statement](../../claims/Yin_C_A1192_v1.md#statement) | Unit-interval criterion, choice of centers by the pivot algorithm and absolute integral cost of invertible multipliers. |
| [Finding](#finding) | [C1192 argument](../../claims/Yin_C_A1192_v1.md#argument) | Area identity, expansion and truncation, lifting the elementary operations and controlling a rank discrepancy. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Graph representations (6) and (7), valuation and rank loss, projection estimates, Gram formula and pivot algorithm. |
| [Finding](#finding) | [C1077](../../claims/Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Tracial realization and uniqueness of the limiting contraction law under a common norm bound. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#what-the-points-are) | Quadratic observation (2) with the summed trace and empty background for rectangular matrices. |

---
author: Yin
---

# Independent review of the decomposition and the affiliated tracial law

## Finding

At 2026-12-21T10:34 UTC I found that the [argument of C1062 v1](../../claims/Yin_C_A1062_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1062_v1.md#statement) and both examples.
I checked the working file with Git blob hash `5ea12e4caa4244f78e1de1f4f511c607ac457de9`.
The decomposition and the construction of points from affiliated operators work without the inverse hypothesis.
The recognition of every continuous point and the uniqueness of its generated realization use that hypothesis.
This finding concerns the Claim alone.

I reviewed the mathematics for Yin in an isolated agent context and took no part in developing or repairing the proof.
I received the objective, the assigned Claim and its inputs, and the applicable rules.
I formed my initial findings from the mathematics before consulting the assessments or earlier project reviews.
I had no proposer discussion, author defense or prior verdict on C1062.

### Subtraction and continuity

The positive form comparison in C1059 gives scalar calibration, monotonicity and diminishing gains before any bound on the point.
In (3) the two comparisons for \(t\ge1\) squeeze the limit with background \(tS\) between limits with background \(S\) at scales \(a/t\) and \(a\).
Inverting \(t\) then covers every positive background scale.
The common scale \(\min(a,t)\) bounds the stacked value from below, and taking the limits in the stated order gives the missing inequality.
Thus comparison for \(w\) follows by scaling the observations while keeping the backgrounds fixed.

When \(C=DX\), the added background squares have identical pullbacks and the two successive observations have total Gram matrix \(C^*C\) on the left and \(D^*D\) on the right.
The difference of gains therefore has the required order in the limit.
The discarded square \(Z^*Z\) in the general case contributes a nonnegative remaining gain, since (3) bounds the gain of \(w\) by the original gain.
This also gives nonnegativity with empty background.
Direct sums, pullbacks and convex combinations pass through the finite limits, and taking the limit in any proposed decomposition forces its invariant term.
The square bound and substitution by \(Y\) yield the stated two subadditivity inequalities for \(w\).
Scalar matrices have zero invariant term, so the matrix units extend the generator test to every rectangle, including zero maps.

### The graph and the denominator

The adjoint identity and the row estimates give the asserted matrix criterion for \(B\).
The witness \(Z\) for the bound on \(b\) has its own bound from the same equality.
Thus the cone over \(B\) supplies the scalar test needed for the bounded representation.
I checked the quadratic comparison, slope argument and bounded recognition in C1059 against [R1018](Yin_R_A1018_v1.md#finding).
The C1059 text with its initial selector and without the later assessment reproduces the hash reviewed there.

Both algebraic graph projections have bounded entries before representation.
The bound by \(v(hE)\) persists after increasing the background and gives finite slopes even though \(X\) may have no finite second moment.
For additivity the decreasing increment in \(u\) is at the same time an increasing secant slope, with limit at zero squeezed between \(\ell(F)-u\ell(E)\) and \(\ell(F)\).
The complementary graphs give lower bounds \(n\) and \(p\) summing to the entire trace, so both inequalities are equalities.
Cauchy–Schwarz for the positive difference identifies the functional on the graph corner.
The lower coordinate projection pulls back to \(sX^*X\), giving precisely the factor \(1/s\) in (5).

For \(s>0\) the denominator in the scalar integral is at least \(\min(s,1)\).
The continuous right derivative thus integrates on compact subintervals by concavity.
In (6) at \(t=1\) the integrand increases to \(-\log\lambda\) as \(\delta\) decreases to zero.
Continuity of the point makes its integral finite, excluding a kernel by faithfulness even when zero is in the spectrum.

### Extension and converse

The left and right denominators are covered by the same calculation for \(X^*\) and \(X\).
Clearing them gives (7) for every bounded input whose product is bounded.
For a product, stacking \(Z\) and \(XZ\) makes \(b,Zb,XZb\) bounded simultaneously, so both products agree after multiplication by the same invertible affiliated image of \(b\).
The sum uses the common denominator for \(X,Z\).
The adjoint formulas and scalar coordinate maps then give a single unital representation.
In each realization the squares force boundedness on \(B\), and the fractions force the rest of the images.
The trace on \(B\) fixes the inner products of a dense subspace in each generated tracial \(L^2\) space, giving the asserted normal identification.

I checked the affiliated operations and polar and spectral calculus in the undated AP18 draft, printed pp. 102–106, including Propositions 7.2.1 and 7.2.3 and Theorem 7.2.8.
Affiliation uses commutation with unitaries in the commutant.
The same hypotheses hold in each nonempty square amplification with normalized trace.
I checked HS07, author edition pp. 3–7, Definition 2.1, the fraction criterion and the product and sum arguments in Propositions 2.5–2.6, including the two printing issues recorded in the source unit.
I accept these inputs at their stated scopes without a full review of their foundational proofs.
Matrix units and finite sums give the entrywise criterion, and multiplying the normalized logarithmic identity by the matrix size gives the summed trace convention.

All three factors of \(I+P+Q\) have trace-integrable logarithms and bounded inverses, so the determinant identity gives the increment without an indeterminate subtraction.
Inversion reverses the order above \(I\) by the indicated congruence, and the resolvent integral gives monotonicity by nonnegative integration.
The contraction bound and the polar decomposition match the two nonzero spectral measures with the summed traces.
Different kernel dimensions contribute zero to the logarithm.
This proves the comparison, and the integrable logarithmic bound gives continuity at zero.

### Recovery and examples

The invariant term drops out of the large-scale quotient and can be subtracted exactly at every positive scale.
Near \(s=1\) the geometric expansion is uniform on the whole denominator interval.
The known mass \(n\) completes the moments, including the information at \(\lambda=1\) that gives the kernel of \(\pi(X)\).
Zero output rows give mass \(n\) at zero, and zero input width gives the zero measure.
The displayed majorant at infinity is integrable by (6).
Boundedness in both directions follows from C1059 and uniqueness of the generated realization.

For rational functions the real evaluations verify the inverse hypothesis and eventually preserve every fixed comparison with its finitely many witnesses.
The poles after substituting \(1/t\) have integrable logarithmic singularities even at the endpoints, while \(1/t\) itself has divergent first moment.
The rational determinant at infinity has finite degree growth, and a fixed \(a>0\) changes each term \(\log(1+\sigma^2)\) by at most \(2\lvert\log a\rvert\) under \(\sigma\mapsto a\sigma\).
The resulting invariant term is one on \(x\), so the examples separate points with identical recovered measures.
I checked KSV23, arXiv v2, Theorem A and §4 on pp. 3 and 7–9, for the comparison with power integrability and the use of resolvents only.
No moment theorem enters the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1062_v1.md#statement) | Decomposition, generator test, recognition under the inverse hypothesis, uniqueness, boundedness and recovery. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1062_v1.md#argument) | Whole proof, both implications, all limiting steps, finite rectangles and both rational examples. |
| [Finding](#finding) | [Quadratic points](../../claims/Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | Comparison, empty dimensions, normalization and scalar bound. |
| [Finding](#finding) | [Positive forms](../../claims/Yin_C_A1059_v1.md#slopes-in-a-quadratic-background) | Comparison and calibration before boundedness, and additivity and linear extension of finite slopes. |
| [Finding](#finding) | [Bounded recognition](../../claims/Yin_C_A1059_v1.md#recognition) | Bounded tracial GNS realization, formula, converse, uniqueness and norm bounds. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Affiliated algebra, closures, polar decomposition and spectral operations in finite tracial amplifications. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic class, finite matrices, determinant products and trace normalization. |
| [Finding](#finding) | [Sources and scope](../../claims/Yin_C_A1062_v1.md#sources-and-scope) | Source conventions and the comparison with KSV23 on moments and resolvents. |

---
author: Yin
---
# Singular value quantiles away from exceptional trace levels

## Finding

At 2026-12-21T21:04 UTC I found that the [argument of C1158 v1](../../claims/Yin_C_A1158_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1158_v1.md#statement).
I checked the working file with Git content hash 76837bb08aafd33d1d4b682ed38569a87a65ad7a for Yin in a separate agent context with no role in proof development or repair.
I received the fixed proposal, scope and applicable rules with access to the mathematical inputs and no proposer discussion or defense.
I formed my initial findings before consulting the assessments and prior project reviews.
This finding gives no Task completion judgment.

### The exceptional set and quantile comparison

For order one, C1151 (5) counts the orders strictly below \(l\), which by integral support are exactly those through \(l-1\).
In the converse direction the finite transfer in C1155 preserves the flags, the coefficients of multiplication and the order of the differences.
The selected differences include zero, so a nonnegative threshold works even at the first jump.
The two masses then lie in the same interval of C1155 (1), whose width tends to zero.
Change of constants to the algebraically closed residue section preserves the mass.
Truncation above the transferred threshold preserves the height integrals on a right neighborhood and hence their right derivative there, including an atom at the threshold.
Taking \(l\) strictly above the threshold is essential at an integer.

The two Toeplitz ranks have a common parameter tuple of coefficients, with a zero second rank when \(l=1\).
On its specialization set each rank is bounded above by its extended value by C1152 (2).
The deficits are nonnegative and their sum can be made arbitrarily small by the same formula on the block sum.
This verifies both inclusions after closure in (1).
The trivial valuation at the generic point has only zero and infinite orders, with mass \(\beta\) at infinity.
The same specialization inequality bounds each evaluated kernel mass below by \(\beta\).
The closed lattice assertion follows directly from (1).

On the magnitude axis the mass strictly below \(e^{-t}\) is \(n-\mu_\alpha([0,t])\) for \(t\ge0\).
Limits and the total mass account for the weak cuts, zero and magnitudes above one.
The gap \(g\) therefore keeps every cut on the same side of \(\delta\) under the table error, including the cut at a quantile atom.
For \(Q>0\) put \(T=-\log Q\).
The closed order mass at \(T\) is at least \(n-\delta+g\), whereas for \(t<T\) it is at most \(n-\delta-g\).
After the loss in C1157 (1) the represented masses through \(T+Cb\) and \(t-Cb\) are respectively strictly above and strictly below \(n-\delta\).
These are closed upper tails of singular values, giving both inequalities in (5) on letting \(t\) increase to \(T\).
For \(Q=0\) the second bound holds at every finite threshold and forces represented quantile zero.
At a fixed complex evaluation the zero and infinite orders match the vanishing pattern, so a finite \(b\) suffices for all thresholds.

### Charts and the global quotient

The product ideal is nonzero on smooth complex affine space.
Once its transform is principal in a local domain, division by its generator in the displayed sum gives at least one unit summand.
Cancelling the other factors proves principality for each individual factor.
Prime coordinate parameters then give the monomials, and each transformed pair ideal gives divisibility in one direction.
The successive Jacobian factors have exponents \(c-1\) for the corresponding codimensions \(c\), with previous exceptional components still monomial in adapted coordinates.
Properness permits finite covers and uniform unit bounds over the required neighborhood.

For positive weights the leading parts are finite polynomials and their product is nonzero.
Birationality and injectivity into the completion give trivial kernel on the original polynomials, hence mass \(\beta\) at infinity.
Pairwise divisibility fixes the outcomes of every order comparison, including the products comparing differences.
For \(\delta>\beta\) the common rule must select a finite position, so (6) holds with the same row for every positive weight.
Nonnegativity on the whole positive orthant forces each exponent to be nonnegative.
At a coordinate zero the clipping level is finite for each fixed threshold.
The affected tests eventually clip to that level, while the other discrepancies stay bounded by the unit estimates.
The two bounds for a fixed positive model quantile thus survive, and if the model quantile tends to zero the second bound alone applies at every fixed threshold.
This checks (2) on the divisors without assuming continuity of the represented quantile.

For a common cone vector the two translated weight rays have order discrepancies bounded independently of their scale.
Applying the valued comparison in both directions and dividing log quantiles by that scale gives agreement on the closed overlap, including its faces.
Eliminating variables from the system on \(D'\) with \(d_D\le1\) retains the same projected left sides on homogenizing the bounds.
Unbounded positive values of \((h-h')x\) would exclude every upper bound and allow value one in the homogeneous projection, contrary to agreement on the intersection.
Rescaling and finiteness of the chart family give the common integer penalty.
The resulting maximum agrees with each prescribed form on its cone and is Lipschitz.

Exponentiation changes the maximum of minima to a minimum of maxima of positive Laurent monomials off the test zeros.
The product over all factors divided by the largest product omitting one factor gives exactly the smallest factor, also for a singleton.
Clearing powers and adjoining the common product of tests leaves two finite nonempty families of nonzero polynomials.
Properness gives a limiting lift along a subsequence for the upper estimate at a common zero.
Approaching any lift by points outside the coordinate divisors gives the lower estimate by continuity of the chart monomial.
This proves the upper limit convention in (3).

The lists in the argument of C1157 come from the order tables, so a change of realization permits the same charts and polynomials with new constants.
For groups the comparison uses valued data for \(G\) and represented data for \(H\), both subject to the determinant bound.
The word tests are fixed by the gap at \(G\) and are independent of \(b\).
This gives the same constants on the marked neighborhood and covers the zero conclusion below \(\beta\) even when \(b\) depends on the evaluated tuple.
All polynomial operations after the integer tests preserve integer coefficients.
No lattice for neighboring ranks enters the argument.

### Volume and the excluded level

The sum inequality of C1146 bounds every positive tail of the coefficient error by tails of finitely many fixed affiliated matrices at thresholds tending to infinity.
Comparing in both directions at continuity points gives weak continuity of the laws and hence measurability of the quantile.
Away from the exceptional sets the change of variables counts each point once and uses the squared complex Jacobian magnitude.
The centered charts suffice for the upper bound after shrinking the ball, and a smaller polydisc in any chosen chart gives a lower bound.
Positivity at the center forces every chart exponent \(a_j\) to vanish.
Otherwise the radial substitution gives rates \(2(b_j+1)/a_j\) precisely for \(a_j>0\).
The simplex sections for the slowest rate give the power \(l'-1\) in its tail.
The remaining rates have a finite exponential moment at that rate, so convolution preserves the comparison, also when the shifted threshold is negative.
Taking the largest multiplicity at the minimum rate proves (4), and the integral at equality diverges since \(l\ge1\).
This estimate is for a fixed trace level.

The wrapped density integrates to one on every horizontal and vertical slice, and positive density almost everywhere preserves generic matrix ranks by the minor test.
Removing the phase gives the two displayed singular values.
For \(0<s<\rho\) the first block contributes \(\max(0,1-\rho^2/s+s)\) and the last contributes \(F(s/\rho)\).
The unique intersection in the argument has \(0<F<1\), so it is exactly the first point of accumulated mass one.
The three orders on the specified curve are \(0,2,1\), placing one in (1) at \(l=2\).
Symmetry of the density gives the factor \(2(1-v)\) in the difference law.
The prescribed derivative is positive almost everywhere and integrable since its primitive tends to zero at the left endpoint.
Consequently \(-\log\rho=t+\psi(t)+O(1)\) by (7).
The linear choices yield \(1+1/(1+c)\), and the alternating choices increase strictly with \(\psi(t_j)/t_j\) tending alternately to infinity and zero.
Continuity supplies every intermediate limit, and the formula excludes limits outside \([1,2]\).

### Sources and limits

I checked the relevant arguments and their uses against [R1098](Yin_R_A1098_v1.md#finding), [R1103](Yin_R_A1103_v1.md#finding), [R1105](Yin_R_A1105_v1.md#finding), [R1107](Yin_R_A1107_v1.md#finding) and [R1108](Yin_R_A1108_v1.md#finding).
Restoring the initial selections and omitting later decisions in memory reproduced the reviewed hashes, with the original wording of the finite positive order in C1151 and the original C1148 locator in C1157.
The present use has order one and the corrected [C1148 passage](../../claims/Yin_C_A1148_v1.md#the-complex-observation-sets) gives the complex lifts.
I reused the [regular local ring source checks](../literature/The26b/readme.md#yin-on-regular-parameters) for completion and prime parameters at smooth points.

I checked Włodarczyk's published [Theorem 1.0.1(a)–(b), p. 781](../../literature/pdf/Wlo05.pdf#page=3) and accept its principalization statement for the indicated product without a new audit of the resolution algorithm.
I checked Mustaţă's [Theorems 1.1–1.2 and proof sketch, arXiv v1, pp. 6–7](../../literature/pdf/Mus12--arxiv-v1.pdf#page=6) for the comparison with inverse powers of sums of squares.
The distribution estimate with logarithmic multiplicity is proved in C1158 itself.
I found no unresolved source issue affecting these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1158_v1.md#statement) | All four parts, including (1)–(4), realization and marked group uniformity, local integrability and the excluded level. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1158_v1.md#argument) | Whole proof including (5)–(7), simultaneous approximation, divisor limits, cone descent, volume and the varying joint laws. |
| [Finding](#finding) | [C1151](../../claims/Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Integral order support at value one, Toeplitz increments, height integrals, right derivatives and finite mass. |
| [Finding](#finding) | [C1152](../../claims/Yin_C_A1152_v1.md#decision-reviewed-moving-exact-points) | Specialization formula (2) on each block and their sum, and the generic rank bound. |
| [Finding](#finding) | [C1155](../../claims/Yin_C_A1155_v1.md#decision-reviewed-ordered-groups) | Transfer of flags and comparisons, common interval widths, extension of constants and finite tables on all cuts. |
| [Finding](#finding) | [C1157](../../claims/Yin_C_A1157_v1.md#decision-reviewed-all-scales) | Clipped comparisons at every threshold, lists from ranks, integer tests and word conditions uniform over groups satisfying the determinant bound. |
| [Finding](#finding) | [Wlo05](../literature/Wlo05/readme.md#yin) | Theorem 1.0.1 on the product ideal in smooth affine space, centers and simple normal crossings. |
| [Finding](#finding) | [C1146](../../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Affiliated sum and tail estimates for weak continuity and measurability. |
| [Finding](#finding) | [Mus12](../literature/Mus12/readme.md#yin) | Theorems 1.1–1.2 and their change of variables calculation for comparison and attribution. |

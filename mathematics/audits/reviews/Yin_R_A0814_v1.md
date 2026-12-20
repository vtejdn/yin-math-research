---
author: Yin
---

# Normality, holomorphic matrix probes and the rank of the generated star algebra

## Finding

At 2026-12-20T04:06 UTC I independently reviewed the entire statement and argument of [C858 as registered at 2026-12-20T04:03](../../claims/Yin_C_A0858_v1.md#decision-initial) for Yin.
I was a separate agent with no part in proof development.
I received the fixed claim, the applicable rules, its mathematical inputs and the [early spectral mapping test](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope.
I read the claim first and then traced the uses of its dependencies, including the source checks cited below.
I received no proposer discussion or prior verdict on C858.

**Mathematical finding.**
The argument establishes both parts with the given tracial ranks, summed external traces and the same choices of operators at all probe sizes.
This is a result for the specified observables in the one-generator test.
It leaves the general unification and torsion-free group questions of A0009 open.

### The point test

In (7) of C852 take \(A(z)=zI-X\), \(A'=I\), \(\epsilon^2=u\) and \(\Delta=4\partial_{\bar z}\partial_z\).
This gives \(2u\tau(H^{-1}K^{-1})\) for the Laplacian.
The positive lower bound permits the trace differentiation of [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) locally at every \(u>0\).
The second \(u\)-derivative is \(-\tau(H^{-2})/2\).
Polar decomposition gives equal positive spectral masses for the two Gram operators, and equal total trace gives equal zero masses too.
Thus the difference in (1) is half the trace of the square of the self-adjoint difference of inverses.
Faithfulness gives equality exactly when \(H-K=X^*X-XX^*=0\), independently of the center and scale.
The test uses derivatives at that point.

For commuting real and imaginary parts, \(Q_y=|z-X|^2\) in C847 and its third kernel at dimension and exponent two gives (2).
The integral outside radius \(r\) about each spectral point is \(u/(r^2+u)\), including total mass one at \(r=0\).
This proves weak recovery against bounded continuous tests by integration over the spectral probability.

### Simultaneous comparisons and closures

Distinct weights of product one exist in every required size, for instance \(c_j=2^{j-(d-1)/2}\).
The same diagonal similarity acts on both sides of every probe with the respective row and column multiplicities.
Each finite collection of entries has a common annulus containing the circle.
The rotated scalar fibers have the same integrated traces and ranks by Haar invariance.
Their spectral union is compact, and localization of a fixed fiber kernel vector on shrinking arcs rules out a bounded inverse at each point of the union.
A holomorphic function on a neighborhood of that union respects the square similarity by its resolvent integral.
For rectangular probes the right multiplier is onto and the left multiplier is a bounded isomorphism of the closed ranges, preserving dimension by polar decomposition.
The maximal-minor argument includes the zero matrix separately with rank zero.
Exceptional sets may depend on the probe since the assertions compare integrated quantities.

For each scalar shift the bounded determinant formula applies with normalized state, and multiplying its logarithm by the external size restores the summed trace.
The two similarity factors have reciprocal positive determinants, so a zero determinant remains zero and the full logarithm remains \(-\infty\).
The shifted potentials therefore have equal distributional Laplacians with the mass convention of C852.
Injectivity removes just the zero atom, which suffices for agreement of the omitted logarithms.

The diagonal gauge leaves only the wrapping entry with power \(z^d\).
Interpolation and the adjacent non-wrapping units generate all constant matrix units even for \(d=2\).
The powers \(X^d\) and \((X^*)^d\) supply both Laurent directions.
Each nonzero central denominator vanishes only on a Haar null set, so its affiliated inverse is available already for scalar division closure.
Conversely an expanded rational matrix of deficient field rank has positive kernel trace, and a full square one has its field inverse almost everywhere.
This verifies both closures and the faithful rank formula with divisor \(d\), attained at a diagonal unit.

The final localization argument of C833 applies independently of its free-pair construction.
In a proper convex decomposition each component attains the size bound on every full square matrix.
Both therefore extend across the localization of C814.
The Schur difference determines the rank of each localized matrix, so the weighted sum of the extensions equals the localized tracial rank.
Positivity forces both to vanish on the kernel of the map onto the rational closure.
The equivalent primitive diagonal units there have ranks summing to one and elimination fixes all rectangular ranks.
This proves extremality even among arbitrary normalized Sylvester ranks.
For \(Z\), integrality means all matrix values of the specified Haar rank on the scalar Laurent algebra, as follows by clearing monomials and taking minors.
A universal assertion about other Sylvester ranks on that algebra would fail for a mixture of two distinct point evaluations.

### Separating probes

The singular row pencil has output Gram blocks \(I+XX^*\) and zero.
The positive block alone contributes with coefficient \(1/(2d)\) on the ordinary log determinant.
Strict convexity at the distinct logarithmic weights of mean zero gives the stated strict inequality.

In size three the squared weights meet the same product and distinctness conditions.
Transpose commutes with the scalar resolvent calculus and preserves each singular list, including multiplicities at zero.
It exchanges the two diagonal Gram lists, which are different.
The interpolated projections both select index zero for \(X\) and select indices one and two for \(Y\).
For the final pencil the lower diagonal block before elimination is \(2I+2X^*X\) and the subtraction is \(I-(I+XX^*)^{-1}\).
Combining the two determinants gives factors \(11/2,11,7\) for \(X\) and \(5,10,17/2\) for \(Y\).
The products \(847/2\) and \(425\) are distinct, and the half logarithm with normalized internal trace gives precisely the coefficient \(1/6\).

### Source coverage

I found no unresolved source dependency at these uses.
I checked the bounded positive-sandwich argument in FK52-U001 and its [full determinant convention](../literature/MS24/Yin_U001.md#determinant-convention).
For the primary-source statements I relied on the recorded checks in [R807](Yin_R_A0807_v1.md#finding) for HS07 Theorem 2.7 and Lemma 2.8, [R802](Yin_R_A0802_v1.md#finding) for AP18 Appendix A.1, and [R787](Yin_R_A0787_v1.md#finding) for Li21 Theorems 2.4 and 8.4 in the [full square localization](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
The evaluated matrices are bounded, the normal coordinates commute, and the full maps here are between finite free modules of equal size.
I did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0858_v1.md#statement) | Both identities, all dimensions and holomorphic matrix levels, the tracial ranks, closures and both separations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0858_v1.md#argument) | Whole proof including derivative and trace conventions, all simultaneous choices, the gauge and localization, and the two explicit determinant calculations. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Mixed derivative (7) for a scalar shift and Brown measure for a bounded square matrix. |
| [Finding](#finding) | [C847](../../claims/Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Formula (3) on the commuting pair at exponent two. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded similarity and the zero determinant case. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Simple Artinian rational closure and extremality by localization and descent. |

---
author: Yin
---

# Spectral mapping and the classical divisor with a moving image

A polynomial matrix often has linearly dependent columns at a typical parameter.
For the [classical test](../tasks/Yin_T_A0009_v1.md#flexible-milestones) the positive singular values in such a family see both the common zeros of its maximal minors and the variation of their direction.
We describe these two contributions and their behavior under resolutions of a trace and changes of parameter.

## Statement

### Change of parameter and change of trace

Use a homogeneous matrix polynomial \(A\) of grade \(D\) with the notation of [C853](Yin_C_A0853_v1.md#two-measures-on-the-projective-line).
Thus \(\rho_\epsilon\) is the adjusted positive measure on the sphere and \(J(a)\) the excess jet dimension at the point \(a\).
Let \(\mathcal R(A)\) consist of all its weak subsequential limits as \(\epsilon\downarrow0\).
This is a nonempty compact connected set of measures of mass \(D r\), where \(r\) is the maximum rank.

1. For a nonconstant rational map \(g:\mathbb P^1\to\mathbb P^1\) given by a pair of forms of degree \(l\) without a common zero, form the homogeneous substitution \(A\circ g\) of grade \(Dl\).
   With \(e_g(x)\) the local degree, one has
   \[
        J_{A\circ g}(x)=e_g(x)J_A(g(x)),\qquad
        \mathcal R(A\circ g)=\{g^*\rho:\rho\in\mathcal R(A)\}.        \tag{1}
   \]
   Here \(g^*\) counts each preimage with local degree.
   The weak limits correspond along the same sequences of scales.
2. Resolve a marked law \(\lambda\) of the finite list of coefficients, using real and imaginary parts, by [C849](Yin_C_A0849_v1.md#factorial-resolution-of-a-marked-law).
   Write \(A_\eta\) for the corresponding polynomial at a factorial law and \(\mu=\mu_\lambda\).
   Then
   \[
       r=\int r_\eta\,d\mu,\qquad
       J(a)=\int J_\eta(a)\,d\mu,\qquad
       \rho_\epsilon=\int\rho_{\eta,\epsilon}\,d\mu .                \tag{2}
   \]
   If the fiber measures converge for almost every \(\eta\), the global measures converge to the integral of the limits.
   This needs no integrability of the unregularized fiber logarithms across the factors.

### Recovery on matrix fibers

Suppose almost every factorial law has a finite matrix algebra \(M_{q_\eta}(\mathbb C)\), with normalized trace.
The scalar case \(q_\eta=1\) almost everywhere holds exactly when all the real and imaginary parts of the coefficient entries commute with each other.
Commutation of the entries without their adjoints is insufficient.
Then the projective limit is unique without any determinant-class hypothesis.
Every atom has exactly mass \(J(a)\).

At such a fiber expand the polynomial in ordinary complex matrices and write \(l_\eta=q_\eta r_\eta\) for its ordinary maximum rank.
On each affine chart let \(m_\eta(z)\) be the vector of all minors of size \(l_\eta\).
For size zero use the constant vector \(1\).
At a point put \(v_\eta(a)=\min_j\operatorname{ord}_a m_{\eta,j}\), using infinite order for an identically zero component.
After division by any local common factor leaving a nonvanishing vector, call the result \(h_\eta\).
The limit is the integral over the fibers of the measures
\[
  \frac1{q_\eta}\sum_a v_\eta(a)\delta_a
     +\frac1{\pi q_\eta}
       \frac{\|h_\eta\|^2\|h_\eta'\|^2-
                     |\langle h_\eta,h_\eta'\rangle|^2}
                   {\|h_\eta\|^4}\,d^2z .                          \tag{3}
\]
The second term is zero exactly when the projective direction of the vector is constant on the fiber.
The integral of the first term need not be atomic.
In the square generically invertible case on a fiber, the first term counts the zeros of the determinant and the second vanishes.

In particular for \(A(z)=zI-B\) on such fibers the limit is the average counting measure of the eigenvalues with algebraic multiplicity divided by \(q_\eta\).
For an outer matrix of width \(n\), the total mass in this monic case is \(n\).
For a single normal element \(B\) at outer width one this gives its spectral probability.
For a rational function \(p/q\) with no poles on the spectrum of that normal element, the spectral measure of \((p/q)(B)\) is the corresponding pushforward, with support the image of the spectrum.

## Argument

### Parameter changes

At every positive \(\epsilon\) the smooth expressions in [C853, (3)](Yin_C_A0853_v1.md#a-positive-measure-including-infinity) vary continuously in that parameter on compact charts.
Thus the cluster set is the nested intersection of the nonempty compact connected closures of the images of \(0<\epsilon<1/j\), using weak compactness for positive measures of fixed mass on the sphere.
This proves the topological assertion.

In local coordinates the map \(g\) at \(x\) takes the form \(w\mapsto w^e\), \(e=e_g(x)\), after changes of coordinate.
Indeed take an analytic \(e\)-th root of the nonvanishing factor in the leading term locally and use the inverse function theorem.
The homogeneous substitution also multiplies the target matrix by a nonzero scalar frame locally.
These changes do not affect jet dimensions.
For order \(ek\), separation of the coefficients into residue classes modulo \(e\) gives \(e\) independent copies of the original order-\(k\) truncation.
The generic rank is unchanged by surjectivity of \(g\).
Since excesses increase in order, the subsequence \(ek\) suffices for the supremum.
This proves the first formula of (1).

For measures define pullback by
\[
     \int b\,d(g^*\rho)=\int\sum_{x\in g^{-1}(z)} e_g(x)b(x)\,d\rho(z)
\]
for continuous \(b\).
The sum is continuous, since in each local power model the branches near a point coalesce with their full multiplicity.
Compactness excludes other branches entering from outside the chosen neighborhoods of the finite preimage.
Every fiber has total multiplicity \(l\) by the fundamental theorem of algebra in homogeneous coordinates.
Hence pullback is weakly continuous and injective, since \(g_*g^*\rho=l\rho\).

In the domain chart choose the auxiliary scale \(\epsilon^2(|g_0|^2+|g_1|^2)^D\) for the two local forms of \(g\).
Where \(g_0\ne0\) the adjusted potential of the substitution is the target potential evaluated at \(g_1/g_0\) plus \(Dr\log|g_0|\).
Use the other chart when \(g_1\ne0\).
The displayed additional term is harmonic on its chart.
The chain rule and the change of variables on the regular branches give exactly \(g^*\rho_\epsilon\), since neither smooth measure gives mass to the finite critical set or its image.
The auxiliary scale divided by the ordinary projective scale for grade \(Dl\) is smooth and strictly positive on the compact sphere.
As in [C853](Yin_C_A0853_v1.md#a-positive-measure-including-infinity), the adjusted potential difference tends locally to zero in \(L^1\) by the bounded scale derivative and almost everywhere maximal rank.
Thus the two measures have the same limits along each convergent sequence for the original measures.
Conversely take a converging subsequence of the original measures whenever those of the substitution converge.
Injectivity of pullback forces all such subsequential limits to coincide.
This proves (1).

### Resolving coefficients

By [C849, (2)](Yin_C_A0849_v1.md#transport-of-the-data) rank, nullity and regularized logarithms integrate over the factorial measures for every fixed matrix and parameter.
The quantities are jointly Borel in the law and the parameter, since traces of continuous spectral functions are locally uniformly approximable by word formulas and kernel mass is a monotone limit.
The generic rank of a fiber is Borel by lower semicontinuity of the rank in the parameter and supremum over a countable dense set.
Apply Fubini to area on either affine disk, using maximal rank almost everywhere on each fiber and for the global curve by [C852](Yin_C_A0852_v1.md#the-same-count-on-a-whole-domain).
This proves the first identity in (2), and also the identity for generic nullities.
For the second, integrate the jet nullity at every fixed order and point and use monotone convergence of the nonnegative excesses as the order increases.
Use the generic nullity identity also in the adjusted logarithm.
At fixed positive scale on compact chart sets all those integrands are bounded by the coefficient bounds and the scale.
Testing the Laplacian against smooth functions proves the last identity in (2).
It extends to continuous tests by positivity, compactness and the common upper bound \(Dn\) on total mass.
The same reasoning gives Borel dependence by a countable determining set of smooth tests.
Bounded convergence in that formula proves the assertion about fiber limits.

### When the fibers are scalar

If the real and imaginary coordinates commute, [C849](Yin_C_A0849_v1.md#transport-of-the-data) gives a measure concentrated on scalar evaluations.
Conversely if the measure is concentrated on such evaluations, the squared trace norms of the commutators of all those self-adjoint coordinates are zero by integration.
Faithfulness gives their actual commutation.

### The unstarred counterexample

The [earlier scalar-fiber assertion](Yin_C_A0854_v1.md#recovery-on-matrix-fibers) included arbitrary commuting coefficients.
In the one-by-one homogeneous pencil \(tI-se_{12}\) over the normalized \(M_2(\mathbb C)\), the two coefficient entries commute.
But the real and imaginary parts of \(e_{12}\) generate both \(e_{12}\) and \(e_{21}\), and their products give the two diagonal units.
This is already a matrix factor of size two, so its unique factorial resolution has size two.
Even without uniqueness, scalar evaluations cannot recover the squared trace norm of \([e_{12},e_{21}]=e_{11}-e_{22}\), which is one.
This is the counterexample from [R809](../audits/reviews/Yin_R_A0809_v1.md#finding).
The necessary and sufficient condition above replaces only the scalar specialization.
The finite matrix formulas keep their stated scope.

### Classical multiplicities and variation of the minors

At a fixed matrix fiber all omitted logarithms of finite truncations are finite.
The ranks lie in \(q_\eta^{-1}\mathbb Z\).
The criterion of C852 applies at all points.
For an explicit computation suppress the subscript \(\eta\) and denote the ordinary generic rank by \(l_0\).
The product of the \(l_0\) largest singular values equals \(\|m(z)\|\).
Indeed the matrix of the \(l_0\)-th exterior power has these minors as its entries and, by singular value decomposition, at most one nonzero singular value.
The identity includes rank losses by assigning zero to the product there.
Thus the local limiting potential is \(q^{-1}\log\|m\|\) with value minus infinity at every common zero, using \(q=q_\eta\).

Near a point \(a\), factor the vector as \((z-a)^v h(z)\) with \(h(a)\ne0\).
The normalized Laplacian of \(\log|z-a|\) is \(\delta_a\), by the radial derivative or [C852, (6)](Yin_C_A0852_v1.md#argument-principle) for the scalar linear pencil.
Differentiating \(\tfrac12\log\langle h,h\rangle\) gives the second term of (3) after normalization.
Changing the nonvanishing factor adds the logarithm of the modulus of a holomorphic unit, which is harmonic.
Changing a realization of the same matrix law preserves the product of the singular values since it is determined by the tracial spectral measure and \(q\).
Thus the measure is intrinsic.
The smooth term vanishes precisely when \(h'\) is collinear with \(h\) at every point by the equality condition in Cauchy–Schwarz.
This is equivalent to constancy of all ratios in charts with a fixed nonzero component, hence of the projective map.

To check the multiplicities directly, choose a nonzero entry of least vanishing order at \(a\) and permute it into the upper left corner.
Divide its row by the nonvanishing scalar factor.
Its power of \(z-a\) divides every entry as a local analytic germ, so elementary holomorphic operations clear the remaining first row and first column.
Continue on the remaining block.
All operations are invertible at the center.
The resulting nonzero diagonal powers have orders \(v_1,\dots,v_{l_0}\).
The minimal order of the maximal minors is invariant because each minor after either change is a holomorphic linear combination of the original minors, and the inverse has the same property.
It therefore equals \(\sum_i v_i\).
The same operations are invertible on every truncation, so
\[
           b_k-k\beta_\eta=\frac1q\sum_i\min(v_i,k).
\]
This gives \(J_\eta(a)=v_\eta(a)/q_\eta\) also at infinity using the second chart.

The formulas do not require a measurable choice of bases in a matrix field.
The total fiber measures are Borel kernels as limits of the regularized ones.
For completeness, if \(z\) varies, the singleton mass is Borel in both arguments by decreasing continuous tests of the distance from \(z\).
Restricting each kernel to the Borel set of points of positive singleton mass therefore gives a Borel kernel for the first term of (3), and subtraction gives the smooth part.
For each fixed point (2) now gives the claimed exact atom.
Diffuse averaging of point masses occurs already for scalar \(B\) with uniform law on an interval and \(A(z)=z-B\).

For a square monic pencil the determinant on the expanded fiber is the characteristic polynomial.
Its degree equals the expanded input width, so it has no zero at infinity in the grade-one matrix presentation.
Formula (3) is exactly the classical algebraic multiplicity count, including nondiagonalizable matrices.
For one normal \(B\), apply the scalar-fiber computation to its real and imaginary parts, which commute.
This recovers the normal specialization of [MS17, p. 270](../literature/pdf/MS17.pdf#page=278).
A rational function without poles on its spectrum is continuous there and its operator evaluation agrees with the joint calculus by inversion of the nonvanishing denominator after cancellation.
The pushforward and support statements follow from [C847](Yin_C_A0847_v1.md#support-and-its-limitation).

## Current assessment

[Selected decision](#decision-reviewed-divisor)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:39 |
| status | open |
| reason | Recheck the corrected scalar criterion, the counterexample to the earlier scope and the width convention together with the whole transport and matrix-fiber argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Change of parameter with local degrees, disintegration over the marked law, uniqueness for matrix fibers, the scalar criterion with adjoints and recovery of normal spectral measures. |
| argument | [Argument](#argument) | Changes of scalar frame, weak pullbacks, measurable fiber kernels, the unstarred counterexample, exterior minors and local holomorphic elimination. |
| dependency | [C853](Yin_C_A0853_v1.md#decision-reviewed-projective-count) | Projective measures, the metric comparison, fixed total mass and lower bound. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Generic ranks, finite test for exact multiplicity, scalar zero count. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factorial measure, its Borel structure and integration of singular laws. |
| dependency | [C847](Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Continuous pushforward and support for commuting coordinates. |
| support | [MS17](../literature/pdf/MS17.pdf#page=278) | The normal specialization of the Brown measure. |

### Decision unstarred-exception

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:43 |
| status | refuted |
| reason | The v1 inclusion of all commuting coefficients in the scalar case fails at a single nonnormal matrix and the identity. The other projective and matrix-fiber assertions in v1 are unaffected by this counterexample. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C854 v1 statement](Yin_C_A0854_v1.md#statement) | The conjunction including the unqualified scalar-fiber assertion. |
| argument | [Counterexample](#the-unstarred-counterexample) | The commutator square has trace one, precluding any resolution by scalar laws. |
| review | [R810](../audits/reviews/Yin_R_A0810_v1.md#finding) | Independent check of both the exact v1 statement and the counterexample in v2, following the [objection in R809](../audits/reviews/Yin_R_A0809_v1.md#finding). |

### Decision reviewed-divisor

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:43 |
| status | proved |
| reason | The corrected scalar condition uses the real and imaginary parts of every entry. The common-jet divisor and the projective variation formula hold for finite matrix fibers and require no integrated determinant-class hypothesis. The monic probability specialization uses outer width one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Change of parameter with local degrees, disintegration over the marked law, uniqueness for matrix fibers, the scalar criterion with adjoints and recovery of normal spectral measures. |
| argument | [Argument](#argument) | Changes of scalar frame, weak pullbacks, measurable fiber kernels, the unstarred counterexample, exterior minors and local holomorphic elimination. |
| dependency | [C853](Yin_C_A0853_v1.md#decision-reviewed-projective-count) | Projective measures, the metric comparison, fixed total mass and lower bound. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Generic ranks, finite test for exact multiplicity, scalar zero count. |
| dependency | [C849](Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Factorial measure, its Borel structure and integration of singular laws. |
| dependency | [C847](Yin_C_A0847_v1.md#decision-reviewed-joint-mass) | Continuous pushforward and support for commuting coordinates. |
| support | [MS17](../literature/pdf/MS17.pdf#page=278) | The normal specialization of the Brown measure. |
| review | [R810](../audits/reviews/Yin_R_A0810_v1.md#finding) | Independent recheck of all of v2 including the repaired scope, both transport formulas, the local order computation and the normal example. |

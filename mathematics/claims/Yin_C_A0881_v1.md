---
author: Yin
---

# An unstarred polynomial test for a spectral integral in measure

Which ordinary scalar measures suffice to control polynomial evaluation on a commuting tuple?
At the level of convergence in measure, continuity in just one direction forces a simultaneous normal realization.
It determines exactly which measures work, and it controls all matrix sizes at once.

## Statement

### Scalar continuity

Let \(T=(T_1,\ldots,T_d)\) be a finite commuting tuple in a von Neumann algebra \((\mathcal M,\tau)\) with a faithful normal tracial state.
Let \(\mu_T\) be its joint Brown probability.
Let \(\nu\) be **any** Borel probability on \(\mathbb C^d\), possibly of unbounded support.
Use complex polynomials in the coordinates alone, with no conjugate variables.
The following test
\[
        p_n\longrightarrow0\ \text{in }\nu\text{-measure}
          \quad\Longrightarrow\quad
        p_n(T)\longrightarrow0\ \text{in tracial measure}           \tag{1}
\]
holds for all sequences if and only if both of the following hold.

- Some unit \(S\in L^0(\mathcal M)^\times\) makes the \(S T_j S^{-1}\) bounded normal.
- \(\mu_T\ll\nu\).

The test is unchanged if one uses only coefficients in \(\mathbb Q+i\mathbb Q\).
When (1) holds the unique continuous extension from scalar polynomials to \(L^0(\nu)\) is
\[
                   F\longmapsto S^{-1} F(S T S^{-1}) S .           \tag{2}
\]
It is a unital algebra homomorphism, with kernel exactly the functions vanishing \(\mu_T\)-almost everywhere.
The extension at \(\nu=\mu_T\) is a homeomorphism onto the measure closure of the polynomial algebra.
Thus the two tests of [C870](Yin_C_A0870_v1.md#two-tests) together are equivalent to (1) at \(\mu_T\).

### Matrix continuity and individual coordinates

In (1) one may instead allow square matrices \(P_n\) of polynomials of arbitrary sizes \(k_n\), using the normalized matrix trace for convergence in measure on both sides.
Explicitly, on the left require for every \(s>0\)
\[
       \int \frac{1}{k_n}\operatorname{Tr}_{k_n}
                1_{(s,\infty)}(|P_n(z)|)\,d\nu(z)\ \longrightarrow0 .
\]
On the right use \((\operatorname{Tr}_{k_n}/k_n)\otimes\tau\) for the corresponding singular tail of \(P_n(T)\).
At \(\nu=\mu_T\) the reverse implication also holds under (1), even for matrices of measurable functions with (2) applied entrywise.
More generally, under (1) the reverse polynomial test holds exactly when \(\nu\ll\mu_T\).

For a given commuting tuple it is enough to check each \(T_j\) separately with its own Brown probability to conclude (1) at the joint Brown probability.
In particular, if individual affiliated similarities to normal elements exist, one affiliated similarity works simultaneously.

### Why use convergence in measure

Even for a bounded operator with Brown law equal to normalized area on the unit disk, the conclusion can fail if convergence on the left in (1) is required in a fixed \(L^r\), \(0<r\le\infty\), instead of in measure.
The same example passes all these scalar moment tests and has polynomials tending to zero in scalar measure whose evaluations tend to a nonzero nilpotent in tracial measure.

## Argument

### Polynomial density for an arbitrary scalar law

For a probability on the plane, choose a large closed square carrying all but a prescribed small mass and subdivide by vertical and horizontal lines of zero mass.
The boundary of the square can also be chosen to have zero mass.
This is possible since only countably many parallel lines of each orientation can have positive mass.
Choose arbitrarily small mesh.
Shrinking the resulting closed rectangles slightly loses arbitrarily little additional mass, leaving disjoint closed rectangles of positive pairwise distances.
Their union has connected complement, since a path can be diverted around finitely many disjoint rectangles in disjoint small neighborhoods.
Any function constant on each of them is holomorphic on a possibly disconnected neighborhood if extended by the same constants there.
By [polynomial Runge approximation](../audits/literature/GW25/Yin_U001.md#gw25-u001) such a function can be approximated uniformly on this union by polynomials.

Perform the construction for the \(d\) marginal probabilities.
The product of the retained unions misses at most the sum of the discarded masses for the original joint law.
Products of the univariate approximants to individual rectangle indicators approximate the indicators of product rectangles uniformly there.
Their finite linear combinations approximate any step function subordinate to these rectangles.
Every bounded continuous function is uniformly approximated on the retained product by such step functions if the mesh inside the large product of squares is sufficiently fine, by uniform continuity there.
Thus bounded continuous functions are in the polynomial closure in measure.
So are all indicators of open sets by approximation with bounded continuous distance cutoffs.
The sets whose indicators are in the closure form a sigma algebra by continuity of multiplication and convergence in measure of indicators of increasing unions.
Simple approximation now proves density in \(L^0(\nu)\).
Rounding coefficients costs arbitrarily little on any fixed compact set, giving the same density with rational real and imaginary parts.
For each polynomial one can at the same time make the rounding error at \(T\) arbitrarily small in operator norm by finiteness of the expression and boundedness of \(T_j\).
Hence the rational sequence test implies the unrestricted one by rounding each \(p_n\) on a growing compact set of mass tending to one and at \(T\).

### A continuous homomorphism on scalar measurable functions

Under (1), evaluation is well-defined modulo scalar null sets by testing a constant sequence of a polynomial zero almost everywhere.
It is continuous at zero by metrizability, hence uniformly continuous for the additive uniformities by linearity.
Since both measure topologies are complete it extends uniquely to a continuous linear map
\[
                         \Phi:L^0(\nu)\to L^0(\mathcal M)
\]
by the preceding density.
It is a unital algebra homomorphism by [continuity of multiplication in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).

The images of the scalar signs \(2\,1_B-1\) are bounded in measure as a family.
Indeed any fixed trace tolerance at threshold one is met for the images of all sufficiently small multiples of these signs by continuity at zero, and one scales back.
The signs form an abelian group of exponent two, as do their images.
Every finite subset generates a finite subgroup.
A cluster point of the uniform averages over the directed system of finite subgroups gives a right invariant mean, by weak-star compactness and eventual invariance for each group member.
By [C873](Yin_C_A0873_v1.md#two-criteria-for-a-group) there is one affiliated unit \(S\) making these images unitary.
A unitary involution is self-adjoint, so
\[
                         Q(B)=S\Phi(1_B)S^{-1}
\]
are orthogonal projections with \(Q(B)Q(C)=Q(B\cap C)\).
They give a projection-valued measure, since on disjoint sets the increasing partial sums converge to the join in \(L^2\) by normality and also to the prescribed value in measure.
The probability \(\rho(B)=\tau Q(B)\) satisfies \(\rho\ll\nu\) by the definition modulo null sets.

On simple functions conjugation carries \(\Phi\) to spectral integration against \(Q\).
Convergence in \(\nu\)-measure implies convergence in \(\rho\)-measure by absolute continuity, and the latter is exactly convergence in tracial measure of the spectral integrals by their modulus distributions.
Thus the assertion extends to all scalar measurable functions finite almost everywhere.
In particular \(S T_j S^{-1}=\int z_j\,dQ\) are normal as affiliated operators.
They are bounded by [C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded), even if the original \(\nu\) had unbounded support.
The coordinate functions generate the Borel sigma algebra, so \(Q\) is the joint spectral measure of this bounded normal tuple.
The [intertwining identity of C869](Yin_C_A0869_v1.md#intertwiners-and-corners) identifies \(\rho=\mu_T\).
This gives both necessary conditions and the formula (2).

Conversely, if the two conditions hold, the same intertwining identity gives spectral probability \(\mu_T\) in the normal realization.
Formula (2) is defined on \(L^0(\nu)\) and continuous by absolute continuity, spectral integration and continuity of both multiplications by the fixed units.
It agrees with evaluation on the polynomials, proving (1).
The kernel follows from faithfulness.
At \(\nu=\mu_T\) the orthogonal spectral integral preserves the modulus law, hence identifies the topology on its image.
Its image is closed by completeness and the same is true after conjugation.
Density identifies that image with the measure closure in the statement.

### Varying matrix orders

For scalar matrix functions the orthogonal integral preserves the modulus laws with the normalized trace at every size by spectral calculus, first for simple matrices and then by approximation at each fixed size.
Indeed entrywise convergence in measure implies matrix convergence in measure at each fixed size by summing the matrix units times their entries.
For polynomial matrices the scalar tail integrands are in \([0,1]\).
If their integrals against \(\nu\) tend to zero the same holds against \(\mu_T\) by splitting at a small positive level and using absolute continuity.
The conjugating operators \(I_{k_n}\otimes S^{\pm1}\) have the same individual singular laws at every size.
The [product estimates in C868](Yin_C_A0868_v1.md#common-cutoffs-and-weights) therefore transport convergence to zero in either direction, uniformly in the size.
This proves the matrix assertions in the indicated directions.
The matrix test includes the scalar one.
If \(\nu\) charges a \(\mu_T\)-null Borel set \(B\), approximate \(1_B\) by polynomials in the measure of \((\nu+\mu_T)/2\).
They tend to zero in \(\mu_T\)-measure, hence at \(T\), and fail to tend to zero in \(\nu\)-measure.
This proves the converse criterion.

### Combining separate similarities

For each coordinate use the [spectral idempotents of C869](Yin_C_A0869_v1.md#a-measure-with-values-in-the-affiliated-algebra).
Its group of signs \(2E_{T_j}(B)-I\) is bounded in measure by an individual normal similarity and the intertwiner identity.
All these idempotents commute across coordinates by the same identity, first applied to \(T_i\) commuting with \(T_j\) and then to the resulting idempotents.
In their combined group each product can therefore be written with at most one sign from each coordinate.
Since \(d\) is finite the product estimate gives uniform boundedness in measure of the combined group.
It is again abelian of exponent two.
C873 gives a single orthogonalization.
By [C870](Yin_C_A0870_v1.md#the-same-metric-for-every-coordinate) each singleton passes its commutant test by the separate normal similarity, so that orthogonalization makes all the coordinates bounded normal.
This proves the assertion.

### A derivative missed by every positive moment test

Use \(\mathcal M=M_2(L^\infty(\mathbb D,\nu))\) with normalized matrix trace and normalized area \(\nu\) on the open unit disk.
Let \(N=e_{12}\) and \(T(z)=zI+N\).
The two diagonal corners have spectral law \(\nu\), so the Brown law is \(\nu\) by the [triangular identity of CDSZ20, (20)](../audits/literature/CDSZ20/Yin_U002.md#cdsz20-u002).
For any polynomial
\[
                         p(T)(z)=p(z)I+p'(z)N .
\]
If \(\|p_n\|_{L^r(\nu)}\to0\) for \(0<r<\infty\), then \(p_n,p_n'\) tend uniformly to zero on every strictly smaller closed disk.
Indeed the disk mean inequality for \(|p_n|^r\) bounds the values on intermediate disks, and the Cauchy formula then bounds derivatives.
For clarity the circle mean inequality follows by factoring a polynomial and using that the angular average of \(\log|z+s e^{it}-a|\) is \(\log\max(|z-a|,s)\) for \(|z-a|\ne s\), by the power series for the smaller ratio.
Exponentiate the inequality for the mean logarithm using scalar Jensen and integrate in \(s\), ignoring the finitely many exceptional radii.
The zero polynomial and zeros at the center are immediate.
For \(r=\infty\) use continuity and the Cauchy formula directly.
This proves convergence of \(p_n(T)\) in measure in each case.

On the other hand, take the disjoint rectangles of the density argument with mesh tending to zero and discarded area tending to zero.
Enlarge them slightly while keeping them disjoint.
On each enlarged rectangle prescribe \(z-z_0\) with \(z_0\) a point of the corresponding smaller rectangle.
Use Runge approximation on the enlarged union with error tending to zero sufficiently fast compared with the minimum distance of the smaller rectangles from the enlarged boundaries.
The Cauchy estimate gives uniform derivative error tending to zero on the smaller rectangles.
There \(p_n\to0\) uniformly in value and \(p_n'\to1\) uniformly in derivative.
Thus \(p_n\to0\) in area measure and \(p_n(T)\to N\) in tracial measure.
This violates (1) and precludes the normal similarity.

## Current assessment

[Selected decision](#decision-reviewed-polynomial-continuity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:28 |
| status | open |
| reason | Check the single scalar implication for arbitrary control probabilities, simultaneous normality and the sharp distinction from moment convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unstarred polynomial sequences, exact absolute continuity criterion, all matrix sizes with normalized traces, individual coordinates and the planar Jordan example. |
| argument | [Argument](#argument) | Runge approximation, continuous extension, amenable signs, boundedness and covariance of the normal realization, changing matrix sizes and the missing derivative. |
| dependency | [GW25](../audits/literature/GW25/Yin_U001.md#gw25-u001) | Polynomial Runge theorem for a compact set of connected complement. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Metrizable complete tracial measure topology with continuous operations. |
| dependency | [C873](Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization) | Unitarization of the bounded family of signs in measure. |
| dependency | [C870](Yin_C_A0870_v1.md#decision-reviewed-integral-criterion) | Boundedness in a normal realization, commutant test and individual-to-common criterion. |
| dependency | [C869](Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Joint Brown covariance for affiliated similarities and intertwiners of the cuts. |
| dependency | [C868](Yin_C_A0868_v1.md#common-cutoffs-and-weights) | Two-sided multiplications with fixed spectral tails across amplifications. |
| dependency | [CDSZ20 U002](../audits/literature/CDSZ20/Yin_U002.md#cdsz20-u002) | Formula (20) for a bounded triangular operator with the two equal diagonal laws. |

### Decision reviewed-polynomial-continuity

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:33 |
| status | proved |
| reason | Runge approximation in each marginal extends polynomial evaluation to the full scalar measure algebra. Unitarizing the signs recovers bounded normal coordinates and identifies the control probabilities. The disk derivative example distinguishes this topology from every positive moment test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unstarred polynomial sequences, exact absolute continuity criterion, all matrix sizes with normalized traces, individual coordinates and the planar Jordan example. |
| argument | [Argument](#argument) | Runge approximation, continuous extension, amenable signs, boundedness and covariance of the normal realization, changing matrix sizes and the missing derivative. |
| dependency | [GW25](../audits/literature/GW25/Yin_U001.md#gw25-u001) | Polynomial Runge theorem for a compact set of connected complement. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Metrizable complete tracial measure topology with continuous operations. |
| dependency | [C873](Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization) | Unitarization of the bounded family of signs in measure. |
| dependency | [C870](Yin_C_A0870_v1.md#decision-reviewed-integral-criterion) | Boundedness in a normal realization, commutant test and individual-to-common criterion. |
| dependency | [C869](Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Joint Brown covariance for affiliated similarities and intertwiners of the cuts. |
| dependency | [C868](Yin_C_A0868_v1.md#common-cutoffs-and-weights) | Two-sided multiplications with fixed spectral tails across amplifications. |
| dependency | [CDSZ20 U002](../audits/literature/CDSZ20/Yin_U002.md#cdsz20-u002) | Formula (20) for a bounded triangular operator with the two equal diagonal laws. |
| review | [R838](../audits/reviews/Yin_R_A0838_v1.md#finding) | Independent check of density, the two directions of absolute continuity, the extension and normalized matrix assertions, simultaneous similarity and the Jordan example at every exponent. |

---
author: Yin
---

# Resolvent variation characterizes a multiplicative spectral integral

For the [spectral integration test](../tasks/Yin_T_A0009_v1.md#flexible-milestones) the operator must be the first moment of its resolution.
A scalar logarithm gives a probability for every bounded element.
We ask when the same regularization gives an operator-valued measure, with multiplication, that integrates back to the original element.

## Statement

### Two tests on the regularized inverse

Let \(X\) be a bounded element of a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state.
Use trace norm in \(L^1(\mathcal M)\), the tracial \(L^2\) norm and products in \(\mathcal U=L^0(\mathcal M)\).
For \(u>0,\ z\in\mathbb C\), define
\[
  D=z-X,\qquad H=D^*D+uI,\qquad K=DD^*+uI,
  \qquad G_u(z)=H^{-1}D^*,\qquad C_u(z)=\frac{u}{\pi}H^{-1}K^{-1}.
\]
Write \(dA\) for planar area and \(\bar\partial=(\partial_x+i\partial_y)/2\) for \(z=x+iy\).
The inverse \(R(z)=(z-X)^{-1}\) in \(\mathcal U\) exists for area almost every \(z\).
Use any disk radius \(L>\|X\|\).

Consider the following conditions.

1. There is a compactly supported idempotent-valued measure \(E\) on the Borel sets of the plane with \(E(\mathbb C)=I\), finite trace norm variation as in [C859](Yin_C_A0859_v1.md#idempotents-of-finite-variation), and \(X=\int z\,dE(z)\).
2. For some invertible \(S\in\mathcal U\) with \(S,S^{-1}\in L^2\), the operator \(SXS^{-1}\) is bounded and normal.
3. Both of the following tests are finite.
   \[
   \begin{split}
      I_L &=\sup_{0<u<1}\int_{|z|\le L}\|G_u(z)\|_1\,dA(z),\\
      V &=\sup_{(f_j)} \sum_j
             \left\|\lim_{u\downarrow0}\int f_j(z) C_u(z)\,dA(z)\right\|_1 .
   \end{split}                                                         \tag{1}
   \]
   In the second line take all finite families of smooth compactly supported complex functions with \(\sum_j|f_j|\le1\) pointwise.
   When \(I_L<\infty\), all the displayed limits exist in trace norm.

These conditions are equivalent.
In condition 3 the first test is precisely local integrability of \(R\) in trace norm.
The second is a bound on the variation of its distributional derivative \(\pi^{-1}\bar\partial R\).
When they hold the measure is unique, is supported on \(\sigma(X)\), and is given on smooth compactly supported tests by
\[
            E(f)=-\frac1\pi\int \bar\partial f(z)\,R(z)\,dA(z).
                                                                         \tag{2}
\]
Its scalar trace is the Brown probability \(\mu_X\), and
\[
 v(E)=V=\min_{S\ {\rm in\ condition\ 2}}\|S\|_2\|S^{-1}\|_2 .          \tag{3}
\]
The support of \(E\) equals \(\operatorname{supp}\mu_X\).
The measure and its minimizing positive metric belong to \(L^1(W^*(X))\) set by set and for the metric itself, even if condition 1 or 2 is first verified in a larger finite tracial algebra.

### Consequences at all matrix levels

For matrices \(F\) of bounded Borel functions, the Borel integral \(E(F)\) has integrable entries and is multiplicative in the affiliated algebra for compatible products.
Its rank is the integral of the scalar matrix rank against \(\mu_X\).
This also holds for finite almost everywhere measurable functions using affiliated values.
Every operator in \(\mathcal U\) commuting with \(X\) commutes with every \(E(B)\).
The bounded holomorphic calculus on a neighborhood of \(\sigma(X)\) agrees with (2) extended by the measure.
For every \(\lambda\in\mathbb C\), the kernel dimensions of all positive powers of \(X-\lambda\) equal \(\mu_X(\{\lambda\})\).

A sufficient test using only one scale limit is
\[
 \liminf_{u\downarrow0}\int_{\mathbb C}\|C_u(z)\|_1\,dA(z)<\infty .
                                                                         \tag{4}
\]
In particular the scalar quantity
\[
     N_u=\frac{u}{\pi}\int_{\mathbb C}\tau(H^{-2})\,dA(z)
          =-\frac{2u}{\pi}\int_{\mathbb C}\partial_u^2
                      F_{\sqrt u}(z-X)\,dA(z)                          \tag{5}
\]
suffices if its lower limit is finite.
For each \(u\) the integrals in (4) and (5) are at least one.
For any \(X\), with the empty minimum interpreted as \(+\infty\),
\[
  1\le \inf_{S\ {\rm in\ condition\ 2}} \|S\|_2\|S^{-1}\|_2
    \le \liminf_{u\downarrow0}\int\|C_u\|_1\,dA
    \le \liminf_{u\downarrow0} N_u .                                \tag{6}
\]
For each of the last three quantities, a value of one is equivalent to normality.

## Argument

### Differentiation and inverse integrability

Invertibility of \(z-X\) in the affiliated algebra holds when its full logarithm is finite, by injectivity and polar decomposition in the finite algebra.
This holds almost everywhere by [C852](Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means), using bounded invertibility at infinity.
In norm at fixed \(u>0\),
\[
             \frac1\pi\bar\partial G_u
              =\frac1\pi H^{-1}(I-DH^{-1}D^*)= C_u .                \tag{7}
\]
By [C858, (1)](Yin_C_A0858_v1.md#a-point-test-for-normality), or the mixed derivative of C852, \(\tau(C_u)\) is the positive density \((2\pi)^{-1}\Delta F_{\sqrt u}(z-X)\).
Its mass is one.
Indeed by Stokes the mass inside a large circle equals the integral of \(\tau G_u\) divided by \(2\pi i\) on the circle, and \(G_u(z)=z^{-1}I+O(|z|^{-2})\) in norm at infinity.
Also \(\|C_u(z)\|_1\le (u/\pi)\tau(H^{-2})\) by tracial Cauchy–Schwarz and equality of the two inverse-square traces.
These functions are integrable since \(H,K\) are bounded below by \(uI\) and for \(|z|>\|X\|\) also by \((|z|-\|X\|)^2 I\).
Scalar spectral differentiation gives (5).
The measures \(\tau(C_u)dA\) converge on smooth compact tests to the Brown measure by local \(L^1\) convergence of the trace logarithm in C852.

On the set where \(D\) is an affiliated unit, write its polar decomposition \(D=W|D|\) with unitary \(W\).
Then
\[
   G_u=\frac{|D|}{|D|^2+uI}W^*,\qquad R=|D|^{-1} W^* .
\]
In particular \(\|G_u(z)\|_1\uparrow\|R(z)\|_1\) as \(u\downarrow0\).
At finite limiting norm the difference has trace norm exactly the difference of those norms.
The limiting function is strongly measurable there as a trace norm limit of continuous functions.
Thus finiteness of \(I_L\) is equivalent by monotone convergence to local integrability of the affiliated inverse, since it is locally bounded outside that disk.
It gives \(G_u\to R\) in \(L^1_{\rm loc}(dA;L^1(\mathcal M))\).
Consequently (7) gives the limits in (1), with formula (2).

### Construction of the measure

Assume condition 3 and write \(T(f)\) for the right side of (2).
It vanishes on tests supported off \(\sigma(X)\) by holomorphy of the ordinary resolvent there.
Choose a smooth compact cutoff \(\chi\) supported inside the open disk of radius \(L\), with \(0\le\chi\le1\) and equal to one on a neighborhood of the spectrum.
On the closed disk define a bounded map on continuous scalar functions by first putting
\[
                            T_L(f)=T(\chi f)
\]
for restrictions of smooth functions.
It extends by uniform density, since (1) gives a norm bound \(V\).
For continuous \(f_j\) on the disk the extension satisfies
\[
                \sum_j\|T_L(f_j)\|_1\le V\sup_z\sum_j|f_j(z)|.
\]
This follows first for smooth restrictions by common rescaling and then by uniform approximation.
It agrees with \(T\) on original tests restricted to the disk.

There is a positive Borel measure \(\sigma\) on this compact disk of mass \(V\) with
\[
                   \|T_L(f)\|_1\le\int |f|\,d\sigma                  \tag{8}
\]
simultaneously for all continuous \(f\).
Indeed, in the compact convex set of positive measures of mass \(V\) every finite list of these closed conditions is feasible.
Otherwise the vector of their right sides, as the measure varies, is a compact convex set disjoint from the closed orthant of vectors dominating the left sides.
Finite-dimensional strict separation supplies nonnegative coefficients \(c_j\) with
\[
       \sum_j c_j\|T_L(f_j)\|_1
                 > V\sup_z\sum_j c_j|f_j(z)| .
\]
This contradicts the preceding estimate for \(c_j f_j\).
This reasoning includes \(V=0\).

Extend to \(L^1(\sigma)\) by density and denote the extension by \(E(f)\).
For a Borel set \(B\) put \(E(B)=E(1_B)\), extending by zero outside the disk.
This is countably additive in trace norm, with total variation at most \(V\), by (8).
Conversely integration against the variation bounds every sum in (1), so the variation equals \(V\).
Here total variation on a subset is defined by partitions of that subset and is a measure.
For disjoint sets the lower bound on variation of the union follows by combining finite tests, and the upper bound follows by intersecting any finite partition with the sets and using countable additivity and the triangle inequality.
This also gives the integral bound first on simple functions and then by approximation.
The measure vanishes off the spectrum, since continuous tests of compact support there can be approximated uniformly by smooth ones there and determine the restriction, by scalarization or (8).
In particular its variation is supported on \(\sigma(X)\).

Multiplying the inverse by \(z-X\) on either side under (2) gives
\[
                  X E(f)=E(z f)=E(f)X.                              \tag{9}
\]
Indeed the error term is the integral of a derivative of a compactly supported test and is zero.
By restriction, cutoff and density this holds for all \(f\in L^1(\sigma)\) on the disk.
Also \(E(1)=I\).
Use a radial cutoff equal to one up to a radius strictly larger than \(\|X\|\), vanishing before radius \(L\).
In (2) integrate the expansion \(R(z)=\sum_{k\ge0}z^{-k-1} X^k\) on the annulus containing the derivative.
The angular integral leaves only \(k=0\) and the radial integral is the negative of the total change of the cutoff.
Thus \(E(z)=X\) by (9).

### Why the measure is multiplicative

For area almost every \(z\), the function \(h_z(w)=(z-w)^{-1}\) is in \(L^1(\sigma)\).
This follows from Fubini since the integral of \(1/|z-w|\) in \(z\) on a bounded set is bounded uniformly in \(w\).
At such points where \(D\) is an affiliated unit, for any bounded Borel \(g\) on the disk we have
\[
       (z-X)E(h_z g)=E(g),\qquad R(z)E(g)=E(h_z g).                 \tag{10}
\]
The first formula follows from (9), since \(z\) is not an atom of \(\sigma\).
The second uses the inverse in \(\mathcal U\), and its right side is integrable in trace norm locally in \(z\) by (8).
For \(g=1\) this identifies the Cauchy transform of the measure.

For a smooth compact test \(f\), integrate the second identity against \(-\bar\partial f(z)/\pi\).
The right side gives \(E(fg)\) by scalar Cauchy integration
\[
                 -\frac1\pi\int \frac{\bar\partial f(z)}{z-w}\,dA(z)=f(w).
\]
The scalar formula follows by Stokes off a small disk about \(w\), letting its radius go to zero.
Fubini is justified in \(L^1(\sigma)\) by the same uniform kernel integral.
On the left one must allow \(E(g)\) to be unbounded.
Right multiply (10) first by \(q_j=1_{[0,j]}(|E(g)|)\), so \(E(g)q_j\) is bounded.
Integration is then legitimate in trace norm and gives
\[
                       E(f) E(g)q_j=E(fg)q_j .
\]
Since \(q_j\to I\) in measure, continuity of multiplication in the [affiliated topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) proves multiplicativity in \(\mathcal U\).
Approximate any bounded Borel \(f\) in \(L^1(\sigma)\) by smooth restrictions.
The products with fixed bounded \(g\) converge in the same space, hence after application of \(E\) in trace norm.
The products of the images converge in measure.
This proves the assertion for all bounded Borel pairs and in particular for indicators.
It proves condition 1 without assuming multiplicativity of a limiting distribution.

### Necessity and uniqueness

Conversely let \(E_0\) satisfy condition 1.
By [C859](Yin_C_A0859_v1.md#integration-and-rank) the simple-function integral is multiplicative on bounded Borel functions, and \(\|E_0(f)\|_1\le\int|f|\,d|E_0|\) for the variation measure.
Extend this integral linearly to \(L^1(|E_0|)\).
The identity \(X E_0(f)=E_0(w f)\) holds there by approximation, since \(X\) is bounded and the support is compact.
The same reasoning as in (10) with \(g=1\) gives
\[
                              R(z)=E_0(h_z)
\]
almost everywhere, with locally integrable trace norm.
Fubini and the scalar Cauchy formula give (2) for \(E_0\).
Thus the two tests are finite, and every such measure agrees on all smooth tests.
By scalarization and uniqueness of finite Borel measures of compact support it is unique.

Condition 1 gives condition 2 with the same similarity by (3) of C859 and ordinary spectral integration in the compact support.
Conversely for any \(S\) of condition 2 use the orthogonal spectral measure of \(SXS^{-1}\), which belongs to \(\mathcal M\).
Conjugate that measure back by \(S^{-1}\).
Countable additivity in measure is preserved by this conjugation, and [C859, (5)](Yin_C_A0859_v1.md#an-estimate-comparing-two-metrics) gives finite variation.
Its first moment is \(X\).
Thus such similarities are exactly those orthogonalizing the unique resolution, proving (3).

Taking traces against smooth tests in (2) gives the Brown measure by (7) and the convergence already proved.
By C859 the trace of each idempotent equals the trace of its orthogonal conjugate, so zero scalar mass implies zero idempotent.
This identifies supports and gives the rank and measurable calculus assertions directly from C859, including the powers of \(X-\lambda\).
The holomorphic assertion follows by taking the ordinary resolvent contour integral about the compact spectrum.
For \(z\) on that contour the change (10) with \(g=1\) is valid there using the variation measure supported on the spectrum and the bounded resolvent.
Thus scalar Cauchy integration under the measure gives precisely the holomorphic calculus.

For an affiliated \(Y\) commuting with \(X\), inversion gives \(Y R(z)=R(z)Y\) almost everywhere.
Multiply on the left by the cutoff \(1_{[0,j]}(|Y^*|)\) and on the right by \(1_{[0,j]}(|Y|)\).
The outside products with \(Y\) are bounded on the appropriate sides.
Integrate in (2), extend by trace norm approximation to Borel indicators and remove the cutoffs in measure.
This proves \(Y E(B)=E(B)Y\).
Finally all the \(G_u(z)\) are already in \(W^*(X)\).
Their limits, the test integrals and then the idempotents lie in the closed tracial \(L^1\) space of that algebra by (1), (2) and (8).
Closedness follows also from completeness and the isometric inclusion.
Absolute values and finite partition sums in C859 therefore give its minimizing metric there as well.

### A test without taking distributional limits

For fixed \(u>0\) the ordinary Cauchy formula with area derivative (7) gives
\[
                       G_u(z)=\int\frac{C_u(w)}{z-w}\,dA(w) .
\]
Indeed on expanding disks the outer boundary term tends to zero by the norm decay of \(G_u\).
The kernel is locally integrable against the smooth density and at infinity \(C_u=O(|w|^{-4})\) in norm, so this computation holds as a norm integral.
Consequently
\[
       \int_{|z|\le L}\|G_u(z)\|_1\,dA(z)
          \le C_L\int\|C_u(w)\|_1\,dA(w)
\]
for a finite scalar constant, by the uniform kernel integral.
Under (4) take any sequence decreasing to zero with the rightmost integral tending to its finite lower limit.
Monotonicity of the left side in the direction of decreasing \(u\) proves \(I_L<\infty\).
For a finite family from (1), the sum of the norms before the limit is at most \(\int\|C_u\|_1\,dA\).
Pass along that same sequence and take the supremum.
This proves (4) suffices and gives (6) by the earlier bounds.
For a normal \(X\) the two inverse factors agree and (2) of [C858](Yin_C_A0858_v1.md#a-point-test-for-normality) gives \(N_u=1\).
Conversely equality of any of the quantities in (6) to one forces finite cost equal to one, hence orthogonality of the representing measure by C859 and normality of its first moment.

The measure convention is more restrictive than an assignment of complementary invariant subspaces.
For example a nonzero nilpotent matrix has Brown probability at zero, so it cannot be the first moment of any resolution in condition 1.
The single idempotent equal to the identity at zero still describes its whole generalized zero space.
Compare [Schultz, Theorem 3.2](../literature/pdf/Sch06--arxiv-v1.pdf#page=10) for the invariant-subspace construction in a factor and [Dykema and Krishnaswamy-Usha, Definitions 3.3–3.4](../literature/pdf/DKU21--arxiv-v2.pdf#page=9) for the distinction between spectral and scalar type in the operator-norm setting.

## Current assessment

[Selected decision](#decision-reviewed-resolvent-variation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:15 |
| status | open |
| reason | Check the exact variation test, reconstruction and uniqueness, including trace topology, products of affiliated operators and the one-limit bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the analytic conditions, spectral integral and attained similarity, measurable matrix ranks, commutation, intrinsic metric and bounds characterizing normality. |
| argument | [Argument](#argument) | Local inverse integrability, distributional derivative and scalar domination, the affiliated resolvent identity with cutoffs, Cauchy integration, comparison and intrinsic recovery. |
| dependency | [C859](Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Optimal simultaneous similarity, trace variation, orthogonal calculus and affiliated matrix ranks. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Full trace logarithms, local convergence and Brown normalization. |
| dependency | [C858](Yin_C_A0858_v1.md#decision-reviewed-weighted-cycles) | Positive-scale mixed derivative, pointwise excess and normal case. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Products in measure and the affiliated inverse. |
| support | [Sch06](../audits/literature/Sch06/readme.md#unaudited-discovery-overview) | Comparison with affiliated idempotents of the complementary invariant spaces. |
| support | [DKU21](../audits/literature/DKU21/readme.md#unaudited-discovery-overview) | Distinction between spectral and scalar type in the bounded convention. |

### Decision reviewed-resolvent-variation

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:21 |
| status | proved |
| reason | The local trace norm test gives the actual inverse almost everywhere. The derivative defines one finite-variation measure, and Cauchy integration with truncations proves multiplication and uniqueness. Its variation is the attained cost of similarity. The attribution raised in the review is recorded separately below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the analytic conditions, spectral integral and attained similarity, measurable matrix ranks, commutation, intrinsic metric and bounds characterizing normality. |
| argument | [Argument](#argument) | Local inverse integrability, distributional derivative and scalar domination, the affiliated resolvent identity with cutoffs, Cauchy integration, comparison and intrinsic recovery. |
| dependency | [C859](Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Optimal simultaneous similarity, trace variation, orthogonal calculus and affiliated matrix ranks. |
| dependency | [C852](Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Full trace logarithms, local convergence and Brown normalization. |
| dependency | [C858](Yin_C_A0858_v1.md#decision-reviewed-weighted-cycles) | Positive-scale mixed derivative, pointwise excess and normal case. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Products in measure and the affiliated inverse. |
| support | [Sch06](../audits/literature/Sch06/readme.md#unaudited-discovery-overview) | Comparison with affiliated idempotents of the complementary invariant spaces. |
| support | [DKU21](../audits/literature/DKU21/readme.md#unaudited-discovery-overview) | Distinction between spectral and scalar type in the bounded convention. |
| support | [Nao10](../audits/literature/Nao10/readme.md#unaudited-discovery-overview) | Theorem 49, p. 50, Pietsch domination at exponent one for the norming point evaluations. The source comparison after R816 is attribution only. |
| review | [R816](../audits/reviews/Yin_R_A0816_v1.md#finding) | Independent whole-proof verification, including both analytic tests, unbounded products, the three-way equivalence, all rank and normality consequences, and direct argument for (8). |

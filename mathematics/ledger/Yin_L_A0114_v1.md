---
author: Yin
---

# Three classical tests and their limits beyond commuting coordinates

The main research agent for Yin explored [S55](../strategies/Yin_S_A0055.md#route) and [S56](../strategies/Yin_S_A0056.md#route) on 20 December 2026 UTC for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
These tests follow the request to use classical theorems when choosing definitions.
They supplement the [axiom and separation review](../audits/reviews/Yin_R_A0799_v1.md#finding), whose contract and inputs remain fixed.

## From spectral projections to a measure on laws

The two limits in [L113](Yin_L_A0113_v1.md#from-scalar-inversion-to-conditional-expectation) have different uses.
When all coordinates localize at once the remaining measure lives on the abelian part.
When the coordinates localize separately the fixed space is a commutant.
In the generated algebra this gives the center.
Use the central traces of words as commuting coordinates, then perform ordinary spectral inversion there.
The resulting probability in [C849](../claims/Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) resolves the trace and hence all singular laws into factorial laws.

To determine matrix size one must specify the coupling.
Taking independent copies in the trace on the tensor product squares each atomic mass and discards the continuous part of the center.
The same intertwiner test after selecting a single common factorial law first retains every matrix fiber with weight \(q^{-2}\) in size \(q\).
The difference occurs already for a constant matrix pair with a diffuse third scalar coordinate.

One might try to make this resolution continuous by adding every rank to the moment topology.
[C850](../claims/Yin_C_A0850_v1.md#decision-reviewed-central-continuity) identifies the additional test as the atom at zero in the spectral measures of the sum of commutator squares on word vectors in the tracial Hilbert space.
[C851](../claims/Yin_C_A0851_v1.md#decision-reviewed-free-center) gives a single path preserving the two marginal laws and every polynomial rank, with all omitted logarithms convergent and the projected solution spaces convergent in moments.
A small scalar rotation between two free pairs changes the center even under these conditions.
Its first-coordinate commutator atom jumps by \(9/25\).
The [independent checks](../audits/reviews/Yin_R_A0804_v1.md#finding) of the factorial formula, [continuity test](../audits/reviews/Yin_R_A0805_v1.md#finding) and [rotation example](../audits/reviews/Yin_R_A0806_v1.md#finding) concern these separate statements.

## Which logarithm counts zeros

The potential used for analytic multiplicity subtracts the **generic** nullity times \(\log\epsilon\) at every point.
Subtracting the actual pointwise nullity would erase an isolated zero before taking the Laplacian.
The scaled column in [C852](../claims/Yin_C_A0852_v1.md#a-column-that-measures-every-order) adds the output \((z/R)^k I\).
It leaves all \(k\) truncated equations unchanged and gives a bounded below operator at every nonzero parameter.
This gave one side of the generic nullity estimate.
The first output window of [C836](../claims/Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows) gave the other, making the rank conclusion independent of determinant class.

The first version of the argument for the plateau assumed generic injectivity.
Write the divided curve as \(A(z)=A_p(z)W(z)\) with \(W\) the product of the \(p\) factors \(I-p_j+z p_j\) in the order of right multiplication.
When the next nullity increment is zero, \(A_p(0)\) is injective.
The map \(v\mapsto W(z)^{-1}z^p v\) takes values in polynomials of degree at most \(p\) and is an isometry by integration on the unit circle.
Truncated multiplication by \(W\) is contractive and maps this copy isometrically onto the highest coefficient.
Thus the copy is orthogonal to its kernel and to the kernel of \(T_{p+1}(A)\), since \(T_{p+1}(A_p)\) is injective.
The restriction of \(T_{p+1}(A)\) to the copy is \(z^p A_p(0)\).
The small singular subspaces of the latter have dimensions bounded by the positive small singular counts on the former, by intersection with the large spectral subspace.
This gives a finite residual logarithm under the one later truncation hypothesis.
This initial argument does not handle a persistent kernel by itself.
The [weighted truncation calculation](../claims/Yin_C_A0852_v1.md#weights-of-a-finite-truncation) uses opposite ends of the domain and image, and its successive difference treats arbitrary rectangular matrices.
[R807](../audits/reviews/Yin_R_A0807_v1.md#finding) checks the general proof.

At a homogeneous polynomial the sum of all algebraic excesses is bounded by the grade times the maximum rank.
The second contribution in [C854 v2](../claims/Yin_C_A0854_v2.md#decision-reviewed-divisor) on a matrix fiber comes from the changing direction of the vector of maximal minors.
Even the column \((1,z)^{\mathsf T}\) has a whole probability of this form with no rank losses.
The first version of the scalar specialization used commutation without explicitly requiring the adjoints.
[R809](../audits/reviews/Yin_R_A0809_v1.md#finding) found the counterexample \(I,e_{12}\).
The [fixed correction](../claims/Yin_C_A0854_v2.md#the-unstarred-counterexample) uses commuting real and imaginary parts, with [R810](../audits/reviews/Yin_R_A0810_v1.md#finding) covering that change, the exact earlier refutation and the other formulas.

## A unique algebraic lower bound and nonunique analytic limits

The subharmonic comparison can survive a logarithm that is everywhere minus infinity.
[C853](../claims/Yin_C_A0853_v1.md#decision-reviewed-projective-count) compares the original and divided matrices before taking the limit.
The finite difference stays bounded on each fixed circle and supplies the same lower bound on every limiting measure.
[R808](../audits/reviews/Yin_R_A0808_v1.md#finding) checks this order of limits.

The first attempt at nonuniqueness in D169 chose a shift on a dyadic odometer, a signed logarithmic ratio \(X=\xi+\sum c_j 1_{\{v_2(y)=l_j\}}\) and weights \(a=(1+e^{2X})^{-1/2},\ b=e^X a\).
With an independent uniform \(\xi\) in \([-1,1]\), using only \(l_j\ge1\) places every exceptional site next to an ordinary site.
Both \(a^2+b^2\) and \(a^2+U b^2U^*\) are then bounded below.
Choosing \(c_j=(m_j-m_{j-1})2^{l_j+1}\) makes the truncated mean exactly \(m_j\), allowing any sequence of target circles.
After choosing a scale for one truncation, take the next frequency small enough to preserve the preceding observations.
This tests the two poles and all individual circles, with limited angular support for the lamp.

The [adopted construction](../claims/Yin_C_A0855_v1.md#one-function-of-the-dyadic-integers) uses the logarithm of the tangent of a uniform angle, independent quadrant signs and a mixture of long periodic blocks.
The conditional laws now have full support and the reduced trace is faithful.
The input Gram sum remains the identity.
No uniform lower bound on the output Gram sum is claimed in this version.
The entire set of rotation-invariant probabilities occurs in one factorial law.
[R811](../audits/reviews/Yin_R_A0811_v1.md#finding) also verifies approximation in both rank and norm at every prescribed finite comparison mean.
One can therefore have the full division rank on the group algebra and still have no continuous extension of the unique determinant-class measure at this pencil.

A different mechanism in [C856](../claims/Yin_C_A0856_v1.md#decision-reviewed-fractional-mass) uses a free kernel and a signed action of a virtually abelian group.
Independent row signs place a quasinilpotent injective weight and an invertible weight in complementary corners of a single operator.
The shift between rows makes the generated algebra a factor.
The proof keeps all matrix ranks, both vertex laws and many exact joint moments.
[R812](../audits/reviews/Yin_R_A0812_v1.md#finding) checks why the second truncated logarithm must fail for positive extra Brown mass even with a gap on the original singular spectrum.
The alternative trace here is on the algebraic group ring.
Neither example is a violation of the canonical strong Atiyah assertion.

## Holomorphic and metric observations

[C857](../claims/Yin_C_A0857_v1.md#decision-reviewed-holomorphic-rank) passes from the joint Brown measure to full logarithms and the Brown measures of square holomorphic arrays.
A generic left multiplier exposes the discrepancy between the Brown atom and the ordinary kernel.
A test of scalar products of minors and their square ranks creates complementary image and kernel summands in the affiliated algebra.
On each resulting summand the ordinary pivot argument is legitimate.
This is why the scalar criterion controls all matrix ranks for the designated commuting algebra.
[R813](../audits/reviews/Yin_R_A0813_v1.md#finding) checks the scalar source formula via the graph of the enlarged tuple, avoiding the [domain issue in the source proof](../audits/literature/CDSZ20/Yin_U001.md#domain-of-the-displayed-division-in-lemma-111).

[C858](../claims/Yin_C_A0858_v1.md#decision-reviewed-weighted-cycles) and [R814](../audits/reviews/Yin_R_A0814_v1.md#finding) give two separate reasons to retain matrix and metric information.
The weighted cycle is similar to a Haar unitary, but the involution gives matrix units and rank \(1/d\).
Even the scalar regularized potentials of the cycle and its transpose agree for every scalar holomorphic function.
The two-by-two metric test distinguishes them.
This motivates [S57](../strategies/Yin_S_A0057.md#route), which asks when a nonnormal operator itself can be recovered by integrating its spectral idempotents.

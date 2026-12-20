---
author: Yin
---
# Scalar factorial laws and the projective divisor in C854

## Finding

At 2026-12-20T03:42 UTC an isolated independent agent for Yin completed a targeted recheck of [C854 v2](../../claims/Yin_C_A0854_v2.md#decision-initial), dated 2026-12-20T03:39 UTC.
The corrected statement and its whole argument hold.
The counterexample refutes the unqualified scalar specialization in [v1](../../claims/Yin_C_A0854_v1.md#statement), dated 2026-12-20T03:35 UTC.

The reviewer took part in neither development nor repair and received no development discussion or defense.
The assignment identified the prior objection by locator.
I read v2, including its attribution of the example, and the [classical tests](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope.
I checked the mathematical inputs at use and compared the example with v1 before reading the [prior independent finding](Yin_R_A0809_v1.md#finding).
I then compared the two versions directly and confirmed that the changes concern the scalar criterion, its proof and counterexample, and the outer width convention.
I rechecked the entire v2 argument and used [R809's source checks](Yin_R_A0809_v1.md#sources-and-limits) for unchanged inputs within C852, C849 and C847, including C832, C836, C844, C848 and AP18 at the uses identified there.

### The corrected quantifiers

In [C849](../../claims/Yin_C_A0849_v1.md#transport-of-the-data) the marking consists of all self-adjoint real and imaginary coordinates of the entries, after common rescaling if needed.
If these commute, each commutator relation holds on the support and the generated algebra at almost every law is both abelian and factorial, hence scalar.
Conversely the squared trace norm of each commutator is a word polynomial evaluated by the barycenter.
It vanishes if almost all laws are scalar, and faithfulness forces the commutator itself to vanish.

The coefficients of \(tI-se_{12}\) commute even as the original entries of a one-by-one pencil.
Their self-adjoint coordinates generate \(e_{12},e_{21}\) and both diagonal units.
Thus the marked law generates \(M_2(\mathbb C)\) with normalized trace and its unique factorial resolution is its point mass.
In particular \([e_{12},e_{21}]^*[e_{12},e_{21}]=I\) has trace one, whereas every scalar evaluation gives zero.
This disproves v1 as written, specifically the inclusion of arbitrary commuting coefficients by taking \(q_\eta=1\).
The example itself satisfies the finite matrix hypothesis with \(q_\eta=2\), so the objection leaves the divisor formula intact.

### Parameter and trace

By [C853](../../claims/Yin_C_A0853_v1.md#a-positive-measure-including-infinity), positive scales give a weakly continuous family in the compact metrizable space of positive measures of mass \(Dr\).
The nested connected tail closures give precisely the sequential cluster set, including when \(Dr=0\).
At local degree \(e\), units and coordinate changes act invertibly on jets, and the residue classes modulo \(e\) give \(b_{ek}^{A\circ g}(x)=e b_k^A(g(x))\).
Surjectivity preserves \(\beta\), so monotonicity of excess gives the claimed supremum along these orders.

The local power form makes the weighted preimage sum continuous through branching and its total multiplicity is \(l\).
On \(g_0\ne0\) the auxiliary shift scales with the Gram matrix by \(|g_0|^{2D}\), leaving the harmonic correction \((n-\beta)D\log|g_0|\).
The second chart covers the remaining points.
The area Jacobian gives the asserted pullback off the finite branch locus, which has zero mass at positive scale.
The log ratio of the two shifts is bounded and the derivative in \(\log u\) lies in \([0,n/2]\) and tends to zero at maximal rank.
Thus the potential difference vanishes locally in \(L^1\) even if the limiting logarithm diverges.
Fixed mass \(Dlr\) extends the comparison from smooth to continuous tests.
Compactness and \(g_*g^*\rho=l\rho\) give the converse along the same scale sequence.

Each fixed evaluation and jet is a polynomial matrix for C849 (2).
Continuous spectral cutoffs give joint Borel nullities and lower semicontinuous ranks, so a countable dense supremum detects the maximum.
Integrating over a disk of normalized area and applying [C852](../../claims/Yin_C_A0852_v1.md#the-same-count-on-a-whole-domain) on each fiber and globally proves the rank identity without a common exceptional set.
Subtracting the integrated generic nullity at each order permits monotone convergence of the jet excesses at every fixed point.
At positive scale the local potentials are uniformly bounded on compact sets, so Fubini against Laplacians gives the measure identity.
A countable determining family of smooth tests gives measurable kernels, and the mass bound \(Dn\) permits bounded convergence along every sequence, independently of fiber sizes.

### Matrix fibers and source scope

For matrix size \(q\), the rank grid and finite omitted logarithms give the [C852 finite test](../../claims/Yin_C_A0852_v1.md#the-plateau-test) everywhere.
The exterior power at ordinary maximum rank has rank at most one, so its Hilbert–Schmidt norm gives the product in v2, including zero at rank drops and the empty product at generic rank zero.
After removal of the common order \(v\), the normalized Laplacian gives \(v/q\) at the point and the coefficient \(1/(\pi q)\) in (3) from \(\Delta=4\partial_z\partial_{\bar z}\).
Units add harmonic terms and equality in Cauchy–Schwarz makes all local component ratios constant exactly in the case of constant projective direction.
Least-order pivots divide all remaining germs and the invertible operations preserve the ideal of maximal minors and act invertibly on jets.
The diagonal exponents sum to \(v\), contributing \(\sum_i\min(k,v_i)\) ordinary kernel dimensions beyond the free columns at order \(k\), also in the chart at infinity.
Division by \(q\) therefore gives the stated jet mass.
Distance cutoffs make singleton evaluation jointly Borel, so the atomic restriction is a kernel and each global singleton has mass \(J(a)\).
Integrating moving scalar point masses against the uniform interval law indeed gives diffuse mass.

In the generically invertible square case the sole maximal minor is the determinant.
For the grade-one monic pencil its degree is \(nq\) with no zero at infinity, giving total mass \(n\) after division by \(q\), including for defective matrices.
At outer width one a normal element has commuting real and imaginary parts, hence its scalar law gives the spectral probability.
After cancellation the denominator is nonvanishing on the spectrum and [C847](../../claims/Yin_C_A0847_v1.md#support-and-its-limitation) applies to the two continuous real coordinates of the rational function.
Faithfulness gives full image support.
I verified the normal Brown measure identification in [Mingo and Speicher (2017), p. 270](../../literature/pdf/MS17.pdf#page=278) as attribution for this specialization, without auditing the book's proof.
I found no missing source input at these uses.
This review covers the classical tests above and makes no completion judgment on A0009.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C854 v2 statement](../../claims/Yin_C_A0854_v2.md#statement) | All quantifiers of (1)–(3), the scalar equivalence, the finite matrix cases, outer width, normal spectral probability and rational pushforward with support. |
| [Finding](#finding) | [C854 v2 argument](../../claims/Yin_C_A0854_v2.md#argument) | Whole proof including both directions of scale correspondence, Borel integration of ranks, jets and measures, the corrected scalar criterion, minors, multiplicities and all examples and direct dependencies at use. |
| [Finding](#finding) | [C854 v2 counterexample](../../claims/Yin_C_A0854_v2.md#the-unstarred-counterexample) | Commutation of the two original coefficients, generation of the full size-two factor and the commutator moment excluding every scalar resolution. |
| [Finding](#finding) | [C854 v1 statement](../../claims/Yin_C_A0854_v1.md#statement) | Refutation of the universal assertion as written through its scalar inclusion for arbitrary commuting coefficients, leaving (1)–(3) under their own hypotheses unaffected. |

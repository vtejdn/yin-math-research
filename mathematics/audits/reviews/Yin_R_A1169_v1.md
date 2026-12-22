---
author: Yin
---
# Independent review of scalar recovery of logarithmic limits with factor coefficients

## Finding

At 2026-12-22T03:47 UTC I found the full statement of [C1218](../../claims/Yin_C_A1218_v1.md#statement) supported by its argument and the inputs below.
I reviewed the text in Git blob 476f1bc0c5a363a0741970078a042f35c3fbf180 for Yin as a separate agent who took no part in developing the proof.
I formed the initial findings from the statement, argument, input locators and necessary mathematics before consulting the assessment and earlier review findings.
I received no development discussion or author defense.
This review covers the Claim only.

### The scalar conditions

The positive forms in (3) act on the same formal span, so domination by the form for \(1\) kills its null vectors and gives positive contractions on the quotient.
Testing against every \([c]\) identifies \(T_a[b]\) with \([ab]\), even though no additive relations on the symbols were imposed.
Thus each character of the generated commutative \(C^*\)-algebra gives a multiplicative function.
The inverse pair of contractions for each nonzero constant forces value one.
In the expansion of \((a+b)^n\) all nonzero binomial coefficients therefore have value one, giving the factor \(n+1\) and the maximum inequality after taking roots.
The two one-term square inequalities force equality of the values at \(a\) and \(a^*\), also when one vanishes.
Permuting the summands yields the reverse of the maximum bound on sums of squares.
Conversely the kernels at any such point are nonnegative multiples of the same outer product, with the multipliers ordered as required.
The vector at \(1\) has norm one and recovers \(h\) by evaluation.
The coordinate span on the closed compact space \(K\) contains constants, separates points and is closed under products, which verifies uniqueness in (5).

### Real points at a common precision

For the extension \(w\), the last minimizing indices in two polynomials of finite order give the only minimizing pair at their sum.
For a sum of squares, at twice the last minimizing index across all polynomials every pair of minimal terms must use that index twice.
Equation (7) for the corresponding coefficients prevents cancellation, and coefficients of infinite order cannot change a finite minimum.
This verifies both uses of the extension even in a quotient with nilpotents.

The rational cuts on either side of a finite order give differences with strictly smaller order on the positive square, including the cut below zero.
An infinite order needs just the lower cut.
The two tests on \(q^2\) have the same property.
All strict tests enter both the nonvanishing and weak positivity lists of the sign certificate.
Modulo the defining equations the monoid term has finite order, and every finite term in the cone has a Hermitian square as its lowest part.
The minimum cannot cancel by the extended (7).
Evenness in \(q\) and semialgebraicity of the existential projection now give an entire positive interval next to zero.
In particular finite requests can share any sufficiently large \(L\).
Neither smoothness nor a dimension restriction entered the real presentation.

### Matrix distributions

For the identity representation of \(E\), the valued case of C1157 uses precisely the tracial distribution of C1145 by [C1151, (2)–(4)](../../claims/Yin_C_A1151_v1.md#the-distribution-for-any-exact-point).
The polynomial orders on a presentation are nonnegative and trivial on nonzero constants.
The represented \(b_0\) tends to zero, and for fixed error, threshold \(t>0\) and sufficiently small fixed \(b\), all the finitely many clipped orders converge, even at infinite order.
The two comparisons at \(t\) and \(t-Cb>0\) bound the represented distribution at \(t\) between the limiting values at \(t\pm Cb\) up to the error.
Clipping negative orders at zero preserves these comparisons.
At continuity points one can first decrease \(b\) and then the error.
The known mass equal to the column count handles the compactified endpoints.
This check uses no moment bound.

Every presentation gives the same evaluated operators along the realizing net, so the resulting measure is intrinsic.
Continuity follows by composition with the polynomial order coordinates.
If no finite list of scalar tests and lower bound on \(L\) ensured a given accuracy, a net of violations would contradict the preceding convergence.
Consequently finite convex approximations to the probability can be realized with one common \(L\), with generator growth bounded by \(e^{\epsilon L}\) for arbitrarily small \(\epsilon>0\).
Fixed polynomial degrees then give (1).

### Arbitrary representations and joint limits

Positivity bounds the images of bounded coefficients, and commutation of the bounded resolvents gives commuting spectral projections also commuting with these images.
The finite real relations hold almost everywhere under the joint law.
Conditioning on a nonzero joint projection gives a tracial state on the factor.
Comparison in its matrix amplifications squeezes the value on any projection of trace \(b\) between \(\lfloor nb\rfloor/n\) and \(\lceil nb\rceil/n\).
Norm approximation extends this identity to bounded coefficients without assuming normality of that state.
This justifies trace factorization for the Gram moments on bounded boxes.

Right truncation of each affiliated coefficient loses at most the trace of the omitted projection on both sides, uniformly in the scalar parameters.
The sum of these losses bounds the rank error and hence every singular tail error by intersecting with the kernel of the difference.
Continuous tests on the compactified interval admit uniform step approximations, so the bounds give measurability and passage to the averaged law after removing the box and coefficient cuts.
For the upper tail one can first fix the bounded truncations, apply (1) to the finitely many scalar factors with smaller exponent, and then send the omitted trace to zero.

For uncountably many coordinates, continuous cylinder tests separate points and determine a regular probability on the compact product.
Each support neighborhood admits a nonnegative cylinder test with positive limiting integral.
Excluding the upper tails of the finitely many generators leaves a realizing point at arbitrarily late indices.
Polynomial growth excludes negative limiting orders and the fixed factors in the triangle and square bounds disappear after dividing their logarithms by \(L_i\).
Thus the limiting law is supported on the compact graph in (6).
Regularity justifies the full mass assertion even without a countable base.
For each fixed scalar the integral in (2) reduces to \(\int_v^\infty(t-v)e^{-t}\,dt=e^{-v}\), with zero at infinity.
The unique marginal therefore determines every convergent subnet's limit, giving convergence of the net by compactness.

### Scalar tables and the factor hypothesis

The power rule forces the moments of the pushforward of \(t e^{-t}d(t)\,dt\) to vanish at every degree \(n-1\), including degree zero.
The measure is finite and \(t\mapsto e^{-t}\) is a homeomorphism onto \((0,1)\), so polynomial density and continuity give equality at every positive \(t\).
Both affine maps out of the compact probability space are continuous in each coordinate, and splitting a probability at distinct support points verifies the extremal assertion.
In the diffuse example both evaluations preserve the scalar polynomial algebra faithfully since each nonzero polynomial has only finitely many zeros.
The same null sets stay null on every fixed central cut, while the mixed difference evaluates to zero and \(1-2b\), of ranks zero and one.

### Source scope

I checked [LPR20, arXiv v3, pp. 3–5](../../literature/pdf/LPR20--arxiv-v3.pdf#page=3), including Definitions 1.2.1–1.2.2, Notation 1.2.3, Definition 1.2.4 and Theorem 1.2.9, and [Coste, October 2002, printed p. 28](../../literature/pdf/Cos00--october-2002.pdf#page=29), including the projection step of Theorem 2.6.
For the compact Hausdorff arguments I checked the [Gelfand theorem in AP18, Appendix A.1](../../literature/pdf/AP18.pdf#page=317), the separation and density criterion used in [Blackadar, 8 February 2017, II.2.2.1–4](../../literature/pdf/Bla06--author-2017.pdf#page=69) and the [Riesz representation statement in BHV08, 23 February 2007 draft, Appendix A.3](../../literature/pdf/BHV08--draft-2007.pdf#page=322).
These uses allow arbitrary compact Hausdorff spaces, without relying on the separable cyclic model.
I accept these inputs in the stated scopes and found no unresolved source issue.
I checked the cited project arguments at their uses and reused their reviewed results, without re-auditing the entire predecessor chains or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1218_v1.md#statement) | All quantifiers, (1)–(6), both recognition criteria, extreme points, realization, presentation independence and the nonfactor example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1218_v1.md#argument) | Whole argument including (7)–(8), the sign certificate, matrix transfer for nets, the conditioned trace, truncation, compact products and moment recovery. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Commutative representation, character space for arbitrary generating families and probability conventions. |
| [Finding](#finding) | [C1145](../../claims/Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Formula (3), total mass and weak continuity at fixed tracial rank for nonnegative polynomial semivaluations. |
| [Finding](#finding) | [C1157](../../claims/Yin_C_A1157_v1.md#decision-reviewed-all-scales) | Both directions of (1) at positive thresholds comparing a fixed affiliated representation to the valued data. |
| [Finding](#finding) | [C1212](../../claims/Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Summed trace, zero singular values, rescaling and the upper-tail hypothesis for nets. |
| [Finding](#finding) | [C1214](../../claims/Yin_C_A1214_v1.md#decision-reviewed-real-curve-scales) | Comparison in factors and finite real defining equations, independent of the curve hypotheses. |
| [Finding](#finding) | [LPR20](../literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 with both fields real, strict inequalities and equations modulo their ideal. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 for the existential formula in the real parameter with real coefficients. |

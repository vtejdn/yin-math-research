---
author: Yin
---

# Independent review of Haar measure on commuting projections in the rank closure

## Haar measure on commuting projections

At 2026-12-13T07:26 UTC I independently reviewed for Yin the complete [statement](../../claims/Yin_C_A0452_v1.md#statement) and [argument](../../claims/Yin_C_A0452_v1.md#argument) of the [worktree candidate of 2026-12-13T07:23](../../claims/Yin_C_A0452_v1.md#decision-haar-on-commuting-projections).
I received the fixed claim, the research objective and a list of interfaces to check in a separate context.
I took no part in development or repair and read no draft, development discussion or proposer defense.
I reconstructed the argument and reported my first findings before consulting the earlier reviews of its dependencies.
I checked the parts of C451 used here directly, without relying on a verdict on that claim.

The proof establishes (1), including its matrix and arbitrary cardinality assertions, the stated spectral measure, the field property (2) and the cyclic root obstruction.
I found no unresolved mathematical or source dependency at this scope.
Two points essential to this conclusion are the control of a positive fraction of the embeddings **before** choosing the fine rank approximation, and the use of determinant multiplicativity **after** removing the kernel.

### The action on subspaces

The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) acts on identical copies indexed by right cosets, preserving supports, traces and relative inverses.
I used [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) only for this general observation.
For [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits), expansion by the four relative inverse identities gives a sum of three terms each of rank at most the initial rank distance.
The resulting continuity of supports gives projection approximation by taking the left supports of matrix approximants.
The matrix and entrywise convergences agree by coordinate compression and subadditivity.
Finite meets and joins belong to the same ring by the support and complement formulas.
These are the relevant conclusions of [R359](Yin_R_A0359_v1.md#rank-filtrations), with the general tracial setting and expectation verified in [R350](Yin_R_A0350_v1.md#source-completeness-and-limits).
The group labels in the countably many finite expressions, together with \(h\), generate a countable subgroup.
For projections, \(\|P-Q\|_2^2\le d(P,Q)\) since \(\|P-Q\|\le1\).
Thus the rank limit lies in the subgroup von Neumann algebra, and the same convergence in the subgroup rank puts it in its rank closure.

For the [coordinate construction](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) I checked the graph equations for relative inverses and compared [R172 v2](Yin_R_A0172_v2.md#whole-finding).
The equation \(y=x^*w\) enforces initial support and \(x^*(xy-v)=0\) specifies the range component of \(v\).
Consequently finite systems suffice even for expressions with adjoints and relative inverses.
If \(K\) projects onto \(\ker A\), the coordinate projection is the left support of \(LK\).
Its affiliated right module is the actual image, by the relative inverse of \(LK\).
The trace is \(\nu(A)-\nu\binom{A}{L}\) by polar decomposition.
Equating the selected outputs of two systems gives their intersection over the affiliated ring, since the intersection of the two projection modules is the module of their meet.
This avoids assuming that an intersection of closed Hilbert images consists of attained outputs.

The kernel of \(P-Q\) splits orthogonally into the common range and the common orthogonal complement.
The projection dimension formula now gives (3).
All the preceding nullities, including those for the coupled systems, are preserved by [Jaikin-Zapirain's rank theorem](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
I checked the [same-model argument](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) against [R20 v10](Yin_R_A0020_v10.md#whole-finding), including Theorem 1.3 and Corollary 1.7 on journal pp. 470–471.
Group inversion on the basis, with transposition and inversion of the labels, gives the right-row convention without conjugating scalar coefficients.
The two matrices on each finite permutation model have equal rank by minors.
Thus (3) is preserved even when the original distance is zero, giving independence of the system chosen.
Composition and inversion follow on systems, and translation by a group element uses an extra equation with fixed coefficients.
An automorphism need not respect adjoints of the original expressions.

For completeness, the \(2\)-norm Cauchy condition gives strong convergence first on the coordinate vectors and their right translates, then everywhere by the norm bound.
The limit is a selfadjoint idempotent.
For the selfadjoint differences from a fixed term, each trace polynomial in [C446, (3)](../../claims/Yin_C_A0446_v1.md#all-ranks-on-fixed-supports) passes to this limit.
A common \(D>1\) works, and the scalar functions \(1-(1-t/D)^j\) increase to the positive support indicator on \([0,1]\).
Taking the supremum gives the needed lower semicontinuity and hence rank convergence by the Cauchy bounds.
This uses only the spectral calculation in [R388](Yin_R_A0388_v1.md#computable-traces).
The extended actions are mutually inverse isometries, compatible with subgroup embeddings by approximation.
Inclusion is determined by equality \(d(P,Q)=\operatorname{tr}Q-\operatorname{tr}P\) for \(P\le Q\), with the converse by faithfulness.
Thus meets and joins are preserved as order operations.
Invariance under both translations by \(h^{\pm1}\) transports commutation with \(h\).

### Conditional traces and the number field

Both HNN applications use [Collins and Dykema, Corollary 3.6, journal p. 114](../literature/CD11/Yin_U001.md#hnn-soficity).
The cyclic intervals tile and have relative boundary tending to zero under each fixed translation.
The identity and \(h\mapsto u^r\) are injective on the edge.
I checked the convention \(s^{-1}hs=\theta(h)\), including the source's harmless left-endpoint index slip as recorded in [R313 v2](Yin_R_A0313_v2.md#the-cd11-soficity-application).
For the [normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) I used the DW13 v3 checks on pp. 20–25 in [R304 v3](Yin_R_A0304_v3.md#review-arrangement-and-inputs).
In the centralizing extension a reduced alternating product from the base and its conjugate has no intervening edge element in either pinch orientation.
This gives the amalgam, also when the base equals the edge.
For arbitrary cardinality one can test each finitely generated subgroup of an HNN extension in the extension of a countable base containing its finitely many base letters and the two cyclic edge groups.
The same normal forms give the inclusion.

The [two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) applies to arbitrary bounded vertex rows.
I used [R20 v13](Yin_R_A0020_v13.md#whole-finding) for the full expected support argument, its spectral cuts and maximization, including the recorded use of BBL21.
Taking rows \(1-P_i\) gives common kernel \(P_1\wedge P_2\).
Every edge projection \(e\) commutes with both rows, so the objective is \(\int e(u_{P_1}+u_{P_2}-1)\).
The characteristic function of its positive locus attains the claimed integral.
The two choices involving the complements give the positive and negative parts of \(u_P-u_Q\).
After transport, the images of \(Q\) and \(1-Q\) have zero intersection and dense sum.
Each cut \(e\) reduces both projections, so their cut ranges still intersect trivially and have dense sum in \(e\).
The dimension formula on every cut makes the two conditional traces sum to one almost everywhere.
This uses neither orthogonality nor a lower bound for the angle between the two spaces.
The same reasoning applies to \(P\), which proves (4).
The bound by \(d(P,Q)\) follows by testing the conditional difference against its sign and using \(\operatorname{tr}|P-Q|\le d(P,Q)\).

For a countable field of definition of the approximating sequence, adjoining the algebraic numbers and taking algebraic closure inside \(\mathbb C\) still gives a countable field.
Its embeddings determine the action on the limit.
For any two images with independent bases, [Rowen and Saltman, Lemma 1.1 and qualification, arXiv v1, pp. 3–4](../literature/JZ19/Yin_U001.md#external-foundations) apply over the algebraically closed central field \(\overline{\mathbb Q}\).
The tensor product is a domain and the polynomial algebra on the union of the bases injects under multiplication.
Localizing at the nonzero elements of that polynomial algebra gives an algebraic domain over a field, hence a field.
Multiplication is therefore injective on the localization and on the tensor product.
This proves compatibility of the two prescribed field maps on the compositum, including the algebraic parts.
The countable composita have complements of the same transcendence degree in \(\mathbb C\), giving the simultaneous automorphism.

For a nonempty basis one can choose uncountably many disjoint copies in a transcendence basis of \(\mathbb C\).
By (4) the conditional traces have a common pairwise distance.
A positive distance would give uncountably many disjoint open balls in separable \(L^1(\mathbb T)\).
A third independent image compares any two given embeddings over \(\overline{\mathbb Q}\), including dependent ones.
The empty basis case is immediate.
For (5), the finite list of constants fixes both the rational expressions and the minimal polynomial in the primitive element construction.
The induced automorphism on \(\overline{\mathbb Q}(t)\) thus extends fixing \(\theta\) and then extends to \(\mathbb C\).
The order of composition matters here.
Applying \(\sigma\rho^{-1}\) to \(P^\rho\) preserves its conditional trace and produces \(P^\sigma\).
Since \(P_0^\rho=P_0\), the two approximation errors sum to at most \(2d(P_0,P)<\delta\).

### Determinants on supports and uniform comparison

I checked the integral bound used in [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) separately.
The product of permutation approximations passes every finite word test by the union bound for relations and detection on one factor for a nonrelation.
Subgroups use the same tests after word substitution, finite factors use their regular actions and free abelian factors use large finite tori.
For the fixed integral matrix the Gram matrices on the finite models have a common norm bound and converge in normalized moments by those tests, with no division by the matrix size.
Polynomial approximation gives weak convergence of the singular measures.
The product of the positive Gram eigenvalues is the absolute value of a nonzero integer coefficient, including the empty product.
The logarithmic integral for singular values is half that for the Gram eigenvalues.
The bounded lower truncation with value zero at zero is upper semicontinuous on the common interval, giving a nonnegative limiting integral for every truncation.
Monotone convergence on negative parts gives precisely the [kernel-removed convention of Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant), with no assumption of logarithmic convergence on the models.

For (7), write \(D=K_0'\), \(B=L^*W_lL\) and \(Y_0=Y|_{J_0}\).
The first input copy of \(K\) and the second of \(K-D\) are killed.
The first output copy of \(K-D\) and the second of \(K\) are orthogonal to the range, since \(B(K-D)=0=(K-D)B\).
With the indicated identifications the retained operator is
\[
  \begin{pmatrix}
    Y_0 & J_0BD & J_0BJ_0\\
    0 & DBD & DBJ_0\\
    0 & 0 & Y_0
  \end{pmatrix}.
\]
It is injective by successive solution from the bottom, since \(W_l\) has trivial kernel by Haar measure and \(LD\) is injective on \(D\).
The identifications are isometric between corresponding copies, so only zero singular mass is removed.
On this corner the ordinary log determinant equals the kernel-removed logarithm.
Iterating [HS07, Proposition 2.24, (2.60), pp. 22–23](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) and multiplying by the trace of the corner gives the sum of the three inherited logs.
Zero corners are omitted.

For \(LD=V|LD|\) the polar part identifies the range of \(D\) with the closure of the image of \(LD\), which is the range of \(P_0\).
The middle block is \(|LD|V^*(P_0W_lP_0)V|LD|\) on \(D\).
The [bounded finite-tracial product rule](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applies there even without bounded inverses.
The two log contributions from \(|LD|\) are nonpositive by contractivity of coordinate selection.
All positive parts are finite for each \(l\), so the lower bound on (7) rules out any negative infinity in the sum.
The integral matrix \(Y\) has \(0\le\mathcal L(Y)<\infty\), giving (6) uniformly, also for the zero image or zero \(Y\).

In [C451's Fourier calculation](../../claims/Yin_C_A0451_v1.md#the-determinant-identity), the measure against \(Q\otimes Q\) is dominated by Haar measure because the spectral projections commute with this projection.
The product trace pairs opposite powers to give \(|\tau_G(h^{-j}Q)|^2\).
For \(1/2\le a<1\), \(|1-az|^2=(1-a)^2+a|1-z|^2\) gives an integrable majorant for the absolute logarithms.
The absolutely convergent expansion at \(a<1\) thus passes to the integral at one, and its integrated series after negation increases termwise.
Doubling the result gives (8) with the stated sign and factor.
The same integrability gives \(e(s)\rightarrow0\).

In (9) the two compressions differ by rank at most \(2d(P_1,Q_1)\), even for noncommuting \(P_1\) and \(v\).
Cutting a strict upper spectral subspace by the kernel of this difference loses at most that rank.
Every nonzero vector left has quadratic form strictly above the threshold times its squared norm for both operators.
Its projection to the other strict upper space is therefore nonzero.
Polar decomposition yields the dimension inequality without a spectral gap or a closed image.
Interchanging the operators bounds the absolute difference.
Integrating with \(dt/t\) over the stated interval contributes at most \(2l(s+\log4)d(P_1,Q_1)\).
For either projection \(R\), the kernel of \(RW_lR\) is \(1-R\) by positivity and injectivity.
Changing the truncated value there from \(-sl\) to zero therefore costs in the difference at most \(sl|\operatorname{tr}(P_1-Q_1)|\le sl\,d(P_1,Q_1)\).
On the \(Q_1\) range functional calculus reduces the truncation divided by \(l\) to \(\max(-s,\log w)\).
This proves (9), including the case of an infinite negative left side.
In (10) the invertible scalar change restricted to the direct sum intertwines \(v\) and \(v^*\).
Its polar part does too, so bounded truncated pairings are unchanged even for an ill-conditioned change of basis.
The omitted Fourier terms are nonpositive and the truncation costs at most \(e(s)\) per summand.

### One embedding in both tensor positions

Pairing (5) with \(h^{-1}\) proves (11) before choosing \(s,\epsilon,P'\), in that order.
Thus the degree \(d_0\) is fixed independently of the fine approximant.
The joint kernel of the two tensor rows is the range of the product of their commuting kernel projections.
The selected image contains the algebraic tensor product of the two coordinate images and lies in the Hilbert space tensor product of their closures.
It therefore gives the claimed tensor projection.
The same conclusion holds after each embedding, since one first stacks the systems and then restricts scalars **once**.

I checked the [multiplication matrices of C451](../../claims/Yin_C_A0451_v1.md#an-alternative-proof-by-finite-field-extensions) at the needed scope.
A primitive element gives a power basis whose evaluation at the distinct roots yields an invertible Vandermonde matrix.
Almost every Fourier tuple is independent over \(\mathbb Q\) by countability and successive one-variable polynomial tests, hence also over the algebraic extension \(K_0\).
Clearing common denominators has no effect on these fibers.
The tower through \(K_0(t)\) gives exactly \(b/d_0\) embeddings acting identically on \(K_0\), including for an empty tuple.
Every embedding extends to an automorphism by the countable-field argument above.
Its extension may affect the comparison projection but (11) holds for every extension in the specified fraction.

The output change of basis on the equations leaves kernels unchanged.
The input change induces the same invertible change on the selected coordinates, hence transports closed images.
The projections onto these images need not be obtained by similarity.
An invertible map preserves intersections and dimensions by restriction and polar decomposition, hence preserves (3).
Expanding the tensor difference into two products and using the product trace bounds its rank by \(2\epsilon\) in each summand, as each scalar projection has trace at most one.
The total error in (9) is therefore at most \(2b(3s+2\log4)\epsilon\).
Together with \(b e(s)\) it is less than \(b\delta^2/d_0\), whereas (10) and (11) contribute at most \(-2b\delta^2/d_0\) before these errors.

The integral system is fixed as \(l\) varies.
The kernel projection is obtained fiberwise by the resolvents \((I+m\widetilde A^*\widetilde A)^{-1}\) as \(m\rightarrow\infty\), and the selected image projection by the support of the compressed kernel projection.
Both are measurable by bounded functional calculus and limits.
The comparison projection and the extensions of the embeddings need no measurable selection since the bound for the actual fiber is independent of them.
Bounded positive parts and increasing truncated negative parts with zero value at zero justify integration.
Consequently (6) would imply \(-C_{\widetilde A}\le-lb\delta^2/d_0\) for every positive integer \(l\), which is impossible.
Applying the result to \(h^{-k}\) gives (1) for every nonzero \(k\).

### Amplification and scope

The products \(y^az^c\) are distinct also for composite \(n\), and \(yp=p,\ zp=\zeta p\) give \(y x^ip=\zeta^{-i}x^ip\).
Orthogonality of these distinct eigenspaces gives \(p x^{j-i}p=0\) for \(i\ne j\) in the indicated range.
Thus the matrix units have diagonal trace \(1/n^2\) and off-diagonal trace zero.
The embedding using them preserves relative inverses by the four identities even on extending by zero outside the corner.
It carries matrices of regular expressions into the regular closure by applying those operations to the entries on the diagonal corners and then multiplying by matrix units.
The trace on supports scales ranks by \(1/n^2\), so the embedding extends to the indicated rank limits.
The scalar conclusion on \(G\times F_n\) gives the coefficient in (1) with this same factor.
Trigonometric polynomial density determines the finite spectral measure, including when its mass is zero.

In the abelian intersection, every projection is bounded and supported on the subgroup.
Equation (1) applied to each nonidentity subgroup element makes the projection scalar, hence zero or the identity.
Each nonzero element therefore has full support, so its relative inverse is an inverse in the intersection.
Finite supports in free abelian subgroups give the group-ring domain assertion and hence inclusion of its fraction field.
Trace-preserving subgroup inclusions preserve the actual field elements and identities.
In the second HNN extension \(sus^{-1}\) has no pinch because \(u\notin\langle u^r\rangle\), while its \(r\)-th power is \(h\).
In the enlarged cyclic field the scalar linear factors of \(X^r-1\) force \(x/t\) to be one scalar root.
This would put the bounded group element \(t\) in \(M_{\langle h\rangle}\), contradicted by its Fourier support.

The recorded primary-source inspections suffice for the statements and adaptations used above.
I relied on them at their stated editions and proof depths without a fresh audit of the original articles.
In particular I used the bounded determinant formulas only on the indicated corners, and no center-valued rank conclusion or power-sum argument of C451.
The semicircle example has first Fourier coefficient of modulus \(1/\pi\), confirming the limit of the assertion for arbitrary von Neumann algebra projections.
The result gives neither equality with \(\mathbb C(H)\) nor exclusion of roots outside \(U_{\langle h\rangle}\) in the [finite-extension question](../../claims/Yin_C_A0036_v2.md#the-central-root-problem).
It leaves the [integer trace](../../tasks/Yin_T_A0001_v1.md#contract), [zero-divisor](../../tasks/Yin_T_A0002_v1.md#contract) and [unrestricted deletion](../../tasks/Yin_T_A0003_v3.md#contract) questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Statement](../../claims/Yin_C_A0452_v1.md#statement) | All matrix sizes, discrete sofic groups, Haar measure, field inclusion and obstruction to cyclic roots. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Argument](../../claims/Yin_C_A0452_v1.md#argument) | Whole proof, (3)–(11), both HNN applications, amplification and limits. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Rank closure](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses, approximation by projections and embedded lattices. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace, supports and affiliated operations on subgroup copies. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Coordinate systems](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Graphs, affiliated images and closed coordinate images. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Rank approximation](../../claims/Yin_C_A0446_v1.md#all-ranks-on-fixed-supports) | Spectral powers in (3) and semicontinuity on a common norm ball. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Rank invariance](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Approximation convention, Theorem 1.3 and the embedding consequence in Corollary 1.7. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [HNN soficity](../literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 over the cyclic edge in each extension. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Both orientations, the double and the reduced root word. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Two-row formula](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Common kernel maximum for arbitrary bounded rows over the cyclic amalgam. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Field tensor product](../literature/JZ19/Yin_U001.md#external-foundations) | Rowen and Saltman over the algebraic numbers and the two independent bases. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Triangular factorization](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular corner with inherited trace, including vanishing determinants. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite-tracial positive sandwich on the initial support of the coordinate map. |
| [Haar measure on commuting projections](#haar-measure-on-commuting-projections) | [Determinants and embeddings](../../claims/Yin_C_A0451_v1.md#argument) | Only the Fourier integral in (4), multiplication matrices, sofic product and subgroup tests and the integral bound, checked directly. |

---
author: Yin
---

# Independent review of the double-coset reduction of cyclic-coset multiplication

Review performed at 2026-12-01T21:26 UTC for Yin.
The inspected target is the complete [Statement](../../claims/Yin_C_A0370_v3.md#statement) and [Argument](../../claims/Yin_C_A0370_v3.md#argument) of C_A0370 v3 as present at this time.
The reviewer did not participate in this development and read no draft or proposing-agent development discussion.
Initial findings were formed from the fixed statement and proof, followed by the necessary dependency interfaces, before a later scoped read reached the candidate-assessment heading.
No previous verdict on v3 was used.
The v1 module identification and the v2 single-leg and comparison results are reused only at their exact unchanged interfaces; they do not supply automatic coverage of the new double-coset argument or either calibration.

## Double-coset equivalence and its conditional comparison

The complete argument establishes the stated equivalence between the full multiplication injection and all of the actual nontrivial-intersection single-leg injections.
It correctly proves that trivial-intersection components impose no further condition.
The centralizer hypotheses imply the claimed two-sided comparison and the restricted-target operator conclusion.
Both calibrations and their limitations are correct.
No mathematical correction is required for acceptance at this scope.

### The domain decomposition is algebraic and has the correct twisting

For each g, the left action on the right vertex module is through \(\beta_g(h)=g^{-1}hg\).
The relation \(hg=g\beta_g(h)\) verifies balancing in (8).
The right \(\mathbb C[J_g]\)-module decomposition of \(\Lambda\) by representatives of \(C/J_g\) gives one copy of R for each representative.
Their images have the distinct supports \(cgA\), with equality exactly under (9).
This proves the bimodule isomorphism by actual group bases, not by an assertion about later multiplication images.

Left multiplication by C and right multiplication by A preserve each double coset, so (10) is an algebraic bimodule direct sum.
Associativity and commutation of algebraic tensor products with direct sums give (11), with the twisted action retained.
Its multiplication map is precisely \(f\otimes d\mapsto fgd\).
Each tensor has only finitely many nonzero components, even when the representative set is infinite.
Thus the finite family of common cutoffs used next is sufficient.

### The first bounded support separation

The left cutoff in (14) is a positive bounded function in \(\mathcal N(C)\), is nonzero almost everywhere, and makes each selected L2 first factor bounded.
It is an actual affiliated unit.
The right cutoff in (15) is formed from the finite affiliated column of all selected vertex coefficients.
The retained matrix spectral-calculus construction gives a bounded column \(\mathbf d\beta\), while \(\beta\in\mathcal N(A)\) is injective with dense range and hence an affiliated unit.
These are operator cutoffs, not scalar Ore denominators in the vertex group ring.

Associativity in the affiliated algebra gives exactly the ordered bounded expression (16).
For bounded u in \(\mathcal N(C)\) and v in \(\mathcal N(A)\), each finite Laurent approximation \(u_n\) makes \(u_ngv\) supported in \(CgA\).
The estimate \(\|(u-u_n)gv\|_2\le\|u-u_n\|_2\|v\|\) is valid with v on the right and does not require uniform boundedness of the approximating \(u_n\).
The closed L2 support subspace therefore contains \(ugv\).
All terms of (16) have the required double-coset support.

Distinct double cosets are disjoint, so orthogonality separates their bounded Fourier vectors.
It follows that each \(\alpha F_g\beta\) is zero, and actual affiliated inversion on the indicated left and right sides gives \(F_g=0\).
No Fourier support is assigned to an uncleared unbounded product.
The fact that \(\beta\) may be outside D causes no problem: it is used only in an equality of actual operators, not as a balancing coefficient in an algebraic tensor.
This proves independence of the component images and reduces injectivity to the component maps without presupposing their injectivity.

### Trivial intersections and the completed Hilbert tensor

When \(J_g\) is trivial, (18) is a bijection by the displayed intersection calculation.
It consequently gives the actual Hilbert-space unitary (19).
For bounded u and v, the vector of the product \(ugv\) is \(W_g(u\otimes v)\): this follows directly for finite Laurent u and then from the same L2 estimate and Hilbert tensor continuity.

A finite algebraic kernel tensor can be written with complex-linearly independent first factors.
Multiplication by the injective cutoff \(\alpha\) preserves their independence.
The common right cutoff makes each second factor \(d_i\beta\) bounded and hence an L2 vector of A.
Equation (21) therefore becomes exactly a zero finite tensor in the completed Hilbert tensor product.
Bounded coordinate functionals on the finite-dimensional span of the first factors extract each second factor, giving \(d_i\beta=0\), and the actual inverse of \(\beta\) gives \(d_i=0\).
This proves the trivial-intersection injection.
It does not replace \(\ell^2(C)\) by the algebraic direct sum of its individual group coordinates; the completed tensor product is used only at the justified bounded-vector stage.

### Nontrivial intersections and the second support separation

A nontrivial subgroup of the infinite cyclic group is \(\langle b^m\rangle\) with finite positive index m.
Thus (23) is an exact finite orthogonal direct sum and also a direct sum of right subgroup-ring modules.
Conjugation by \(g^{-1}\) is the actual subgroup isomorphism onto \(J_g'\), preserving its regular trace and its affiliated extension.
Its coefficient action is precisely the twisting already present in (11).
This proves the module identification (24) and the multiplication formula (25) with the stated order.

The cosets \(b^rgA\), for \(0\le r<m\), are distinct because equality would put \(b^{r-r'}\) in \(\langle b^m\rangle\).
The combined coefficients \(u_r\) are elements of \(U(A)\), although they need not be bounded or square-integrable.
A common right cutoff t in \(\mathcal N(A)\) makes every \(u_rt\) bounded.
Their group translates then lie in orthogonal left-coset L2 subspaces, so (27) forces each \(u_rt=0\) and then each \(u_r=0\).
No factor t was commuted past a coefficient or translated group element.

If \(\nu_g\) is injective, these vanishing coefficients imply that every tensor summand in (24) is zero.
Conversely, placing a nonzero kernel tensor of \(\nu_g\) in the r equal to zero summand preserves its nonzero algebraic identity but gives zero product under \(\mu_g\).
This verifies both directions of the component equivalence.
Together with the first separation and the trivial-intersection proof, it proves the full if-and-only-if assertion in the statement.

### Centralizers, representatives, adjoints and the comparison

For a nontrivial intersection, \(h_g\) has infinite order in A.
The division and centralizer assumptions are exactly those of the retained v2 single-leg theorem, now applied to this actual cyclic subgroup inside A.
That theorem supplies \(\nu_g\)'s injectivity without requiring its L2 first factors to be units.
Changing g to \(cga\) leaves \(J_g\) unchanged and conjugates \(h_g\) by a vertex group unit.
Conjugation preserves D and carries both sides of the centralizer equality to the new equality, so the certificate is independent of the representative.

The group division closure is star-stable and \(X^*=Y\).
The conjugate-linear flip in (28) respects R balancing because \(r\) becomes \(r^*\) on the opposite side.
It is bijective and takes the product to its adjoint, so right-leg injectivity gives left-leg injectivity as stated.

The exact missing multiplication inputs in v2 have therefore been supplied under (5).
The retained flatness of Y, the canonical inclusion of X in its scalar extension, associativity and flatness over the division ring give (29) and its injection into \(U\otimes_DU\).
Balancing actual inverses identifies this with \(U\otimes_RU\), and the composite through \(H_G\otimes_RH_G\) is the same injective map.
This proves both comparisons in (6), without an action of D on the Hilbert space or flatness of that whole Hilbert module.
At both vertices, the operator-quotient interface and the v1 intersection theorem then give (7) and the unique finite-rank edge primitive.
The target is still required to belong to \(\mathcal F_C^{\mathrm{alg}}\).

### The actual non-Ore free-group calibration

The amalgam in (30) is the free group on b, a and c.
The retained free-group result supplies the actual vertex division rings, and the free-pair principal-ideal obstruction supplies failure of Ore for those vertex group rings.
These two facts are compatible and have not been confused.

For A, its one double coset containing A has intersection C.
For \(g\notin A\), the normal form in \(A*\langle c\rangle\) retains a nontrivial c-syllable in \(gsg^{-1}\) for every nonidentity s in A after the outer A-syllables are removed.
It cannot belong to A.
Thus every other double coset has trivial intersection with C.
The same argument applies to the other vertex.

Inside \(A=\langle b\rangle*\langle a\rangle\), an element commuting with a nonzero power of b must lie in C by the same normal form.
For a bounded operator commuting with b, Fourier coefficients are constant on the b-conjugacy orbits, and L2 summability makes the coefficient zero on every infinite orbit.
Every finite orbit comes from such a centralizing element, so the Fourier support lies in C and the operator belongs to \(\mathcal N(C)\).
For an affiliated commuting operator, unitary conjugation also fixes its bounded transform.
Spectral recovery from that transform places it in \(U(C)\), giving (33).

C_A0169 applies at the exact free-group/subgroup interface \(F=A\), \(J=C\).
It gives \(D_A\cap U(C)=D_C\), and the cyclic division closure is \(\mathbb C(b)\) by Laurent fractions and the Haar functional calculus.
This proves the identity-component centralizer equality and hence every required certificate in the free calibration.
The use of C_A0169 is at this established interface; its general descent proof and underlying external source chain have not been newly audited here.
The whole group is already free, so this is a genuine non-Ore application of the comparison mechanism but no new group-integrality coverage.

### The congruence calibration excludes the sufficient certificate only

In the congruence vertex, the explicit matrix formula (36) proves that a and b commute, generate a copy of \(\mathbb Z^2\), and have \(a\notin C\).
The actual division closure contains a whether or not that closure is a division ring.
If a belonged to \(\mathbb C(b)\), then its bounded affiliated representative would belong to \(\mathcal N(C)\).
Its Fourier vector \(\delta_a\) rules this out.
Thus the identity component contains an element of the centralizer outside the proposed rational field, and (37) is false.

This is stronger than leaving that sufficient hypothesis unchecked, but does not show failure of the single-leg or full multiplication maps.
It does not settle the division property of the congruence vertex.
The statement and proof maintain all three distinctions correctly.

### Source interfaces and final scope

The common-cutoff construction was checked from the retained Lin00 finite-matrix spectral-calculus argument: its column form gives the right cutoff and its finite-tracial norm bound, with actual affiliated-unit denominators.
It is applicable to the indicated subgroup algebras and does not require scalar group-ring Ore denominators.
The free-group division-ring and non-Ore inputs are reused at their inspected source scopes, separately from any universal-free-field identification.
The prior v1 and v2 findings are used only for the fixed module and comparison interfaces identified above.
No claim is made that their old reviews automatically cover this new decomposition and its cutoffs.

The exact reduction leaves the actual single-leg injectivity questions as the necessary and sufficient component conditions.
Centralizer equality is one sufficient certificate, with its asserted success and failure calibrations now checked.
The finite-coset target restriction remains, and neither density, the generic free-ideal control, nor the bounded cutoffs prove the unrestricted finite-rank intersection or the SP25 Tor assertion.
No numerical computation, formal verification, new source proof audit or completion of A0001 is asserted.
No unresolved mathematical or source-applicability issue was found within the selected statement and argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Statement](../../claims/Yin_C_A0370_v3.md#statement) | Entire multiplication equivalence, trivial-intersection assertion, centralizer certificate, two comparisons, operator conclusion and both calibration boundaries. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Argument](../../claims/Yin_C_A0370_v3.md#argument) | Whole new algebraic decomposition, both bounded support separations, Hilbert tensor argument, finite cyclic decomposition, converse, representative and adjoint checks, calibrations and limits. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Actual finite-coset modules](../../claims/Yin_C_A0370_v1.md#the-induced-modules-are-the-stated-subspaces) | Unchanged embeddings and left/right module actions for X and Y. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Retained module flatness](../../claims/Yin_C_A0370_v1.md#flatness-uses-the-cyclic-edge) | Exact algebraic flatness used by the later comparison, without a Hilbert completion. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Restricted intersection and uniqueness](../../claims/Yin_C_A0370_v1.md#statement) | Conditional edge primitive after both vertex comparisons, with the finite-coset target restriction retained. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Operator quotient](../../claims/Yin_C_A0370_v1.md#the-operator-action-and-balanced-quotients) | Actual augmentation quotients and unique finite-rank cyclic primitive. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Non-Ore comparison interface](../../claims/Yin_C_A0370_v2.md#what-survives-without-ore) | Comparison conditional on both actual localized-leg multiplication injections; no automatic Ore conclusion. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Single cyclic-leg theorem](../../claims/Yin_C_A0370_v2.md#a-conditional-test-for-one-actual-cyclic-leg) | Division and exact-centralizer hypotheses applied to each actual subgroup Jg prime inside A, with unbounded L2 first factors permitted. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Tensoring localized legs](../../claims/Yin_C_A0370_v2.md#the-tensor-of-the-localized-legs-is-still-embedded) | Flatness, associativity and division-ring tensor steps once the new injections are supplied. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Ambient balancing](../../claims/Yin_C_A0370_v2.md#balancing-over-r-and-d) | Actual inverse balancing and the Hilbert comparison through the affiliated tensor product. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Common bounded cutoffs](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Finite-matrix spectral calculus, right column cutoff and affiliated-unit properties at the actual subgroup algebras. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Actual free-group division ring](../literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate) | Known division closures for the two free vertices and the established free-group coverage boundary. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Free-group Ore obstruction](../literature/Lin06/Yin_U001.md#free-subgroup-obstruction) | Actual non-Ore status of the calibrated vertex rings, distinct from their division closures. |
| [Double-coset equivalence and its conditional comparison](#double-coset-equivalence-and-its-conditional-comparison) | [Free-subgroup descent](../../claims/Yin_C_A0169_v1.md#statement) | Established equality D(A) intersect U(C) equals D(C) for A equal to the displayed free rank-two group and C its cyclic free factor. |

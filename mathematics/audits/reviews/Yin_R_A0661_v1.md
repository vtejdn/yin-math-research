---
author: Yin
---

# Independent review of rational functions on a torsion-free abelian subgroup

## Finding

At 2026-12-15T23:56 UTC I completed the mathematical review for Yin of the [initial C710 v1](../../claims/Yin_C_A0710_v1.md#decision-initial) dated 2026-12-15T23:48 UTC, Git blob `1836f73aeb0c71da71fc98fc40d84f99553059bf`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input, scope and instructions without development dialogue, drafts, defenses or prior verdicts on C710.
I formed my first findings from the Claim, the three relevant contracts and the necessary mathematical arguments before consulting prior independent findings on those inputs.
I then checked the source passages and earlier coverage described below.

**The complete proof establishes (1), (2a), (2) and the stated comparison of filtrations.**
The first assertion uses the omitted-zero determinant bound on the single group with the unnormalized matrix trace, for any torsion-free abelian subgroup and any conjugation-stable subfield of the algebraic numbers.
For complex coefficients the proof uses the bound on the double.
For rank closures it uses the bound and the separate exclusion of nontrivial scalar projections on the countable amalgam.
There is no conclusion here that hyperlinearity implies the bound, that it passes to arbitrary products, or that the local condition can be deleted in the finite-rank criterion for arbitrary torsion-free groups.
This finding assesses no Task for completion.

### The restricted determinant

The finite equations of [C516 as checked in R459](Yin_R_A0459_v1.md#finding) applied to a projection give its affiliated image by keeping just the output coordinates.
For the graph of \(f\) the projection is over the actual regular closure by taking the left support of the column with entries \(1,f\).
In both cases coordinate images are the full modules of their left supports by relative inversion.
Thus no assumption that a Hilbert space image is closed enters (3).

On the power basis, clearing denominators in the presenting equations preserves the kernel, and the multiplication matrices for the entries of \(T\) are already integral.
The resulting rational subspace has projection over the actual rational regular closure by the kernel and support operations.
I checked [R627](Yin_R_A0627_v1.md#finding) for C676, in particular existence, additivity and nonnegativity in part 2.
The inequality for \(d\) copies gives the lower bound \(-d h(\widetilde W)\) independently of the size and support of the integral entries.

The evaluated equations split into all \(2s\) systems, and coordinate selection commutes with the repeated evaluation matrix.
The restriction to the domain is an isomorphism onto the new domain with both norm bounds inherited from the ambient map.
The transformed map is obtained by composing on the right with the inverse domain isomorphism and on the left with the output isomorphism.
The Gram inequalities for the left factor preserve the kernel and compare the positive singular values within a factor \(M\), by spectral subspace comparison.
Adjunction gives the same estimate on the right, also for rectangular maps with nonclosed image.
This agrees with [R241 on C347 v7](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains).
The total loss is at most \(4sld\log M\).
Conjugation on the group basis pairs the logarithms exactly, so \(C_W=h(\widetilde W)/2+2sl\log M\) suffices.
There is no need to transport the involution through a field embedding.

For (4) the other restricted operators are contractions, and the omitted part in the distinguished copy is precisely the complement of \(S\) up to null sets.
For (5) the first \(d-1\) rows use disjoint coordinate pairs, with norm at most \(\sqrt2\), and the last row has norm at most one at the other embeddings.
In the distinguished copy the pivots \(-1\) give the final coefficient \(P(f)\), also for \(d=1\) with no pivots.
Normalization subtracts \((d/2)\log(1+|f|^2)\) in the fiber logarithm.
This is a bounded nonnegative cost for bounded \(f\), and the fiber determinant is nonzero almost everywhere in the stated application.
Consequently \(C_f=C_W+2(s-1)\log 2\) suffices in (5).

### Volume and localization

The power basis lattice and pairing are those in [R242 on C352](Yin_R_A0242_v1.md#regular-ranks-across-number-field-embeddings).
In real dimension \(2sN\) the unitary change of coordinates has absolute Jacobian one.
The lower bound for log volume minus log covolume is
\[
        \eta N a t-O(sN\log(2N))-N\log c,
\]
which is positive eventually for fixed \(s,\eta,a,c\).
For a difference of two points the enlarged component contributes at most \(e^{-\delta t}/(4\sqrt N)\) after applying \(L_t\), and the other distinguished component contributes at most \(e^{-\delta t}/4\).
At each other embedding its norm is at most \(e^{-\delta t}/(4\sqrt N)\).
This proves (7) for a nonzero vector in \(O^N\), including \(s=1\).
The integer coefficients mentioned in the introduction and scope are algebraic integers in this order.
The argument does not require the vector to have rational integer entries.
Normalizing the restricted measure adds \(-\mu(S)\log\mu(S)/2\) in (8), and undoing the weight adds exactly \(Bt\mu(E)\).

I checked the subgroup Fourier conventions with [R495](Yin_R_A0495_v1.md#finding).
Bounded functions use countably many frequencies, so compact approximation may take place on a compact metrizable quotient.
For any finitely generated frequency subgroup the character extension gives a surjection with Haar image measure.
Successive one-variable root bounds on this torus give the full support of every nonzero Laurent polynomial.
The compact images used for (9) are separated from the images of the corresponding closed complements by the finite character tests.
The product kernels therefore give both bounds by their mass away from zero.
After the filters and all other fixed characters are chosen, enlarging the subgroup changes coordinate degrees by at most a fixed factor.
The margin costs a vanishing fraction of the box in every fixed rank, with no loss in rank zero.

For a concentration form on \(m\) monomials the trace \(b_jm\) and norm bound one give at least \(b_jm/2\) eigenvalues at or above \(b_j/2\).
On this subspace the lower bound on \(K_j\) and upper bound outside \(O_j\) give the ratio \(3^{-p}\) in (10), using nonnegative powers of \(Y\) on the disk.
In the projection case one may use any bounded disk-valued function in (6) since only degree zero occurs.
The smaller box and \(p=3t\) give the asserted dimension fraction \(b/4\) and eventual decay with exponent one after weighting.
The choice \(2\mu(E)<\delta\mu(S)/2\) forces the upper bound to tend to minus infinity, contrary to (4).
Thus every nonzero element of the intersection has full support by relative inversion and the intersection is a field.

### The two alternatives for a bounded function

I compared the concentration argument with [C706 as checked in R657](Yin_R_A0657_v1.md#finding).
Here reversal in the two specified degrees gives the multiplier \((1-c_jY)^{l_0}\) even when \(c_j=0\).
The truncated inverse has coefficient sum in absolute value at most \(\binom{t}{l_0}\) for \(|c_j|\le1\).
Outside \(O_j\) and on \(K_j\), the logarithms of the respective bounds relative to \(\|u_j\|_2\) are at most
\[
  (3\log 2-10a\log 3)t+o(t),\qquad (2\log 2-10a)t+o(t),
\]
and both are below \(-3at\) eventually for \(a\ge1\).
For \(q\) disjoint neighborhoods the restrictions are orthogonal, and the sum of the discarded norms is at most \(\sqrt q e^{-3at}\) times the square root of the sum of squared norms.
Since \(q\) is fixed this gives injectivity and the lower bound with factor \(1/2\).
The dimension lower bound divided by \(N\) tends to \(3/16\), leaving the common choice \(1/16\) independent of the accuracy.
On the exceptional set the weight absorbs the coefficient bound \(\sqrt N\).
Thus \(a\) can be chosen first to give \(\delta/2>C_f\), followed by the sets, frequencies and finally the limit in \(t\).
Transcendence in the field guarantees full support for the nonzero lattice polynomial evaluated at \(f\), contradicting (5) by (8).

For an algebraic \(f\), separability and the finite torus zero-set test exclude a null set containing all leading-coefficient and discriminant zeros.
On a smaller neighborhood the fixed contour denominator ratio in the geometric series has modulus at most \(1/2\).
Truncating at \(mt\) gives error \(O(2^{-mt})\), so a fixed integer \(m>3/\log 2\) suffices.
The contour coefficients give Laurent polynomials of degree \(O(t)\) with a global exponential bound by compactness of the torus and contour.
Only one of the countably many branch agreements needs positive measure.
It can be taken on the full dual, even if the selection varies within a fiber.
A constant equation has finitely many roots and needs no contour.
The coefficient of \(Y\) in \(u\) is \(w\), so the dimension fraction \(b/8\) is available and the local error is \(e^{-3t+o(t)}\) relative to \(\|u\|_2\).
Off the neighborhood the exponent is at most \((C-(C+5)\log 3)t+o(t)\).
The exceptional weight gives (6) with exponent one and \(3\mu(E)<\delta/2\) leaves a strict negative linear upper bound.
Nonrationality in the field gives full support at degree one, contradicting the fixed lower bound.
For an arbitrary affiliated \(f\) the two bounded transforms belong to the same intersection and the denominator is nonzero almost everywhere.
The quotient therefore proves the regular closure assertion, and all the subgroup fractions already belong to the division closure.

### Coefficients and rank limits

For the smaller field \(K\), adding the equation \(Qy-Px=0\) preserves the kernel exactly when the nullities agree, by inclusion and faithfulness.
C352 applies on every finite list of algebraic coefficients.
An automorphism fixing \(K\) preserves the system and hence the fraction on the same finite basis.
Unique factorization and monic normalization fix both polynomials, including the pair \(0,1\).
Any coefficient outside \(K\) has a distinct conjugate by separability, and the isomorphism between the two simple extensions extends to their common algebraic closure.
This works also for an infinite algebraic \(K\).

For (2a) I checked the transport and specialization of [C705 with R656](Yin_R_A0656_v1.md#finding) using [C476 part 2 with R418](Yin_R_A0418_v1.md#finding) in place of its class hypotheses.
Right cosets preserve the determinant hypothesis on \(G\) inside the double.
The nullity differences for the input and the pair stay one, so the projection from the affiliated module of pairs onto the input has zero kernel and is surjective.
In the double the output difference for a common input still has dimension zero.
The common graph projection has bounded entries supported on \(A\) by the amalgam normal form.
This recovers every transported function over \(U_A\).
An inverse embedding on the countable coefficient field extends to finitely many extra coefficients by choosing independent images and then extending to corresponding splitting fields.
Thus a rational equation for even one transported function returns a rational equation with nonzero denominator.

The independent torus parameters avoid all nonzero polynomial relations over the countable field \(k\) almost everywhere.
At such points the power basis evaluation is invertible and acts on both coordinate blocks and the auxiliary variables.
Kernel and image projections are obtained fiberwise by bounded functional calculus, and subgroup membership of the graph projection follows by applying the expectation fiberwise.
One may restrict to the countable group of labels as in C705.
For \(r=0\) the coefficient field is already \(k\).
For \(r>0\) the finite quotients modulo increasing integers give the sofic models of \(\mathbb Z^r\) required in [C559 with R503](Yin_R_A0503_v1.md#finding).
Each fixed polynomial trace test passes to the limit before imposing all determinant tests.
Now (1) applies to \(G\times\mathbb Z^r\) and its torsion-free abelian subgroup.
One nonzero coefficient polynomial of each denominator suffices to keep it nonzero after specialization on a common conull set.
Conjugating back by the scalar evaluation matrix preserves rationality over \(\mathbb CA\).

On \(J=\Gamma_\infty\) the assumed exclusion of nontrivial scalar projections makes the indicated complex intersection a field by rank continuity of relative inversion and the support argument.
Diagonalizing an idempotent over that field gives constant integer trace as in [C545 with R488](Yin_R_A0488_v1.md#finding).
Renumbering the copies fixes \(A\), so the countable amalgam of copies of \(J\) has the same gap one.
I checked [C699 with R650](Yin_R_A0650_v1.md#finding) for precisely this hypothesis and the preservation of the coefficient field in (3).
The triple and its double are again isomorphic to \(J\) over \(A\), so both determinant bounds needed on the triple hold.
This proves the two intersections first on \(J\) and then on \(G\) by subgroup inclusion.
The subgroup fraction field is rank closed since distinct elements have distance one.
The identity on \(J\) thus gives exactly the converse direction of [C417 (2) with R359](Yin_R_A0359_v1.md#rank-filtrations).
The [sofic comparison with R396](Yin_R_A0396_v1.md#sofic-descent) is used only for context.

### Source coverage

I found no unresolved substantive input or outstanding identification of a known result.
In the reviewed blob the two links for the branch calculation in C698 point to the cyclic intersection discussion.
The actual computation is in [Functions permitting the approximation](../../claims/Yin_C_A0698_v1.md#functions-permitting-the-approximation).
This locator correction leaves the proof unchanged.
I checked the following primary statements for applicability without a full review of the external proofs.

* [Hungerford, Algebra, III.6.14, p. 164](../../literature/pdf/Hun74.pdf#page=190) applies to polynomials over \(k\) in any finite number of variables.
  [V.3.8, pp. 260–261](../../literature/pdf/Hun74.pdf#page=286) applies to corresponding splitting fields for arbitrary sets of polynomials, including all positive-degree polynomials for the algebraic closures.
* [Vaughan, The Geometry of Numbers, Theorem 3.8, p. 4](../../literature/pdf/VauND.pdf#page=4) is Blichfeldt's principle for an arbitrary full lattice and measurable set of volume strictly exceeding its covolume.
  It identifies the result proved by integration in (7).

I reused [R495's Fourier inputs](Yin_R_A0495_v1.md#source-coverage), [R649's checks of Tao09 Exercise 26 and DLM26 (1.10.9)–(1.10.10)](Yin_R_A0649_v1.md#source-coverage), [R650's source checks](Yin_R_A0650_v1.md#source-coverage-and-comparisons) for normal forms and affiliated operations and [R656's algebra inputs](Yin_R_A0656_v1.md#source-coverage).
The counting and weighted integrals apply to positively oriented circles avoiding the roots, and products of the unit-mass kernels retain the required concentration by summing the coordinate tail bounds.
For C516, C676, C552, C706, C698, C705, C476, C545 and C699 I recovered the candidate hashes in the respective independent findings by restoring the initial selector, omitting the later decision and using LF endings.
For C559 the product argument is unchanged from the R503 blob at commit b981a48b.
For C352, C347 v7, C417 and C454 I compared the actual uses with the version and section bindings.
I used prior findings only at the scopes specified above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0710_v1.md#decision-initial) | Exact initial input and selected dependencies at the stated blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0710_v1.md#statement) | All group and field quantifiers, (1), (2a), (2), projection and filtration consequences. |
| [Finding](#finding) | [Height](../../claims/Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies) | Whole argument for (3)–(5) including uniformity in the subgroup labels. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_A0710_v1.md#the-volume-estimate) | Whole lattice and localization argument for (6)–(10), including arbitrary cardinalities. |
| [Finding](#finding) | [Functions](../../claims/Yin_C_A0710_v1.md#exclusion-of-projections-and-nonrational-functions) | Projection, transcendental and algebraic cases, (11) and both closures for unbounded functions. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_A0710_v1.md#changing-the-coefficient-field) | Complete field descent, complex transport, rank closure and filtration arguments. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0710_v1.md#scope) | Mathematical comparisons and source roles only. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite presentations and affiliated coordinate images. |
| [Finding](#finding) | [C352](../../claims/Yin_C_A0352_v1.md#statement) | Rank invariance for algebraic embeddings under the single-group bound. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_A0352_v1.md#varying-the-archimedean-sizes) | Power basis lattice, conjugate pairs and integration over a fundamental domain. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Existence of a nonnegative additive height with (1) for rectangular integral maps. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of metric on positive singular values. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Fourier representation, reduction to countably many frequencies and full support. |
| [Finding](#finding) | [C706](../../claims/Yin_C_A0706_v1.md#singular-values-from-concentration-of-the-graph) | Concentration comparison only, with the weighted disk argument checked here. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#functions-permitting-the-approximation) | Selection of a root by the two contour formulas at the actual passage. |
| [Finding](#finding) | [R649](Yin_R_A0649_v1.md#source-coverage) | Kernel and contour source checks. |
| [Finding](#finding) | [Hungerford on factorization](../../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14 and normalized quotients. |
| [Finding](#finding) | [Hungerford on extensions](../../literature/pdf/Hun74.pdf#page=286) | Theorem V.3.8 on corresponding splitting fields and restriction to subfields. |
| [Finding](#finding) | [Vaughan](../../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 for attribution of Blichfeldt's principle. |
| [Finding](#finding) | [C705](../../claims/Yin_C_A0705_v1.md#transport-of-a-graph) | Coordinate ranks and testing equality in a double. |
| [Finding](#finding) | [C705 parameters](../../claims/Yin_C_A0705_v1.md#independent-circle-variables-for-the-scalar-coefficients) | Restriction of scalars, fiber graphs and specialization. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 2 for the two groups in (2a). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Direct product with a finite-rank free abelian group. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Trace of an idempotent over the field of functions. |
| [Finding](#finding) | [C699](../../claims/Yin_C_A0699_v1.md#statement) | Equation (3) under the separately established gap one. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Part 1, from the intersection on the countable amalgam to filtration equality. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#statement) | Sofic comparison for amenable subgroups only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Single-group determinant convention and limits of the application. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Comparison with the hyperlinear question only. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Comparison with the division closure criterion only. |

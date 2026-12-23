---
author: Yin
---

# Independent review of relative algebraic closure and scalar extension over abelian subgroups

## Finding

At 2026-12-23T08:11 UTC I completed an independent mathematical review for Yin of the [initial C1374 v1 submission](../../claims/Yin_C_A1374_v1.md#decision-initial) dated 2026-12-23T07:38 UTC.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed submission and review scope without development dialogue, author defenses or prior findings on this submission.
I checked the statement, argument and cited inputs before comparing my findings with the existing reviews of the inputs.

**Mathematical validity.**
The whole argument establishes the field assertion, both parts of (2) and the equality in (3) for arbitrary discrete groups satisfying (1).
I found no unresolved mathematical dependency.
The proof leaves the transcendental case and extension by all of \(U_A\) open and supplies no Task completion assessment.

### The field and its finite-dimensional torus

Finite cyclic groups admit a relative test by averaging, so (1) excludes torsion in \(A\).
A nonzero subgroup polynomial has full support since its finitely many labels generate a free abelian group and successive one-variable zero sets have Haar measure zero.
This realizes \(K\) inside the regular closure by actual inverses.
For a finite list of algebraic elements, reducing each exponent below the degree of its equation gives a finite spanning set of monomials for their algebra.
All its elements therefore satisfy polynomial relations even when some are zero divisors.

The trace of each crossed product restricts to the same trace on the subgroup crossed products and on the corresponding group algebras.
Thus C547 (9) gives (4) for the asserted intersection.
The three possibly nonzero corners of the relative inverse commutator in C540 each cost at most the initial commutator rank.
This gives regularity of the ring of simultaneous solutions, and a character twist on the \(A\)-coordinates fixes every event and preserves its test.
For a projection in this ring the loss under multiplication by the event on the arc is bounded by C547 (10), tending to zero since the limiting conditional probability is strictly larger than the arc length.
In (11) the remaining error is controlled by (4), and the trace term factors by the identity Fourier coefficient.
Rational \(\delta\) approach each arc length from above, and complementary arcs force equality because the projection commutes with the group letter.
Testing all nonidentity letters leaves only the constant Fourier coefficient.
Hence every nonzero support in this ring is one, proving the field property and uniqueness from positive-measure agreement.
The original intersection is itself closed under relative inversion.

The subgroup \(H\) fixes all coefficients of the polynomial, so the orbit inside the field has size at most its degree.
Translation in measure is continuous by truncation and approximation in \(L^2\), giving a closed stabilizer in \(H\).
The characters of \(A/B_0\) separate elements by extension across successive cyclic quotients, so \(A'/B_0\) embeds in the dual of the finite orbit group.
This gives finite generation of \(A'\) and \(A'\subset B_*\).
Invariance places the Fourier support of the bounded transform in \(A'\), and the transform is injective with measurable inverse on its image.
The same character extension gives every coordinate rotation needed on this torus.
If \(A'\) has rank zero, it is trivial and the function is constant almost everywhere.

### Rank along a path

For almost every \(y\) the leading coefficient times the discriminant is a nonzero polynomial in one variable, by separability and the polynomial zero-set test.
For each fixed polygonal path and each excluded nonzero point, a bad phase requires a segment to meet the circle of that point's modulus.
Only finitely many phases arise, including for constant segments.
The simple-root charts persist for nearby vertices and data on every finite chain avoiding collisions and degree loss.
Countable local covers and the measurable initial label give joint measurability on the good set.

On the compact restriction the polynomial root bound and nonvanishing discriminant give uniform boundedness and separation.
The uniform disks and Cauchy estimates there give norm holomorphy after extension by zero, even for a merely measurable starting label.
Only consecutive disks need compatible branches on their overlap.
Taking the commutator with the fixed bounded event preserves norm holomorphy in the finite tracial algebra.
C852, part 1, places every drop from the supremal rank in one subharmonic minus-infinity set.
On the straightened subarc the displayed harmonic majorant has boundary value \(M\) on the other three sides.
Inside the rectangle it tends to minus infinity, contradicting local integrability.
This rules out a drop throughout an arc and also throughout an open overlap.

For each sufficiently small rotation, separation bounds the measure of disagreement on the restriction by the measure of a fixed positive displacement of the rotated function from the original one.
This tends to zero by translation continuity since the continued values converge uniformly to the initial choices.
The twist preserves the full commutator rank.
The discarded region and disagreement region each cost at most \(2\varepsilon\) in rank by the product bound.
Propagation along the disks incurs no further error, and restoring the endpoint costs at most \(2\varepsilon\).
Letting \(\varepsilon\) decrease proves (5) for each event individually, which suffices for every sequence of tests.

### Returning to the chosen branch

For a disk of relative radius \(\rho\), the possible phases of each excluded point occupy at most \(2\arcsin(\rho)\) radians.
The union bound leaves positive measure uniformly in the good slices.
There the small loop contracts through simple roots and reversing the access path returns the starting value.
Equation (5) and the field property turn this into almost everywhere equality for each based loop of the prescribed form.
For short chords the same positive-measure argument identifies continuation with rotation.
One fixed sufficiently large \(m\) therefore gives a winding-one polygon fixing the initial value almost everywhere, by finitely many measure-preserving rotations.

The countable based loops and that polygon admit a common conull set.
For each datum there, the distance of any further admissible loop from the finite puncture set and zero permits rational approximation within the strict disk bounds.
Straight interpolation preserves continuation on the puncture complement.
After cancellation of winding, contraction via the closed logarithm fills a loop in \(\mathbb C^*\).
The small triangles can have edges avoiding all punctures since the boundary is already good and each movable vertex has only finitely many forbidden directions from a fixed neighbor.
Transporting their boundaries along the edges gives the outer loop by cancellation.
This uses all the based small loops, so it only requires that they fix the selected root.

The resulting single-valued holomorphic branch has polynomial growth in inverse local coordinates at every missing point, including infinity, by the coefficient ratios in the root bound.
Its singularities are at worst poles, hence the branch is rational.
For each fixed angle the \(m\) chords give equality with rotation almost everywhere.
Joint measurability permits Fubini in the angle before fixing the datum, identifying this rational branch with the measurable slice almost everywhere.
This order avoids an intersection of uncountably many conull sets.

### Joint rationality and subgroup roots

For a reduced nonzero rational root, clearing powers of the denominator gives the numerator and denominator divisibilities by coprimality.
Specializations losing an entire nonzero coefficient polynomial are null, and an identically zero constant term before specialization forces the zero root by irreducibility.
Thus the common bound \(D\) works in every coordinate.
The weighted Gram entries are integrable even for unbounded \(f\), and the weight is positive almost everywhere.
Measurable pivot choices give a nonzero polynomial pair whose denominator cannot vanish identically, since the monomials alone are independent.
Fubini and induction permit the same distinct samples to avoid poles and give rational functions of the remaining coordinates.
The homogeneous system has \(2D+2\) unknowns, and a solution with zero denominator has numerator zero at \(2D+1\) points and hence identically.
Outside a null set of specializations the denominator remains a nonzero polynomial.
Cross multiplication gives degree at most \(2D\) with \(2D+1\) zeros, also when \(D=0\).
This yields rationality over \(A'\).
Conversely any finite list of labels in \(B_*\) generates a finite field extension over the subgroup fraction field by their power relations, and all required nonzero denominators have actual inverses.
This proves (3), including trivial and nonprimitive subgroups, and taking \(B=A\) gives relative algebraic closure.

### Scalar extension and arbitrary groups

Adjoining a finite list of algebraic elements inside the reduced ring \(U_A\) gives a product of finite field extensions by splitting the square-free minimal polynomials on successive factors.
In characteristic zero the number of embeddings of a factor equals its degree, and separation by a linear combination over the infinite base gives a single generator.
If the minimal polynomial over \(K\) factors in \(F'[t]\), the coefficients of each monic factor are symmetric functions of roots algebraic over \(K\).
They therefore belong to \(K\) by relative algebraic closure, ruling out a proper factor.
The extended product therefore consists of fields, and multiplication preserves every nonzero factor idempotent.
Its kernel contains no factor and is zero, giving the required independence even for coefficients supported on proper subsets.

For \(XY=0\), left multiplication by the relative inverse of the row yields \(pY=0\) with \(p=X^\dagger X\).
The fold preserves the failure of every relative test by pullback.
The join of the copies of \(p\) lies over the rank closure by C417, and permutation invariance kills all its Fourier coefficients off \(A\) by the infinite reduced-word orbits in C545.
This part of the copy argument allows torsion outside \(A\).
Every copy is orthogonal to the left support \(YY^\dagger\), hence so is their join.
Applying the established field assertion and relative algebraic closure in the countable amalgam gives independence against every row of the join, forcing it and then \(p\) and \(X\) to vanish.
The basis reduction uses the right \(K\)-action on \(E_G\) throughout and requires no centrality in the ambient ring.

For arbitrary cardinality, the regular approximants have countably many labels in total, as do the Fourier supports of the bounded transforms of the subgroup coefficients.
Including the finite equation data retains the algebraic relations and the required subgroup power conditions.
Subgroup inclusions preserve ranks, supports and products, and the rank limits of the selected expressions belong to the smaller rank closure.
Restriction preserves (1), and independence over \(K\) implies independence over the smaller fraction field.
Thus the countable conclusions give the stated conclusions without further hypotheses.

### Source completeness and limits

I checked the five declared proof inputs at the uses below and compared them with [R490](Yin_R_A0490_v1.md#finding), [R483](Yin_R_A0483_v1.md#finding), [R807](Yin_R_A0807_v1.md#finding), [R488](Yin_R_A0488_v1.md#finding) and [R359](Yin_R_A0359_v1.md#rank-filtrations), respectively.
I used their existing source checks at those scopes, including the finite-test convention, the regular operations and amalgam normal form.
I did not re-audit the underlying external proofs.
The determinant hypothesis in C698 and the prescribed characters in C552 belong only to comparisons.

The initial submission omits two applicable attributions for steps proved locally.
The [second scalar fact in C419](../../claims/Yin_C_A0419_v1.md#random-rows-and-rational-functions), also cited in [C552](../../claims/Yin_C_A0552_v1.md#directional-rationality) and checked in [R361](Yin_R_A0361_v1.md#divided-differences), already gives joint rationality for measurable almost everywhere rational slices without requiring a uniform degree bound.
The same interpolation argument applies here because the set of slices of degree at most \(D\) has full measure.
For the finite separable field factors the primitive element theorem is [Stacks Project, Tag 030N](https://stacks.math.columbia.edu/tag/030N), identified in [C476](../../claims/Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) and checked in [R418](Yin_R_A0418_v1.md#finding).
These references should be credited in C1374.
Both local arguments are complete independently of the citations.
I make no priority determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1374_v1.md#statement) | All hypotheses, algebraic coefficient ring, field assertion, (2) and (3), including arbitrary subgroup and group cardinalities. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1374_v1.md#argument) | Whole proof through the initial decision, including (4)–(5), all exceptional sets, loops, slices, scalar extension and countable reduction. |
| [Finding](#finding) | [C547](../../claims/Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Torsion exclusion, events (8), commutators (9) and the projection argument in (10)–(11) with the test (4). |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Tracial crossed product and commutator ranks for regular operations, including relative inverses. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Part 1 for norm-holomorphic bounded commutators on the parameter disks, including the exceptional set. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#decision-reviewed-cyclic-amalgam) | Countable copy join and its Fourier support on the common subgroup only. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Subgroup inclusion, rank convergence, matrix supports and joins in the rank closure. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#statement) | Comparison with the conditional cyclic algebraicity assertion. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#statement) | Comparison with full descent under character hypotheses. |
| [Finding](#finding) | [C419](../../claims/Yin_C_A0419_v1.md#random-rows-and-rational-functions) | Attribution for the second scalar fact and its measurable interpolation argument. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Attribution of the primitive element theorem for finite separable extensions. |

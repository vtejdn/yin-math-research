---
author: Yin
---

# Independent review of complex ranks and marked convergence from a logarithmic determinant estimate

## Finding

At 2026-12-13T18:16 UTC I independently reviewed for Yin the [initial C476 candidate](../../claims/Yin_C_A0476_v1.md#decision-initial) of 2026-12-13T18:10 UTC, unfiltered Git blob `a8c2ab1c280f669348d50eb0f25a835ca8e07027`.
I worked in a separate Codex context, with no role in proof development.
I received the fixed input, scope and instructions without development dialogue, defenses or prior findings on the candidate.
I formed my first findings from the candidate, the mathematical inputs with their declared assessments, the relevant contracts and source evidence before consulting earlier project reviews.
I then compared the inputs with [R413](Yin_R_A0413_v1.md#finding), [R417](Yin_R_A0417_v1.md#finding) and the earlier findings on their dependencies.
The differences from the initial C472 and C475 blobs inspected there consist of the selectors and the additional decisions.
I rechecked both arguments through the inequalities used here.

**Verdict.** The proof establishes all three parts and the conditional Atiyah implications under the stated hypotheses.
I found no unresolved mathematical dependency at these uses.
The logarithmic bound must use one constant across all matrix sizes on the given group, and the marked convergence argument uses one constant across the sequence.
This result supplies neither such a bound in general nor a proof that \(D(G)\) implies soficity.
I make no Task completion assessment.

### The two arithmetic estimates

In C472 I checked the descent through (2)–(24).
The geometric components of a rationally irreducible variety are conjugate, so a rational form surviving on the variety cuts all components properly.
The incidence projection is closed and the general complementary section consists of distinct points by avoidance of the singular locus and smooth sections on the smooth open.
The last row of the primitive incidence equation factors with no repetitions over the generic section in characteristic zero.
In (7) the changes of representatives cancel, and at every height-one prime of the integral polynomial ring the normalized linear factors have nonzero product after reduction.
Thus the scalar is integral at each such valuation, including those over integer primes.
In specialization a zero limiting scalar forces a positive-dimensional section meeting the cutting form, while a nonzero scalar accounts for every point via its hyperplane of last rows.
This gives precisely the components in (8) with positive multiplicities.

The logarithmic norm loss for a product is linear in total degree by iterating the circle mean estimate in a bounded number of coordinates, also on the row subspace annihilating the given point.
In (5) the small representative agrees with the integral form on the section, so the height of the lift never enters.
In (6) one truncated proximity reaching \(U\) already suffices, and otherwise no truncation occurs.
The same estimate applies to the ambient space with infinite proximity.
The lower Hilbert bound in (9) uses only isolation of the specified points.
In (10) each row difference is a relation on the coordinates.
Contraction of a generating relation with the cofactor row gives a minor with column \(Rz\), hence zero modulo the pure powers, whereas \(\prod_i z_i^{N-1}\) survives.
This separates the points even for nonreduced equations.
The surjection to each reduced section gives the required direction of the Hilbert function inequality.

The saturated lattices give logarithmic projected volumes \(-A_Y(t)\) and \(A_Y(t)-A_Z(t)\), respectively.
For monotonicity the extra vectors project to independent integral vectors on the complementary monomial coordinates.
Failure of all the tests in (12) would isolate \(Y\) below its defining degree.
At a proper stopping component the preceding degree bounds \(\delta_W\), and the ratio of successive degrees allows the induction in (13).
The ambient case permits \(u=0\).
In (14) the multiplication is injective over the rational coordinate domain.
The successive section errors in (15) each contribute \(O(A_Y(2\delta)/\delta^{m+1})\) after at most \(n\) steps.
The power of the short restriction in (16) preserves independence, and completion by projected monomials bounds the volume from above.
Using (9) at \(p\ge t/2\) gives (11) uniformly.

The two short real axes in (17) handle complex evaluation, and the remaining dimension is bounded below by a constant times \(d_X e^k\).
This allows \(2c<c_1\) followed by a fixed large \(M\), uniformly in \(h_X/d_X\).
In (18) the polynomial bound on the number of components costs only \(O_n(\log D)\) in logarithms.
In the downward step of (21) the error relative to the threshold is at most \(C_2/(b_mD^m)\) for \(m\ge1\), and the new objective is at most a quarter of the old one.
In the upward step (20) excludes the ambient space, (4) loses only \(O(d_X)\), and the new objective ratio is below \(b_k/c_*<1\).
For \(n=1\) the first cut already gives a closed point.

One sufficiently close conjugate puts the whole orbit in the affine chart outside \(q=0\) because the excluded equations are rational.
The multiplication determinant in (23) is primitive even at ramified primes.
Indeed the images sum to the target by the inverse ideal identity, and over the algebraic closure of the residue field one can avoid the finitely many proper linear conditions from its maximal ideals.
The resulting surjection between spaces of equal dimension has nonzero determinant.
The height in (24) counts the common denominator ideal just once and counts both members of every complex pair.
The affine metric comparison costs \(O_{\alpha,n}(d)\) in the sum.
Since \(d\le T_Y\), taking \(D\) sufficiently large after fixing \(\alpha,q,K\) gives the strict inequality of C472 without any single-conjugate rate.

For C475 the adjoint specialization attains the upper rank bound of the rightmost factor.
C128 and the root bound on the torus give a full-measure set of maximizers whose evaluations span the dual of the input polynomial space.
The inner box has largest possible output exponent \(q-l-1+l=q-1\).
Thus the loss \(r_\sigma-R_{\sigma,l}/b\) lies between zero and \(kml/q\).
On the initial space of the product the dimensions of the successive closed images cannot increase and have equal endpoints.
Polar decomposition therefore identifies these supports with a common corner, where bounded multiplicativity applies even for zero ordinary determinant.
In the Gram regularization the complementary Schur pivot is at least \(\epsilon(1-e)\), with no term for a zero corner.
Subtracting the original kernel contribution leaves precisely the error in (4) of C475.

For a nonnegative integer degree bound \(a\), \(J^{al}\) clears all terms, including when \(a=0\).
Local principality gives the successive quotients of size \([O:J]\) in C471 (6), independently of any determinant hypothesis.
The box volume for the multiplier uses the complex lengths twice and is a constant times \([O:J]^{al}\).
The repeated basis change has fixed condition number, and the two complementary compressions in C347 v7 have equal trace, giving a cost at most \(kbd\) times its logarithm.
Each shift monomial costs exactly \(b\) in the permutation entry norm before collection.
With the field, tuple and \(\epsilon\) fixed, divide by \(bl\) and let \(l\) tend to infinity.
The basis and box constants disappear, the rank error tends to zero and \(\log b=o(l)\).
Only then does \(\epsilon\) decrease to zero.
This proves the field-independent bound in C475 (2), including singular matrices.
The identically zero specialization is immediate.

### Loss of rank and specialization

For C128 the lowest nonzero Taylor term at a smooth point gives injectivity on polynomial sections valued in the initial space there.
Evaluation on a dense sublevel would then bound \(h_l\) times the larger rank by \(h_{l+c}\) times the sublevel bound, which is impossible as the ratio tends to one.
This applies on the full affine space and on every irreducible component used here.
At a fixed strict sublevel the equations for a containing polynomial on its algebraic points have a finite row basis over \(\overline{\mathbb Q}\).
Rank over this field is unchanged over \(\mathbb C\), and taking the product over coefficient embeddings gives the required nonzero rational polynomial up to scaling.
This works even if the set of algebraic points is empty.

For \(t=L\|\gamma-\alpha\|_\infty<1\), the old kernel has trivial intersection with the spectral space strictly above \(t\), since the new operator has norm at most \(t\) on the old kernel.
The trace inequality for projections and the rank gap thus give mass greater than \(\eta\) in \((0,t]\).
The contribution there is at most \(\eta\log t\).
For the remaining distances the proximity term costs at most \(\eta\log L\).
One can take \(C_0=k(\log M+a)+\eta\log L\) in C476 (4).
Write \(B=d+\log[O:J]+\sum_\sigma\log^+\|\sigma\beta\|_\infty\).
In C475 (2) one can take
\[
 C_1=k\big((C+1)(\log(sM)+a)+\log s\big)
\]
for the lower bound \(-C_1B\).
Thus \(C_0,C_1\) are fixed before C472 chooses the field.
Every conjugate avoids the rational exception, so summing (4) gives an upper bound strictly below \(-C_1B\) for the stated choice of approximation constant.
Padding changes no positive singular values.
Clearing a rational function denominator preserves rank on the open domain, which contains every independent tuple.

### Finite extensions and inverses

The finitely generated coefficient field is finite separable over its rational function subfield.
After primitive element reduction, a purported complex factorization of a normalized irreducible factor is a finite polynomial system with nonvanishing leading coefficients enforced by inverse variables.
The Nullstellensatz would give a factorization over \(\overline{\mathbb Q}\).
Primitivity excludes factors in the base variables alone, separability gives distinct roots on the specified open set, and an orbit product of normalized factors descends to \(\mathbb Q\).
Consequently there is just one orbit.

The power basis at a good fiber is related to the root evaluations by an invertible Vandermonde matrix on both domain and target.
The summed trace gives a sum of ranks, with exactly \(b_j\) terms from \(V_j\).
Gauss's lemma and the cleared Bézout identity exclude the projection of each bad locus by one nonzero base polynomial.
For each fixed \(\eta>0\) the finitely many exclusions leave algebraic base points, even when the exclusion polynomials have complex coefficients.
The resulting sum approaches \(\sum_j b_j r_j\) within \(b\eta\).
Equation (3) applied to \(A_0\) after clearing denominators now forces equality at every independent tuple, hence equality in each summand.
The same algebraic fibers give the asserted limits with unchanged matrix sizes and available labels.

For a finite normal coefficient field \(L/\mathbb Q\), \(K_0L/K_0\) is a finite Galois extension as the splitting field of separable polynomials.
The restriction image on \(L\) has fixed field \(K_0\cap L\), giving exactly the group asserted in the candidate.
The correction \(\sigma_2^{-1}\sigma_1\) on \(L\) fixes this intersection, so one can precompose the second extension by a lift fixing \(K_0\).
Agreement on the factor coefficients suffices to select the same component, which is unique at each such point by the discriminant condition.
The optional compactness argument has the finite intersection property by taking composita.
For \(D(G)\), C352 uses a fixed similarity loss for all nonzero multipliers in the chosen order, followed by boxes in both signs of every weighted zero-sum direction.
Complex conjugation on the group basis equates the two ranks in a conjugate pair.
The resulting equality of all number-field ranks applies to each paired algebraic fiber, so all component suprema coincide.
In transcendence degree zero the restricted embeddings already agree in part 1, and C352 suffices in part 2.

The auxiliary system of C347 v3 uses only block operations for sums and products and a new square pivot for each actual inverse.
These operations work over the given coefficient field on any group.
In the affiliated ring invertible block elimination preserves rank, and polar decomposition with the inverse on the support identifies a full-rank square matrix with a unit.
The full block rank less the pivot size therefore transfers the next rank and the next inverse test in both directions, including unbounded evaluations.
The embeddings act on the coefficients after expanding adjoints, so their domain must contain those coefficients.
Reapplying complex conjugation after an arbitrary embedding would be a different operation.

### Marked convergence and the Atiyah implications

For each word matrix the equalities among its finitely many labels stabilize, as do the traces for each fixed polynomial in the Gram matrix.
The majorants of C466 decrease to the logarithm on the positive spectrum and vanish at zero.
Halving the Gram logarithm gives exactly the omitted-zero convention of (1).
Monotone convergence after subtraction from the first majorant passes the same lower bound to the limit.
Every integral matrix there lifts to a word matrix.

For fixed algebraic coefficients one can choose \(s,M,a\) before collection of labels and use the same field on every group.
The positive log integrals at all embeddings are uniformly bounded by the fixed word coefficient norms and the matrix size.
Subtracting the other embeddings from the summed estimate bounds the negative log integral at the chosen one.
Thus the mass in \((0,\epsilon]\) is uniformly \(O(1/|\log\epsilon|)\).
Weak convergence from the bounded Gram moments and a continuous cutoff at zero yield convergence of nullities, including any padding by zeros.

For the complex matrix the component and the cleared polynomial can be fixed using the original word coefficients.
For each \(l\) choose a dual basis of output evaluations at algebraic points, using the same avoidance argument for any nonzero restriction.
The resulting evaluation is invertible on the output space and bounds the multiplication rank above by the sum of those fixed algebraic ranks.
For the lower bound, the points of rank greater than \(r_j-\eta\) form a dense open set on the component for the group in question.
Choosing a basis of input evaluations there makes the evaluated product have rank at least \(h_l(r_j-\eta)\).
These latter points may vary with the group.
The fixed average differs from the desired rank by at most \(k(1-h_l/h_{l+c})\) for every group, including the limit.
The ratio tends to one independently of the group, so one first fixes \(l\), passes to the limit for finitely many algebraic matrices and then lets \(l\) increase.
No uniform estimate for the heights of the interpolation points is required.

The column count minus rank is the kernel dimension in the summed trace.
Both stated denominator lattices are closed and contain that column count.
For a subgroup the right cosets carry copies of the original convolution and the trace at the identity sees the subgroup copy.
The universal group used in C413 therefore suffices under the two hypotheses specified in C476.

### Source scope

I checked the official Stacks Project statements on 13 December 2026, including [030N](https://stacks.math.columbia.edu/tag/030N), [00FV](https://stacks.math.columbia.edu/tag/00FV) and [09DW](https://stacks.math.columbia.edu/tag/09DW) for the field arguments.
For the arithmetic inputs I checked [01WC](https://stacks.math.columbia.edu/tag/01WC), [0B2N](https://stacks.math.columbia.edu/tag/0B2N), [0FD6](https://stacks.math.columbia.edu/tag/0FD6) and [0364](https://stacks.math.columbia.edu/tag/0364) for projective sections and components, [00IA](https://stacks.math.columbia.edu/tag/00IA) for valuation domination, and [032L](https://stacks.math.columbia.edu/tag/032L), [034X](https://stacks.math.columbia.edu/tag/034X) and [00JB](https://stacks.math.columbia.edu/tag/00JB) for integral closure, local principality and finite ring decomposition.
I checked [Cha89, author version, pp. 1–3](../../literature/pdf/Cha89.pdf#page=2) for the all-degree Hilbert upper bound for a homogeneous prime over the perfect field \(\mathbb Q\), and [VauND, Theorems 3.8–3.9](../../literature/pdf/VauND.pdf#page=4) for the strict lattice volume bounds in the real spans.
I checked [Chiodo, arXiv v4, Theorems 3.9–3.10](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) for the finitely presented torsion-free universal group.
I accept these external statements at those uses without an independent audit of their underlying proofs.
For FK52 and HS07 I checked the retained source arguments and their finite-trace application, using R417 for the original page checks.
The JZ19 comparison agrees with the inspected coefficient induction in its source unit.
The proof here is independent of JZ19, the Massold preprints and the proof of CP99.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0476_v1.md#decision-initial) | Fixed open candidate and its exact selections at 2026-12-13T18:10 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0476_v1.md#statement) | All matrix sizes, groups, embeddings, algebraic rank limits, expanded adjoints, rational expressions, marked convergence and conditional Atiyah implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0476_v1.md#argument) | Whole proof through (3)–(4), all finite extensions, inverse tests, uniform approximation of ranks and the subgroup application. |
| [Finding](#finding) | [C472](../../claims/Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) | Whole arithmetic argument through (1), with arbitrary approximation constant, prescribed exception, generated field, common ideal and all embeddings. |
| [Finding](#finding) | [C475](../../claims/Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) | Whole proof of (2) on one group, order of limits, singular matrices and uniform constants. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels and interpolation on affine space and the irreducible hypersurfaces. |
| [Finding](#finding) | [C352](../../claims/Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings) | Equal ranks under number-field embeddings when the constant in (1) is zero. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Auxiliary linear system and actual inverses, independently of its later spectral arguments. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial majorants, zero endpoint and Gram trace normalization. |
| [Finding](#finding) | [Field and polynomial facts](../../claims/Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | The26b, Tags 030N and 00FV, factorization, specialization and agreement on the algebraic constants. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Only the existence and embedding property of the universal group in Chiodo's theorem. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#base-change-proof) | Comparison with the sofic argument at the scope of the source unit. |
| [Finding](#finding) | [C471](../../claims/Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Ideal index identity (6) used in C475. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of basis on singular matrices in C475 and C352. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Identified support corners with inherited traces. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular factors and complementary Schur pivots. |

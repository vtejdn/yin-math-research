---
author: Yin
---

# Independent full-chain review of the unified ring and operator algebra spectrum

## Finding

At 2026-12-29T20:51 UTC I completed an initial independent mathematical review for Yin as an isolated agent outside proof development.
I read the [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) at file blob `0e7e79592bdb4cb7f206dd7892d83650251060f4`, the entire [C2451 v1](../../claims/Yin_C_A2451_v1.md) at working blob `185b5ab2b60763218b6820486a2a120e309d6b2f` and the proofs and sources at their uses below.
The reference commit for the earlier Claims was `f008eb9d617ef7e6d9e0cb1c02737159e8b92292`, with C2448 v1 taken at blob `c35d19b83716e46486f6aab46118ed4f3452454f`.
I formed my findings from the contract and proofs before consulting earlier reviews of the lower inputs for comparison and source checks.
No prior verdict on C2451, development discussion, draft, strategy or author defense entered the review.

**PASS.**
The statement and argument of C2451 establish criteria 1–3 across the full domain of each equivalence.
This finding supplies the independent full-chain verification required by criterion 4.
Adoption remains with the Claim assessment and Task completion decision.

### Recovering the ring and its arrows

The only original data in the ternary presentation are a nonempty compact Hausdorff space, one continuous circle function and a preorder on triples.
There is a single fixed circle in every characteristic.
Even the set of allowable transformations is derived by testing the preorder.
In the forward construction the multiplier in an orbit has been forgotten, and taking a closure can add further triples.
There are no ring labels, input-indexed axes, arbitrary target rings in a test family or prescribed multiplication tables in the converse.
The enrichment data use maps of this same envelope, matrices of derived operators and subsets of finite powers of the envelope.

For a discrete additive group the circle characters separate elements, including nonzero torsion elements, by extension from cyclic subgroups using divisibility.
In the other direction C2346's finite-torus argument separates a point from a closed subgroup by an integer frequency.
Uniform trigonometric approximation distinguishes the two compact cosets, and averaging translates on the subgroup removes each nontrivial restricted frequency while preserving the distinction.
Thus if a character subgroup \(D\) separates a compact group, a point missing from its evaluation image in \(\widehat{D_{\rm disc}}\) would violate a finite integral relation among members of \(D\).
Applying the same surjectivity to the full character group and separating a nonzero quotient by \(D\) proves that \(D\) is the full group.
This checks both uses of duality without a countability restriction.

On the dual of a ring the orbit of a triple contains its starting triple, is an additive subgroup and has closure invariant under every simultaneous translation.
The sum test on this closure says exactly that \(x(a)+y(a)=z(a)\) at every ring element \(a\).
Conversely the functions \(eT\) embed the abstract compact space into a product of circles and force every proposed sum to be its coordinatewise sum.
Existence makes the image closed under sums.
For each element \(a\), a finite cover by small translates gives positive even multiples \(na\) arbitrarily close to zero by differences, so \((n-1)a\) approaches \(-a\).
This proves the group assertion both for the image and for every nonempty closed lower set.
Transitivity makes each lower transformation additive and makes their family closed under composition.
Subgroup closure gives pointwise subtraction.
The two separations now identify this ring additively with the entire continuous character group via \(T\mapsto eT\).
Composition gives the ordered product, and evaluation carries the density axiom back to exactly the orbit closure defining the original relation.

Projection to two slots commutes with the closure here by compactness.
On the dual of a ring the projected orbit at \((x,L_bx)\) stays in the closed graph of \(L_b\).
Thus a lower transformation commutes with all \(L_b\), and if \(eT\) evaluates at \(a\) then \((Tx)(b)=eT(L_bx)=x(ba)\).
The same unit test with the two roles interchanged identifies the whole commutant.
In the abstract binary presentation the two separating families exhaust the characters and commutation makes both unit tests injective.
The annihilators of a simultaneous pair orbit are exactly the characters \(e(Lu+Mv)\) with \(Lx+My=0\) at the starting pair.
The transfer axiom and closed subgroup separation therefore give equality with its prescribed lower set.
This also checks the converse when addition is supplied initially.

The inclusion in (1) transports the sum test in the correct direction and gives an additive dual \(h\) preserving the unit.
At \(y=L_{h(u)}x\) every image pair \((v,w)\) satisfies \(v(u)=w(1)\).
Testing the target pair translated by \(a\) gives \(x(h(ua))=x(h(u)h(a))\), hence multiplicativity.
Conversely \(T_a f=fT_{h(a)}\) gives the inclusion by compactness, with equality for surjective \(h\).
A character killing a proper additive image but nonzero on \(b\) has zero pullback while the pullback after \(T_b\) is visible.
Thus equality would exclude even proper field inclusions.
Pullbacks compose, and both evaluation isomorphisms commute with them.
Every invisible point is a difference of visible ones when \(e\ne0\), so restrictions lose neither sections nor arrows.
If \(e=0\), separation forces a singleton and the point space is empty.
The unique arrow out of the empty spectrum and the absence of arrows into it from nonempty spectra match the unital maps involving the zero ring.

### Scope and sharpness of the base equivalence

The class is all unital associative rings, so no additional exclusion by characteristic, radicals or finiteness is needed.
Exchanging the two translation families reverses products.
An isomorphism after exchange is exactly an anti-automorphism of the ring.
In the five-dimensional triangular example over \(\mathbb F_2\), the square-zero off-diagonal ideal is intrinsically the set of nilpotents.
Its two annihilator conditions kill respectively one and two diagonal coordinates, giving dimensions four and three.
For fields, a nonzero character orbit in one slot is dense by the annihilator test.
The countably infinite rational bases containing one in \(\mathbb Q(t)\) and \(\mathbb Q(\mathrm i)(t)\) match their additive data, whereas specialization at a rational non-pole excludes a square root of \(-1\) in the former.
Without addition, on the square-zero extension by \(\mathbb F_2^3\) the possible pairs of evaluations on a common vector depend only on zero and equality of the forms.
Interchanging a basis form with the sum of the other two preserves pair orbits and breaks addition.
This proves the stated sharpness for simultaneous orbit comparisons.

The intrinsic ideal tests give maximal left ideals, their intersection and descending chains on either side.
In the dual numbers the nilpotent generator spans the unique maximal ideal, whereas in the product of fields the two coordinate kernels already intersect in zero.
Matrix units prove simplicity for the full matrix example and exclude unital maps to fields in size greater than one.
For commutative rings, field kernels are exactly primes, by embedding each prime quotient in its fraction field.
Universal inversion on a basic open gives its localization.
On a finite basic cover common powers still generate the unit ideal, so clearing denominators on overlaps and summing the adjusted numerators against a partition of one gives the glued section.
This recovers the scheme with its nilpotents and is natural by contraction of primes and maps of fractions.

The inverse of an invertible translation array commutes with diagonal left translations, so every inverse entry is again a right translation.
In the Weyl example commutators extract the top differential coefficient and then a constant, proving independence of ordered monomials and simplicity.
Leading exponents add, giving a domain, and the finitely many minimal exponents of each one-sided ideal give Noetherianity by descent.
In the skew series ring \(tq(z)=q(z-1)t\) gives \([t^{-1}z,t]=1\).
The two translated degree filtrations of dimension \((n+1)(n+2)/2\) must intersect inside the filtration of degree \(n+O(1)\) for large \(n\), giving common denominators.
The coordinate \(t\) misses constants on polynomials and becomes invertible in the division ring.
On the countable basis the unilateral shifts violate direct finiteness, and the even and odd embeddings with their projections factor \(I_2\) through one column.
Normalization of a rank there would give \(2\le1\), while discrete character separation still applies.

### Independent structural choices

Commutation with every right translation is centrality for an element of the right family.
The order of \(e\) measures the order of \(1\), distinguishing the characteristic-zero and characteristic-two polynomial rings directly.
A unital central action gives exactly the chosen scalar homomorphism, allowing a kernel.
Conjugation by \(j\) sends \(T_a\) to \(L_{a^*}\) by the unit test and hence reverses products.
The inverse construction \(x\mapsto x\circ *\) works already over bare rings, including the group inversion involution on \(\mathbb Z[G]\).
Testing against all sections proves the scalar and adjoint intertwining equivalences on arrows and the stated compatibility when both are chosen.
Identities and rectangular congruences force every square, and finite sums of squares obey all the matrix preorder rules.
Additional cone preservation is precisely entrywise preservation under pullback.
Forgetting any choice compatible with those remaining commutes with these constructions.

For a bare ring an additive real functional extends to its realification, and approximation of finitely many coefficients by rationals transfers positivity of squares there.
This allows a kernel, including the entire ring in positive characteristic.
For either state cone in C2351, adding \((h\pm1)^2\) to the bound for a selfadjoint \(h\) bounds both signs of \(h\) by multiples of the unit.
When \(-1\) is excluded, the infimum of upper scalar bounds is finite and sublinear.
Real Hahn–Banach domination gives a normalized positive functional.
Conversely a state gives the bounds \(r(a)^2=\varphi(a^*a)\) on its cyclic vector.
Thus statelessness is equivalent to inclusion of \(-1\) for every assignment, while requiring all congruences tests boundedness on every vector of the cyclic quotient.
These tests respect the separate real and complex scalar conventions.

In C2388, adjoining \(s^2=1\) preserves the old algebra by the retraction \(s\mapsto1\).
The changed adjoint squares to the identity and makes the image of \(s\) precisely the required symmetry.
The two bound generators, closure under congruences and the square of a difference propagate finite bounds to products and sums.
The same order-unit argument and cyclic quotient now give a nonzero bounded representation exactly when the enlarged cone excludes \(-1\).
The algebraic action on \(A\oplus X\) uses the nondegenerate evaluation pairing and the opposite composition law of the left translations, giving a faithful action even when there is no state.
The antilinear dual over the complex field cancels the scalar conjugation and gives both signs.

Evaluation at zero or one in \(\mathbb F_p[t]\) gives inequivalent actions on the same prime field, and conjugation fails complex linearity.
Transpose and symplectic adjoint on \(M_2(\mathbb Z)\) have fixed ranks three and one, with a trace state in the first case and square \(-I\) in the second.
The identity would pass the involution equations without exchange of the translation families.
Evaluation at a negative argument distinguishes the two polynomial preorderings.
The leading-coefficient order on \(\mathbb R((z))\) is proper, but the formal square roots of \(z^{-2}-n\) force an impossible real state value.
For \(u^*u=-1\), the alternating symmetry gives \(JS^\dagger J=-S^\dagger\) on the unilateral shift.
Successive tests on the basis isolate the coefficients of \(S^i(S^\dagger)^j\) in increasing \(j\), proving faithfulness despite statelessness.
Conversely the finite-sequence example has vector states, yet the commutator with \(U^m\) and invertibility of its image imply \(m\le2\|\pi(H)\|\) for every \(m\) in any nonzero bounded realization.

### Matrix norms, probes and the generated cover

The polar tests identify the full real dual unit ball.
On a ball scaled by \(1/m\), testing the first \(m\) multiples forces the chosen arc representative to have absolute value at most \(1/(4m)\).
This proves norm continuity, and lifting on each real line gives the unique real functional after multiplying the slope by four.
Scaling a Hahn–Banach norming functional to give a value strictly between one and three separates every exterior point by the same arc.
Rescaling arguments into the ball proves continuity of the inverse on pointwise topologies.
Complex reconstruction by \(\ell(a)-\mathrm i\ell(\mathrm i a)\) preserves the norm by rotations.
Saturation makes transport of these compact sets equivalent in both directions to contractivity of section pullback at each size.
Padding, compression and finite entry bounds include rectangular and empty sizes and imply completeness from size one.

In the representation proof, stacking and direct sums make the differences \([u]-[Zu]\) a cone for matrix contractions \(Z\).
Equality of bracket tensors gives equality of the coordinate Gram matrices and hence a scalar unitary after padding.
For \(r[1]-[a]\) in the cone, each repetition uses the same auxiliary column \(u\) and consumes one scalar input.
For \(r\ge0\), scalar row averaging gives \(m\|a\|^2\le mr+\|u\|^2\).
For \(r<0\), one could extract arbitrarily many copies of \(\sqrt{-r}\,1\) from a fixed input.
This proves the sharp order bound and gives a norming positive form by domination.
Left multiplication acts contractively at every size on the Hilbert quotient.
Applying the construction to flattened matrix algebras and using the orthogonal diagonal matrix units and isometric off-diagonal identifications gives a norming amplification for every matrix.
The direct sum is completely isometric and has closed image by completeness.
Concrete unital operator algebras satisfy the tests by Hilbert direct sums and operator multiplication, with no adjoint assumed on the algebra.

The normalized restriction to all scalar matrices recovers the complex normalized trace by testing real and imaginary multiples.
With \(w=n^{-1/2}\sum_i e_i\otimes e_i\), the coefficient at \(w\) reads \(\Phi(a)_{ij}/n\) on \(E_{ij}a\), fixing the order of indices.
Conversely the norm-one extension of the functional is positive by testing \(1+\mathrm i tD\) for selfadjoint \(D\), then positive contractions.
Every test vector has the form \((S\otimes I)w\).
The two scalar trace normalizations in Cauchy–Schwarz give contractivity at size \(n\), and compression of the first-factor supports of the two test vectors gives all sizes.
Compressing to the span of the \(p+n\) components of input and output vectors recovers each rectangular norm, with padding by vector states if needed.
The formulas are affine, continuous in both directions and commute with precomposition.

For the cover in C2357, each vector test on a dilation or its adjoint needs at most one extra dimension to retain that output.
The bounded consistent coefficients on increasing unions define the limit operators.
Revisiting every old test with tolerance tending to zero forces both off-diagonal parts of every further dilation to vanish on a dense set.
Finite-dimensional compressions extend by the normalized functional argument even on a unital linear subspace.
A common subnet of all coefficients gives the unital completely positive extension on any generated cover.
The tensor-product dilation is bounded by the positive matrices with entries \(a_i^*(\|c\|^2 1-c^*c)a_j\).
Reduction on generators by maximality gives a surjective \(*\)-homomorphism onto the minimal cover, unique on generators.
Factoring any other completely isometric quotient gives the largest boundary ideal, and factoring a concrete algebra realization recovers its product uniquely.
This is natural for surjective unital complete linear isometries.
First diagonal compression of the triangular algebra cannot extend from its simple matrix cover to the scalar cover.

The distinct norms on the dual numbers are separated by \(1+d\), since a square-zero Hilbert contraction gives norm at most \((1+\sqrt5)/2\) after adding the identity.
The two-entry \(\ell^p\) row or column violates the scalar bound for \(p\ne2\), and the Hilbert–Schmidt radical norm assigns \(\sqrt2\) to \(d\oplus d\).
The unital linear identification \(t\mapsto E_{12}/2\) gives \(\|t\|=1/2\) despite \(t^2=1\), and the geometric partial sums for \(1/(2-t)\) detect incompleteness of the polynomials on \([0,1]\).
For the two column models with \(d=N+1\), eliminating the strictly positive block at thresholds above the diagonal norm reduces the comparison to a transformed column.
At size \(m\le N\) a norming output uses at most \(m\) directions, so a compression to \(N\) dimensions retains the norm.
At \(d\) an orthonormal column gives \(\sqrt d\) against \(\sqrt N\), a discrepancy unchanged by any size-one isometry of the square-zero ideal.
Finally the isotropic range line in the indefinite adjoint example makes \(a^\#a=0\) for nonzero \(a\).

### The two-level specialization

Here compatibility means operator algebra matrix norms extending the given complete \(C^*\)-norm.
Every such realization respects the adjoint, since the pulled-back vector states are positive and detect selfadjoints by polarization.
Faithful amplifications are isometric, and positive square roots identify the canonical matrix cones.
The normalized maps are completely positive by the extension test, and conversely a unital \(n\)-positive map into size \(n\) is completely positive by compression and completely contractive by the positive two-by-two block norm test.
Thus \(F_1\) gives exactly states and \(F_2\) gives all the indicated Bloch maps.
The domain of a Bloch map is itself the first normalized set for \(M_2(\mathbb C)\).
The Pauli boundary values and center recover the matrix pullbacks continuously.
No extra probes are attached.

I checked C1281 v2 in both directions.
Separation of the two compact convex sets below and above the graph of a real affine function gives uniform approximation by evaluations.
The selfadjoint image is closed by the commutative norm formula and state extension, so complexification gives all affine functions.
The probe family contains constants and is closed under matrix convex combinations and pointwise limits by the pullback formulas.
The block Gram inequality gives the upper bound \(\widehat{a^*a}\).
At each state the normalized residual of \(a\) orthogonal to the cyclic unit gives the second compression vector, with a constant probe sufficient for zero residual.
The first column then forces every bound to dominate \(\varphi(a^*a)\).
In (9) the surviving cross term is \(ab\), exactly the translation product.

Conversely constant probes and decomposition into real parts bound the probe norm between the uniform norm and twice it.
Translation and homogeneity of the least element give the unit, adjoint and square identities, with \(\|Q(f)\|_\infty=\|f\|_{\mathcal G}^2\).
Under (G3a) polarization first bounds multiplication by a factor four.
Repeated squaring removes the constant on commuting selfadjoints.
For \(h=f^*\star f/\|f\|_{\mathcal G}^2\) when \(f\ne0\), the binomial square root of \(1-th\) therefore converges in the closed one-generator algebra for \(0<t<1\).
Congruence by \(g\) and passage to \(t=1\) give submultiplicativity.
The same square root argument after adding a positive constant, then cone closedness, identifies pointwise nonnegativity with positivity.
Strict separation rules out a state outside the compact convex evaluation image.
Every positive two-by-two matrix is a sum of row Gram matrices, so (G3b) recovers precisely the entire probe family.
Applying the base, scalar, reversal and polar constructions to this algebra restores the original enriched object.

The larger arrow category retains additivity of envelope maps explicitly.
Testing the normalized sets gives precomposition on states and probes.
To test the second amplification for positivity one can compress a faithful target representation to a plane containing both components of an arbitrary test vector, doubling the representation if necessary.
Thus preservation of the probes gives \(2\)-positivity, and the converse follows by composition.
Preservation of \(Q\) gives multiplicativity by polarization, equivalently (1), with adjoints already preserved by positivity.
Transpose carries the positive block \((E_{ij})\) to the flip, negative on the antisymmetric line.
A vector state passes the probe test and fails multiplicativity.
The empty pair for zero gives the reversed arrows directly and has only the zero affine function.

### Scalar comparisons

The annihilator of an equation kernel is the left row span, by separating any outside row in the discrete quotient.
Inclusion and inverse images therefore give exactly the two product bounds for rank.
In C2361's splitting condition one may append the bottom block \([0\ D]\) without changing the kernel.
The triangular inequality then gives the condition, and applying it to an upper triangular array gives the converse.
Products of kernels give direct sums, and the closed axioms in the bounded coordinate intervals give compactness including the empty cases.
For the dual map of \(h\), the intersection defining \(f^\sharp\) tests all multipliers \(s h(t)\), which exhaust the target ring at \(t=1\).
Consequently \(f^\sharp\ker T_A=\ker T_{h(A)}\), proving functoriality even for proper inclusions.

The compatible comparisons of C1258 v2 give the unmarked direct sum identity by projection and inclusion on the two padded coordinate blocks, with zero and empty values forced by partial permutations.
Combining substitution and central contraction gives C1186 v2's marked comparison, with the baseline sign removable at zero and by the sign isometries for Hermitian squares.
For exact systems the empty evaluations give Sylvester ranks by splitting, product comparisons and projection to the bottom block of a triangular array.
Testing the square-zero block containing any rectangle equates the two ranks by the coupled difference identity.
Conversely the block eliminations in C1059 and C1068 use only rank inequalities and work over arbitrary unital rings.
The two rank increments therefore restrict along every homomorphism, even if it fails to send the center into the center.

At scale one, C1068's rotation of two marks gives homogeneity and independent addition for a single column.
By C1060, stacking equal-Gram tests gives an additive positive functional on sums of squares and hence a state by differences and complexification.
The difference identity at \(1+M\) equates the two states on selfadjoints.
The \(C^*\)-estimate on \(x^*a^*ax\) supplies the common squared bounds.
The two affine substitution bounds meet at \(d=(I+BB^*)^{-1}c\), \(z=B^*d\) in the cyclic representation.
For the reverse comparison the central contractions and their adjoints preserve the closed fitting graph, and the transpose contraction estimate in C1186 v2 follows by factoring \(I-UU^*\) in their commutative represented algebra.
Thus the bilateral formulas apply even to nontracial states.

The unmarked test with empty baseline gives C1059's bounds \(R_a=\max(1,\|a\|)\).
In that proof the decreasing gains and linear small-scale bounds give finite right slopes.
Homogeneity expresses the decreasing gain at \(sA\) as a secant slope with step \(1/s\), increasing in \(s\) by concavity, so it is constant and yields additivity.
Diagonal sign averaging gives the summed matrix functional.
Testing \(1+\mathrm i t a\) for selfadjoint \(a\) costs only \(O(t^2)\) in the positive functional difference and forces traciality by the two signs.
The bounded left and right cyclic actions commute and the cyclic vector is separating for the weak closure.
Equality of the two functionals on the graph projection forces equality on its corner and gives the derivative \((\operatorname{Tr}\otimes\tau)((I+sP)^{-1}P)\).
Integration gives the logarithm with division by \(\log 2\).
Conversely the trace derivative along the positive segment is valid by uniformly convergent differentiated series away from zero.
Congruence by the inverse square root of the baseline reduces the increment comparison to contraction and cyclicity on powers.
The same cyclicity for rectangular products and approximation by polynomials with zero constant give adjoint invariance, also seen from the two complementary graph projections in C1062.
All needed inverses already exist here.
No unbounded extension or localization theorem is needed.

Conjugating by \((\delta I+B^*B)^{-1/2}\) and letting \(\delta\downarrow0\) recovers column order from multiplier comparisons, and adjoints recover row order.
The normalized state character is its path at \(1/4\).
Uniform convergence of paths on bounded intervals corresponds to pointwise convergence of slopes, since every slope difference of magnitude at least \(1/4\) reaches the quarter circle on \([0,1]\).
Equality of the two translations on paths tests both parts of every commutator.
The inverse valuation maps use empty baselines, polarization and the test \((2^h-1)^{1/2}\) for positive \(h\).
These give affine homeomorphisms and commute with the stated homomorphisms by functional calculus.
For \(2\)-positive maps the state action still composes.
The first vector state separates the two equivalent diagonal projections and kills \(E_{21}\) while taking \(E_{21}^*E_{21}\) to one.
This verifies the limits on trace, rank and direct bilateral substitution.

### Sources and limits

The checked sources support the mathematical uses.
I matched the rank convention and textbook hypotheses to the identified passages, including the real separation arguments, compact products, bounded functional calculus and unital representations.
I checked selected passages directly in Conway, Paulsen, the Anantharaman–Popa draft and Davidson–Kennedy, using the repository source records for the other stated comparisons.
In particular [Davidson–Kennedy, §3.1, p. 18](../../literature/pdf/DK25--arxiv-v4.pdf#page=18) states Kadison's representation for closed function systems and [reference 31, p. 87](../../literature/pdf/DK25--arxiv-v4.pdf#page=87) identifies Kad51.
The complete order-unit space here has that hypothesis.
This supplies a secondary attribution for the affine representation proved locally in C1281 v2.
I did not inspect the Kad51 original.
Paulsen's Theorem 7.5 concerns operator systems, Corollary 7.6 gives the unital subspace extension and Theorem 15.16 treats completely isometric homomorphisms.
C2357 proves its required linear cover property directly.
I found no unresolved source dependency at the uses reviewed.

This review covers the whole synthesis and the lower proofs at the indicated uses, including the nonzero convention of C1281 v2 and the separate zero case.
It does not extend to unrelated stronger conclusions of the lower Claims, earlier Task contracts, optional touchstones, external proof audits or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Entire question, scope, exclusions and all four completion criteria. |
| [Finding](#finding) | [C2451 v1 statement](../../claims/Yin_C_A2451_v1.md#statement) | All foundational data, enrichments, both presentations, categories, domains and scalar comparisons. |
| [Finding](#finding) | [C2451 v1 argument](../../claims/Yin_C_A2451_v1.md#argument) | Entire proof, both directions, composing and forgetting choices, examples, sharpness and restrictions on arrows. |
| [Finding](#finding) | [C2346 v1](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Duality, graph argument, binary axioms, comparison, orientation, morphisms, ideals, inversions, scheme and boundary examples. |
| [Finding](#finding) | [C2448 v1](../../claims/Yin_C_A2448_v1.md#decision-reviewed-ternary-reconstruction) | Ternary recognition, both additions, recovered comparison, arrows, projection and arity countermodel. |
| [Finding](#finding) | [C2351 v1](../../claims/Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central actions, reversals, matrix orders, paths, cone criteria, cyclic and algebraic realizations and separation tests. |
| [Finding](#finding) | [C2388 v1](../../claims/Yin_C_A2388_v1.md#decision-reviewed-bounded-krein) | Symmetry extension, bounded existence with fixed and variable bounds, faithful shift and commutator obstruction. |
| [Finding](#finding) | [C2353 v1](../../claims/Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Polar recognition, norm hypotheses, concrete representation, normalized maps, all-size norm recovery and necessity examples. |
| [Finding](#finding) | [C2357 v1](../../claims/Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Generated cover, product, compatible adjoint, canonical norms, two levels, recovery and both arrow categories. |
| [Finding](#finding) | [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Lemma 1, Definition 1, Proposition 2 and Theorems 1 and 2 at the nonzero Bloch representation, recognition and arrow interfaces. |
| [Finding](#finding) | [C2361 v1](../../claims/Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Kernel axioms, transport, both scales, comparison formulas, topology and failure of unrestricted substitution. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Definitions 1–3 and item 1 for the exact, square and stabilized comparisons and the two valuation conventions. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Items 1–3 for exact valuations and the bounded complex case, central contractions, coupling and both tracial comparisons. |
| [Finding](#finding) | [C1068 v1](../../claims/Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Rectangular block elimination, rotation of marks, reduction to a single column and bounded quadratic recognition. |
| [Finding](#finding) | [C1060 v1](../../claims/Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | Positive state from empty observations, the two affine substitution bounds and the represented inverse. |
| [Finding](#finding) | [C1059 v1](../../claims/Yin_C_A1059_v1.md#decision-reviewed-comparison) | Exact unmarked rank equivalence and bounded quadratic recognition, derivative, trace, integration and converse. |
| [Finding](#finding) | [C1062 v1](../../claims/Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | Complementary graph projections and equality of resolvent derivatives only where all entries and inverses are bounded. |
| [Finding](#finding) | [C844 v1](../../claims/Yin_C_A0844_v1.md#which-germs-occur) | Bounded commuting cyclic actions and tracial extension as used in C1059. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Section 2.4 convention for normalized Sylvester matrix ranks, with empty dimensions handled in the project. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | III §6, IV.3.9, V.1.3 and VIII §§1–5 for domination, separation, weak-star continuous functionals, positive calculus, quotients, closed range, states and faithful representations. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Compact images, compact Hausdorff embeddings, products and pointwise convergence, especially Theorem 37.3. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#yin-edition) | Undated draft, §§2.2 and 2.6.1 on bounded functional calculus and cyclic representations. |
| [Finding](#finding) | [Pau02](../literature/Pau02/readme.md#yin) | Comparison with Exercise 3.4, Theorems 4.1, 6.1, 6.3–6.4 and 7.5, and Corollary 7.6. |
| [Finding](#finding) | [Pau02 matrix tests](../literature/Pau02/readme.md#matrix-tests-and-the-generated-envelope) | Attribution and scope of Proposition 8.11, Theorem 15.16, Corollary 16.7 and Theorem 17.9. |
| [Finding](#finding) | [DK25](../literature/DK25/readme.md#maximal-dilations) | Theorem 5.1.3 for comparison with the direct maximal dilation proof. |
| [Finding](#finding) | [Kad51](../literature/Kad51/readme.md#yin) | Historical attribution via DK25 §3.1 and reference 31, with local proof in C1281. |
| [Finding](#finding) | [Mor77](../literature/Mor77/readme.md#yin) | Chapter 5, Theorems 15–16 and intervening corollary, and Chapter 3, Example 3, for duality and real characters. |
| [Finding](#finding) | [HH21b](../literature/HH21b/readme.md#yin) | Corollary 8 for the compact subsemigroup attribution. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#affine-schemes-on-basic-opens) | Tag 01HR for gluing, localization and stalks. |
| [Finding](#finding) | [Lin06](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Section 3 on universal matrix inversion. |
| [Finding](#finding) | [EoM26b](../literature/EoM26b/readme.md#yin) | Weyl algebra properties in characteristic zero and Ore fractions. |
| [Finding](#finding) | [Oza13](../literature/Oza13/readme.md#yin) | Comparison to algebraic bounds and the cyclic construction in Sections 3 and 6 and Theorem 1. |
| [Finding](#finding) | [Kaw06](../literature/Kaw06/readme.md#yin) | Theorem 1 and (2.5) on symmetry constructions with a given involutive action. |
| [Finding](#finding) | [IS16](../literature/IS16/readme.md#yin) | Shift and normal form comparison on pp. 1–2. |
| [Finding](#finding) | [BRS90](../literature/BRS90/readme.md#yin) | Abstract for the classical representation criterion, also checked in Paulsen. |
| [Finding](#finding) | [JKPP11](../literature/JKPP11/readme.md#yin) | Comparison with fixed-level norms in Section 3. |
| [Finding](#finding) | [Rod80](../literature/Rod80/readme.md#yin) | Vidav–Palmer comparison for the selfadjoint specialization. |

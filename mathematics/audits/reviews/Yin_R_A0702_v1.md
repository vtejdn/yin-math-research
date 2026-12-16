---
author: Yin
---

# Independent review of invariant heights and projection graphs for the dyadic extension

## Finding

At 2026-12-16T05:32 UTC I found all five parts of the [statement](../../claims/Yin_C_A0751_v1.md#statement) established by the full argument selected in the [initial decision](../../claims/Yin_C_A0751_v1.md#decision-initial) at Git blob `5e21981796c0063b5a841f2a931e7fb141d0b2ec`.
I reviewed for Yin in an isolated agent context and took no part in development or repair.
I received the fixed input and scope without development dialogue, working drafts, author defenses or prior verdicts.
I formed and reported my initial findings from the candidate, the three contracts, the necessary mathematical inputs and the original nonsoficity criterion before consulting the earlier reviews of dependencies.

The trace is the full group trace summed on matrix diagonals, and every logarithmic determinant omits zero.
The precise tests in (3a) and (33) use all heights with the indicated invariances.
The finite tests give necessary conditions for failure.
No simultaneous fixed height for the original two actions or witness of failure has been obtained.
The implications for [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) concern particular hyperlinear groups.
The lower bound and congruence calculations leave open the general product and characterization questions of [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) and the general and torsion-free lower bounds of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
This review assesses the Claim alone.

### Integral systems and the height

Extending a basis of the primitive kernel lattice to one of the input lattice leaves projected volume \(\exp(b(U)-b(K_U))\).
The corresponding images form a basis of \(D\Lambda_U\), so dividing their volume by the covolume of \(\Lambda_{V_U}\) gives the index in (4), also for a zero image.
The projection difference kills precisely the sum of the common range and the common orthogonal complement, giving the distance and its triangle inequality by rank.

The output of the integral equations for a projection in C516 gives (5) on affiliated columns.
The kernel of the selector on the solution space contributes exactly the nullity of \(B\).
Adjunction gives the complement system because the image module of \(D^*\) is the orthogonal complement of the kernel module of \(D\).
For a matrix with \(k\) input coordinates the singular measures have mass \(k\) after division by \(N_i\).
The finite multiplication and separation tests give moment convergence, and the coefficient bound gives compact support.
Equation (4) on full domains gives the lower bound required by C641 for convergence at zero and proves \(D(G)\).
The same argument on joined systems computes dimensions of intersections and therefore controls changes of presentation.

For the first kernel approximation the squared normalized \(L^2\) norm of the error is the normalized trace of the power \(2j\) minus the normalized nullity.
Its limit tends to zero by bounded convergence.
Trace Cauchy–Schwarz in each telescoping term gives the joint moments, first for the kernel and then for the adjoint of its selected image map, whose nullity is already controlled.
A bounded projection difference of normalized rank tending to zero has vanishing normalized \(L^2\) norm.
Thus C641 gives the upper limit for the logarithm on every approximating sequence along \(\omega\).
For a finite limiting input cost, (4) and the uniform upper bound on the logarithm bound the nonnegative output costs as well.
Taking the infimum of the input cost gives the asserted sign in the height inequality.

The selector is contractive, so (4) bounds the exact representative's cost by the logarithmic determinant of the equation matrix on the full domain.
Passing through the common intersection bounds changes of images and intersections by the original distance.
Projection onto one block and intersection with the other then give the lower bound for additivity, with the reverse coming from separate approximants.
The same filtration of the intersection with the target sum bounds the sum of block distances.
After discarding the fraction at most \(\sqrt{a_i}\), a retained cost is at most the original mean divided by \(1-\sqrt{a_i}\) whenever \(a_i<1\).
This works for unbounded repetitions and also for \(a_i=0\).

The two restricted actions satisfy the equal-size sofic tests of C695.
After its common repetition and conjugation, each fixed integral system changes by rank \(o(l_i N_i)\).
Intersecting both kernels with the kernel of the difference bounds the two codimensions by this rank, so (6) agrees for both embeddings.
For the free product the paths are in the actual \(H_i*\mathbb Z\), so the cyclic arrows form a partial bijection even when paths meet.
Completing it retains the tested nontrivial words and the faithful \(H_i\)-action.
Including the finite syllable reductions for products and differences gives local embeddings whose regular restrictions are repetitions, hence an extension of the same height.

### Prime contributions

Primitivity identifies the kernel of reduction on the image lattice with its \(p^a\) multiple.
An inclusion of rational domains of codimension \(b\) adds \(b\) primitive basis vectors, so each term of (8) changes by at most \(ab\).
This suffices at fixed \(a\) before taking the supremum.
Image sizes are multiplicative on block sums, unchanged by transpose, and satisfy both the product and triangular rank bounds by image projection.
Multiplication by \(p^{b-a}\) embeds level \(a\) into level \(b\) with the same image size.
The common ultrafilter therefore gives the compatible ranks of C663.
For finitely many primes with one precision each, the sum of the truncated lengths weighted by \(\log p\) is at most the log index in (4).
After the ultralimit and infimum, taking increasing suprema proves (10).
The increments count nonzero diagonal entries of valuation below the precision.
They increase to regular rank because their nonnegative deficits have bounded partial sums.
This identifies (9) with precisely the truncations in C673.

For a short exact sequence, quotienting by \(p^a\) gives the first comparison in the proof of (11a).
The excess in the middle sum is bounded by the truncated length of the subgroup intersected with \(p^a A\).
Counting elements killed by \(p^a\) bounds this by \(\ell_{2a}(A)-\ell_a(A)\), proving additivity in the specified order of limits.
The kernel at \(C_i(T,U_i)\) consists of classes represented in \(\Lambda_{V_i\cap\ker S_i}\), since one can subtract \(T_i u\) for an integral \(u\) in the domain.
The denominator there is exactly \(T_i\Lambda_{F_i}\).
The final quotient divides out by \(S_i\Lambda_{V_i}\), and \((ST)_i=S_iT_i\) eventually on fixed labels.
Splitting at the middle image proves (11a), with all lengths finite by (10) and the subgroup bound.

In (14) the projection onto the first block leaves the fiber of the scaled observation on the congruence kernel.
For a true lattice solution, multiplication by \(p^b\) makes every nonzero Smith row of \(B_i\) with valuation at most \(b\) solvable.
Killing the remaining corresponding coordinates of \(A_i x\) costs at most one primitive dimension per row.
In the reverse direction, reduction in the free quotient by \(B_i^{\rm sat}\) forces \(A'_i x=0\bmod p^b\).
Valuations at most \(b-a\) force the corresponding input coordinates to vanish at precision \(a\), and the free kernel coordinates give \(L_i\).
The quotient on cokernels has finite kernel, so every torsion class lifts to torsion.
Thus (4) on \(B_i,[A_i,B_i]\) bounds both exceptional counts after multiplication by their respective thresholds.
This gives the uniform normalized error \(O(a/(b-a))\) even after applying \(T_i\).
Ordinary ranks compute the image dimension by (5), and the other terms are values of (12) at fixed finite precisions before letting \(b\) grow.

### Graphs, transport and simultaneous choices

In (16) the image of the stacked column and the kernel of the block row both equal the exact graph.
Adding the image by C676 (5) and then taking the restricted kernel by (4) costs at most the distance times the sum of the two log norm bounds, using \(\log\max(1,\|\cdot\|)\) for empty blocks.
This removes the relaxation error.
The primitive graph lattice projects onto the integer preimage of the kernel modulo \(m\), giving the image index in (16).
The Gram matrix of the graph embedding has spectrum bounded below by one, so its logarithm is continuous on the common spectral interval.
For a prime power this isolates the indicated single rank.
For (24) the projection identities hold eventually and the same two operations give the exact range height.
The kernel of the modular projection test on integer inputs is the sum of the two perpendicular primitive lattices, of index \(\exp(2b(U_i))\).
This also proves equality in (11) in the fixed denominator case, including \(m=1\).

In the infinite-order example the two graph lattices give by elimination the cokernel of \(3I+\rho_i(g)+\rho_i(g)^{-1}\).
The kernel on a cycle has at most \(p^{2a}\) elements at precision \(a\), and local separation makes the common cycle length tend to infinity.
Every fixed truncation in (11) thus vanishes.
The chord on \([0,4]\) and the trace two of \(A^*A\) still give \((\log 5)/4\) as a lower bound for the height.
For the scalar line the index five accounts for all the height at five.
These tests exhibit the loss in (11) without implying any failure of invariance.

A full \(B\) is invertible on affiliated columns, so its map on \(W\) and its quotient map are isomorphisms on the indicated supports.
The adjoint of the quotient map takes \(V^\perp\) onto \(W^\perp\) there.
C675 applies to (18) with finite tails from \(D(G)\) and C516.
The finite quotient lattices are dual to the primitive perpendicular lattices, so transpose gives precisely the image size needed for the second contribution in (19).
Triangular projection bounds that sum of truncations below by the total truncation in the limit.
For the reverse comparison the middle shear in the displayed factorization is unimodular.
Fixing the inner output modulo \(p^a\) leaves a translate of a subgroup of the outer image scaled by \(p^a\) modulo \(p^{2a}\).
The two identity blocks cost \(a(\dim V_i+mN_i-\dim W_i)\), whose normalized limit is \(am\).
The diagonal ranks divided by \(N_i\) tend to \(d(W)\) and \(m-d(W)\), even if some \(B_i\) are singular.
Hence the total at \(2a\) dominates the sum at \(a\) in the limit, proving (19).
Complement symmetry then gives (17), and the two differences from the same invariant cost belong to the same interval of length \(c_p(B)\), giving (20).

Padding by identities and passing to preimages preserve this bound.
At zero cost, conjugation gives a block shear by \(B^{-1}\), and two commutators with selectors isolate an entry in the stated multiplication order.
Extra coordinates begin and end at zero, so repeated sums and products yield the required shears over the generated ring.
The two restricted graph maps in the proof of (3) then preserve \(\delta_\alpha\).
A projection and its complement give twice the same change on a decomposition of a full space, hence zero.
Projective summand isomorphisms extend via the source idempotent and their inverse identities persist on affiliated columns.
This proves the additive factorization through \(K_0\), with opposite values on \(E,E^*\) by complement symmetry and the class of \(I-E\).

For the dyadic models the constant block preserves the two identical central tests and the fixed Laurent row eventually uses only tested shifts.
Either dilation and its inverse shift the intervals by at most one.
The characteristic factor is finite by finite generation and leaves the comparison kernels central of two-power order.
Thus the C681 monotonicity and the two endpoint differences give vanishing mean errors for each finite list.
A single choice of widths works for increasing lists by summing the errors, and triangular inversion uses only finitely many levels at each precision.
This proves invariance of (12) at two for the chosen family, hence simultaneous invariance of the recovered lengths.

Each signed permutation representation of degree \(l\) eventually factors through the characteristic quotient.
The fiberwise conjugation works on the equations for the subspace and preserves both the lattice costs and distances.
Dividing by \(N_i\) instead of \(lN_i\) gives the factor \(l\) in C730 (14).
Averaging on the free product preserves the required restriction properties because \(\theta\) normalizes \(\mathcal L\), permutes the twists by precomposition and preserves the recovered dyadic terms.
Pointwise compactness and telescoping give the fixed height with its extension, so C692 (3) applies under its tests against all complex scalar subspaces and for real positive definite metrics.
The two coordinate restrictions follow respectively from \(\Delta=\theta^{-1}\) and \(\Delta=I\) on the specified subgroups.
Joint cluster points with the averaged finite precision values preserve (16) and (24) because their prime sums are finite.

### The two kinds of graph test

An equality of the two class sums in C677 lifts to a finite integral sum of individual transport differences.
Applying the height in parts 1–3 gives (22), since each \(Y\) term vanishes.
The map \((x,y)\mapsto(x+y,x)\) on \(W\oplus W^\perp\) and its inverse are integral, so both height inequalities are equalities with opposite logarithmic costs.
The costs are preserved by the automorphism, proving (23) for every height.
The reflection version uses the inverse with denominator two in the specified ring.

The set fixed by \(\Delta\) is nonempty by averaging, compact and convex by C676.
If \(D(P)\) fails, \(D(\Gamma)\) allows the finite negative witness in C677.
The order-three relation for \(Y\) changes each negative coefficient to two positive contributions without reference to the tested height.
Direct sum and (23) then give one graph with a common strictly negative upper bound.
Conversely a common fixed height excludes this bound and passes even the tests with added invariances from the action group.
When only the full \(\Delta\)-fixed set is used, compactness yields a maximizer separately on each graph.

For the finite test, \(\Delta s\Delta=\theta^{-1}s\) reverses the sign on \(s\Delta W\) for the stated fixed heights.
The same direct sum gives the bound \(-2\varepsilon\) there.
If every length in (26) failed, averaging the corresponding heights over \(\theta\) would give changes at least \(-\varepsilon\) on \(X_0\) because \(\Delta\) commutes with \(\theta\).
Each end term is uniformly bounded at each fixed coordinate by compactness of the entire height space.
A cluster point would therefore retain \(\mathcal L\)-invariance and gain \(\theta\)-invariance, a contradiction.

Bounded primitive exterior vectors give finitely many candidates in each dimension for (27).
The block filtration proves exact dimension-weighted additivity even for different target spaces.
In (28) a fixed penalty disappears in the limit on any approximant, while the largest passing initial list yields minimizers of vanishing normalized distance and limiting cost at most the stated supremum.
Every point in the intersection of closed convex tail hulls can be approximated on initial coordinate lists by disjoint sums with repetitions, since the finite model dimensions can be absorbed into the multiplicities.
The uniform local tests and \(\mathcal L\)-conjugacies persist in those sums.
The difference of the two increasing limits in (28) is then strictly below \(-m\varepsilon\) by (26).
Compactness selects finitely many coordinates excluding the closed lower-bound orthant.
The nearest-pair vector points toward that orthant and has nonnegative entries by variation in every positive direction.
Its strict separating margin survives rational approximation and a reduction by half passes to all sufficiently late models, proving (29) for both choices of characteristic factor.
Submodularity of distance follows by inclusion of the sum of the two intersections in the intersection with the sum.
Together with C676 (3) this gives a largest minimizer, preserved by all right translations.
Its rational projection is therefore left convolution and admits the finite denominator calculation individually.
No uniform denominator or converse for the model tests is used.

### Triples of actions

For purely linear actions the first model separates every fixed failure of scalar form and tests integrality on the first scalar coordinate.
In the odd modulus factor evaluation at two exists and detects every nonzero dyadic value in either remaining coordinate once the modulus exceeds the absolute numerators.
Both central subgroups are invariant under every indicated linear block.
Testing the finitely many transformed products and separating free coordinates gives the local embeddings.
Their regular actions on the kernel consequently yield heights fixed by all purely linear actions.
The shear version on these models follows by dropping the fixed left factor of \(Y\) in (3a).

For (30) the three reduced conjugates are free since distinct successive exponents of \(y\) leave a separating nonzero power.
The first two linear blocks are as displayed and conjugation by \(Y\) permutes the triple.
Thus every pair has the preceding local models.
The order-three action also permutes the three free labels in the abstract extension.
The map to this finite extension of \(P_0\) is injective on the kernel, so retaining the free coordinate embeds \(P\) in the asserted product.
The finite coset and product tests in C695 would then transfer soficity from \(P_0\) to \(P\), contradicting C467.
Right cosets give determinant restriction, and averaging a common height for the triple over \(Y\) gives the other direction of (31).

For (32) conjugation by \(D\) multiplies the lower parameter of the last block of \(DB\) after removing its scalar factor \(x\) by \(x^{-1}\), giving the square \((x^{-1}-1)^2\) by subtraction.
Since \(Y^{-1}e_3=e_2\) and \(e_2^{\mathsf T}Y=-e_3^{\mathsf T}\), the upper family has no first-row error.
With \((1+s_0)b_0=1-x^6\), the lower left entry after modifying \(B^6\) is \(1-x^6-s_0b_0=b_0\).
The displayed product then has rows \((1-u,u)\) and \((-u,1+u)\).
The common row \((-e_2+e_3)^{\mathsf T}\) annihilates both image directions, so multiplication by \(G^{-1}\) cancels the last-block term exactly.
Multiplying the \(D\)-conjugate by the inverse of the original shear leaves the parameter \(u(1-x)=x^{-6}\eta\), using the factorization of \(1-x^6\).
The indicated conjugations now give both full ideals in (32).

For the free lifts, the central reduced word \(d^{-N_i}w_i^{\pm1}d^{N_i}\) begins and ends in the \(d\) letters, including a pure nonzero power.
Equal consecutive indices in a reduced product have equal sign and leave a nonzero power \(y^{\pm6}\) between such words.
Distinct indices retain the separating power \(y^{3(j-i)}\).
This handles countable lists including repeated or identity actions.
The pair with one linear letter and one shear has an action image with abelian kernel and cyclic quotient.
The finite translation balls provide Følner sets in both abelian quotients since a uniform growth ratio above one would contradict polynomial growth.
Two applications of C695 with sofic labels and retention of the free coordinate prove the claimed soficity.
Two shears have trivial last block and the same proof applies.

At \(x=1/2\) the last block of \(L\) is \(J\), and the row coefficient of \(LU\) is \(21/2\).
The difference from \(Y\) is ten times the last coordinate in the first position, integral on the four indicated labels.
The product of the lifts thus cycles \(a,b,c\), while the dilation sends \(a^2\) to \(a\) and fixes \(b\).
They normalize the infinite finitely generated Kazhdan subgroup of this countable extension, and the central product \(abc=j\) has order two.
This verifies every hypothesis of Burton and Juschenko for \(P_1\).
Both triples inherit hyperlinearity from \(P\), and the determinant implication for \(P_1\) uses only restriction.

Averaging with \(\sigma\) retains invariance under the two linear actions and under \(U\) when the latter holds.
In the opposite direction \(U\sigma U=\sigma\) converts each negative coefficient to a positive one at \(\sigma UV\).
C677 and (23) therefore give (33) over the entire specified compact set.
For nonzero evaluated coefficients the common power of \(x\) makes the first scaling factor odd integral at \(1/2\).
This reflects integrality of a dyadic number, while the other factor reflects zero.
Injectivity on each ring summand reflects scalar form, and \(af=gb\) intertwines the shears.
These facts give the embeddings both ways and permit pullback of fixed heights, transferring the graph margin for the original pair.
Conjugation by \(\theta^{-1}\) replaces \(x\) by \(1\) in the row of \(Y\).

In (34) the lower row of the block of \(L\) gives \(((x-1)v,0)\) by the indicated difference.
All Laurent multiples follow from powers of \(D\), and another multiplication by the block gives second entries in \((x-1)v^2(-3+2v^2)R_0\) after canceling the first.
The chosen common multiple \(a\) evaluates to one, so the injection \(\Phi\) pulls this invariance back to every row while commuting with all purely linear actions.
Likewise \(128\eta\) evaluates to the odd integer \(21\) and sends every row into the ideals of (32).
The free lifts prove (35), and the sign reversal still applies to the single remaining shear since \(\sigma\) commutes with every linear block.
The equivalence uses C677 at countable rank with finite obstructions.
It supplies no reverse implication from \(D(P_1)\) to \(D(P)\).

### Reused evidence and source scope

For the following ten dependencies I reproduced each earlier review's candidate blob in memory by omitting the later assessment and restoring the initial selector.
I checked the independent arrangements, finding bindings and relevant arguments and reuse only their indicated coverage.
[C467 in R408](Yin_R_A0408_v1.md#finding) supplies the kernel, central labels, finite tests and properties of \(P\).
[C516 in R459](Yin_R_A0459_v1.md#finding), [C641 in R592](Yin_R_A0592_v1.md#finding) and [C675 in R626](Yin_R_A0626_v1.md#finding) cover the integral presentations, singular limits and logarithms on supports.
[C676 in R627](Yin_R_A0627_v1.md#finding) and [C677 in R628](Yin_R_A0628_v1.md#finding) cover the height inequalities, compactness, restriction, free quotient equivalence and finite obstruction.
[C681 in R632](Yin_R_A0632_v1.md#finding) covers the original central models and normalized cover inequality.
[C692 in R643](Yin_R_A0643_v1.md#finding), [C695 in R646](Yin_R_A0646_v1.md#finding) and [C730 in R681](Yin_R_A0681_v1.md#finding) cover respectively the conditional entropy estimate, matching and coset arguments, and lattice and twist formulas.
The finite rank conditions in C663 and product bound of C673 were checked directly here.
C712 and C729 supply precedents for the relaxation and distance calculations.

I checked [Burton and Juschenko, arXiv:2612.02968v1, pp. 1–3](../../literature/pdf/BJ26.pdf#page=1) and the [source unit](../literature/BJ26/Yin_U001.md#the-action-and-the-proof-of-nonsoficity).
I accept Theorem B (1.1) at the verified interface above without a new audit of its proof.
For integer diagonalization I checked [Hungerford, Algebra, VII, Proposition 2.11, p. 339](../../literature/pdf/Hun74.pdf#page=365).
It applies over \(\mathbb Z\) to every positive-rank rectangle, with zero matrices immediate.
The resulting cyclic cokernel factors suffice for the elementary divisor computations.
I also checked [III, Theorem 2.25 and Corollary 2.26, pp. 131–132](../../literature/pdf/Hun74.pdf#page=157).
The exact prime powers of \(m\) are pairwise coprime, so the Chinese remainder isomorphism applies independently to each coordinate and splits the matrix image in (16) and (24).
I accept these textbook inputs at that scope.
I found no remaining source gap in the reviewed uses and make no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0751_v1.md#decision-initial) | Initial assessment, exact statement, argument sections and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0751_v1.md#statement) | All five assertions, including the common height, trace convention, tested graph and subgroup quantifiers. |
| [Finding](#finding) | [Finite models](../../claims/Yin_C_A0751_v1.md#a-height-from-finite-models) | Integral presentations, lattice index, convergence of nullity and both kernel approximations. |
| [Finding](#finding) | [Height](../../claims/Yin_C_A0751_v1.md#the-relaxation-and-repeated-copies) | All height axioms after relaxation, including arbitrary varying repetition counts. |
| [Finding](#finding) | [Two embeddings](../../claims/Yin_C_A0751_v1.md#amenable-subgroups-and-a-free-letter) | Amenable matching on presentations and restriction of the free product height. |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_A0751_v1.md#recovering-the-length-on-a-subspace) | Well-defined truncations, Sylvester axioms, limits in (9)–(11) and all prime sums. |
| [Finding](#finding) | [Composition](../../claims/Yin_C_A0751_v1.md#composing-the-restrictions) | Both short exact sequence bounds, the middle kernel and (11a). |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_A0751_v1.md#recovering-the-truncations-from-integral-matrices) | Fiber sizes and both estimates in (15) with their uniform normalized error. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_A0751_v1.md#graphs-and-a-fixed-denominator) | Exact costs for a scalar denominator and equivalence at one prime. |
| [Finding](#finding) | [Strict gap](../../claims/Yin_C_A0751_v1.md#what-the-prime-contributions-can-miss) | Vanishing on long cycles, positive graph cost and the scalar line. |
| [Finding](#finding) | [Full matrices](../../claims/Yin_C_A0751_v1.md#changes-by-a-full-matrix) | Both precision comparisons in (19), support determinant and (17)–(20). |
| [Finding](#finding) | [Isomorphisms](../../claims/Yin_C_A0751_v1.md#the-subring-generated-by-the-inverses) | Generation by shears, stabilization, projection case and additive map on projective classes. |
| [Finding](#finding) | [Dyadic models](../../claims/Yin_C_A0751_v1.md#a-simultaneous-choice-for-the-dyadic-group) | Simultaneous choice of widths, characteristic factor, twists, averaging and all restrictions. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_A0751_v1.md#what-a-negative-test-still-needs) | Individual formal transports, graph and reflection, and (24) before and after averaging. |
| [Finding](#finding) | [Exact criterion](../../claims/Yin_C_A0751_v1.md#an-exact-graph-criterion-for-the-original-group) | Both implications in (3a), attainment and additional fixed subgroups. |
| [Finding](#finding) | [Central covers](../../claims/Yin_C_A0751_v1.md#a-single-comparison-on-all-central-covers) | The sign reversal and removal of the extra dilation in (25)–(26). |
| [Finding](#finding) | [Penalties](../../claims/Yin_C_A0751_v1.md#finite-penalties-on-that-graph) | Existence, additivity, limiting identity, uniformity in (29) and invariant minimizers. |
| [Finding](#finding) | [Linear actions](../../claims/Yin_C_A0751_v1.md#the-pairwise-finite-models) | Two compatible finite factors, free extensions and the resulting necessary test. |
| [Finding](#finding) | [First triple](../../claims/Yin_C_A0751_v1.md#an-equivalent-triple-of-actions) | Free conjugates, all pairs, nonsoficity and determinant equivalence (31). |
| [Finding](#finding) | [Shear extraction](../../claims/Yin_C_A0751_v1.md#extracting-a-pure-shear-from-the-given-actions) | Both Laurent ideals in (32), including the exact row coefficient. |
| [Finding](#finding) | [Second triple](../../claims/Yin_C_A0751_v1.md#a-subgroup-with-one-independent-shear) | Free words for arbitrary countable lists, sofic pairs and four central labels. |
| [Finding](#finding) | [Shear test](../../claims/Yin_C_A0751_v1.md#an-exact-one-graph-criterion-for-the-shear) | Both directions of (33), attainment and the necessary model test. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_A0751_v1.md#changing-the-shear-coefficient) | Mutual injections, conjugacy and transport of strict graph margins. |
| [Finding](#finding) | [All shears](../../claims/Yin_C_A0751_v1.md#all-shears-from-the-one-shear) | Generation of the ideal of rows and pullback along the injection in (34). |
| [Finding](#finding) | [Intermediate groups](../../claims/Yin_C_A0751_v1.md#including-all-the-purely-linear-actions-in-the-given-group) | All embeddings, both directions of (35) and the remaining single shear test. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#the-group) | The ring action, central kernel, Kazhdan property and four labels. |
| [Finding](#finding) | [C467 properties](../../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) | Local models, free path separation, hyperlinearity, nonsoficity and determinant scope. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Relative inverse equations in (3) and finite logarithmic tails on the regular closure. |
| [Finding](#finding) | [C641](../../claims/Yin_C_A0641_v1.md#singular-limits) | Part (a) on bounded singular measures of fixed mass with zero omitted. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Triangularity, adjunction and composition on initial and final projections. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Height definition, compactness, subgroup passage, (3) and (5). |
| [Finding](#finding) | [C677](../../claims/Yin_C_A0677_v1.md#statement) | Free quotient criterion for all ranks and finite negative list under the base bound. |
| [Finding](#finding) | [C681 models](../../claims/Yin_C_A0681_v1.md#a-family-of-central-quotients) | Uniform endpoints and fixed lifts under changed central subgroups. |
| [Finding](#finding) | [C681 covers](../../claims/Yin_C_A0681_v1.md#a-double-cover) | Monotonicity of the weighted combination on full regular covers. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#statement) | Part 1 for the restriction of the free product height with the full intersection hypothesis. |
| [Finding](#finding) | [C695 matching](../../claims/Yin_C_A0695_v1.md#matching-two-actions-of-an-edge-group) | Equal-size repeated tests of (5) for both restrictions. |
| [Finding](#finding) | [C695 cosets](../../claims/Yin_C_A0695_v1.md#products-and-coset-actions) | Finite index, amenable quotient and sofic label substitution. |
| [Finding](#finding) | [C730 lattices](../../claims/Yin_C_A0730_v1.md#integer-bases-and-a-finite-group-example) | Primitive extensions, complement symmetry and the index retained in the volume calculation. |
| [Finding](#finding) | [C730 twists](../../claims/Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations) | Signed permutations, supports, relative inverses and factor of the degree in (14). |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=2) | ArXiv v1, pp. 1–3, Theorem B (1.1) applied to the product of lifts and the dilation. |
| [Finding](#finding) | [BJ26 source inspection](../literature/BJ26/Yin_U001.md#the-action-and-the-proof-of-nonsoficity) | The criterion and the evaluated central action. |
| [Finding](#finding) | [C663](../../claims/Yin_C_A0663_v1.md#statement) | Rank axioms and conditions (1)–(2) as conventions for the tested family. |
| [Finding](#finding) | [C673](../../claims/Yin_C_A0673_v1.md#statement) | Full-domain deficit and comparison with (1) at two precisions. |
| [Finding](#finding) | [C712](../../claims/Yin_C_A0712_v1.md#the-determinant-inequality-on-the-closure) | Precedent for rank relaxation only. |
| [Finding](#finding) | [C729](../../claims/Yin_C_A0729_v1.md#statement) | Dimension formula and distance only. |
| [Finding](#finding) | [Source checks](../../claims/Yin_C_A0751_v1.md#source-checks-and-limits) | Source attribution and actual limits of the proof, without a novelty search. |
| [Finding](#finding) | [Smith form](../../literature/pdf/Hun74.pdf#page=365) | VII, Proposition 2.11 on rectangular integer matrices. |
| [Finding](#finding) | [Chinese remainder theorem](../../literature/pdf/Hun74.pdf#page=158) | III, Corollary 2.26 on positive pairwise coprime moduli. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Hyperlinear scope and determinant convention only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Comparison with the modular and product questions only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with individual and uniform lower bounds only. |

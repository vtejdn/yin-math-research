---
author: Yin
---
# Diagonal support and the minimum cost of a regular realization

## Finding

At 2026-12-29T14:25 UTC I found that the [statement](../../claims/Yin_C_E0007_v1.md#statement) follows from the [argument](../../claims/Yin_C_E0007_v1.md#argument) and that the result meets [E0001](../../tasks/Yin_T_E0001_v1.md#contract), alternative 2(b), for the class and cost specified in the Claim.
The obstruction concerns the full chain (3) and its consequence that no regular lift in this class beats the minimum linear realization cost by diagonal support gain.
The six classes of countermodels violate different parts of (3).
The upper estimate on the graph alone has weaker hypotheses and would not by itself meet the discrimination requirement.

I worked for Yin in a separate agent context and took no part in development or repair.
I received the fixed contract and candidate locators, the assignment and the governing rules.
I verified Git blobs `112f06521f67097fc666c085b64b72d5806706c3` for the Task and `34f4aa55cf63eb01efb13965e10bebcc15c4f5e1` for the Claim.
I formed my initial findings from the contract, statement, proof and relevant mathematics before checking the selected decisions and prior reviews of the dependencies.
I received no development discussion, author defenses or prior verdict on the candidate.

### Quantifiers and the algebraic calculus

I read the scalar test with both input projections nonzero, as expressly required by [C935](../../claims/Yin_C_A0935_v1.md#product-and-stabilizer), the calibration named in the contract.
Taking the contract's abbreviated formula literally also at \(0,I\) would give \(0\ge1\) and exclude its own torsion-free examples.
The application to \(p,1-p\) uses \(0<\tau p<1\).
All dimensions in (1)–(9) use the product state and **summed** matrix traces.

The ambient arrows are partial on affiliated matrices, with each expectation acting on \(L^1\).
Arbitrary finite words remain available, including words with nonregular intermediate values.
The regular comparison is made at the observation of a regular endpoint.
The circle calculation rules out requiring regularity after every bounded expectation.
In the coordinates \(z=xy,w=x\), the conditional integral has square \(1/(4+(2+z+z^{-1})^2)\).
The two quadratics obtained by setting \(2+z+z^{-1}=\pm2i\) have distinct simple nonzero roots, so extension by the independent coordinate \(w\) leaves odd pole orders.
The integral is outside the rational field, whereas its square belongs to the field.
Thus the domain convention allows all iterated compositions in 2(b) without claiming a total expectation operation internal to the regular ring.

I checked the affiliated operations against [C836](../../claims/Yin_C_A0836_v1.md#inclusions) and [the finite-trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface).
A trace-preserving normal inclusion preserves spectral cuts and hence the measure limits, polar supports and inverses on them.
Column orthogonalization stays in the scalar regular ring even for zero residual columns.
The constructed \(B\) has \(FB\) equal to the column support, and left projection of \(B\) to the row support yields the unique supported inverse.
Consequently elimination over the diagonal regular ring gives the same projection in the ambient affiliated ring.
Projection of a system to visible coordinates is exact because it is the image of the visible map on the kernel projection.
The first coordinate map from a graph is onto, and every preimage gives the same second coordinate.
This proves regular recovery from the graph.
Conversely the equations for \(F^\dagger b\) enforce row support and the vanishing of the image component of \(Fz-b\).
Together with simple tensor expansion and reversal under adjoints this proves finiteness exactly for regular entries, including the division closure.
An infinite Fourier expansion alone would not force infinite cost.

### Cost, gain and the lower tests

Faithfulness and bimodularity identify \(P^+=s(E_NP)\) with the least projection over \(N\) containing the observed module.
For positive inputs the same containment tests use their supports.
Deleting \(k\) scalar constraints enlarges the observed graph into a module over the diagonal.
Subtracting the dimensions of the two kernels of the visible map gives (4), with a loss of at most \(k\) even if many hidden columns disappear under observation.
With \(\Gamma_T^+\) substituted in an observation, the map to \(\Gamma_T^+/\Gamma_T\) has exactly the old solution module as kernel.
Passing to visible coordinates can only reduce this increase.
The graph itself is allowed, proving the maximum formula for the gain.
For regular observations \(C=P\) attains \(d_{\rm alg}\), and every competing column image is contained in \(P\).
The two kernel equations give the two opposite inclusions because \(I-ZT\) fixes every kernel vector.
These arguments apply to every presentation of the endpoint, independently of the depth of the original word.

For (5) the enlarged graph projects onto the entire input.
The section from the relative inverse of this projection has diagonal coefficients, and its difference from \(T\) takes values in the vertical part of dimension at most \(k\).
The rank of a product through a rectangular inverse cannot exceed either internal dimension.
This verifies the separate bound even when direct terms in \(\Sigma\) are free.
The comparison counts scalar channels or internal dimensions as specified in the respective bounds.
It gives no lower bound for the number of inverse signs.

Coassociativity permits the trace of any chosen leg to be taken at a binary split.
The left and right Haar identities reduce it inductively to a scalar.
Thus the projection onto \(N\) kills every centered proper-coordinate summand, giving \(h\le e\), while Cauchy–Schwarz against the support gives \(e\le d\).
For a nonzero tensor product of projections the tower of expectations and the positive support test permit the first block to be replaced by its support before the next binary comparison.
Faithfulness keeps it nonzero, giving \(k\le d\) by (1), with truncation at one at every step.
Orthogonal final projections of the diagonal isometries then justify summation.
This recovers the binary scale of C935, since restriction to the group diagonal retains the pointwise product of Fourier coefficients without conjugation.

I checked the torsion-free implication in C935, including the rotation of the two independent Gaussian rows.
The projection convergence in tracial square norm and truncation of the independent row justify its multiplication in the limiting identity.
After the common cut, the diagonal multiplier of a kernel column is square summable, so its nonzero levels are finite and reduce the sample range.
A positive-probability vanishing of each fixed Gaussian coordinate forces zero variance, giving the deterministic reducing sets by countability.
An infinite stabilizer rules these levels out, and a trivial stabilizer gives full product support.
Restriction to the countable subgroup generated by the two identity columns preserves all traces.
For the opposite-center square, projection of a torsion element to the two base copies forces central representatives, whose two powers coincide only at equal exponents.
Opposite multipliers cancel on the paired diagonal.
A single twisted factor has no general group-like self-coproduct of this form.
The extra typed version requires the binary hypotheses at each split.
Neither the dimension estimate nor the Haar induction uses cocommutativity.

### Sharpness and the excluded collapses

The Blaschke factor \(f(w)\) is a bounded unitary and its series has constant coefficient \(-\alpha\).
When no nonzero power of \(w\) is diagonal, the expected graph block has eigenvalues \((1\pm\alpha)/2\).
Each block therefore adds exactly one unit of excess, attained by the single channel with free feedback in (6).
The row \([-T\ I]\) has relative inverse equal to half its adjoint and the full graph as kernel.
Passing between the two graphs needs only free equations.
The aligned list has both quantities zero.

For \(H=P_0\) the two maps from \(H\) into \((H\times H)^r\) are injective in each coordinate, and the second image meets the diagonal trivially.
Every proper marginal of either marked algebra is scalar trace, first on group words, then by normality.
The joint laws and the individual graph diagonal entries agree.
The gain difference is \(m\), with no bound on \(m\).
The comparison is on the embedded marked algebras, before adjoining any additional joint diagonal tests.
It rules out recovery from proper marginal data, individual spectral laws, a graph diagonal or uncoupled resolvents.
Restriction to the two factors makes every map of \(H\times H\) into the specified class trivial by C1359 v2.
No ordering, quotient reduction, tree construction of a lift or free subordination enters the comparison.

In the commuting model the \(4\cdot2^{r-2}=2^r\) monomials all satisfy the power condition.
After multiplication by their denominators the simultaneous specialization keeps \(\prod x_i,\prod y_i\) free through \(x_2,y_1\), also for \(r=2\).
Every proposed direct term has only diagonal denominators.
The resulting determinant is \((\alpha^{-1}-\alpha)^m\ne0\), certifying full rank over the rational field and almost everywhere on the torus.
Thus even with those direct terms the denominator cost matches the gain.

At scalar size the spare coordinate leaves all paired coordinates independent given their total product with the remaining legs.
The nonconstant graph slope gives a positive definite expectation of the graph projection.
Field elimination is legitimate inside measurable functions because every nonzero rational pivot is invertible almost everywhere.
In (7) the logarithmic derivatives of a simple channel involve only the \(x_i\) and \(z\).
An annihilating row over that field would give a nontrivial linear relation among the independent \(y_i\).
This gives the exact minimum \(\lfloor(r-1)/2\rfloor\) even after arbitrary rational recombination, while gain stays one.
These sharp examples have the Haar trace, a finite algebraic coproduct, the binary support bound and the full relative-inverse kernel simultaneously.
Consequently the obstruction persists in the cocommutative subclass.

### Discrimination by the same support interval

1. A faithful nonregular group-algebra trace gives \(0<|a|<1\) on some nonidentity \(u\).
   The mixed coefficient \(\bar a^{r-1}(1-|a|^2)\) is nonzero for every \(r\ge2\).
   The single-leg graph has zero top part and its expected centered part is nonzero, giving \(h>e\) for the one-member packing.
   The trace in C834 has a nonzero long alternating moment, the marking of C1330 has a letter of mean \(1/2\), and the two laws in C2277 respectively have an atom or a divergent logarithmic integral for \(1-g\).
   Faithfulness in each case is on the complex group algebra.
2. In the free-factor example of L169 the two copies share the base.
   A base projection has centered part in a single copy and is fixed by the diagonal expectation.
   The orthogonal complement of the constants and the centered single-copy spaces therefore gives \(h=1>d=p\).
   This tests the same balance estimate on the shared-base diagram, where no tensor independence is available.
3. In the order of L167, \(p=(1,0)\) belongs to the localization at powers of two.
   Every unital embedding of the complexification partitions four points into two nonempty cells.
   Thus the support of the expectation of \(p\otimes p\) has mass at most \(3/4<k=1\), independently of the congruences.
4. Subgroup averaging gives diagonal coefficient \(l^{-r}\) on each of \(l\) elements, hence \(d=1/l<k\).
   C1114 actually includes \(C_2\) lamps before embedding.
   The marked prime-order element of C2179 survives in the commutator copy of C2274, and both marked limits are torsion-free solvable.
   With \(r=l\) this gives a gap of \(1-1/l\).
   Squaring the two Fourier coefficient values \(1/3,-1/6\) in the \(S_3\) example gives support \(e_{\langle(12)\rangle}\) of trace \(1/2<2/3\), despite the vanishing four-factor defect.
   In the magic unitary, row orthogonality leaves only \(p\otimes p\) when the first factor is cut by \(p\), so the second cut by \(1-p\) vanishes.
   The missing diagonal projection has trace \(1/4\) by permutation symmetry, giving \(d\le3/4<1\).
5. In L168 the outer column is injective and the row is onto over the affiliated ring since \(a^2-1\) and \(a-1\) are invertible there.
   Placing \(t\) only in the first leg kills all its nonconstant frequencies under the diagonal expectation, whereas the kernel projection on the free letters remains diagonal.
   Hence the proposed proper subprojection has \(d=1>p+0\).
   The cost is that of the diagonal operator, with its true kernel of trace one.
   The regular graph chosen inside the kernel of the zero row gives the same strict failure \(2>1\) without any central measurable cut.
6. For the analytic tests I accept [KLM88, Theorem 1.4](../literature/KLM88/Yin_U001.md#klm88-u001) at the recorded publisher statement on p. 676.
   Each direct power is torsion-free elementary amenable and the coefficient field is \(\mathbb C\).
   The products of conjugate lattice polynomials are nonzero central denominators, invertible almost everywhere.
   The resulting domain is finite dimensional over the lattice field on the right, so injective left multiplications are onto.
   Closure under the involution and relative inverses identifies this division ring with the regular closure.
   A nonzero regular column in the graph would then express the observed multiplier as a quotient by its nonzero first entry, impossible for a nonzero element with a nonzero annihilator.
   This gives \(d_{\rm alg}=0<1\le d\) as well as infinite cost.
   It covers the proper measurable projections, the square-zero series and the two annihilating sign factors.
   For the Fox boundary the multipliers are the two disjoint smooth functions of L168.
   The trace-class solution itself acts on the Hilbert space and is not being inserted into the group algebra.

The lower tests estimate the same observed support that is bounded by the channel count.
In particular the scalar Kneser term controls mixed blocks in (8), and the Haar estimate controls the matrix blocks in (9).
The equality \(d=d_{\rm alg}\) and the maximal-kernel condition specify which observed directions count.
The strict failures above therefore test the main chain itself.
They do not give six failures of the last inequality considered in isolation.

### Downstream scope

For a projection the two scalar directions for the kernel and image in its graph are independent.
The invertible change of coordinates preserves the dimension of the least containing diagonal module because the inverse takes each such containment back to the original coordinates.
Hence the two excesses add.
The \(2^r\) scalar complementary blocks have full diagonal support and the sum of the traces of the kernel blocks is one.
The mixed blocks have full support by (1), and the sum of the two remaining lower bounds is strictly larger than one.
This gives (8) and its integer cost conclusion, with equality in cost for algebraic \(P\).
For a nonzero annihilating pair \(xy=0\) the projection \(I-x^\dagger x\) fixes \(y\) and is proper.
The square-zero case is included.
If there is no nontrivial scalar regular projection, each nonzero regular scalar has full left and right supports and hence an inverse in the regular ring.
The division closure is then an involution-stable division subring and so contains the regular closure by minimality.
This verifies the stated direction for the comparison with A0003.

For a nonconstant matrix projection, both complementary centered parts are nonzero.
The ratios defining \(\rho\) are strictly between zero and one.
The constant and fully centered terms in a tensor block factor separately, and \(\sum_\epsilon\prod_j t_{\epsilon_j}=n^r\).
This gives (9) with the summed trace and includes fractional matrix nullity as well as some integral cases.
These are unconditional estimates on the indicated tests, including the universal groups and the amenable class.
Existence or exclusion of the putative witnesses in A0001–A0004 remains open under this argument.

In (10) the squared norm is divided by the input column count.
The cosine comparison is valid on the rotated sector because its cosine is nonnegative for \(s-1\ge2\).
At \(s=2\) it is equality.
In C512 the alternating perturbations on an even cycle or between leaves preserve feasibility in both directions until another edge becomes integral.
The resulting convex combination of matchings consists of permutations when both vertex sums equal one.
Choosing phases on these permutations gives the lower comparison, and each summand in the tensor telescoping estimate has the original normalized norm.
The harmonic inequality for consecutive powers holds on the circle by the triangle inequality and extends to the disk.
For the scalar test \(z=\exp(4\pi i/(2p+1))\), \(p=s-1\), the two powers are conjugate phases with angles \(\pm2\pi/(2p+1)\).
The ratio is \(2\cos^2(\pi/(2p+1))\), tending to two.
One choice of permutations on generators yields all word bounds, with the factor \(1/2\) for normalized Hamming distance coming from the squared distance between distinct basis vectors.
This supplies presentation stability without asserting that hyperlinear approximants have either additional error bound.
The proof invokes no resolvent-tail implication or determinant-class conclusion, so the conditional arithmetic requirement is not triggered.

### Inputs and scope of reuse

I checked the selected proved decisions, the corresponding fixed findings, their independent relationships and their statement and argument bindings at the interfaces below.
I used [R893](Yin_R_A0893_v1.md#finding), [R1315](Yin_R_A1315_v1.md#finding) and [R2135](Yin_R_A2135_v1.md#c2166-v2-finding) for the group, presentation and opposite-center results.
For the presentation I checked the local injections, torsion and target argument in v2, including the use of the lower bound \(2\pi\) for circuit lengths recorded in R1315.
For the tracial examples I used [R788](Yin_R_A0788_v1.md#finding), [R1283](Yin_R_A1283_v1.md#finding) and [R2245](Yin_R_A2245_v1.md#finding).
For the torsion and analytic examples I used [R1068](Yin_R_A1068_v1.md#finding), [R2144](Yin_R_A2144_v1.md#finding), [R2242](Yin_R_A2242_v1.md#finding), [R2136](Yin_R_A2136_v1.md#c2172-v2-finding), [R723](Yin_R_A0723_v1.md#finding) and [R1088](Yin_R_A1088_v1.md#finding).
For C771 I also checked directly that the affine signs leave an odd square translation and move the Fourier support off itself.
For C1135 the two distinct nonidentity Klein classes generate the quotient, the squared lifts generate a finite-index lattice, and \(x=2\pi p\) there has sign twist supported on the complementary projection.
I also checked the coordinates of C776 against [R729](Yin_R_A0729_v1.md#finding) and the tracial inclusions of C836 against [R790](Yin_R_A0790_v1.md#finding).
The current arguments at these uses agree with the mathematics checked in those findings.
My conclusion for those interfaces does not require byte identity with the earlier working copies.
For C512 I checked [R455](Yin_R_A0455_v1.md#finding) and the finite proof directly.
The later selected decision supplies the Paffenholz attribution for which R455 had left a follow-up.

I found no missing substantive input at these uses.
I used the existing source inspections of the affiliated topology and KLM88, including the page check recorded in R1088.
I did not re-audit the original proofs of those established theorems or unrelated parts of the earlier project results.
The review covers the entire logical chain for the specified cost and gain.
It makes no assertion for other costs, arbitrary nonlinear observations at the same price or the positive alternatives in the contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [E0001 contract](../../tasks/Yin_T_E0001_v1.md#contract) | Entire original question, scope, six strict failures, non-collapse, downstream interfaces and completion by 2(b). |
| [Finding](#finding) | [E0007 statement](../../claims/Yin_C_E0007_v1.md#statement) | All definitions, quantifiers, domains, hypotheses, normalization and conclusions. |
| [Finding](#finding) | [E0007 argument](../../claims/Yin_C_E0007_v1.md#argument) | Whole argument through (1)–(10), sharp examples, strict failures and scope of the obstruction. |
| [Finding](#finding) | [C935](../../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Nonzero scalar inputs, Fourier support formula and all torsion-free groups. |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#decision-reviewed-local-development) | Nontrivial torsion-free group, quotient embeddings and triviality of maps to the stated class. |
| [Finding](#finding) | [C2166 v2](../../claims/Yin_C_A2166_v2.md#decision-reviewed-hopf-fiber-bridges) | Torsion-free square and the paired trace-preserving inclusion with opposite phases. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Faithfulness and a nonregular moment of the amalgam trace. |
| [Finding](#finding) | [C1330](../../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Injective group-algebra marking with a nonzero generator mean. |
| [Finding](#finding) | [C2277](../../claims/Yin_C_A2277_v1.md#decision-reviewed-diagonal-orders) | Faithful deformations and distinction from the regular law beyond the prescribed finite tests. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Involutions in the unconditional example and preservation by embedding. |
| [Finding](#finding) | [C2179](../../claims/Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Prime-order marked element and torsion-free solvable marked limit. |
| [Finding](#finding) | [C2274](../../claims/Yin_C_A2274_v1.md#decision-reviewed-uniform-walks) | Retention of prime torsion in two generators and convergence to the stated type of limit. |
| [Finding](#finding) | [C2172 v2](../../claims/Yin_C_A2172_v2.md#decision-reviewed-hopf-twopole-pencils) | The four-factor example and the proper Klein bottle projection. |
| [Finding](#finding) | [C771](../../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models) | Nonzero summable square-zero series and its torsion-free virtually abelian group. |
| [Finding](#finding) | [C1135](../../claims/Yin_C_A1135_v1.md#decision-reviewed-sign-model) | The two nonzero sign factors, their zero product and the group hypotheses. |
| [Finding](#finding) | [KLM88 U001](../literature/KLM88/Yin_U001.md#klm88-u001) | Theorem 1.4 for ordinary complex group rings of torsion-free virtually abelian direct powers, at statement level. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Finite bipartite fractional matching decomposition with unit row and column sums. |
| [Finding](#finding) | [C836 inclusions](../../claims/Yin_C_A0836_v1.md#inclusions) | Extension to affiliated operators and preservation of supports under normal tracial inclusions. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace and the measure continuity of the affiliated operations. |
| [Finding](#finding) | [C776 coordinates](../../claims/Yin_C_A0776_v1.md#the-fourteen-labels) | The torsion-free affine model and squares of lifts in the sign example. |
| [Finding](#finding) | [L167 order](../../ledger/Yin_L_A0167_v1.md#eulergausswitt-power-trace-congruences-on-torsion-free-group-matrices-and-an-explicit-commutative-lattice-barrier-to-idempotent-integrality) | The two-point order and its half-trace rational projection. |
| [Finding](#finding) | [L167 intertwining](../../ledger/Yin_L_A0167_v1.md#structural-blind-spots-of-bare-noncommutative-spaces-on-discrete-group-rings-and-quantitative-diagonal-intertwining-separation-of-soficity) | Two-factor normalization and generator stability comparison. |
| [Finding](#finding) | [L168 subprojection](../../ledger/Yin_L_A0168_v1.md#subprojection-inheritance) | The pencil, kernel and proper central cut. |
| [Finding](#finding) | [L168 boundary](../../ledger/Yin_L_A0168_v1.md#schwartz-rank-one-boundary) | Multipliers on disjoint arcs distinguished from the auxiliary operator. |
| [Finding](#finding) | [L169 shared base](../../ledger/Yin_L_A0169_v1.md#base-blindness-and-two-comultiplications) | Fixed base for the coaction and vanishing of the relative derivative there. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Group and matrix quantifiers and summed kernel dimension. |
| [Finding](#finding) | [A0002](../../tasks/Yin_T_A0002_v2.md#contract) | Scope of the finite zero-product test. |
| [Finding](#finding) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Comparison with the division closure question. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v2.md#contract) | Finitely presented restriction of the matrix problem. |
| [Finding](#finding) | [A0007](../../tasks/Yin_T_A0007_v4.md#contract) | Normalization of the presentation test and limits for the determinant question. |

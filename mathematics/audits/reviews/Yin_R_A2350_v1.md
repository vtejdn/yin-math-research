---
author: Yin
---
# Matrix probes, associative reconstruction and the scope of probe preservation

## Finding

On 2026-12-29T16:30 UTC I independently reviewed the full statement and argument of C2379 v2 for Yin.
I worked in an isolated agent context and took part in neither the original proof nor its revision.
I read the A0009 v6 contract, v2, the relevant v1 passages and the supporting mathematics and sources.
The revised proof itself credits an earlier reviewer for the example and estimate.
I received no earlier finding on this family and consulted no development discussion, draft or strategy.

The reviewed working copies of C2379 v2 and v1 had Git blob identifiers `14b69f0e87dfdbe06be76df77d76818b9b01bee9` and `714485eeed64f7dd626c072924f6142a0ad86ca6` respectively.
I used C1281 v2 at `6209622b99fc286dc26abfa07cc3237f79b8a1ff`, including the inequality in the proof of (18), and C2374 v1 at `fefdb776858e6e7915ae8d4c20144de7003c1ec2`.

**Verdict.** The proof establishes all of v2 for fixed \(n\ge2\) and nonempty \(K\), with nonzero unital complex \(C^*\)-algebras on the algebra side.
The final assertion after (5) in v1 fails if one adds product and involution preservation to probe preservation and expects to obtain *all* unital \(*\)-homomorphisms for arbitrary families in (1).
The distinction matters already for an automorphism of one object.
This review covers the matrix and Bloch specialization in the contract, leaving the full reconstruction chain outside its scope.

### From the envelope to the algebra

Separation of the compact convex evaluation image tests a putative extra state by a single real affine function.
The converse pullback uses the affine representation in C1281 v2, Theorem 1, applied to \(M_n\).
States span its dual, so the two pointwise topologies agree.
Real and imaginary parts give the factor \(2\) in the uniform bound, and the linearity, unit and positivity conditions are closed in the product of the resulting compact balls.

The isometries parametrizing the corners form a compact set.
Extending the coefficients by zero and filling the complementary projection with a constant proves matrix convexity of the corners.
Composing the rectangular coefficients with the corner isometries lifts their normalized sums.
The span of \(v,\Phi(a)v\), enlarged to dimension two if necessary, retains the full squared norm on \(v\).
Together with the compression inequality this gives the same majorants and norm in both sizes.

I checked the application of C2374, including the passage from a least affine majorant to equality at each first state.
Compression of two maximizing columns gives concavity, compactness gives upper semicontinuity and separation of the truncated hypograph gives the pointwise infimum.
The norming point identity cancels the three increments of the even second difference field.
Its linear growth and local Lipschitz bounds give a reversible flow.
For a difference of trajectories \(w\), the derivative \(\dot w(t)\) vanishes at every point maximizing \(|w(t)|\).
Compactness therefore gives a uniform \(o(1)\) bound for \(\dot w(t)\) at maximizers of \(|w(t+h)|\) as \(h\to0\), so the distance has derivative zero.
The resulting isometries preserve midpoints by reflection, so the even field is constant.
The real and imaginary second differences then give the mixed bilinear term and continuous complex polarization in the indicated order.

For \(y(b):=x(a^*ba)\), associativity makes \(y\) positive on squares and continuity bounds its dual norm before submultiplicativity is available.
Repeated Cauchy–Schwarz contributes precisely \(y(1)^{2^m-1}\), since each new squaring doubles the old exponent and adds one.
If \(y(1)=0\), the first step already gives zero.
Otherwise the dyadic norm identity for selfadjoint powers permits taking roots and then testing \(b=c^*c\).
The supremum of the resulting bounds for \(x((ca)^*ca)\) over \(x\) gives the product bound by (18).
Completeness follows from (14), and scaling pointwise positive functions to contractions identifies positivity in both directions by the selfadjoint norm test.
This recovers exactly the given states and the upper bound in (1).

### Why the lower endpoint is forced

For an irreducible representation, the projection onto the closure of a finite tuple orbit has scalar blocks and hence commutes with every amplification \(I\otimes D\).
The tuple itself lies in the orbit, which proves simultaneous approximation.
Weak symmetrization and separation of convex sets on the finite tuple give the selfadjoint approximants.
For \(s=\pm1\), the error after applying \(2t/(1+t^2)\) is \((t-s)^2/(1+t^2)\le2|t-s|\).
Functional calculus on the two eigenvectors therefore gives contractions approaching the swap on the required pair.
The factor one in v1 fails for \(s=1,\ t=-1/2\), where the error is \(9/5>3/2\).

The maximizing first column and a phase choice force its off-diagonal entry to tend to one.
Contractivity of the second column then forces the remaining diagonal entry to tend to zero.
For every unit \(z\), scalar Cauchy–Schwarz gives
\[
 |z^*D_j(h_j,c_j)z|\le
 \|I_2-\Phi_j(h_j)^2\|^{1/2}\|c_j\|.
\]
This covers both \(c_j=b\) and \(c_j=bh_j\), and polarization in \(z\) gives matrix norm convergence.
Thus on a single pointwise convergent subnet one obtains the two off-diagonal entries from the first state on \(bh_j,h_jb\) and the last diagonal from \(h_jbh_j\).
This use of the Schwarz condition requires no block positivity of the defect.

With the inner product linear in the second variable, (6) reads the \(ij\) entry divided by \(m\) on \(E_{ij}\otimes a\).
Matrix units in the cyclic representation give (7) with the factor \(\sqrt m\).
Domination of a state gives a bounded positive form on the cyclic subspace, whose representing contraction commutes with the representation.
A nonscalar reducing projection conversely gives a nonproportional summand by cyclicity.
Commuting with the matrix units forces each operator in the amplified commutant to be \(I_m\otimes D\), so purity tests irreducibility of the representation in (7).
Krein–Milman provides a net of finite convex combinations of pure states converging to (6), with scalar marginal tending to \(I_m/m\).
After factoring through the range of \(T\), padding by states and absorbing the weights, the sum of coefficient squares tends to \(I_m\).
Right normalization by its inverse square root preserves each pointwise limit.
For \(m=k=2\) the rank-one terms come from constants and the rank-two terms from the swap argument.
This proves the lower inclusion, including in the absence of irreducibles of dimension two or more.

### Converse, threshold and separation

Schwarz maps are positive, and compression of direct sums preserves the inequality.
Each \(\mathcal H_{n,k}\) is closed under matrix combinations by multiplication of coefficients and passage to the pointwise closure, and padding realizes each generating probe as a corner.
Thus (1) admits the original square and tests every competing majorant on all standard two-dimensional probes.
The matching norm follows by the same corner test and Schwarz, and the four phases retain \(ab\) in that order.

For (4) the normalization argument works at \(m=n\) under the dimension bound, while \(k=n\) requires only the identity coefficient.
When \(k<n\), compression of a larger irreducible representation to \(m=k+1\) vectors gives a pure state by cyclicity of a nonzero vector in the amplification.
Padding to \(n\) and compressing back would approximate this state by convex combinations of states with scalar densities \((W^*W)^{\mathsf T}/\operatorname{Tr}(W^*W)\), omitting zero terms.
The weights are \(\operatorname{Tr}(W^*W)/m\).
Apply Milman's converse to the closed convex hull of the rank-bounded states inside the compact state space.
The proposed pure state remains extreme in this hull, and the generating set is closed since all minors of order \(k+1\) vanish.
The pure state's full-rank marginal gives the contradiction, also for \(k=1\).
Taking \(A=M_n\) shows that the required generating size can grow without bound.

For a commutative domain the partition of unity argument gives complete positivity at every fixed amplification and all irreducibles have dimension one.
Otherwise a pure state is nonzero on \(c^*c\) for some commutator \(c\), so its irreducible representation has dimension at least two.
For the map \(R\) of v2, subtracting the scalar part leaves a traceless \(d\) with Schwarz defect
\[
 \tfrac14\bigl(\operatorname{Tr}(d^*d)I_2-(dd^*)^{\mathsf T}\bigr)
       +\tfrac12(d^*d)^{\mathsf T}\ge0 .
\]
The two Gram inputs approximating \(E_{11},E_{12}\) need control only on the chosen vectors, since the compressed products are inner products of their images.
The limiting antisymmetric eigenvalue is \(1/4-1/2=-1/4\), so finite approximants already violate positivity.
Padding retains the violation.
The compact convex interpolations are nested, and the maximum of a separating real functional increases affinely with strictly positive slope.

### Arrows and the v1 conclusion

The matrix-target test follows by compressing the first tensor factor of each test vector to its at most \(k\) component directions and padding smaller sizes.
It gives complete positivity of \(\Psi h\) from \(k\)-positivity.
Conversely the padded \(k\)-corners and a faithful representation test every tuple of \(k\) vectors.
Schwarz maps compose by positivity, and in the converse test two directions retain the whole norm of \(h(a)\xi\) in that representation.
These tests give (5) in both directions, including the positive-map test at \(k=1\), which by itself gives no general reconstruction assertion.
State precomposition reverses composition, and affine pullback is its inverse by evaluation and separation.
At \(n=k=2\) this identifies the least family with the standard Bloch family and recovers precisely the complex-linear \(2\)-positive arrows.
Applying transpose entrywise to the positive block matrix \((E_{ij})\) gives the flip with eigenvalue \(-1\), excluding reversed orientation on \(M_2\).
For all families in (1), preservation of \(Q\) among continuous affine maps is equivalent by polarization to multiplicativity, with the adjoint already preserved.
For a common rule in (5), complete positivity of a unital \(*\)-homomorphism and equality on squares give probe preservation.

The last step of v1 proves the polarization equivalence.
It supplies no implication from multiplicativity to probe inclusion for arbitrary choices.
On \(M_2\oplus M_2\) the Schwarz family with completely positive restriction to the first summand is closed under the required operations and contains every unital completely positive map.
The probe \(R\) on the second summand has zero first restriction, whereas after interchange that restriction fails the Gram test above.
Hence the v1 conclusion holds among all continuous affine state maps if only the algebraic test is intended, and fails as a characterization of all homomorphisms among probe-preserving arrows.
Version 2 distinguishes these assertions.

For independent choices it suffices and is necessary to test the greatest family on \(B\) against the least on \(A\).
The range is closed and unital.
If it is commutative, the endpoints coincide there, and (5) applies to \(h\) viewed as a map onto its range.
For a noncommutative range, state extension from \(M_2(h(A))\) preserves the marginal on the common scalar matrix subalgebra.
Formula (7) thus extends the unital completely positive compression before applying \(R\).
Lifting the two Gram inputs along the surjection onto the range preserves the violation in the first two coordinates at every \(n\).
This establishes the universal quantifier in v2.

### Source scope

I accepted the foundational topology and functional analysis at statement and applicability depth using the indicated source records.
I also checked Conway's passages on compact convex hulls, closed range, cyclic and faithful representations, states and extension, and the indicated passages of Paulsen, Arveson, Xhabli and Kiri in the retained originals.
The matrix normalization agrees with Paulsen, including the scalar marginal condition, and the domination argument is the scalar case of Arveson's result.
Kaplansky density and these comparisons have direct local arguments where needed.
Xhabli's cone permits unnormalized completely positive blocks.
Kiri's abstract uses an upper bound and the definition on p. 9 uses the smallest bound.
The coordinate rows for the scalar algebra are surjective, so its unique probe at each size above one is a proper combination from size one.
This verifies the objection to reading minimality into Proposition 3.1 and leaves the upper-bound comparison intact.
I found no missing mathematical premise or direct source mismatch in v2.
I did not audit the original external proofs or verify historical priority, including earlier bibliographic comparisons in C1281.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2379 v2 statement](../../claims/Yin_C_A2379_v2.md#statement) | All hypotheses and conclusions, including (1)–(5), arbitrary choices and the commutative range criterion. |
| [Finding](#finding) | [C2379 v2 argument](../../claims/Yin_C_A2379_v2.md#argument) | Entire proof, estimates, examples, category tests, dependencies and literature comparisons. |
| [Finding](#finding) | [C2379 v1 statement](../../claims/Yin_C_A2379_v1.md#statement) | Families in (1) and the final assertion after (5), refuted for the reading that requires probe inclusion for all homomorphisms. |
| [Finding](#finding) | [C2379 v1 argument](../../claims/Yin_C_A2379_v1.md#argument) | Testing arrows through its final polarization step, the missing reverse implication for arbitrary choices and the scalar estimate at the swap only. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Criterion 3 at the matrix and Bloch specialization, including orientation and both arrow classes. |
| [Finding](#finding) | [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Definition 1, Proposition 2 (14), (17)–(18), affine realization and standard Bloch tests of Theorems 1–2 and Proposition 3(2c). |
| [Finding](#finding) | [C2374 v1](../../claims/Yin_C_A2374_v1.md#decision-reviewed-automatic-bilinearity) | Fibre contact, continuous bilinearity and the associated norm identities. |
| [Finding](#finding) | [C2357 v1](../../claims/Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Equivalence of complete positivity and target-size positivity and the two Bloch arrow tests. |
| [Finding](#finding) | [C2353 v1](../../claims/Yin_C_A2353_v1.md#the-normalized-subset-reads-exactly-the-matrix-maps) | Scalar compression with equal isometries used for the matrix-target test. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | IV.3.9, V.1.3, V.7.4 and V.7.8, VIII.1–3, VIII.4.8, VIII.5.11–12 and VIII.5.14–17 for separation, compact state spaces, calculus, range and representations. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Compact Hausdorff spaces, finite partitions of unity and product compactness, Theorems 32.3, 36.1 and 37.3. |
| [Finding](#finding) | [AP18](../literature/AP18/Yin_U001.md#ap18-u001) | Selfadjoint unit ball approximation in Theorem 2.3.1 for comparison. |
| [Finding](#finding) | [Pau02](../literature/Pau02/readme.md#yin) | Theorem 3.11 and pp. 73–75, especially Theorems 6.1–6.2 and the scalar marginal. |
| [Finding](#finding) | [Arv69](../../literature/pdf/Arv69.pdf#page=19) | Theorem 1.4.2 and Corollary 1.4.3, printed pp. 159–161, scalar domination and purity. |
| [Finding](#finding) | [Xha11](../literature/Xha11/readme.md#yin) | arXiv v1, Definition 5.5 and Theorem 5.7 on pp. 21–22, comparison with the dual cones. |
| [Finding](#finding) | [Kir23](../literature/Kir23/readme.md#yin) | arXiv v1, abstract, Definitions 1.4 and 1.11, pp. 9–10 including Propositions 3.1 and 3.4, dimension and generation conventions. |
| [Finding](#finding) | [Nic13b](../literature/Nic13b/readme.md#yin) | Reflection argument used in C2374 for the flow isometries. |

---
author: Yin
---

# Independent review of associative matrix probe families

## Finding

At 2026-12-29T16:20 UTC I independently reviewed the full statement and argument of [C2379 v1](../../claims/Yin_C_A2379_v1.md#statement), working file with Git blob ID `714485eeed64f7dd626c072924f6142a0ad86ca6`.
I was the reviewing agent in a separate context outside proof development.
I received the fixed Claim, the matrix and Bloch scope of [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) and the necessary inputs, with no development discussion, author defense or prior verdict on the Claim.
This initial review covers that specialization only.

**Verdict.** The interval classification, the generation criterion (4) and both equivalences (5) are sound, subject to a local constant correction in the proof of the lower inclusion.
The final sentence about homomorphisms fails if it requires every unital \(*\)-homomorphism to preserve arbitrary chosen families in (1).
I cannot endorse the whole statement at that scope.

### The two qualifications

In the swap approximation the displayed scalar bound fails for the minus sign at \(t=-1/2\), where \(9/5>3/2\).
For \(s=\pm1\) the exact error is
\[
 \left|\frac{2t}{1+t^2}-s\right|=\frac{|t-s|^2}{1+t^2}\le 2|t-s|.
\]
The last inequality follows from \(1+|t|\le 2(1+t^2)\).
Squaring and applying functional calculus to \(v+s w\) gives the needed convergence with this absolute constant, even for unbounded norms of the selfadjoint approximants.
No subsequent estimate requires constant one.

For the arrow issue take \(n=2\), \(A=M_2\oplus M_2\) and let \(\mathcal F\) consist of the unital Schwarz maps whose restrictions to the first summand are completely positive.
This is pointwise closed, contains all unital completely positive maps and is stable under the prescribed combinations since the restriction condition survives each combination.
It satisfies (1) and recovers the original algebra.
With \(R\) as in C2379, the probe \((a,b)\mapsto R(b)\) belongs to \(\mathcal F\), since its first restriction vanishes.
Precomposition by the summand interchange gives \((a,b)\mapsto R(a)\), outside \(\mathcal F\) by the negative flip eigenvalue.
Thus even an automorphism preserving the recovered product, involution and \(Q\) can fail the probe inclusion for a single fixed family.
For arbitrary choices of families, preservation of \(Q\) alone characterizes the homomorphisms among continuous affine state maps by polarization.
If probe preservation is also required, this selects precisely the homomorphisms satisfying that extra inclusion.
For either choice in (5) used consistently on both objects, every unital \(*\)-homomorphism passes the inclusion, since it is completely positive and preserves squares.
The saturation hypothesis in C1281 v2, Theorem 2(2), cannot be assumed for the arbitrary families.

### Reconstruction and contact

Point evaluation identifies \(K\) with all positive unital functionals by real separation, since continuous affine functions separate its points and positivity bounds every real value by its pointwise extrema.
Finite spanning sets of matrix states give the inverse topology for pullbacks.
The product of the closed coordinate balls is compact, and the isometries parametrizing each corner form a compact space.
For a combination of \(j\)-corners the extended coefficients have squares summing to the first \(j\)-coordinate projection, so the complementary projection with a constant probe completes the lift.
Conversely isometric inclusion after each coefficient in (2) preserves the normalization.
Testing the span of \(v,\Phi(a)v\), enlarged to dimension two if necessary, preserves the full column norm and hence both the majorants and the norm.

These facts give exactly the closure and envelope hypotheses of C2374.
I checked the concavity and separation argument for contact, the isometric flow argument for real directions and the separate midpoint identities giving the mixed quadratic terms.
In particular compactness controls the derivative uniformly at near-maximizers without any metrizability assumption on \(K\).
The involution, unit, completeness and square identity now follow from C1281 v2, Proposition 2.
For \(y(b)=x(a^*ba)\), associativity gives positivity on squares and continuity gives a finite dual norm.
Each Cauchy–Schwarz iteration contributes the factor \(y(1)\) before squaring again, giving exponent \(2^m-1\).
The square identity controls the powers without using submultiplicativity.
When \(y(1)=0\) the first inequality suffices, and otherwise taking roots gives the bound with factor \(y(1)\).
The supremum over evaluations at \(b=c^*c\) then yields the product bound.
Scaling the real unit interval test identifies the entire positive cone, giving the state space and the Schwarz upper inclusion.

Irreducibility makes the reducing projection for a finite tuple a matrix of scalar multiples of the identity.
Its range therefore contains the tuple obtained by applying any one bounded operator to all the vectors.
Weak symmetrization followed by convex separation works in the real Hilbert space of tuples.
The corrected scalar estimate then gives contractions in the original algebra.
At the maximizing first state a diagonal unitary fixes the phase, and contractivity of the second column forces the last diagonal entry to zero in the limit.
For each fixed \(z\), scalar Cauchy–Schwarz bounds the mixed defect against any bounded sequence \(b_j\) by
\[
 |z^*D_j(h_j,b_j)z|^2
 \le (z^*D_j(h_j,h_j)z)\,\|z\|^2\sup_i\|b_i\|^2.
\]
Polarization in the two coordinates controls even the non-Hermitian mixed matrix.
This justifies the moving input \(b h_j\) as well as fixed inputs.
Along a single pointwise convergent subnet the first diagonal entries for \(b h_j,h_j b,h_j b h_j\) recover the \(12,21,22\) entries respectively, without assuming convergence of the probes on varying arguments.

### Matrix states, generation and arrows

With the inner product linear in the second variable, (6) evaluates the amplified map at \(m^{-1/2}\sum_i e_i\otimes e_i\).
The matrix units in the cyclic representation give (7) with \(T e_i=\sqrt m\,\xi_i\) and scalar density \((T^*T)^{\mathsf T}/m\).
The dominated form is well defined by Cauchy–Schwarz and its representing contraction commutes with the cyclic action by moving a factor across the form.
Conversely a commuting projection acting as a scalar in all cyclic matrix coefficients is scalar.
Purity is therefore equivalent to irreducibility, which is unchanged by the matrix amplification.

Krein–Milman gives a net of finite convex combinations of pure states whose individual marginals need not be the required one.
The associated maps take the unit to matrices \(P\) tending to \(I_m\) in norm, so conjugation by \(P^{-1/2}\) on a tail preserves the pointwise limit.
Absorbing weights into the coefficients and padding smaller ranks yields all unital completely positive maps of size two in the corner family and gives generation at size \(n\) under the dimension bound.
Conversely the lower endpoint supplies all size-two tests by padding, while the Schwarz upper endpoint makes \(a^*a\) admissible.
Theorem 1 of C1281 v2 then recovers the exact majorant, product and norm.

For \(k<n\), compression to \(k+1\) orthonormal vectors in an irreducible representation of dimension at least \(k+1\) gives a pure state of \(M_{k+1}(A)\).
It remains extreme in any convex subset containing it.
Padding and compressing back would place this state in the closed convex hull of states with marginal rank at most \(k\), since each nonzero summand has mass \(\operatorname{Tr}(W_j^*W_j)/(k+1)\) and its normalized marginal has the rank of \(W_j\).
The hull is compact inside the full state space and the marginal rank bound is closed, so Milman's converse would impose the same bound on the pure state.
Its marginal has rank \(k+1\), proving necessity even for infinite-dimensional representations.
The case \(k=n\) follows by the identity coefficient, and \(k=1\) gives the commutative threshold.

For commutative \(A\) the partition of unity approximation works at each finite amplification.
Otherwise a pure state detects \(c^*c\) for a nonzero commutator \(c\), yielding a representation of dimension at least two.
The matrix entries of the compressed products \(a_i^*a_j\) are inner products of the approximating vectors, so their convergence needs no uniform bound on the \(a_i\).
The Schwarz defect of \(R\) on a traceless \(B\) is positive since \(\operatorname{Tr}(B^*B)I\ge (BB^*)^{\mathsf T}\), while its Choi matrix has antisymmetric eigenvalue \(-1/4\).
Padding preserves this obstruction.
Convexity gives nesting of the interpolated families, and the maximum of a separating linear functional interpolates strictly between its endpoint maxima.

For (5), \(k\)-positivity into \(M_k\) suffices because each vector testing any larger amplification uses at most \(k\) dimensions of the first factor.
Padding and compressing give the converse by testing arbitrary \(k\)-tuples in a faithful representation.
For the Schwarz test the span of \(\xi,\pi(h(a))\xi\) retains the full squared norm, and composition preserves the inequality by positivity.
The continuous affine correspondence follows from evaluation and pullback, with composition reversed.

### Sources and limits

I checked the cited applications of Conway's separation, compact convexity, functional calculus, state and representation results and the compactness and partition of unity inputs in Munkres at statement and hypothesis depth.
I also checked the following attributions for arguments given locally.
Paulsen, Theorems 3.11 and 6.1 and the formulas on pp. 73–75, cover positive maps from \(C(X)\), the target-size test and the precise scalar marginal.
The scalar case of [Arveson, Theorem 1.4.2 and Corollary 1.4.3, pp. 159–161](../../literature/pdf/Arv69.pdf#page=19), applied to \(M_m(A)\), gives the dominated functional and pure state criteria.
The selfadjoint unit ball assertion of AP18, Theorem 2.3.1, matches the swap approximation in the represented algebra.
I did not audit the original external proofs.

Xhabli's Definition 5.5 uses completely positive diagonal blocks before any unital normalization.
Kiri's arXiv v1 abstract uses an upper bound, while p. 9 immediately before Proposition 3.1 requires the smallest integer.
The proof gives the upper bound, and the coordinate rows for the scalar algebra are surjective in Definition 1.4, excluding matrix extremality above size one by Definition 1.11.
Thus the right side at \(N=2\) cannot certify the least index.
Proposition 3.4 uses the closed matrix convex hull of the single level.
Neither comparison supplies a premise of (4).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2379_v1.md#statement) | All hypotheses and conclusions, including the failed unrestricted homomorphism interpretation after (5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2379_v1.md#argument) | Entire proof and comparisons, including the false constant in the swap estimate and the scope of the final polarization argument. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Matrix and Bloch specialization of the analytic module only, excluding Task completion. |
| [Finding](#finding) | [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Proposition 2, Theorems 1 and 2 at their respective saturation hypotheses and Proposition 3 part 2(c). |
| [Finding](#finding) | [C2374](../../claims/Yin_C_A2374_v1.md#decision-reviewed-automatic-bilinearity) | Fibre maxima and automatic continuous bilinearity at the compressed level. |
| [Finding](#finding) | [C2357](../../claims/Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Matrix-target positivity test and identification of the standard Bloch family. |
| [Finding](#finding) | [C2353](../../claims/Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Scalar compression argument underlying the target-size test. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | IV.3.9, V.1.3, V.7.4 and V.7.8, VIII.1–5 for separation, compact convexity, order, states, GNS and faithful representations. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Theorems 32.3, 36.1 and 37.3 on compact Hausdorff spaces, finite partitions of unity and product compactness. |
| [Finding](#finding) | [Pau02](../literature/Pau02/readme.md#yin) | Theorems 3.11 and 6.1 and the matrix functional normalization, for attribution. |
| [Finding](#finding) | [AP18](../literature/AP18/Yin_U001.md#ap18-u001) | Theorem 2.3.1, selfadjoint Kaplansky density comparison. |
| [Finding](#finding) | [Xha11](../literature/Xha11/readme.md#yin) | arXiv v1, Definition 5.5 and Theorem 5.7 on dual cones. |
| [Finding](#finding) | [Kir23](../literature/Kir23/readme.md#yin) | arXiv v1 abstract, Definitions 1.4, 1.11 and 3.2 and Propositions 3.1 and 3.4 on bounds and generation. |

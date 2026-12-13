---
author: Yin
---

# Independent review of uniform logarithmic bounds on locally indicable groups

## Finding

At 2026-12-13T23:34 UTC I independently reviewed for Yin the [C514 candidate](../../claims/Yin_C_A0514_v1.md#decision-initial) of 2026-12-13T23:29 UTC.
The unfiltered file had Git blob hash `7504160ee2b88ce6518a4e07ba63f51642a2f015`.
I worked in a separate agent context and took no part in developing the argument.
I received the candidate locator and review instructions without the proposer's discussion, defenses or prior conclusions on C514.
I formed my findings from the candidate, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the reviews of the earlier arguments.
I checked the interfaces of [C513](../../claims/Yin_C_A0513_v1.md#argument) in its unfiltered blob `2cd9fb19ecae5adc504e29f2830b4a0edb528339` and used [R456](Yin_R_A0456_v1.md#finding) for the unchanged underlying proof.

**Verdict.** The whole argument establishes all three parts at the stated source scope.
The complex template bound and the computable integral bound extend to groups with a locally indicable subgroup of bounded index.
The finite word tests for ranks and rational expressions concern locally indicable markings themselves.
The result leaves the unrestricted and general torsion-free lower-bound questions open.

### Effective rank and equality tests

For a tuple of length \(d\) the exponent vectors of its relations present the abelianization as a quotient of \(\mathbb Z^d\).
If their rational span is proper, an integer functional annihilating the span can be chosen primitive and gives a cyclic quotient.
If the span is full and the subgroup is nontrivial, \(d\) independent relation vectors and one nontrivial tuple entry witness failure of local indicability.
The test for the nontrivial entry leaves the trivial subgroup admissible.
All witnesses use finitely many marking coordinates.

The expression quotient is generated as a division ring by its group-ring image, since inverse-or-zero returns either an inverse or the constant zero.
Its matrix rank is therefore a division rank on \(kG\).
For \(D\) above the square of the formal coefficient norm, powers of \(I-A^*A/D\) decrease to the kernel projection in the strong topology.
Taking their summed traces gives the nullity limit of C447, so imposing the lower bounds on the division rank for every power imposes domination on **every** group-ring matrix.
Each violation has a finite witness, enumerable over \(\mathbb Q\).

JZLA20, Corollary 6.3, gives the Hughes-free epic division ring for this \(k\) and locally indicable \(G\).
Its division closure in the complex regular envelope agrees with the actual one by Lemma 4.5.
Invertible row and column transformations preserve affiliated rank, so its rank equals the regular rank.
This also agrees with the right multiplication convention, since basis inversion gives group inversion and transposition, preserving rank by complex conjugation and polar decomposition.
Theorem 8.1 gives equality for the competing rank already known to dominate this one.
No comparison with an incomparable rank is required.

Testing inversions from the inside out replaces exactly the zero-input operations by zero.
For the remaining operations the Schur pivot is invertible in both rings, so subtracting its size from the full block rank gives the rank of the expression, including a difference testing equality.
Thus each marked group has precisely one table.
The two compact projections for opposite answers are disjoint and cover the marked space.
Finitely many word coordinates separate them by compactness.
For each trial window and pattern, detecting inconsistency of either answer is sufficient, even if the pattern itself is impossible.
Dovetailing the finite cylinder covers therefore computes a decision table.
This reasoning and the finite branching of elimination require no logarithmic estimate.

### Leading terms and all inverse inputs

The cyclic fraction embedding of C513 applies also over \(\mathbb C\), where \(t\mapsto st\) respects the skew relation and preserves nonzero Laurent polynomials.
The inverse substitution extends to the same fractions.
All nonzero elements at every such scale have finite ordinary logarithm by C513, including for \(s\) outside the original coefficient field.
For a polynomial with nonzero constant \(b_0\), C513 (2) gives the lower bound \(\ell_J(b_0)\) at each scale.
The single multiplier \(C=(I+\sum_j b_jb_j^*)^{-1/2}\) makes \(Cb_j\) bounded and has finite logarithm since the sum has integrable positive logarithm.
The multiplied polynomial tends in norm to \(Cb_0\).
Upper semicontinuity by regularization and cancellation of \(\ell_J(C)\) give the reverse limit bound.
A right power of \(t\) adds its exponent times \(\log s\).
For \(Q^{-1}P\) the two finite asymptotics subtract, with leading monomial \((\operatorname{in}_\chi Q)^{-1}\operatorname{in}_\chi P\) in that order.
This verifies (3).

In the Schur recursion the logarithm of the pivot alone is the sum over all inverse inputs strictly within the expression, counting each occurrence.
Identity pivots contribute zero, and block diagonal or triangular pivots add the two prior contributions.
At an inversion the new pivot is the old full matrix, whose elimination adds precisely the logarithm of the nonzero input to the old pivot contribution.
Only the full matrices at the inversions and the final root need to be invertible.
This covers a vanishing intermediate sum outside those positions.
The shears and their inverses lie in the logarithmic ring by C513 and have zero logarithm by sign conjugation.
Applying the same identities after scaling gives (5) with the summed matrix trace.

On each annulus the bounded holomorphic Laurent matrix \(W(z)\) gives \(Y=W(z)/\sqrt{\epsilon}\).
The mixed derivative of \(\operatorname{tr}\log(I+YY^*)\) is the trace of \(BB^*\) for
\[
 B=(I+YY^*)^{-1/2}Y'(I+Y^*Y)^{-1/2}
\]
by the local calculation in C468.
For \(W\) of size \(m\), adding \(m\log\epsilon\) to the traced logarithm and dividing by two gives \(\tfrac12\operatorname{tr}\log(\epsilon I+WW^*)\).
The character action makes this regularization radial, so comparison with the harmonic interpolant gives convexity in \(\log|z|\).
As \(\epsilon\downarrow0\) the pointwise decreasing limit remains finite and convex.
After subtracting the affine asymptote supplied by (3) and (5), the left limit is zero.
Each secant slope is nonnegative by comparison with slopes from points tending to \(-\infty\).
At \(s=1\) the lower bound on the full logarithm thus loses only \(\ell_H(L)\) when passing to \(b\).
The operator norm of \(L\) is bounded by the sum of its absolute formal coefficients, giving the stated integer upper bound on this loss.
In particular (4) uses no uniform control of the errors in (3).

### Ordered images and strict descent

The zero signs form a subgroup of the exponent lattice, and adding a zero-sign vector preserves each sign.
The quotient order is total and translation invariant, and the relation tests make the quotient map factor through \(H\).
The nonzero-letter condition is clopen for the fixed tuple.
The resulting compact fiber has a cyclic member whenever \(H\ne1\).
Each ordered image is torsion-free, hence free abelian of positive finite rank \(a\) by Hun74, Theorem II.2.1.

For coefficients on the left, multiplying by \((I+\sum_i d_i d_i^*)^{-1/2}\) on the left clears them into bounded operators.
Disjoint cosets then give independence as in C158.
Right multiplication by a fixed nonzero sum is injective and left \(D_J\)-linear, and all products of basis terms have the sum of their degrees even if the quotient has no group section.
Since \(2m^a>(m+C)^a\) eventually, the two image spaces intersect nontrivially.
Common left multiples allow addition and multiplication of left fractions, and inversion exchanges the numerator and denominator.
They thus exhaust \(D_H\), justifying (6).

A minimal convex combination of the finitely many positive differences giving zero would have rational weights by affine independence.
After clearing denominators the resulting positive sum cannot be zero.
For the closest point \(p\) of the nonempty convex hull to zero, each difference \(d\) satisfies \(\langle p,d\rangle\ge\|p\|^2>0\).
A rational perturbation and primitive rescaling give one cyclic quotient for the whole finite list, with any primitive coordinate sufficient for an empty list.
Its kernel contains \(J\), so the coefficient expressions stay in the kernel division ring.
The strict comparisons within each sum make (7) the actual leading term simultaneously for every occurrence.

Stripping the right unit preserves minimal complexity by translating back.
For the image \(H\) of its source the primitive expression belongs to \(\operatorname{Rat}(k^\times H)\), giving equality of the two minima in \(H\) and \(G\).
If a formally nonempty subtree evaluates to zero, follow it to the first nonzero ancestor.
That ancestor must be a sum, where deletion strictly decreases the tree.
All other formal factors remain nonempty, so Lemma 4.1 propagates strictness through products and sums, and adjoining two roots preserves strictness at a rational operation.
This contradicts minimality and verifies that the chosen inversions are actual.
If the source projects trivially, the normalized expression is a scalar, giving the leaf.

For the comparison quotient with kernel \(K\), Proposition 5.1 applies over the regular coefficient ring \(D_K\) in its skew Laurent series division ring.
The embedded \(D_H\) is a division ring, so the lower-complexity invertibility hypothesis holds.
Equality for an output term would put every minimizing expression in \(\operatorname{Rat}(k^\times K)t^j\), forcing the chosen source into \(k^\times K\) by Theorem 4.4(iii).
This contradicts its projection onto \(H\).
For each inverse input \(c\), Lemma 4.3 already gives strict growth at the enclosing inversion and no subsequent decrease, so
\[
 T_G(z_c)\le T_H(z_c)\le T_H(c)<T_G(a).
\]
All comparisons concern the original marking alone.

### Uniformity, search and matrix estimates

The child bounds hold on clopen neighborhoods in the original marked space with its equality table.
Intersecting their inverse images with the finitely many conditions in (6) and (7) gives the required pair neighborhoods.
For every cyclic pair there, the zero signs and strict comparisons certify exactly the leading terms used in (4), yielding (8) after multiplication by the right unit.
No constancy of the kernel or of the minimum tree on the neighborhood is needed.
Finitely many neighborhoods cover the central fiber, and the uncovered compact set has closed projection missing its center.
Shrinking to a clopen neighborhood disjoint from that projection preserves a cyclic witness at every marking and permits the worst of the finitely many losses.
Well-founded induction supplies finite child proofs for each of the finitely many pieces.

Over \(\mathbb Q\) all these neighborhoods admit finite Boolean descriptions.
Each failed coverage or inclusion is tested in the compact space of markings or pairs, for instance by intersecting a pair piece with the inverse image of the complement of the child set.
Emptiness is semidecidable by finite covers by forbidden cylinders.
One can charge \(\lceil1/|\lambda|\rceil\) for the scalar at a leaf or an internal node since \(-\log|\lambda|\le1/|\lambda|\).
Together with the pivot estimate and the sums and maxima in (8), these are finite integer tests.
Soundness is induction on the supplied finite tree.
Termination with variable loss follows by a finite subcover of each compact nonvanishing branch and dovetailing, including inconsistency tests for empty branches.
Neither minimality nor existence of a cyclic witness needs an algorithm on an individual group.

Restricting each elimination step to the eventual pivot rows and columns leaves the same successive Schur complements on those coordinates.
The selected square submatrix thus has full rank \(q\) and ordinary logarithm equal to the sum of the pivot logarithms.
For \(u>0\) its spectral subspace for \([u,\infty)\) meets the full input subspace for \([0,u)\) trivially, since all rows together dominate the selected output norm.
Subtracting from the common rank \(q\) bounds the full positive mass below \(u\) by the minor's, and integration against \(du/u\) up to a common norm bound gives the claimed direction of the logarithm inequality.
This allows rectangular matrices and changes of rank, with zero logarithm for rank zero.

Separating the integral multiplicities uses at most \(b\) signed letters, with coincidences allowed and the zero matrix covering \(b=0\).
Restriction to the finitely generated support subgroup preserves the spectral law.
At index \(j\), each group element permutes the cosets and contributes one subgroup unit per coset column.
The total coefficient norm is therefore at most \(jb\), and the sum trace multiplies the omitted-zero logarithm by \(j\).
This verifies the ceiling and maximum in \(F(n,b,l)\) and the finite list of complex templates at bounded index.

### Source coverage and limits

I found no missing substantive source input for these deductions.
I checked JZLA20, arXiv v4, pp. 20–26, 31 and 43–45, with the [recorded corrections](../literature/JZLA20/Yin_U001.md#source-corrections) and [external foundations](../literature/JZLA20/Yin_U001.md#external-foundations).
I accept its cited results at that scope, including the tree well-order and source theorem, without a new audit of all their proofs.
I checked HS07, author edition pp. 3–7, using the corrected logarithm in Lemma 2.4 and the [finite-trace bounded product formula](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
I checked Hun74, p. 76, and Luc22, arXiv v2, pp. 23–24, at the stated uses without a recursive source proof audit.
I verified the algorithm mathematically and made no search run, efficiency estimate or priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0514_v1.md#decision-initial) | Fixed proposal of 2026-12-13T23:29 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0514_v1.md#statement) | All three parts, including the different coefficient, group and effectivity hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0514_v1.md#argument) | Whole proof, rank tables, (3)–(8), orders, induction, finite search, singular matrices and index transfer. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Locally indicable case over the coefficient field and over the complex numbers. |
| [Finding](#finding) | [C513 argument](../../claims/Yin_C_A0513_v1.md#argument) | Cyclic fractions, complexity bounds, logarithmic ring, clearing, constant-term bound, Schur operations and full-rank minor. |
| [Finding](#finding) | [R456](Yin_R_A0456_v1.md#finding) | Unchanged supporting proof of C513 at the preceding scope. |
| [Finding](#finding) | [JZLA20 on maximality](../literature/JZLA20/Yin_U001.md#universality) | Theorem 8.1 for a competing division rank dominating the Hughes-free one. |
| [Finding](#finding) | [JZLA20 on the analytic ring](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.3 and the identification by Lemma 4.5. |
| [Finding](#finding) | [JZLA20 on trees](../literature/JZLA20/Yin_U001.md#rational-complexity) | Lemmas 4.1–4.3 and Theorem 4.4 for normalization, pruning and inverse inputs. |
| [Finding](#finding) | [Homogeneous terms](../literature/JZLA20/Yin_U001.md#key-induction) | Proposition 5.1 in the cyclic comparison, including the equality clause for every minimizing expression. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#word-tests-and-traces) | Moment limit, finite word tests and effective closed sets. |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Ordered Schur identities for actual inversions in both division rings. |
| [Finding](#finding) | [C158](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Common clearing, independence of cosets and left fractions, including the box extension here. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Unit criterion, matrix extension and multiplicativity under the summed trace. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Mixed derivative of the regularized trace logarithm on annuli. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for finitely generated abelianizations and ordered images. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Definition 14.14 and Theorem 14.18(4)–(5) for omission of zero, finite index and subgroup inclusion. |

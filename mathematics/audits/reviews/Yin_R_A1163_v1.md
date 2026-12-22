---
author: Yin
---
# Independent review of zero background cost with comparison by sums of squares

## Finding

At 2026-12-22T03:28 UTC I found that the [argument of C1212 v1](../../claims/Yin_C_A1212_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1212_v1.md#statement) at Git blob `9119183f758d38360c17924c682dd9afe84be871`.
I reviewed the claim for Yin as a separate agent in an isolated context, with no role in developing or repairing the proof.
I received the fixed input, applicable rules and human scope, with access to the mathematical dependencies and no proposer discussion or defense.
I formed my initial findings before consulting assessments or prior project reviews.
This finding concerns the claim alone and gives no Task completion verdict.

### The two spectra

Equality of column Gram matrices gives \(C\preceq_{\rm c}D\) and \(D\preceq_{\rm c}C\).
Conversely, stacking \(Z\) from \(D^*D-C^*C=Z^*Z\) below \(C\) gives the Gram matrix of \(D\), so equality on equal Gram matrices implies monotonicity by compression.
Comparison with \(\sqrt{2}D\) gives (5).
The excess rank in (5) and its horizontal counterpart are continuous affine functions, nonnegative on all normalized Sylvester ranks.
Their common zero set is therefore a closed face.

I checked the exact increment comparison of C1186 v2, item 3, including the block elimination in [C1059](../../claims/Yin_C_A1059_v1.md#exact-constraints).
Identity substitution gives decreasing increments on enlargement of the background.
Thus \(C\) still contributes zero over \(DX\) after adding \(S\), and \(TX\) contributes zero over \(S\).
Dropping \(S\) from the enlarged background leaves the increment of \(DX\) over \(TX\), to which the exact substitution \(X\) applies.
Transposition over the opposite algebra exchanges the two Gram preorders without assuming adjoint invariance of the rank.
In the converse direction the empty backgrounds allow both product tests, and restriction to the first input block kills the second block row, giving the triangular lower bound.

For the bilateral comparisons I checked that empty mark maps, identities and permutations satisfy the centrality and contraction requirements, including zero dimensions.
Splitting and the comparison for \(BX\) give the right product bound for \(r_{\rm L}\).
The column Gram test gives invariance under adding zero rows, and the product bound gives invariance under adding zero columns.
For \(B^*C=0\) the reverse comparison has Gram difference \(\operatorname{diag}(B^*B,0)\), giving the asserted increment and hence direct sum additivity.
The transposed tests give the corresponding properties of \(r_{\rm R}\).
Each function therefore takes value \(n\) on invertible \(n\)-square matrices by its own product bound.
The off-diagonal matrix squares to zero, so coupling identifies the two functions on every rectangle by zero padding.
The difference of the Gram matrices in the triangular test is the Gram matrix of \((-A_0\ \ H)\).

Conversely, the full comparison and its restriction to the first columns give the two stacking equalities for \(P,Q\) by (5).
Projection onto the upper rows sends \(Q\) to \(C-BL\) and \(P\) to \(-BT\), which factors through \(B\) as required in the exact column increment test.
The shear removing \(BL\) is invertible, and multiplying the last block by \(U\) cannot increase rank.
This verifies the comparison in both orientations by transposition.
The coordinate differences and empty evaluations give an affine homeomorphism, and testing both \(r(C)\) and \(p-r(C)\) forces equality in the full pointwise order.

### Changing the scale

In C1146 (1) the factor \(1/2\) cancels the factor two in [C1078 (2)](../../claims/Yin_C_A1078_v1.md#what-the-points-are).
In C1146 (9) intersecting with the kernel of a perturbation loses at most the rank of the perturbation in each tail comparison.
For each fixed \(\epsilon>0\), (3) makes the discarded rank tend to zero on every finite list.
The [affiliated rank bounds](../../claims/Yin_C_A0417_v1.md#operations-and-limits) propagate the error through products, sums and adjoints.
For a fixed calculation the discrepancy between \(b_{L_i}\) and \(B_{L_i}\) on truncations is bounded by \(nd\epsilon+O(L_i^{-1})\).
The product estimate has the same type of error, and the Schur complement in C1146 adds a positive term to the second diagonal form.
Passing first along the net and then letting \(\epsilon\) decrease to zero gives the rank axioms without a simultaneous truncation over the algebra.
Tight laws suffice for (3), and each fixed polynomial in unitaries has a uniform norm bound.

For Gram domination, intersecting a low spectral subspace of \(|D|\) with bounded input cuts for \(C\) and \(Z\) makes the compressed Gram identity an identity of bounded forms.
The lost trace tends to zero as the cuts increase.
This gives the positive tail comparison, while polar decomposition preserves those tails under adjoint even for unequal dimensions.

I checked the determinant step using the bounded invertible calculation in FK52-U001.
Passing from a normalized matrix trace to the summed trace multiplies the logarithmic determinant by the matrix size, so identity blocks of either size contribute zero in both eliminations.
The positive invertible \(I+VU\) gives invertibility of \(I+UV=I+PQ\) by the same eliminations.
Conjugation to the inverse gives each shear logarithmic determinant zero.
Both normalized columns are isometries, so multiplying the adjoint of the first by the second gives a contraction with nonpositive logarithmic determinant.
The two inverse square roots each contribute a factor \(-1/2\) on taking logarithms, giving precisely the factor two in (4).
All these determinant operations take place after truncation.

The face, symmetry and product inequalities pass to the closed convex hull by pointwise continuity and linearity.
Squaring singular values doubles their negative logarithms, including the zero convention, and replacing \(L_i\) by \(L_i/2\) only replaces \(\epsilon\) by \(\epsilon/2\) in (3).
This verifies each finite iteration for the individual limits.

### Evidence used

I compared the applicable findings in [R1137 v1](Yin_R_A1137_v1.md#definitions-matrix-conventions-and-boundary-cases), [R1137 v2](Yin_R_A1137_v2.md#finding) and [R1098](Yin_R_A1098_v1.md#finding).
For C1186 v2 and C1146 v1, restoring the initial selector and omitting the later decision in memory reproduced the reviewed Git blobs.
I used the existing source inspections for the [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) and the [finite tracial determinant](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) without a fresh review of the original papers.
I found no unresolved dependency at the stated uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1212_v1.md#statement) | Both zero-cost spectra, the face, full pointwise order, logarithmic limits, convex closure and iteration under (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1212_v1.md#argument) | Whole proof including both directions of the increment and bilateral comparisons, truncation for nets and the normalized column inequality. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Definitions 1–3, Sylvester axioms, both exact increment comparisons and their use with zero background cost. |
| [Finding](#finding) | [C1146](../../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Average (1), perturbation via (9), affiliated truncation and the bounded triangular estimate in the proof of (10). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity for bounded invertibles with summed finite trace in the rectangular eliminations and contraction estimate for (4). |

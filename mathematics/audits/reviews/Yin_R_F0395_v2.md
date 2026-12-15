---
author: Yin
---

# Fixed-law determinant limits on all eligible sizes

<a id="finding"></a>
## Independent finding on the fixed-law proof

At 2026-12-15T12:30 UTC a separate agent for Yin, uninvolved in developing the proof, independently checked the whole [v17 argument](../../claims/Yin_C_F0385_v17.md#proof) and its fixed-law conclusions.
The initial inputs were the candidate, its mathematical dependencies, the applicable rules and the assigned scope.
No earlier finding on this argument, development discussion, strategy or proposer defense informed the inspection.
I find the proof valid for each prescribed pencil and each prescribed polynomial and shift, with the exact parity restriction in v17.
I took the [inverse-block interval theorem](../../claims/Yin_C_F0396_v1.md#statement) as an input and checked its application and the separate use of its sparse-vector proof.
This review does not certify that theorem's frequency argument, extend the result to varying entry laws or assess completion of either Task.

### Reduction, clipping and the old singular values

Restriction to a tight subspace and passage to the quotient both preserve absence of a shrunk subspace, since a deficient quotient lifts to a deficient subspace containing the tight one.
A shrunk subspace itself gives positive kernel dimension at finite and free evaluations.
The deviation statement uses only the finite-log branch.
For each remaining block the combined image dimensions are unchanged under positive dilation of all noise coefficients.
Thus the free no-kernel hypothesis holds on the entire compact segment of divided drifts.
Only the free part of the semialgebraic estimate is used.
The two cut comparisons require fixed-height convergence and positive-log tail control under two moments.

For a fixed small cut \(u\), the native starting index has positive linear slope \(1-u^{\kappa/2}\) up to the rounded logarithmic correction.
Equal indices at two large arguments force bounded separation by the derivative bound on that correction and bounded rounding errors.
Consequently finitely many injective subsequences suffice for the arbitrary-coupling clipped law, also at the terminal index.
The fixed-cut mass \(O(u^\kappa)\) fits inside the initial discarded fraction of order \(u^{\kappa/2}\).
Its clipped cost tends to zero, since the upper end of this discarded portion stays below a fixed bulk quantile.

At deficit \(d\ge H\) a gain of \(2q\) retained values reduces the deficit by \(q\).
If fewer than \(d/2\) values are low, old compression supplies that gain above the cut for large \(N\).
Otherwise the [two projections](../../claims/Yin_C_F0347_v1.md#block-application) retain at least \(d/2-q\) low directions.
Strict expansion for the tuple and its adjoint gives the two observations in v12.
A complex singular projection of rank \(s\) restricted to actual support lines yields a real positive contraction of trace \(s\) and rank at most \(2s\) after the phases are absorbed.
This leaves linearly many real directions even for atomic laws.
An \(e^{-td}\)-mesh in the fixed channel dimension with sufficiently small \(t>0\) covers the exponential Markov cutoff for the projected norms.
The two projected lower tails then cost \(O(e^{-cd})\) by a union bound on the same reflected border.
Summing along the arithmetic progression of deficits and then taking countably many cuts gives both trims almost surely.
For a scalar block one active coefficient suffices for the projection.
For its initial puncture the [sparse test](../../claims/Yin_C_F0396_v1.md#spread) uses only the off-support cross rows and the retained row norm.
The row lower bound survives subtracting a sufficiently small fixed residual and the mesh error, for both the pencil and its adjoint, without needing invertibility.

Subtracting the two trims bounds \(H\log^-s_{2H+1}\) whenever \(s_{2H+1}<1\).
Comparing the retained values above index \(2H\) with a fixed lower clip \(v\) charges each retained value below \(n^{-\rho}\) at least \(\rho\log n+\log v\).
The omitted clipped values cost \(O_v(H)\) and the normalized discrepancy tends to zero as \(v\downarrow0\).
Hence the count is \(o(n/\log n)\).
Adding any of the prescribed extra sites costs \(O_q(k)\) ranks.
Using the row restriction first at a smaller fraction and charging oversized raw diagonals by the independent indicator bound gives the required common \(C_*/\alpha\) margin with \(C_*\) fixed before \(\alpha\).

### Physical symmetries and initial groups

For a planar or oblique active color the ordered field intersection leaves only the axial colors.
At the regular matrix substitution the ideal of words containing the active letter surjects onto each inequivalent simple factor.
Trace separation gives \(A_k C^* A_j=0\) for all pairs and hence \(C=0\) by the joint ranges and kernels.
In the adjoint-equivalent normalization the two terms agree on Hermitian tests.
For noisy imaginary-axis diagonals v13 separates the zeroth-order and diagonal-linear tests.
Its exact difference formula charges omitted singular ranges in rank before approximating bounded factors.
For the actual inverse the dual normalization loses at most \(\sqrt N\) in testing the identity.
For the initial cut the scaled complementary target costs \(N^{-(q-1)/2}\) per site.

For exact axial laws the signed transpose, conjugation and adjoint operations give the cases of v14.
The nonalternating real spaces contain the identity and the indicated coordinate complements.
With quaternionic structure one deletes a whole pair of coordinates.
Projection off earlier pairs commutes with that structure, so the second column contributes the same length, orthogonally, and every strict gap index is even.
The full stabilizer with negative transpose and negative antilinear square uses the Hermitian quaternionic normalization.
In the remaining alternating cases \(qn\) is even on eligible sizes and the nullity and positive singular multiplicities are even.
Separate incoming sites give an unrestricted ordered cross block over the relevant field and its negative transpose.
The target with identity cross block is invertible, and its restriction after one omission at each site is invertible on the complement.
For \(q=1\) the nonzero noise coefficient gives both joint kernel conditions and the full matrix-unit algebra at a regular base.
The scalar alternating case has zero drift and only purely imaginary active colors with zero diagonal.
It uses two sites with empty initial complement.
The fixed-accuracy rank comparisons allow the prescribed sparse periodic panels and the removal of the last \(O(k)\) labels, since each chosen density is fixed and the rank fractions can then be chosen smaller.

The largest gap includes all exact zeros when \(s_{2H+1}>0\).
With no gap the old determinant already gives the baseline.
Otherwise multiplying the intervening lower ratio bounds gives the \(O(AH^3\log N)\) log loss in (5).
The early bases reproduce both whole linear lists from common witnesses on the unreserved sites.
For late pairs both orders of earlier cross terms and all old linear lists are set to zero, and successive maximum-volume replacements preserve the matched values.
The \(O_q((HK)^2)\) exclusions fit the puncture and singular-count margins.
At zero old bottom the early slots are exhausted by the two active volumes, with a square up to sign in the alternating case.
The remaining mixed determinant is nonzero, including the empty case.
Each restored bottom entry costs \(s_r\max(1,s_{r+1}^{-1})\) times polynomial factors, so the strict gap pays for all \(N^{O(H)}\) costs on the polynomial norm guard.

The degree per unit is \(2q\) for one site and \(4q\) for two.
Each selected top monomial uses distinct old physical labels within a unit.
Whole-site differences give nondegenerate tensor contractions with uniformly integrable squared norms by independence across the labels.
The reverse comparison loses a factor at worst \(N^{O(H)}\) in width per unit over \(O(H)\) units.
With \(K=\lfloor n^{1/8}\rfloor\) it gives failure \(n^{-1/16+o(1)}\) per group on the common old tests.
The gap and internal edges are already fixed, and the forty groups use disjoint cross edges.
Their joint failure is therefore \(n^{-5/2+o(1)}\).

### Regular ratios and return to the full size

For each deterministic order the incoming matrix in natural order has the required marginal law.
All edges used in the fresh draws have their old endpoint among the first \(n\) sites.
Fixing the internal and complementary edges changes only terms below the full panel degree.
The designated last pair in the mixed determinant gives exactly \(U_{h-1}\) at \(B\), including the two-site cross target.
All other terms have last-panel coefficients in a bounded-dimensional space determined before the penultimate difference.
After rotating the functional, projecting away this space leaves a linear number of singular values at least \(cN^{-1/2}|U_{h-1}|\).
The projection estimate for bounded retained site blocks gives (7) with exponential failure and arbitrary translation.

Crucially the final coefficient is the original \(Z\).
Each column combines actual inverse channel blocks, their adjoints, transposes and conjugates on the padded coordinate vectors of earlier differences.
The scalar multipliers may depend on all this data.
The source space itself is independent of the old matrix, has bounded dimension and uses at most \(\alpha m'\) sites by the fixed choice of period.
The last panel differs from a residue class by \(O(k)\) sites and its fresh difference law has positive covariance on the real support.
On (7), \(d_h-d_{h-1}=P+4\) gives \(N^{-d_h}\le(m')^{-P-2}\|Z\|_{\rm HS}\) eventually.
The exceptional \(O((m')^{-P-2})\) is paid jointly before restricting to any favorable history.
The finite incoming count and row tests suffice, with no conditioning on eventual asymptotic success.

The alternating difference has top coefficient \(2^bN^{-b}U_b\), as each of the \(2b\) labels must occur once and each pair gives two orders.
Conditional Cartesian Cauchy–Schwarz followed by Jensen keeps the incoming indicator unchanged.
The exponent \(P=4\cdot2^{2b}\) leaves \(O(N^{-4})\) per deterministic step, including a zero outgoing determinant.
The union over all orders and steps is summable before any winning group is selected.
Together with (3) and (5) the remaining logarithmic cost is \(o(N)\).
The common clipped upper bound then yields the asserted limit.

Finite factor weights are \(q/m\), and the same weights hold for the free logarithm under the bounded triangular comparison.
The unit triangular word chains multiply the normalized pencil log by their channel size at both evaluations.
Away from \(P(0)\) their constant coefficient is invertible, excluding a skew block of odd size.
An obstruction forces odd-size singularity, which also precludes inconsistent decompositions by the proved finite-log limit on any purported unobstructed decomposition.
For each fixed tolerance a divergent deviation sum would force infinitely many deviations under the independent size coupling by the product bound in C0190.
This gives (1) without any rate for convergence of the trimmed sums.
The row incidence estimate of v16 at a fixed exponent above \(p\), multiplied by the chain size in the polynomial case, gives uniform integrability on the tail.
No integrability of ordinary finite logarithms follows.

### Source applicability

I checked the [GNT14](../literature/GNT14/readme.md) v1 original, p. 30, Theorem 3.7 and Corollary 3.8.
The product coordinates can be normed vector blocks, and fixed truncation and rescaling give the diameter bound.
The [MNV16 matching estimate](../literature/MNV16/Yin_U001.md#matching-rank) applies after a real projection, whole-site fair selectors and rescaling the fixed-degree coefficients to unit threshold.
The [RV18 row estimate](../literature/RV18/readme.md#local-regularization) is used on separate real iid upper rectangles with both reflected endpoint sets removed.
I checked the finite substitution and affiliated-inverse interfaces against [GGOW20](../literature/GGOW20/Yin_U001.md#ggow20-u001) and [MSY23](../literature/MSY23/Yin_U004.md#msy23-u004).
For the latter, minus right annihilation on semicircular Fock space has the commutator sign of [Proposition 6.2](../literature/MSY23/Yin_U005.md#msy23-u005).
The complex matrix algebra step uses Burnside's theorem over \(\mathbb C\) as stated in [CKMYZ26 v2](../literature/CKMYZ26/readme.md), Lemma 5.3, p. 43.
The [bounded determinant product](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applies to the channel changes and unit triangular factors.
I found no missing source premise in the synthesis.
These checks use the recorded source statements and their applicability, without a fresh audit of the external proofs or unrelated conclusions of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Affine theorem](../../claims/Yin_C_F0385_v17.md#statement) | Fixed laws, zero case, parity classification, absolute marginal sum and limits. |
| [Finding](#finding) | [Scalar theorem](../../claims/Yin_C_F0385_v17.md#scalar) | Fixed polynomial and prescribed shift, including constants and the center. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0385_v17.md#proof) | Complete proof through the return, with both trims, all-size counts and the listed input boundaries. |
| [Finding](#finding) | [Border tests](../../claims/Yin_C_F0385_v17.md#targets) | All support classes and the one- and two-site targets in (4). |
| [Finding](#finding) | [Initial groups](../../claims/Yin_C_F0385_v17.md#start) | Singular and invertible starts, gap estimates and joint failure. |
| [Finding](#finding) | [Regular ratios](../../claims/Yin_C_F0385_v17.md#regular) | Mixed determinants, projection, final law, joint exceptions and resampling. |
| [Finding](#finding) | [Return](../../claims/Yin_C_F0385_v17.md#return) | Eligible-size induction, finite and free weights, couplings and marginal implication. |
| [Finding](#finding) | [Parity and moments](../../claims/Yin_C_F0385_v16.md#statement) | Block obstruction, scalar transfer and eventual moment bounds. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_F0385_v15.md#argument) | Shrunk and tight subspaces, free value and word-chain normalization. |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0186_v4.md#log-statistics) | Fixed native clipped law and positive tails. |
| [Finding](#finding) | [Uniform free estimate](../../claims/Yin_C_F0195_v2.md#argument) | Free mass and continuity on the divided-drift segment only. |
| [Finding](#finding) | [Volumes](../../claims/Yin_C_F0385_v9.md#trim) | Deficit chain and two projected borders. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_F0385_v11.md#regularization) | Fractional row norm and genuine prefix scope. |
| [Finding](#finding) | [Low spaces](../../claims/Yin_C_F0385_v12.md#low) | Both low observations, matrix bases, nonaxial detection and free weights. |
| [Finding](#finding) | [Ordered supports](../../claims/Yin_C_F0385_v5.md#panels) | Oriented physical polarization and corner separation. |
| [Finding](#finding) | [Noisy diagonal](../../claims/Yin_C_F0385_v13.md#return) | Actual normalized kernel, finite difference in rank and scaled complements. |
| [Finding](#finding) | [Exact axial tests](../../claims/Yin_C_F0385_v14.md#one-site) | Signed forms, quaternionic pairs and alternating returns. |
| [Finding](#finding) | [All-size trims](../../claims/Yin_C_F0186_v46.md#trims) | Native multiplicities, log budgets and forty initial groups. |
| [Finding](#finding) | [Paired sites](../../claims/Yin_C_F0186_v47.md#packets) | Cross block slots, top degree and skew volume. |
| [Finding](#finding) | [Old frames](../../claims/Yin_C_F0385_v2.md#terminal) | Simultaneous active observations and mixed complementary matches. |
| [Finding](#finding) | [Reverse comparison](../../claims/Yin_C_F0362_v9.md#many-power-original-return) | Depth recursion, widths and failure on disjoint alternatives. |
| [Finding](#finding) | [Supported tensors](../../claims/Yin_C_F0376_v15.md#return) | Fixed-degree extension using independent whole sites. |
| [Finding](#finding) | [Mixed determinants](../../claims/Yin_C_F0363_v2.md#argument) | Target recursion and top difference only. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0363_v5.md#projection) | Truncation and bounded-product concentration for the actual block dimension. |
| [Finding](#finding) | [Inverse-block intervals](../../claims/Yin_C_F0396_v1.md#statement) | Statement assumed, all hypotheses, source independence and joint exceptional probability checked. |
| [Finding](#finding) | [Sparse states](../../claims/Yin_C_F0396_v1.md#spread) | Direct sparse proof with small residual for the scalar block and its adjoint. |
| [Finding](#finding) | [Couplings](../../claims/Yin_C_F0190_v1.md#statement) | Full-limit criterion on the eligible subsequence. |

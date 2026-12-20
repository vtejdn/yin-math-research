---
author: Yin
---

# Eigenvalue prescriptions with only a logarithmic moment

## Finding

At 2026-12-20T13:37 UTC I completed an initial independent review for Yin of the [C953 v1 revision registered at 2026-12-20T13:31 UTC](../../claims/Yin_C_A0953_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I read the statement and argument, using [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope, then checked the mathematical inputs at their uses.
I received no proposer discussion, defense or earlier review of C953.
After forming my findings I compared the relevant independent coverage of the earlier inputs and checked the supplied source locator for the harmonic Liouville theorem.

**Mathematical finding.**
The argument establishes the three equivalent conditions, convergence in \(J\) for every sequence in condition 2, the finite norm bound in condition 3 and the cyclic example.
I found no missing mathematical step.
I checked the [C952 v1 argument](../../claims/Yin_C_A0952_v1.md#argument) directly at the scope needed here while its initial decision was open.
I then confirmed the uses against its [reviewed decision](../../claims/Yin_C_A0952_v1.md#decision-reviewed-logarithmic-continuity) and [R910](Yin_R_A0910_v1.md#finding).
This finding covers neither the other conclusions of C952 nor Task completion.

### Necessity and selection of the initial matrices

The quantile comparison of C944 extends convergence of bounded Lipschitz tests from the dense set of translates to zero and every other point.
At zero, subtracting bounded truncations from the converging integrals gives uniform integrability of \(\log(1+s)\).
A difference with vanishing \(\ell\) has vanishing singular mass above every fixed positive level and uniformly integrable logarithms.
The decomposition at this level and the singular count estimate for a sum in C952 preserve weak convergence and the logarithmic test.
The scaled Brown inequality in C952 bounds the expected excess of \(\log^+|w|\) above \(\log R\) by the expected excess of \(\log^+s\) above the same level for \(R\ge1\).
Thus the eigenvalue probabilities are tight and their weak limits have the required moment, with convergence in \(J\) since its integrand differs from \(2\log^+|w|\) by a bounded continuous function.

For the order in C952 I checked the adaptation of [C947](../../claims/Yin_C_A0947_v1.md#recovering-the-segment-laws-under-scalar-convergence).
At positive cutoff the translated logarithmic tails suffice on each compact disk.
C944 (1) integrates the cutoff probabilities against \((s+u)^{-2}\,ds\) to recover the mixed inverse trace times area divided by \(\pi\).
The block resolvent estimate \(2u^{-5/2}\) gives pointwise convergence at fixed \(u>0\), and the inverse square tests determine the segment laws.
The positive segment logarithm is bounded by the two positive endpoint logarithms.
C944 (3) bounds the area error for the lower cutoff of the half logarithm by \(\pi\delta/2\).
Consequently [C946 (5)](../../claims/Yin_C_A0946_v1.md#the-two-ways-of-averaging-the-logarithm) gives the local \(L^1\) limit of \(W\) after subtraction of the Brown potentials, whose scalar lower cutoff costs at most \(\pi\epsilon^2/2\).
Fatou for the nonnegative scale integrand gives the stated direction of the order almost everywhere.
Shrinking disk means give it everywhere, including at a potential equal to \(-\infty\).

For [C952 (4)](../../claims/Yin_C_A0952_v1.md#selection-at-the-matrix-sizes), the [C948 determinant estimate](../../claims/Yin_C_A0948_v1.md#a-finite-matrix-estimate) is uniform in the input matrix.
For fixed clipping fraction \(0<\alpha<1/2\) the [exceptional translates of C938](../../claims/Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) are negligible, so the uncut portion stays away from zero at almost every fixed translate.
The positive tails suffice for the moving endpoint in [C948 (8)](../../claims/Yin_C_A0948_v1.md#choosing-both-budgets-to-vanish), and the empirical negative kernels give uniform area integrability.
The decreasing limit in \(\alpha\) is the locally integrable Brown potential.
After the slow choice of fractions, the averaged determinant error is \(O(k_j\log(en_j/k_j)/n_j)=o(1)\) with zero cost for \(k_j=0\).
A single realization at each index therefore works on every compact disk.
Tightness and uniqueness by the distributional Laplacian identify the full limiting law with both budgets vanishing.

### Subharmonic comparison and polygon approximation

Radial smoothing at radii at most one preserves a uniform bound on the difference from \(b\log^+|z|\), since this last function changes by at most \(b\) on translating by a vector of length one or less.
The resulting growth bound is integrable against both endpoint probabilities.
The submean inequality and upper semicontinuity give pointwise convergence.
For each smooth function the logarithmic average of its increasing disk masses tends to the total mass, which C852 (8) and the growth condition identify as \(b\).
The integral of the mass deficit from one to infinity with \(dr/r\) is exactly \(\int\log^+|w|\,d\rho(w)\) by Tonelli.
It is finite because the circular mean differs from \(b\log R\) by a bounded amount.
This includes \(b=0\).

The smooth density locally controls the logarithmic singularity and the tail bound applies uniformly for centers on compact sets.
Thus the potential is continuous and has distributional Laplacian \(2\pi\rho\).
The difference from \(q\), taken as \(q-U_\rho\), has a global lower bound.
Each smoothing is entire harmonic and becomes positive after adding a constant, so the one-sided Liouville theorem applies.
Passing to the limit gives the claimed constant.
Against each product of \(\rho\) and an endpoint law, the positive kernel is integrable by both moments and the integrated potential is finite by this representation.
This also controls the negative kernel and justifies Fubini in (2).

The finite test separation of C949 still applies to the convex hull with (1).
One step with arbitrarily large radius rules out \(b<0\) because \(k\) can be taken large after fixing that radius.
At fixed \(x,d,L\), all finite-angle choices stay inside the disk of radius \(|x|+dL\).
The recursion with rounded angles gives a limsup of the discrete infima at most the circle infimum while meeting (1).
The lower bound by \(b\log^+|x|+\inf h\) is needed for the circle iterates only.
As \(L\) increases those iterates dominate the unrestricted ones.
Conversely, induction and bounded convergence on each fixed circle bound the limit above by that circle's average of the preceding unrestricted iterate.
Taking the infimum gives equality.
The subsequent decreasing limit in depth is upper semicontinuous and satisfies the submean inequality at every radius.
Applying (2) to this limit contradicts strict separation.
The countable tests, tightness and rounding at fixed finite mixtures preserve both endpoint limits and logarithmic moments as the depth cost decreases.

### The two groupings

At finite \(R=\limsup\|A_j\|\), faithfulness gives \(\|T\|\le R\) from the law at zero and the second trace moments converge by boundedness.
C944 gives the Brown support bound, and the circular test at every radius above \(R\) forces the same bound on \(\lambda\), including when \(R=0\).
C951 then applies with \(\ell(X)\le\|X\|_2\).

In the general case division of circular means by \(\log r<0\) gives \(\lambda(\{x\})\ge\mu_T(\{x\})\).
The common atomic potential can be canceled almost everywhere and disk means restore the residual order everywhere.
If the laws coincide the selection already suffices.
Otherwise the diffuse mass \(\alpha\) is positive, the forest sizes \(\lfloor\alpha n_j\rfloor\) diverge and the inactive list is empty for \(\alpha=1\).
Matching on continuity cells gives convergence of distances in probability, sufficient also on each sublist with weights \(1/n_j\).
Hence the forest limit is nonatomic and the exclusion disks of C951 leave enough entries for the separated groups.

At each fixed \(h\) the tolerance in C951 (3) can be chosen after the separation and \(M_h\).
The interpolation uses distinct original eigenvalues only, allowing repeated targets.
The residue and the spectral projection bounds contribute one factor each of \(((2M_h+1)/\delta_h)^{h-1}\), so the small positive tolerance is available for every fixed \(h\).
The left and right singular vectors of the discarded large blocks separately form orthonormal lists.
In their common block order the compressed matrix is triangular with diagonal entries the block norms.
The contraction bound on its singular values therefore gives \(m h^3\le n_j\ell(X_j)\) for \(m\) discarded blocks.
Along the slow choice of \(h\), mismatches, ungrouped positions and large blocks together cost at most \(2/h+\ell(X_j)/h^2=o(1)\) in proportion.
The retained block updates have both norm and relative rank at most \(1/h\).
Deleting the exceptional rows and columns leaves every retained block intact.
For a projection of rank \(m=o(n_j)\), the logarithmic cost of either projected matrix is bounded by the normalized sum of its largest \(m\) original singular logarithms.
Uniform integrability makes this negligible, as it does for the corresponding restored terminal labels.
Integrating the two singular counts at half the height gives the factor two in the sum bound, used for a fixed number of errors.

In the new Schur order, C950 gives the polynomial \(p'/k\) on each compressed positive-radius group, and zero radii require no change.
The orthogonal sum with the restored scalars increases the prior cost by at most the sum of their normalized logarithms.
Including off-diagonal entries costs at most two ranks per direction.
For a tree of size \(N\) the two bounds before normalization are \(Nd\log(1+M)/k\) and \(2Nd/k\), both summable by (1) after division by \(n_j\).
Rank comparison preserves the weak singular limit and truncation forces the lower bound matching the upper bound on \(\ell(B_j)\).
Thus \(B_j\) and \(Y_j\) both have uniformly integrable singular logarithms.
Restricting each to the initial support of \(B_j-Y_j\) now gives vanishing cost and their difference vanishes on the complement.
Conjugation back preserves all bounds, and the inactive positions and roots have combined limit \(\lambda\).
No second moment enters this unbounded construction.
For cyclic shifts the single changed entry costs exactly \(\log b\) in \(\ell\) and gives roots of \(z^n-b^n\), whose limiting potential at zero exceeds that of the original Haar law.

### Sources and limits

I checked [HS07, Theorem 2.7](../../literature/pdf/HS07--author.pdf#page=8), [Lemma 2.12](../../literature/pdf/HS07--author.pdf#page=12), [Proposition 2.14](../../literature/pdf/HS07--author.pdf#page=15) and [Lemma 2.20](../../literature/pdf/HS07--author.pdf#page=19) in the author edition against the [source record](../literature/HS07/Yin_U002.md#affiliated-brown-probability) and their uses.
Finite \(\ell\) gives the required positive logarithm, and scaling by \(1/R>0\) gives the tail comparison.
I checked the [independent verification of (2.51)](../literature/HS07/Yin_U002.md#the-unitary-in-lemma-223) against [C927 (3)](../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force).
The contraction factorization proves subadditivity of the positive logarithm in trace under products before any convergence assumption or use of Lemma 2.20.
For \(S^n\), (2.18), the power image and the unit shift then bound \(n\int\log^+|w|\,d\mu_S(w)\) by \(\log 2+n\tau\log^+|S|\).
Thus the adjoint error reported in the auxiliary Lemma 2.23 does not affect the tail estimate.
I checked [Axler, Bourdon and Ramey, Theorem 3.1, p. 45](../../literature/pdf/ABR01.pdf#page=52) in the second edition dated 17 July 2020 for the positive harmonic functions on \(\mathbb R^2\) above.
I accept these external inputs at statement and applicability depth without a full review of their proofs.
The [spherical method](../literature/GKL20/readme.md#yin), [differentiator](../literature/Per03/readme.md#yin) and [rank-one interpolation](../literature/MMM%2B21/readme.md#yin) have their recorded attribution in the earlier claims and the required calculations there.
I found no unresolved source issue at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C953 statement](../../claims/Yin_C_A0953_v1.md#statement) | All three conditions, convergence in the moment J, the finite limiting norm bound and the cyclic example. |
| [Finding](#finding) | [C953 argument](../../claims/Yin_C_A0953_v1.md#argument) | Whole argument including the potential representation, both envelope limits, both groupings and the final control on the initial support. |
| [Finding](#finding) | [C952](../../claims/Yin_C_A0952_v1.md#statement) | Preservation of the hypotheses, logarithmic tails, convergence in J, potential order and deterministic selection (4). |
| [Finding](#finding) | [C952 reviewed decision](../../claims/Yin_C_A0952_v1.md#decision-reviewed-logarithmic-continuity) | Same matrix input and scaled estimate with the independent power check. |
| [Finding](#finding) | [C952 argument](../../claims/Yin_C_A0952_v1.md#argument) | Logarithmic extensions needed for the matrix conclusions and necessity in C953. |
| [Finding](#finding) | [C949](../../claims/Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Endpoint separation and discrete angle recursion at fixed depth with the growth and radius restrictions of C953. |
| [Finding](#finding) | [C950](../../claims/Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) | Rounding, matching on continuity cells, polygon compression and the simultaneous changes on one matrix. |
| [Finding](#finding) | [C951](../../claims/Yin_C_A0951_v1.md#decision-reviewed-original-rank-class) | Bounded specialization, common atoms, diffuse positions, separated assignment and both Schur orderings. |
| [Finding](#finding) | [C944](../../claims/Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Singular cuts, affiliated cutoff probabilities, segment formula and bounded Brown support. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Annular means and normalization of the Riesz mass. |
| [Finding](#finding) | [ABR01](../../literature/pdf/ABR01.pdf#page=52) | Theorem 3.1 applied to a constant shift of each smoothing on the entire plane. |

---
author: Yin
---
# Eigenvalue limits under perturbations of the original matrices

## Finding

At 2026-12-20T13:25 UTC I completed an initial independent review for Yin of the full statement and argument of [C951 v1](../../claims/Yin_C_A0951_v1.md#decision-initial), registered at 2026-12-20T13:22 UTC.
I worked in a separate agent context and took no part in developing the proof.
I read the claim first, then its mathematical inputs and the relevant [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no development discussion, author defense or earlier verdict on C951.
I find the argument complete, including the comparison to the prescribed sequence at its own sizes.
This is a review of the claim and its use of established inputs only.
It does not assess completion of A0009.

### Required limits and common atoms

The hypotheses coincide with [C950 (1)](../../claims/Yin_C_A0950_v1.md#a-complete-order-criterion).
Its necessity argument applies to the normalized Hilbert–Schmidt change alone, by singular value truncation and the rank bound on distribution functions.
For bounded sequences the squared norm of the change in this metric is at most its squared operator norm times its relative rank.
The deterministic selection in [C948](../../claims/Yin_C_A0948_v1.md#choosing-both-budgets-to-vanish) gives \(X_j\) on the full sequence with both required bounds relative to \(A_j\).
It uses a single perturbation at each size across the translates.
Its operator norm error preserves the singular limits and the second trace moment.
[C947](../../claims/Yin_C_A0947_v1.md#recovering-the-part-at-scale-zero) then gives the eigenvalue second moment at the selected law.
Equicontinuity of the singular tests includes the translate zero, so both singular and eigenvalue squares have the uniform integrability needed for [C950's matching and projection estimates](../../claims/Yin_C_A0950_v1.md#necessity-and-a-matching-observation).

In the circular mean, \(\log r<0\) reverses the order, and the bounded normalized negative part converges to the atom indicator.
Thus \(\lambda\) contains all of \(\sigma\), and \(X_j\) suffices when \(\alpha=0\).
The common potential is locally integrable, so cancellation almost everywhere followed by disk means handles even points where it equals \(-\infty\).
For \(\alpha>0\) both residual laws have finite second moments.
[C949](../../claims/Yin_C_A0949_v1.md#two-endpoint-laws) and [rounding](../../claims/Yin_C_A0950_v1.md#preparing-the-endpoint-lists-at-the-given-sizes) apply at the diverging sizes \(\lfloor\alpha n_j\rfloor\), preserving both endpoint limits and \(\max d/k\to0\).
The complementary list is empty for \(\alpha=1\).
Otherwise truncation of the atoms and slow rounding control its second moment too.
The mean square matching error bounds the error on each sublist with the same denominator \(n_j\).
Thus the forest eigenvalues of \(X_j\) have nonatomic weak limit \(\alpha\mu'\), while the inactive ones contribute \(\sigma\).

### Assignment and compression

For fixed \(h\), a failure of uniform disk control would put mass at least \(1/h^2\) at a limit center by tightness and the closed set inequality.
Fewer than \(h\) exclusion disks therefore leave a choice while forming a group from more than \(n_j/h\) entries.
The tolerance in (3) can be fixed before taking \(j\) large.
Disjoint Schur blocks above the norm threshold discard at most the proportion \(\|X_j\|_2^2/h^3\).
Together with mismatches and remainders this costs at most \(2/h+\|X_j\|_2^2/h^3\) along the slow choice of \(h\).

For each retained block, the residues of \(1-v(zI-D)^{-1}u\) are \(-c_i=q(\xi_i)/p'(\xi_i)\), including removable poles.
The value at infinity fixes the ratio, even for repeated target roots.
The interpolation polynomial gives the projection \(x_i f_i\) on the eigenbasis without orthogonality.
Its norm bound multiplies the coefficient bound \(\eta(2M+1)^{h-1}/\delta^{h-1}\), giving (3) after the two sums.
The block diagonal changes therefore have norm at most \(1/h\) and relative rank at most \(1/h\).
Deleting exceptional positions leaves every retained block intact and preserves block upper triangularity.
For their projection \(E\), the deletion and restoration together are a sum of a term with range in \(E\) and one vanishing on \(E^\perp\).
Both row and column costs tend to zero by the singular square estimate applied also to the adjoint, and the restored diagonal costs \(o(1)\) by uniform integrability of the terminal squares.

The new Schur ordering uses the resulting multiset with multiplicities, so the first grouping imposes no restriction on siblings.
In [C950's compressions](../../claims/Yin_C_A0950_v1.md#performing-every-collapse-on-the-same-matrix), the cofactor gives \(p'/k\) for each positive radius and zero radius needs no change.
The inactive diagonal block is preserved.
The full compression includes off-diagonal entries in its rank cost of at most two per removed direction.
At each level the restored squared moduli cost at most \(1/k\) of the terminal sum in that tree by conditional averaging.
Summation gives the stated \(2\epsilon_j\) relative rank bound and \(o(1)\) increase in squared normalized norm.
On the initial support \(P\) of \(B_j-Y_j\), C950 (3) and \(\|Y_j-A_j\|_2\to0\) give \(\|Y_jP\|_2\to0\).
Subtracting the common squared norm on \(I-P\) gives \(\|B_jP\|_2\to0\).
Each change is transported back before comparison, so the bounds add relative to \(A_j\).
For finite \(R\), \(X_j\) places the limiting law in the closed radius \(R\) disk and every restored scalar lies within \(R+o(1)\).
Orthogonal compression and direct sum preserve that bound without any final rescaling.
The resulting limit is \(\sigma+\alpha\lambda'\).

### Tuples and sources

Bounded star moment convergence gives the required singular tests by polynomial approximation on compact intervals.
Telescoping preserves mixed moments with the unchanged coordinates.
In the [relative inverse identity](../../claims/Yin_C_A0950_v1.md#what-the-rank-comparisons-preserve) each of the three rectangular terms factors through the difference or its adjoint.
Fixed expression sizes therefore give vanishing rank differences after division by \(n_j\).
Convergence to ranks at the limiting tuple is conditional on the original models having that convergence.
The root averages give Haar moments and [C944](../../claims/Yin_C_A0944_v1.md#the-two-classical-limits) identifies the Brown law.
The inequality \(\log|z|\le\log\max(1,|z|)\) verifies the example \(\delta_0\), excluded by exact unitarity.

I checked [Merzel et al.](../literature/MMM%2B21/readme.md#yin), arXiv:2111.10624v1, Theorem 1 on p. 1 and Lemma 3 on p. 6 against the local original.
The simple-pole condition suffices for rank at most one, and the row functional has the stated sign in the determinant formula.
The quantitative estimate is proved locally.
I found no missing source input at this scope.
I used the established Brown potential formula at [HS07, Theorem 2.7](../literature/HS07/Yin_U002.md#affiliated-brown-probability) for finite positive logarithmic moment and the [Pereira source record](../literature/Per03/readme.md#yin) for attribution of the differentiator proved in C950.
I did not re-audit those original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0951_v1.md#statement) | Both directions at the prescribed sizes, the operator norm bound, bounded models, tuple rank differences and the cyclic example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0951_v1.md#argument) | Full proof including common atoms, both groupings, nonnormal interpolation, global perturbation bounds, transported coordinates and source scope. |
| [Finding](#finding) | [C950](../../claims/Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) | Necessity, matching, projection estimates, rounding, compressions and relative inverse ranks. |
| [Finding](#finding) | [C949](../../claims/Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Residual endpoint laws with second moments, disk and depth bounds. |
| [Finding](#finding) | [C948](../../claims/Yin_C_A0948_v1.md#decision-reviewed-two-budgets) | Deterministic recovery with both budgets vanishing on the given matrices. |
| [Finding](#finding) | [C947](../../claims/Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Singular convergence at zero, potential order, disk means and convergence of eigenvalue second moments. |
| [Finding](#finding) | [C944](../../claims/Yin_C_A0944_v1.md#the-two-classical-limits) | Brown law of the normal limit. |
| [Finding](#finding) | [MMM+21](../literature/MMM%2B21/readme.md#yin) | Theorem 1 and Lemma 3 for comparison with the local rank-one calculation. |

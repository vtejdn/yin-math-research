---
author: Yin
---

# Center lifting and rank comparison for scalar extensions of tracial regular subrings

## Finding

At 2026-12-21T18:51 UTC I completed an initial independent review for Yin of the entire [statement](../../claims/Yin_C_A1139_v1.md#statement) and [argument](../../claims/Yin_C_A1139_v1.md#argument) in Git blob b49f3913001b81b739a135abf3bd5cf5d484e73e.
I worked in a separate agent context and took no part in proof development.
I formed my findings from the submitted mathematics, its mathematical inputs and the comparison source before consulting assessments or prior reviews.
I received no proposer discussion or defense.

The proof establishes all the assertions, including (2) simultaneously for every normalized rank, lifting across arbitrary two-sided ideals and (1) without a prescribed rank on \(E\).
I found no unresolved mathematical step.
This review makes no Task completion assessment.

### Projections and a single commutator

The splitting argument in C1020 uses only regularity up to the construction of rectangular inner inverses.
For an idempotent \(d\), put \(H=d+d^*-1\).
The positive lower bound on \(H^2\) gives an ambient inverse, so \(H\)'s inner inverse over the matrix ring is that inverse.
Since \(Hd=d^*H=d^*d\), we have \(dH^{-1}=H^{-1}d^*\) and \(dH^{-1}d=H^{-1}d^*d=d\).
Thus \(dH^{-1}\) is a selfadjoint projection with the same range as \(d\).
The right module calculations therefore use the actual ambient supports.
Normality of the finite trace gives rank convergence of finite joins to the ambient join, and faithfulness allows a countable subfamily with the same join.

The join of the ranges of \(Tp\) is invariant under every matrix and its adjoint, since the kernel of the component outside the join contains every such range.
This gives a central projection over \(E\) by matrix units.
The comparison in C991 requires only this internal centrality here.
In an orthogonal family of equivalences, domain and range tails bound the ranks of the two sums of inverse maps.
The inverse equations pass to the limits and a nonzero residual map would match two more supports.
For the corner argument, a remainder in the central support of \(q\) would likewise receive a nonzero map from \(q\).
Between any two matched pieces the transferred block lies in \(qEq\), so it intertwines the restrictions of the central corner element even when the original subprojections of \(q\) overlap.
Finite block sums converge in rank, proving commutation with all of \(E\).

The condition on \(e\) passes to increasing joins by rank continuity.
For the proposed enlargement by \(h\), the component \(q-f\) kills \(be\) and \((q-f)bh\) has right support \(h\).
Thus \(b\) sending an input from \(e+h\) back into \(e+h\) forces its \(h\)-component to vanish, then its \(e\)-component.
Maximality excludes such an enlargement.
Preservation of both complementary idempotent ranges gives commutation with the idempotent.
The two off-diagonal blocks of \(u\) relative to it commute with \(a\), so the Jacobi identity makes \([a,u]\) commute with every idempotent.
Invariance of its image under each idempotent and its adjoint gives the same commutation for the image projection.
Commuting with the idempotents obtained by adding either off-diagonal block to that projection forces the blocks to vanish.
Hence these image projections are central in the corner.

Disjoint central pieces of their countable covering carry the chosen commutators separately, so pasting gives the full image projection \(p\) for one commutator.
The lift of \((q-p)a\) leaves zero compression on \(q-p\).
The matrix with block rows \(n-e,q\) and block columns \(e,q\) factors through \([b,e+u]\) by compression and is upper triangular because \(qbe=ube=0\).
Its first diagonal map identifies \(e\) with \(n-e\), and the other has image \(p\).
The triangular rank bound and \(\sigma(n)=2\sigma(e)\) give
\[
  \sigma(b-z)\le 2\sigma(n+p)=4\sigma(e)+2\sigma(p)
        \le 4\sigma([b,e+u]).
\]
The first inequality counts the rows and columns on \(n+p\).
Both diagonal maps belong to the commutator ideal by compression, as do their supports by splitting.
The same row and column decomposition therefore puts \(b-z\) in that ideal, proving the quotient assertion without any rank condition on the ideal.

### The simple quotients and residue fields

For each rational comparison the cut in \(x\) enforces the same weak inequality on every nonzero central subcut and for every rank giving that cut mass one.
Distinct candidate values on a projection would be separated by a rational, and every matrix has the rank of its image projection.
This proves convergence and uniqueness without requiring countable additivity of a competing rank.
For a projection of positive \(r_x\)-rank, a sufficiently large multiple strictly exceeds one in rank, forcing the comparison that embeds the unit on some cut in \(x\).
The cut becomes the unit in the quotient, proving simplicity since each nonzero element generates its image projection.
The ideal conclusion above gives exactly the center \(K_x\).

For completeness, each strict bound \(2^{-j}\) on a lifted difference in quotient rank supplies a cut with this upper bound uniformly on its subcuts.
After multiplication by that cut the normalized rank on any central cut satisfies the same bound, since the intersection has at most the trace of the test cut.
Consequently the series converges in tracial rank and its tails satisfy the geometric estimate on each fixed cut, hence also in \(r_x\).
This proves convergence of the chosen subsequence and then of the Cauchy sequence.

A basis of \(B\) separates the coefficients of commutators with \(E\), giving \(Z(S)=A\).
A central element generates the same ideal of \(C\) as its central support by inversion there.
Thus \(\ker(C\to\kappa(\mathfrak p))=\ker(C\to K_x)\).
The chosen prime gives the required copy of \(K_x\) in the residue field.
Every candidate rank descends through the null ideal of \(r_x\) tensored with \(B\), since finite sums of multiples of null entries have rank zero.
Surjectivity of \(C\to K_x\) gives \(A\to A_x\) onto, and reduction by the image of \(\mathfrak p\) gives \(E_x\otimes_{K_x}(A/\mathfrak p)\).
The remaining nonzero scalar denominators act injectively by a \(K_x\)-basis of \(E_x\) and have full rank.
C1020 therefore permits clearing denominators, and C1023 applies to the simple complete regular ring just verified and the arbitrary extension \(\kappa(\mathfrak p)/K_x\).
The residue rank exists by pullback and is unique among all competitors.
Constructible convergence fixes the limiting scalar indicators, so compactness and uniqueness give convergence on every finite matrix.

### Row tests and regular measures

C1034 applies first with coefficient ring \(k\) and scalar algebra \(A\).
The integrated rank on \(S\) has the prescribed measure since its scalar values are the integrals of the indicators of \(D(a)\).
For the discrepancy argument, ranks split over orthogonal central cuts by mutual factorization with the block diagonal.
Pasting two padded rows approaching their separate suprema gives additivity of the row supremum, hence of \(w\).
Splitting a subcut of a union into two disjoint pieces proves the ideal property, and the strict inequality at the unit makes the ideal proper.

The common denominator \(s(f)\) is positive and both \(\theta(f)/s(f)\) and \(\rho(f)/s(f)\) are at most three.
Compactness gives a simultaneous cluster point with the gap at least \(\delta\) for each fixed lifted row.
Every member of the ultrafilter eventually contains the selected subcuts.
Thus the nonzero limits restrict after normalization to \(r_x\), and a zero mass forces every matrix value to vanish.
The square identities persist since \((fa)^2=fa^2\), and all rows over \(A_x\) lift.
This verifies (3) for the entire indicated row family.

Apply C1034 separately at each positive mass with coefficient ring \(E_x\) and scalar algebra \(A_x\), which is nonzero by extension of scalars over \(k\).
The integral is exact for \(\theta'\) and a lower bound for \(\rho'\).
For \(O=\{g>t\}\), C1035 gives a union of principal opens.
Covering a compact subset of \(O\) of nearly full \(\nu\)-mass by finitely many of them gives \(U\subseteq O\) with
\(\nu(O)-\mu(O)\le\nu(U)-\mu(U)+\epsilon\).
Integrating over \(0\le t\le1\) works for the two finite measures separately.
The row power limits in C1035 recover every such finite union difference, including the zero row for the empty set.
This contradicts (3) even for unequal masses.

Central rows have smaller size one, and C1035 on \(A\) over \(k\) gives the second equality of (1).
Taking \(\theta=P\rho\) yields domination, and reversing the comparison when \(\rho\) satisfies the square identities gives equality.
For any fixed point below \(\rho\), replacing \(\rho\) by \(P\rho\) preserves the supremum in (1), proving greatestness and then monotonicity.
Nonnegative affine square losses give a closed face.
The scalar indicators determine regular probabilities by the clopen partitions of C1034, so agreement on single central elements suffices there.
Continuity of the matrix integrands and compactness of the regular probabilities give the affine homeomorphism.

### Evidence and source limits

I checked the cited arguments at these uses and compared the applicable independent findings [R949](Yin_R_A0949_v1.md#finding), [R979](Yin_R_A0979_v1.md#finding), [R982](Yin_R_A0982_v1.md#finding), [R993](Yin_R_A0993_v1.md#finding) and [R994](Yin_R_A0994_v1.md#finding).
For tracial rank completeness I followed [C977](../../claims/Yin_C_A0977_v1.md#equality-in-the-original-factor) through [finite-trace measure completeness](../literature/FK86/Yin_U001.md#measure-topology-interface) and [closed rank sublevels](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set).
Neither step uses factoriality or generation by \(E\).
I used the recorded [rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) and [Riesz representation](../literature/BHV08/readme.md#regular-probability-measures) at their indicated scopes.

I checked Goodearl's published statements on the rendered pages of *Centers of regular self-injective rings*, Pacific Journal of Mathematics 76 (1978).
[Theorem 3.3, p. 391](../../literature/pdf/Goo78.pdf#page=12) concerns minimal primes.
[Proposition 3.5, p. 392](../../literature/pdf/Goo78.pdf#page=13) compares principal right ideals and [Theorem 3.6, p. 393](../../literature/pdf/Goo78.pdf#page=14) lifts across arbitrary ideals under the type \(\mathrm I_f\) hypothesis.
These are comparisons only.
I found no unresolved source issue at the stated uses and did not re-audit the external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1139_v1.md#statement) | All scalar extensions and normalized ranks in scope, the residue ranks, measures, closed face, (1), order properties, (2) and arbitrary quotients. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1139_v1.md#argument) | Whole argument from projection comparison through the single commutator, simple quotients, localization and both row comparisons. |
| [Finding](#finding) | [C991](../../claims/Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) | Tracial rank completeness and comparison using only centrality internal to the subring. |
| [Finding](#finding) | [C1020 splittings](../../claims/Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring) | Finite column summands, inner inverses and ranks of equivalent idempotents over a regular ring. |
| [Finding](#finding) | [C1020 localization](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) | Clearing full central denominators after reducing by the scalar prime. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#decision-reviewed-all-fields) | Existence and uniqueness on the tensor product of the complete simple quotient with the residue field. |
| [Finding](#finding) | [C1034](../../claims/Yin_C_A1034_v1.md#decision-reviewed-central-measure) | Measure, integral bound and square identities for the scalar restriction and the normalized positive masses on each simple quotient. |
| [Finding](#finding) | [C1035](../../claims/Yin_C_A1035_v1.md#decision-reviewed-specialization) | Zariski lower semicontinuity on the simple quotient, row power limits and the scalar normalized distance on finite unions. |
| [Finding](#finding) | [Goo78](../literature/Goo78/readme.md#unaudited-discovery-overview) | Comparison only with the statements of Theorems 3.3 and 3.6 and Proposition 3.5 in the journal edition. |

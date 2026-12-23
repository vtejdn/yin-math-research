---
author: Yin
---
# Minimal corners and cyclic rank extensions for moving kernels

## Finding

At 2026-12-23T16:10 UTC I independently reviewed the full statement and argument of [C1438 v1 through its initial decision](../../claims/Yin_C_A1438_v1.md#decision-initial) dated 2026-12-23T16:07 UTC.
I was an isolated reviewing agent for Yin with no role in developing the proof.
I read the submission, its mathematical prerequisites at the points of use, applicable rules and a standard algebra reference.
I received no development discussion, author defense or prior verdict on this submission.

**The claim passes at its stated scope.**
The common denominator gives the required faithfulness and detection of units, and the two compressions establish the natural extension for every specified cyclic quotient.
I found no mathematical gap.

### Rings and degrees

The coefficient rings meet the hypotheses of C1436 (1) at each site.
C399 v4 (8) applies to any unital involutive subring, so it applies to both group rings even when the coefficients vary.
In fixed matrix size the resulting discrete ranks form a finite set.
On the two products of regular closures this makes rank zero equivalent to zero on a set in the ultrafilter.
For both \(A\) and \(C\), a proper inclusion of principal right ideals gives a nonzero difference of nested generating projections, of rank at least \(1/d\).
Splitting off minimal right ideals therefore terminates.

Distinct cosets stay distinct simultaneously for each finite sum, so the independence over the affiliated kernel algebras in C1436 proves the crossed product assertion.
An orbit sum commutes with every successive matrix relative inverse by splitting along that projection at the sites.
This only requires commutation with the entries being inverted.
The equivalences in the simple blocks of \(A\) and their translates supply both the matrix units and homogeneous units in \(pBp\).
Their inverse equations hold in the site corners even if \(p_i\) is further decomposable there.

Each word relation holds on its own set in the ultrafilter.
At every site where the chosen character is onto, at least one generator has nonzero degree.
Finiteness of the tuple gives one generator of nonzero degree in the ultraproduct.
The resulting ordered image is finitely generated and torsion free.
The introductory possibilities are consistent even in elementary cases.
For example, the constant rational group algebra of the cyclic group of order three has a cyclotomic field summand whose identity splits over complex coefficients at the sites.
Also the degrees \(1,i\) in the cyclic groups \(\mathbb Z\) at sites \(i\) admit no nonzero fixed integral relation on a set in the nonprincipal ultrafilter.

### Compression and the two limits

For bounded coefficients, right multiplication on rows has domain multiplicity \(m\) and codomain multiplicity \(n\).
With all \(P+S\) outputs retained the restricted kernel is supported on \(P\) and contained in the global kernel.
Its projection is thus bounded above by the compression of the global kernel projection.
Left translations give identical diagonal trace contributions at all chosen group vectors, yielding the kernel bound \(|P|(m-r(X))\).
The same comparison for the range closure gives the upper bound in (2).
Discarding one output degree costs at most \(n\).
For affiliated coefficients each \(X_s^*X_s\) has degree zero, and \(C_0 X_s^*X_s C_0\le I\) makes the regularized terms bounded.
The right multiplier is invertible in the affiliated algebra both globally and after diagonal conjugation in the finite compression.

Preserving the distinct elements and additions of \(P\cup S\cup(P+S)\) also prevents a missing block from acquiring a spurious coefficient.
The change from group lifts to corner lifts factors through degree-zero matrices.
In the reverse factorization the two residual factors immediately beside each \(X_{s,i}\) are \(p_i\), which recover that block exactly.
Thus ranks agree in both directions.
Subgroup inclusions preserve these ranks by the coset decomposition in [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Dividing (2) by \(c|P|\) gives (3) since \(r(X)\le n\).

For fixed \(m'\), the transverse degrees of each block of \(Y_{m'}\) come from the corresponding degrees of \(X\), since \(t\) has zero transverse component.
The second compression has exactly the indicated product lifts in the stated order.
The relative transverse boundary tends to zero even after multiplication by the fixed column count \(nm'\), and the boundary is empty in transverse rank zero.
For \(X\) the enlargement in each transverse direction has bounded width, leaving at most \(2b_0/m'\) in the limiting relative boundary.
Consequently the distance from \(r_0(Y_{m'})/m'\) to \(r_0(X)\) is at most \(2nb_0/(cm')\).
The order of limits avoids any uniformity requirement on the site representatives.
Conjugation by \(t\) preserves the coefficient rank, and the nonnegative polynomial blocks agree with C814 (3).

### Division rings and independence

The normalized Sylvester rank has \(r_0(p)=1\).
Every nontrivial finitely generated subgroup of \(L\) admits one of the cyclic quotients just checked.
The trivial subgroup gives the division ring rank by elimination, so C814 applies with equal ranks.
The Schur recursion used by C1436 requires only actual invertible pivots, as seen in [C12 (13)–(19)](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations).
Each scalar in the division closure belongs to \(pCp\) and has integral normalized rank.
A nonzero one has full rank there and hence full rank in the site corners on a set in the ultrafilter by discreteness.
This supplies actual inverses in the ultraproduct corner.
The assembled matrix rings are generated by \(B\) and these adjoint-stable division rings.
Positive definiteness and regularity give the same matrix relative inverses as in the ambient ring by [uniqueness](../literature/JZ19/Yin_U001.md#regular-closure-definitions), forcing equality with \(C\).

For \(D_J\), adjoining \(1-p_i\) reduces each inverse to unit reflection under the subgroup inclusion.
For a fixed relation all the coefficient expressions and distinct integer degrees hold simultaneously on a set in the ultrafilter.
Fourier separation can use a different cyclic order larger than the degree span at each such site.
Multiplying each vanishing term on the right by its inverse corner unit shows that its coefficient vanishes.

### Sources and limits

The cited project results supply the indicated interfaces.
C1271 provides the comparison with ordered quotients of tuples, while the present proof establishes the required independence directly.
For the structure theorem invoked for \(\Gamma\), I checked and accept [The Stacks Project, Lemma 15.22.11 (3), Tag 0AUW](https://stacks.math.columbia.edu/tag/0AUW) as read on 23 December 2026.
It applies over the principal ideal domain \(\mathbb Z\) to this finitely generated torsion-free module.
I checked its statement, applicability and the projection argument for part (3), without reauditing the underlying general module results.
I found no unresolved source input at the inspected scope.
This review covers the argument of C1438 and the cited interfaces only.
It does not certify the underlying project proofs anew, convergence to a regular representation of the ultraproduct group or completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1438_v1.md#statement) | All ring, corner, rank, ordered degree, independence and natural extension assertions under the stated assumptions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1438_v1.md#argument) | Whole proof including (2), (3), the iterated limits, the division closure and the sitewise separation argument. |
| [Finding](#finding) | [C1436 v1](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Site denominators, coset independence, orbit coordinates, corner units, Schur realization and reassembly. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups in (8) for unital involutive subrings and finite length from bounded denominators. |
| [Finding](#finding) | [C814 v1](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Formula (3), its multiplication convention and the integrality implication with equal normalized Sylvester ranks. |
| [Finding](#finding) | [C1271 v1](../../claims/Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Comparison with the ordered quotient and independence condition for one finite tuple. |

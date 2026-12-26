---
author: Yin
---

# Independent review of resolvents under affiliated dilation

## Finding

At 2026-12-26T18:24 UTC I found the full statement and argument of [C1988 v1](../../claims/Yin_C_A1988_v1.md#decision-initial), dated 2026-12-26T18:22 UTC, correct under the stated hypotheses.
I reviewed the fixed submission for Yin in an isolated agent context and took no part in its development.
I formed my judgment from the mathematics of the submission and its inputs without drafts, development discussions, author defenses or prior findings on C1988.
I then checked the selected decisions and review coverage of the direct dependencies.
This finding concerns the full logarithm in a finite tracial algebra.
It gives no group-ring realization or completion assessment for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Resolvents and Brown probability

For distinct eigenvalues, applying their interpolation polynomials to a zero sum of eigenvectors in the right module isolates each summand.
Multiplication by \(S\) maps the module for \(\lambda\) bijectively to that for \(\lambda/c\), preserving dimension by equality of the support traces.
Thus no nonzero eigenvalue can have a nonzero kernel projection, since the finite sums of its translates would have unbounded dimension.
The same argument uses \(c^n\) for \(X^n\).
In a finite algebra injectivity gives dense range by polar decomposition, hence all the required affiliated inverses.

After replacing \(X\) by \(wX\), put \(R=(1-X)^{-1}\).
The scalar map \(z\mapsto z/(z-1)\) preserves plane null sets off its pole in both directions.
The integral of \(\log^-|r-u|\) over any bounded set of \(u\) is at most its integral over the unit disk centered at \(r\), uniformly in \(r\).
The Brown probability of \(R\) integrates \(\log^+|r|\), so the affine denominator \(D_z=z+(1-z)R\) has finite full logarithm for almost every \(z\).
For each such nonzero \(z\), the scalar denominator is nonzero almost surely and
\[
 \log^+|f_z(r)|\le \log^+|r|+\log^-|z+(1-z)r|.
\]
The numerator \(R-\xi D_z\) is affine, with nonzero constant value if its linear coefficient vanishes.
Subtracting \(\ell(D_z)\) from \(\ell(R-\xi D_z)\) gives the potential of \(R D_z^{-1}\) at every \(\xi\), including a possible value \(-\infty\).
This proves (6) by uniqueness.

The good sets for \(z\) and \(cz\) intersect in a conull set.
Both resolvents there belong to the logarithmic ring, as required by C1504, with no tail assumption on \(S\).
On the sphere \(f_z\) is invertible for \(z\ne0\) and \(f_{cz}=f_z\circ f_c\).
Cancelling the common pushforward gives invariance under \(f_c\) even if an intermediate map has a pole.
In the coordinate \(1-1/r\), all the disjoint half-open annuli between consecutive powers of \(c\) have equal mass, hence zero mass.
Only \(r=1,0\) remain, and both are fixed by every \(f_z\).
The denominator takes values \(1,z\) there, so all nonzero parameters work.
Undoing the scaling replaces \(z\) by \(z/w\) in the denominator calculation and yields (1) with \(p=\mu_R(\{1\})\).

### Invariant modules and limits

By C1505 the singleton projections have meet zero and join one, since the Brown mass of their union is one.
The row of projections has a right inverse in the affiliated algebra by its full final support, using the inverse of its modulus on the initial support.
The two right modules therefore sum algebraically to \(U\), and their intersection is zero by the meet identity.
The projection along this direct sum commutes with \(R\) by invariance of both summands, hence also with \(R^{-1}\) and \(X\).
If an affiliated unit \(T\) commutes with \(E\), both \(T\) and \(T^{-1}\) preserve the two summands, so their restrictions are inverse in the respective projection corners.

When \(p_1\ne0\), the Brown law of \(R\) in the normalized \(p_1\) corner is \(\delta_1\).
Its logarithm is zero, so \(R^{-1}\) belongs to that corner's logarithmic ring.
The potential difference for \((1-\xi)R-1\) and \(R\) is exactly \(\log|\xi|\), also at \(\xi=0\).
When \(p_0\ne0\), the same calculation in its corner uses \(1-R\) and \(X^{-1}=1-(1-R)^{-1}\).
The weighted invariant-corner identity passes a point mass to any nonzero invariant subcorner of the indicated operator.
All these calculations allow \(p=0\) or \(p=1\) by omitting the zero corner.

For \(t=e^{-Cn}\), the low projection of the first restriction at \(t\) has ambient trace tending to \(p\) by the root law at the positive continuity point \(e^{-C}\).
On its range the full \(X^n\) is defined and bounded by \(t\), since a closed operator composed on the right with a projection is closed and the affiliated product here is bounded.
This space meets the full strict high space only at zero, so projection onto the full low space preserves its dimension as the rank of the resulting map.
For \(X^{-n}\) the second restriction gives the other lower bound.
Polar decomposition identifies its low trace with the full high trace of \(X^n\) at \(t^{-1}\), including the endpoint.
Injectivity excludes mass at zero and the two full projections are disjoint, so the lower bounds force both limits.

Each inverse in (2) is a product of linear resolvents by factoring the scalar polynomial.
For \(C'>C\) the first restricted low cut at \(e^{-C'n}\) makes \(\|\zeta_n X^n\|\) on that cut at most \(e^{-(C'-C)n}\), with vanishing trace loss.
The reciprocal sequence gives the same estimate for the inverse on the second summand.
If \(1-Z\) is invertible and \(\|Z e\|\le\epsilon<1\), the image of \(e\) under \(1-Z\) is closed with equal trace and the inverse differs from the identity there by at most \(\epsilon/(1-\epsilon)\).
This proves the required inversion limit.
The reciprocal identity gives zero on the second summand, and right multiplication by the fixed affiliated idempotents recombines the limits by continuity in measure.
Replacing \(X\) by \(bX\) changes the exponential bound by at most \(|\log|b||\), and inversion swaps the two limits.
Finally the intertwining identity uses the admissible sequence \(a^n\), so passing to the limit requires no inverse of the intertwiner.

As a check on possible nonorthogonality, take injective contractions \(P,Q\) from C1328 (5) with \(PQ=e^{-d}QP\).
For \(P\) a small nonzero parameter gives a bounded resolvent and the high tail in (2) vanishes, hence \(E=1\).
For \(P^{-1}\) the idempotent is zero.
The pair \(\operatorname{diag}(P,P^{-1}),\operatorname{diag}(Q,Q^{-1})\) has dilation \(e^d\).
Conjugating both by the bounded shear with rows \((1,1),(0,1)\) preserves the resolvent hypothesis and carries the limiting idempotent by the same similarity.
The two new ranges are the first coordinate and the diagonal, which are nonorthogonal.

### Pencils and signed vectors

For the left fraction, multiplying \(AU_1+BU_2=1\) by the pencil inverse on the left gives the claimed formula because \((A-zB)^{-1}B=z^{-1}(R_z-1)\).
Conversely a logarithmic unit pencil gives both \(R_z\) and the displayed right inverse.
In the row polar decomposition \(N\) has full support since \(A\) is an affiliated unit.
The coisometry \(V\) and \(V^*\) transfer right inverses in either direction between the row and \(N\).
For the right fraction, \(U_1A+U_2B=1\) is multiplied on the right, and the column has an isometric polar factor by injectivity of \(A\).
Thus the side of each inverse and the order of its factors agree.
The relative pencil factor in (1) multiplies \(A-B\) on the right for the left fraction and on the left for the right fraction.
Multiplicativity gives (3), and the Brown atoms at zero of \(R_1\) and \(R_1-1\) have weights \(1-p,p\), respectively.
This gives precisely the two endpoint tests when the pencil succeeds.
Upon failure the full logarithm diverges negatively, while the affiliated factorization still excludes a kernel.

For \(AB=qBA\), conjugation by \(BA^{-1}\) multiplies both entries by \(q^{-1}\).
Choosing this conjugator or its inverse gives the scalar \(e^{-|\log q|}\).
Its truncated cost divided by \(T\) tends to zero by bounded convergence.
A logarithmic unit pencil would have bounded cost, violating C1328 (3) even at \(z=0\).
Conjugation by \(A\) scales both fractions by \(q\), so the two criteria apply with the appropriate orientation of the dilation.

Commuting the powers gives \(W_uW_v=e^{-d\det(u,v)/2}W_{u+v}\), hence a transverse conjugation scales \(W_v\) by \(e^{-d\det(u,v)}\).
Each idempotent commutes with all monomials and hence with the resolvents approximating every other idempotent.
The product range is invariant for all monomials and their inverses, and lies in each chosen summand.
Thus each signed monomial on that corner belongs to the logarithmic ring with Brown probability \(\delta_0\).
If zero belongs to the convex hull, a minimal convex representation has independent augmented columns because varying along a dependence eliminates a positive coefficient.
Solving the integer linear system gives rational coefficients.
Clearing denominators produces a nonempty product of determinant zero equal to a nonzero scalar, which is impossible.
Otherwise the nearest point of the hull defines the strict separating functional.
An empty list satisfies the half-plane assertion vacuously.
For each nonzero nonnegative integer combination of the signed vectors, the corresponding monomial belongs to the corner logarithmic ring by multiplication and has Brown mass only at zero by transverse similarity in that corner.
For a lattice vector in the real cone, minimal support gives independent columns without augmentation, so clearing rational coefficients proves exactly the positive-power assertion.

### Inputs and scope

I checked the selected conclusions against [R1463](Yin_R_A1463_v1.md#finding), [R1464](Yin_R_A1464_v1.md#finding), [R1281](Yin_R_A1281_v1.md#finding) and [R1929](Yin_R_A1929_v1.md#finding) at the uses below.
R1464 took the initial C1504 assertions as premises, and R1463 covers those same assertions on the selected version.
I used the HS07 author-edition inspections in U001 and U002 for the logarithmic ring, full determinant, Brown potential and weighted corners at statement and applicability depth, without a new audit of the original proofs.
The two supporting comparisons supply no premise of the proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1988 v1 proposal](../../claims/Yin_C_A1988_v1.md#decision-initial) | Fixed submission and the actual uses of its six dependencies and two comparisons. |
| [Finding](#finding) | [C1988 v1 statement](../../claims/Yin_C_A1988_v1.md#statement) | All hypotheses and conclusions, including endpoint masses, both fractions and the signed cone. |
| [Finding](#finding) | [C1988 v1 argument](../../claims/Yin_C_A1988_v1.md#argument) | Whole proof of (1)–(6), the affiliated splitting, all limits and the simultaneous assertions. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Arbitrary affiliated similarity of two logarithmic operators for the paired resolvents and transverse dilations, and continuity of products in measure. |
| [Finding](#finding) | [C1505 v1](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Invariant singleton projections, meet and join, trace weights, root laws for the two restrictions and convergence in measure. |
| [Finding](#finding) | [C1328 v1](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Absolute cost bound (3) for the conjugator and pencil, with the contractions in (5) used separately to check nonorthogonality. |
| [Finding](#finding) | [C1962 v1](../../claims/Yin_C_A1962_v1.md#decision-reviewed-log-area) | Oriented monomial law, inverses, powers, scalar products on closed paths and transverse dilations. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring operations, unit criterion, reciprocal singular laws and multiplicativity including zero determinant. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness by the full potential, integrable positive logarithm and normalized invariant corners with trace weights. |
| [Finding](#finding) | [C1983 v1](../../claims/Yin_C_A1983_v1.md#three-entries-with-a-common-denominator) | The common-denominator comparison motivates the scalar pencil tests. |
| [Finding](#finding) | [C1961 v1](../../claims/Yin_C_A1961_v1.md#statement) | Comparison to (2) on escape from moving intervals, with the new two tail proportions restricted to powers under the resolvent hypothesis. |

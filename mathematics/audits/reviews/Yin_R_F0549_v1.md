---
author: Yin
---

# Independent review of the planar comparison for sublinear transpose rank

## Finding

I reviewed the argument for Yin at 2026-12-26T04:24 UTC.
I was the isolated reviewing agent and took no part in developing the argument.
I received the fixed [candidate](../../claims/Yin_C_F0546_v1.md#decision-defect-candidate) dated 2026-12-26T04:16, its selected mathematical inputs, the Task scope and the applicable rules.
I checked the statement and the entire proof through the last subsequence argument without consulting development discussions or earlier reviews.
I used the fixed dependency results at their indicated scopes and checked the applications and changes to their arguments.
This review does not reprove their full antecedent chains.

**Verdict.** I find the quantitative bound (3), the implication from (1) to (2) and the stated weak convergence consequences proved at the specified scope.
The result holds for each coupling on one event for all qualifying sample subsequences.
The free trace gives the factor \(q\) with the normalization \(1/n\).
A common deterministic diagonal unitary conjugation preserves the entry assumptions as well as the determinant.
The proof has no outstanding mathematical gap for these conclusions.
It gives no general existence of invertible sizes, absolute determinant normalization, fixed-level limit or completion of the broader Task.

### Scope of the rank hypothesis

The informal comparison to “small average transpose discrepancy” has no specified norm or averaging convention.
I accept the point that approaching a signed line does not ensure (1).
For example take a scalar block with zero drift, noise coefficient one and independent centered imaginary Gaussian strict upper entries of second moment \(1/n\) and add \(n^{-1}I\) on the diagonal.
The defect has rank \(n\), even though its normalized squared Hilbert–Schmidt norm tends to zero.
Conversely (1) gives no such norm bound for the full sample.
For the same off-diagonal law take just one diagonal entry \(n\) and all others zero.
The defect then has rank one and normalized squared Hilbert–Schmidt norm \(4n\), under (L-off) and (D-trunc).
Both examples are invertible almost surely on even sizes since their determinants are nonzero polynomials in the Gaussian variables, as seen by pairing the sites in disjoint two by two blocks.
No implication to an unqualified average norm should be inferred.
Any separate comparison of that kind would need a specified discrepancy and a proof for it.

### Preparation and determinant estimate

The enlarged space contains the column ranges of the Schur correction and its transpose.
Consequently (4) holds with no bound on the changed principal inverse.
The original ranges and exposure order remain available for the tail, the force tests and recovery.
In particular the extra polynomial tests can restrict the event without changing the product law used for selection.
Only the exponentially accurate graph cuts need to be subtracted from the hypothesized failure probability.
The threshold comparison with the sample error is part of the event and has summable unconditional exceptions.

The initial spaces can be chosen measurably by the indicated rational approximation.
At fixed size, at every point satisfying the tighter bound, convergence of projections gives eventual success for the relaxed bound.
Integrating the failure indicators gives the claimed approximation in area.
This fixes \(P_0\) before taking supremum norms over levels.
The additional tests are norms of polynomial expressions after removal of their common scalar.
Averaging the oscillation losses over pivots suffices because only a fixed fraction must pass.
Outside (5) the initial estimate costs at most \(100\alpha n+o(n)\) in the log norm and twice this in the log test.

On (5), the rank-one term of the scaled adjugate at a regular pivot dominates its remainder even after the two coordinate losses \(e^{-b^4}\).
Division gives the column errors \(e^{-t+u+o(n)}\).
In \(P_0R\) this error multiplies a leading term bounded by \(e^{t-u+o(n)}\) by the index-two projection, and the remaining singular terms are bounded using their own indices and the tail.
This also works for the transpose.
For a two-dimensional restriction the mixed determinant term is linear in the rank-one summand.
Replacing its second vector by the first costs \(e^{d_*-m+o(n)}\).
The remaining quadratic form sees only the symmetric part of the adjugate, which is linear in the restricted matrix in this dimension.
Its cost is \(e^{s_*-2m+o(n)}\), zero for \(\Gamma_j=0\).
This verifies both terms in (9).
If \(m_1<t/2\), then \(m_1\ge u\) and \(h_*\le m_1+a_*+10\alpha n\).
Under (11) one has \(m_2>m_1+20\alpha n\), giving all three margins in (12).
When \(m_1=t/2\) the projected norm itself suffices.

### First improvement

Every selected central corner is regular, and the disjoint changes affect only the first channel.
Hence the deleted inverse is common and each axis has a force of norm at least \(1/(3n)\) away from the central coordinate.
The lower bound on \(\Delta\) follows because the skew part of \(R\) is at most \(e^{u+o(n)}\) while the whole skew part has norm \(e^{d_*+o(n)}\).
Polarization of (15) at the central coordinate controls \((y')^p-x^p\).
Subtracting its product with the first form leaves a product of two forms with norm at least a constant times \(\Delta\|x^p\|\).
Thus the loss before truncation is at most \(e^{O(b^4)}\) relative to \(\Delta\).
Discarding singular values below \(\Delta e^{-b^5}\) preserves this lower bound up to a constant.
In the remaining frame, the off-source error in the original orientation is at most
\[
  Cn\epsilon e^{b^5+O(b^4)}/\Delta
      \le e^{a_*-d_*+o(n)}\le e^{-b^4}.
\]
The transpose columns here use (4) in that same orientation.
The polynomial on the first row of the frame has coefficient norm at least its symmetric matrix norm.
The degree-two observation at the specified point therefore survives restoration of the discarded terms, for all axes outside the stated fraction.

The unchanged central cofactor compares scales across corners, and the cofactor at \(i\) compares regular bases within its exterior fiber.
The minimum corner score and the maximum reference score give the required ordering for the two product comparisons.
No ordering of \(m_1\) is used.
At a sampled point the matching error after eight deletions is at most \(e^{-t/2+o(n)}\sqrt{D_*}\).
At or above the threshold in the proof of (17), division by the diagonal factor costs at most \(e^{-m_1+\alpha n/4+o(n)}\) in the resulting response bound.
Below it the matching error is exponentially smaller than the sampled separation \(e^{-t+m_1-o(n)}\).
After four further deletions both restricted products have coefficient bound \(e^{-t+o(n)}\), so division by the opposite form gives \(e^{-m_1+o(n)}\), including when \(D_*=0\).
Only a fixed triple is sampled at a time.
Fixing the exception set on a positive-probability subset allows annulus transfer uniformly at the unrestricted heights.

The retained exterior mass exceeds the ordered selection error after fixing the minimizing corner.
Two alternatives lose at most 24 of 100 axes together, so one axis works on at least half the marks in both orientations.
Cofactor rescaling and division by the distinguished weight fit inside the slack for \(\sigma=m_1-\alpha n\).
The central coordinate and force bound give the required minimum stretch.
Only the first column needs the full residual bound in each orientation.

### Second improvement

Ordering by \(t-d_*\) controls the difference of the two normalized columns at the changing center on each alternative.
Deleting that coordinate leaves exactly the same inverse on the base and alternatives.
The last estimate in (20) uses \(u+a_*<t\).
At sampled points the two diagonal inverse entries need only lower bounds and a controlled ratio, which follows from \(\beta_i/\beta_j\).

In (21), multiplying the deleted inverse by \(X\) on the left and \(Y^{\mathsf T}\) on the right leaves it unchanged and kills the leading term of the original inverse.
The column and row formulas then bound
\[
   |(w')^{\mathsf T}XRe_i|,\qquad
   |(w')^{\mathsf T}Y R^{\mathsf T}e_i|
\]
by \(e^{o(n)}\) using \(R_i^{\mathsf T}w'\) and \(R_iw'\), respectively.
The identities also hold when \(i=j\).
The choice of \(a'\) cancels \(x^{\mathsf T}a'\), and \(u+d_*<t\) absorbs the error of \(Y^{\mathsf T}a'\) in the preliminary bound on the two deleted images.
Pairing the small vector \(w'+v'\) against \(R_i^{\mathsf T}a'\) avoids a factor \(e^u\).
The two scalar bounds above control the rank-one corrections by \(e^{-t+o(n)}\) and the replacement of \(Y^{\mathsf T}a'\) by \(a'\) by \(e^{-t+d_*+o(n)}\).
This verifies (22) at its claimed scale.

Multiplication by \(\beta_j^2 x_i/\Gamma_j\) yields precisely the weighted wedge, with a fixed base column for every mark.
Its bound transfers separately for each mark since the resulting expression is polynomial.
The lower bound (18) and the zero second entry at the pivot give minimum stretch off the small submean exception.
Off the pivot the second residual equals the scaled restriction of \((L+L^{\mathsf T})R^{\mathsf T}a\).
Restricting the approximating enlarged-range vector bounds the distance by \(e^{-s_*+a_*+o(n)}\).
This suffices after orthonormalization for enlarged linear visibility.
The graph observation is simultaneous over the resulting points and columns.
The final ordinary recovery uses only the first column, whose original full residual is at most \(e^{-t}\).
The second leading line follows from the skew bound and (12).

### Limits and quantifiers

Both recovered distances absorb the submean cofactor loss and the additive error \(e^{-t+u+o(n)}\).
The relative errors \(n^{-\rho}+w/g_0+b^{-60}\) are \(o(1/b)\), with the separate fixed \(\delta\) loss in the second test.
The two integrated failure bounds are summable over sizes and grid disks.
Intersecting the remaining points with the tests leaves a common choice of \(z_*\).
The additional dimensions per chart cost \(O(n^{1/100+1/5})\), with each common space counted once.
The successive fixed tolerances give both vanishing exceptional area and sublinear total dimension.

At fixed size continuity of the inverse and its exterior square permits the strengthened deterministic principal perturbation by bounded convergence.
The exterior square controls every directional determinant since a wedge of two unit vectors has norm at most one.
The additional inverse tolerance controls the right side of (3) even for large \(\epsilon\).
Enlarging the removed spaces is contractive in both tests.
In the common complementary coordinates with isometry \(U\), the inverse block is \(U^*\mathcal B\bar U\), so the skew determinant comparison applies with both sets of omitted sites included.
Convergence in area after subtracting its scalar, together with the centered exponential estimate, yields all the finite local norms on every sheet.

For a prescribed rank bound, evaluation at the fixed basis points gives zero coefficient error at \(r_n=a h_n\).
Replacing any valid constants by the stated unit-disk means changes them by \(o(1)\).
This makes the failure tests measurable with countable disk, norm and tolerance choices.
On a positive-probability failure event, the disjoint deterministic intervals in the proof miss the required rank-restricted failures only finitely often almost surely by summability.
Their deterministic rank bound would then violate the prescribed-bound conclusion.
No independence across sizes enters this argument.
The finite sum in the affine comparison gives weak convergence on the sphere when every noisy block qualifies along the nonzero projective sizes, and on the plane along exact sizes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rank hypothesis](../../claims/Yin_C_F0546_v1.md#statement) | Field invertibility, deterministic gauge, sample subsequences, all finite local norms and weak consequences, with the discrepancy qualification above. |
| [Finding](#finding) | [Grid and preparation](../../claims/Yin_C_F0546_v1.md#argument) | Original and enlarged ranges, principal change, heights and measurable initial projections. |
| [Finding](#finding) | [Quantitative bound](../../claims/Yin_C_F0546_v1.md#quantitative) | Sample error, arbitrary prescribed sublinear cutoff, level-independent compression and area conclusion. |
| [Finding](#finding) | [Pivot expansion](../../claims/Yin_C_F0546_v1.md#pivots) | Cofactor lower bounds, projected remainders and both terms of the directional determinant. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_F0546_v1.md#plan) | All cases in (5) and (10)–(12), including a zero symmetric test. |
| [Finding](#finding) | [Conditional events](../../claims/Yin_C_F0546_v1.md#selection) | Order of exposure, polynomial probabilities, enlarged observation and original recovery. |
| [Finding](#finding) | [Quadratic test](../../claims/Yin_C_F0546_v1.md#first) | Force bound, relative lower bound, truncation and observation in one orientation. |
| [Finding](#finding) | [Ordered responses](../../claims/Yin_C_F0546_v1.md#matching) | Revised matching scale, exceptional axes, wedge recovery and two leading lines. |
| [Finding](#finding) | [Pivot change](../../claims/Yin_C_F0546_v1.md#second) | Alternative ordering, deleted equations and the contractions in (19)–(22). |
| [Finding](#finding) | [Symmetric column](../../claims/Yin_C_F0546_v1.md#second-recovery) | Polynomial transfer, column stretch, restricted residual and leading-line comparison. |
| [Finding](#finding) | [Final comparison](../../claims/Yin_C_F0546_v1.md#finish) | Summation, removal of perturbation, area limits, centering and deterministic intervals. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array conditions and scope under arbitrary couplings. |
| [Finding](#finding) | [Array conventions](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, off-diagonal Lindeberg condition and diagonal truncation. |
| [Finding](#finding) | [Ordinary estimates](../../claims/Yin_C_F0502_v1.md#statement) | Strict tuple, two orientations, source visibility and logarithmic singular tail. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0510_v1.md#statement) | Projective and exact sizes, scalar shifts and weak limits. |
| [Finding](#finding) | [Numerical defect](../../claims/Yin_C_F0545_v1.md#statement) | Prescribed cutoff, sample scale and reduction from field rank. |
| [Finding](#finding) | [Retained candidates](../../claims/Yin_C_F0545_v1.md#centers) | Uniform increment bounds and surviving cuts. |
| [Finding](#finding) | [Revelation order](../../claims/Yin_C_F0545_v1.md#sites) | Original ranges and conditional product law. |
| [Finding](#finding) | [Enlarged observation](../../claims/Yin_C_F0545_v1.md#visibility) | Common orientation, bounded source sets and area quantifiers. |
| [Finding](#finding) | [Polynomial convention](../../claims/Yin_C_F0539_v1.md#statement) | Coefficient norm, widths and two thresholds in the enlarged estimate. |
| [Finding](#finding) | [Mark convention](../../claims/Yin_C_F0441_v1.md#statement) | Reflected increments, magnitude, probability and cut definitions. |
| [Finding](#finding) | [Rank-two tests](../../claims/Yin_C_F0544_v1.md#statement) | Skew norm, directional determinants and comparison constants. |
| [Finding](#finding) | [Skew comparison](../../claims/Yin_C_F0544_v1.md#brown) | Rank-one coefficient, identity left multiplier and simultaneous enlargements. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic approximation and summable exception argument. |
| [Finding](#finding) | [Initial spaces](../../claims/Yin_C_F0524_v1.md#statement) | Projection bounds for both orientations from index two. |
| [Finding](#finding) | [Bordered heights](../../claims/Yin_C_F0524_v1.md#heights) | Degrees, grid counts, good area rate and singular ratios. |
| [Finding](#finding) | [Integrated oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Normed polynomial tests with dimension-independent constants. |
| [Finding](#finding) | [Ordinary recovery](../../claims/Yin_C_F0523_v1.md#statement) | Force estimate, site set, original ranges and common coordinate axes. |
| [Finding](#finding) | [Ordered selection](../../claims/Yin_C_F0523_v1.md#selection) | Scores, labels, retained alternatives and packet weights. |
| [Finding](#finding) | [Two-column recovery](../../claims/Yin_C_F0523_v1.md#recovery) | Threshold, stretch, dimension and full residual of the first column. |
| [Finding](#finding) | [Observation step](../../claims/Yin_C_F0523_v1.md#wedge) | Separation of linear visibility from the final ordinary recovery. |
| [Finding](#finding) | [Graph observation](../../claims/Yin_C_F0522_v1.md#statement) | Uniform implication for all selected points and marked configurations. |
| [Finding](#finding) | [Central cube](../../claims/Yin_C_F0442_v1.md#statement) | Designations, disjoint axis changes and retained exterior probability. |
| [Finding](#finding) | [Scalar deletion](../../claims/Yin_C_F0525_v1.md#cube) | First-channel affine changes on the central cube. |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_F0525_v1.md#scale) | Cofactor identities on regular corners and exterior fibers. |
| [Finding](#finding) | [First column](../../claims/Yin_C_F0525_v1.md#recovery) | Subtraction of weighted wedges and the source force test. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0473_v1.md#proof) | Maximal reference and the first eight exceptional axes. |
| [Finding](#finding) | [Change identities](../../claims/Yin_C_F0473_v1.md#responses) | Both kernel restrictions and four further deletions. |
| [Finding](#finding) | [Fixed exceptions](../../claims/Yin_C_F0473_v1.md#transfer) | Uniform forbidden-pair probability by fixing a common set of axes. |
| [Finding](#finding) | [Sheet labels](../../claims/Yin_C_F0523_v1.md#labels) | Application of algebraic transfer to the response expressions. |
| [Finding](#finding) | [Annulus sampling](../../claims/Yin_C_F0492_v1.md#statement) | Pointwise lower bounds and uniform upper transfer at arbitrary heights. |
| [Finding](#finding) | [Area moments](../../claims/Yin_C_F0506_v1.md#statement) | Centered exponential estimate for a nonzero algebraic determinant. |
| [Finding](#finding) | [Passage to local norms](../../claims/Yin_C_F0506_v1.md#limit) | Bounded centers and all finite powers from area convergence. |

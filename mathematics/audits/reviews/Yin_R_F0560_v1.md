---
author: Yin
---

# Independent review of Brown convergence with one factorized occurrence

<a id="finding"></a>
## Scope and verdict

At 2026-12-26T05:40 UTC, an isolated Codex reviewer for Yin checked the full statement and argument of [the candidate](../../claims/Yin_C_F0557_v1.md#statement) in the version with [decision of 2026-12-26T05:33](../../claims/Yin_C_F0557_v1.md#decision-arbitrary-candidate).
The reviewer took no part in development and received the fixed mathematics, applicable rules and review scope without development discussions, defenses or prior findings.
This is an initial independent review.

The proof establishes the strict comparison (2), its top coefficient and square expression consequences, and in particular the all-size conclusion for each fixed scalar \(A(y)+B(y)xC(y)\) with \(B,C\ne0\).
**I found no outstanding mathematical gap or required correction.**
I checked the cited results at the interfaces used below, including the changes to the earlier proofs.
I take the established input results at their stated scopes without a new audit of their full ancestry.
I found no missing source for a substantive step added in this version.

### Reduction and scalar equations

The unit-disk mean on one sheet fixes the same centering convention on every subsequence, since changing to that mean costs at most the mean absolute error there.
A positive-probability failure has a witness among countably many disks, norm orders and tolerances.
After removing the null exceptions for the cutoffs \(1/j\), one can choose successive deterministic intervals so that the probability of missing a failure below the corresponding cutoff on that event is at most \(2^{-j}\).
Summability then contradicts convergence along the deterministic sequence of retained indices with energy tending to zero.
This reasoning allows arbitrary dependence across sizes.

For a diagonal unitary \(S\) with \(S^2=P\) minimizing the phase energy and marked zero-diagonal part \(W^\circ\), one has
\[
 S\big(X_0+X_0^{\mathsf T}\big)S=P W^\circ+(W^\circ)^{\mathsf T}P,
 \qquad X_0=S W^\circ S^{-1}.
\]
The second gauge uses the fitted diagonal for these laws.
The unitary transformations of the columns in the two orientations are inverse to each other.
Using half the dimension allowance in the final gauge leaves room for the sum of the two output images on returning to the first gauge.
This gives a scalar multiple of the identity in the final coordinates.
Neither gauge changes the array hypotheses or the finite determinant.

The auxiliary triangular inverse uses only a finite sum in the strictly upper triangular part.
The two residuals have ranges in the coefficient images of the kernels of the constant diagonal evaluation and its transpose, respectively.
These spaces have dimension \(o(n)\) and are independent of \(X\).
The omitted first columns contribute the ranges of \(X\) and \(\bar X\) on the omitted axes, together with the two drift ranges.
Thus for each prescribed \(T_0\) the original output plus the bounded source axes uses only independent data and entries meeting \(T_0\).
Enumerating the site and source sets stays within the list allowance.
This verifies the exposure needed for the many-column implication even though the actual \(T_0\) is selected from the data.

In (6), if a positive area persisted, a branch would supply \(p\) evaluations with uniformly invertible coefficient matrix by linear independence of the germs.
The sum of the approximation ranks is below \(3p(l_n+1)\), hence at most \(k_n\), and the combined error is \(o(\epsilon)\) when \(\epsilon>0\).
When \(\epsilon=0\) the lower bound is automatic.

### First experiment

The first product retains all eligible edges within \(V_0\).
The later erasure and the restricted heights may vary with the member.
The marked cut bound applies to each member's surviving regular centers because it holds simultaneously for the cuts.
The designations on the present marks guarantee survival of the central pivot at every corner.
The changing leaves lie in the original set \(V_0\) and may belong to the subsequent erasure.
Deletion of the central coordinate fixes the inverse used in the affine increments, with disjoint nonempty changes on the different axes.

Ordering by the minimum corner height \(t\) keeps the full determinant and cofactor estimates at the base scale, up to \(e^{O(w)}\).
Across an exterior star the cofactor at its regular center is unchanged, so the comparison uses a common scale.
With \(D_*\) the absolute scaled second cofactor, the equal-label error is bounded by \(e^{o(n)}\sqrt{e^{-t}D_*}\).
For \(D_*\ge e^{-t+2m_1-\alpha n/2}\) division gives \(e^{-m_1+\alpha n/4+o(n)}\).
Otherwise the error is at most \(e^{-t+m_1-\alpha n/4+o(n)}\).
The two comparisons with the reference remove at most eight axes and the response quadratic at most four more.
Outside annulus probability \(o(1)\) for each comparison, at least one of the thirteen axes in (10) therefore still separates the normalized forms by \(e^{-t+m_1-o(n)}\) at the sampled point.
The product bounds on the two kernels give \(e^{-m_1+o(n)}\), including at \(D_*=0\).
Only the starting member's \(m_1\) enters.
The annulus loss fits the remaining slack.

Two permitted alternatives lose at most 24 axes per mark, so one common axis retains at least half the supplied marks.
The packet comparison uses the actual row and reversed column weights separately.
The full unforced columns have residual at most \(e^{-t}\) at their own scale and the other residuals vanish off the prescribed sites.
In this branch \(m_1-\alpha n\ge9\alpha n\), so the two recovery bounds and the cofactor division give the requested full distances.
Consequently a failure leaves a member with fewer than \(sn\) usable centers.

### Simultaneous columns

Sampling \(h-1\) axes loses at most \(12hn/m\) additional centers in expectation.
Including the usable centers, the irregular sites, the sites outside \(V_0\) and the central pivot still fits \(\rho n\) without charging \(T\).
For a unit coefficient vector \((c_0,c')\), the norm of the corresponding full column combination is at least
\[
 \max\big\{|c_0|,\ \|c'\|/(3n^5)\big\}.
\]
Indeed its pivot coordinate is \(c_0\), and the disjoint forces away from the pivot have combined norm at least \(\|c'\|/(3n)\) before applying the force bound.
Ordinary visibility after normalization leaves a first-channel entry of the required size even after deleting any \(n/4\) sites.
This verifies the stretch condition on \(F\).

At the good sites the gap and pivot bounds control the ratios and their reciprocals by \(M_n\).
Where (10) fails, dividing the wedge by the base coordinate gives the entrywise error used in (11).
The common output, stretch, error and rank tests now give (12).
Since \(\lfloor\delta n\rfloor+1\le3(l_n+1)\) at this stage, (6) implies
\[
 \epsilon\le e^{b^2} L_n\tau\le e^{-t+m_1+o(n)}.
\]
Thus \(d_*=h_*\ge m_1+10\alpha n\).
The skew part of the remainder has norm at most \(2e^{u+o(n)}\), too small to account for the skew height.
The rank-one term gives (14).
The central coordinate of \(v=y'-zx\) controls \(|1-z|\) even if that site is a phase exception.
It follows that \(\|v\|\ge e^{-t+d_*-o(n)}\).
Modulo the enlarged output and the central axis the only residual is that of \((U+U^{\mathsf T})y'\).
By (5) its norm divided by \(\|v\|\) is at most \(e^{-10\alpha n+o(n)}\).
Scalar visibility contradicts (12) on the intersection of the two large site sets.

### Second experiment

Here exposing the entries meeting \(A\) fixes \(T\) given the independent data.
After exposing the entries meeting \(T\), the thinned graph uses only candidate data.
The cutoff \(u_n\le\epsilon\) is tested on each member.
It is never imposed on the independent marks in the conditional law.
The retained site set exceeds \(0.9n\) eventually on the size tests and has the fixed cut margins required by the packet proof.

The normalized differences use the same deleted inverse at \(i\) because all changes are in its row and column.
Restriction to \(I\) preserves the formulas since the packet is supported there.
The order \(t-d_*\) controls \(R_i v_i-R_i^{\mathsf T}w_i\) by \(e^{-t+d_*+o(n)}\).
The separate bound on \(R_i w_i\) uses \(u+a_*<t\).
For \(a'=a_0-e_j x^{\mathsf T}a_0\), the two deleted inverse identities give
\(\|R_i a'\|+\|R_i^{\mathsf T}a'\|\le e^{o(n)}\)
using the projected suprema and \(u+d_*<t\).
In particular
\[
 |(a')^{\mathsf T}R_i(w_i+v_i)|\le e^{-t+a_*+o(n)} .
\]
This contraction avoids the factor \(e^u\) in the final error.
The remaining pivot corrections and the division by \(\Gamma_j\) give the wedge bound \(e^{-s_*+h_*+o(n)}\).
The strict inequalities in (16) follow from \(m_1<t/2\), \(h_*\le m_1+20\alpha n\) and \(s_*>2m_1+80\alpha n\).

The two deleted equations have identical first-channel force modulo the output and central axis.
Subtracting them leaves the defect acting on \(R^{\mathsf T}a_0\), so the scaled residual is at most \(e^{-s_*+a_*+o(n)}\).
The second column vanishes at the central pivot, where the first is \(\beta_j\).
The two submean lower bounds thus give the required minimum stretch off the small area, and the loss in normalizing combinations fits (16).
The enlarged scalar observation supplies linear visibility.
Only the original full first column needs the original recovery estimate, and the skew-adjugate bound transfers the conclusion to the transposed restricted line.

### Limits and applications

For fixed fractions the width, cube, packet and recovery parameters are finite.
The many-column tests have jointly measurable inputs and a countable cutoff exhaustion, with a finite prefix eventually sufficient at almost every point by tightness.
The output factors have logarithm \(o(n)\) at each such fixed test.
One may delay the deterministic stage changes to make tail failures summable before choosing the enlarged erasure for \(k_n=o(n)\).
The first graph uses the original centers, so this choice requires no rate for \(|T|/(\rho n)\).
The second graph needs only fixed fractions.

The pointwise \(n^{-6}\) bounds concern failures intersected with the tests.
The separate \(n^{-4}\) cutoff exception is summable on its own.
Integration and Markov over \(O(n^{1/100})\) disks leave room for a common specified point after the height, projection and oscillation losses.
The additional dimensions per chart cost \(O(n^{1/5+1/100})\), with common spaces counted once.
The projected determinant estimate costs at most \(84\alpha n+o(n)\) in the uncapped gap case, including both distance errors.
At the cap use the projected norm, and outside the gap the initial bound costs at most \(200\alpha n+o(n)\).
These suffice on decreasing the tolerances.

Approximating both the inverse and its second exterior power preserves the two tests under compression.
Lifting uses the auxiliary residual ranges in both orientations.
The regularized scalar Schur matrix still has bounded entry degrees and tight coefficient singular laws, so the signed minor comparison uses degree \(o(n)\).
These steps give (2) modulo a common scalar on all field-invertible sizes, without eventual invertibility or a fixed-point logarithm claim.

Degree \(rn\) forces every marked letter into exactly one diagonal block and every block to attain its degree bound.
The unmarked blocks reduce to constant tuples.
A block containing another mark has the positive energy comparison, and one with only \(x_1\) has top term \(\det X_1'\det H\) after normalization.
The factor property gives the required auxiliary hypothesis.
For square factors the simultaneous substitution ensures nonvanishing, and for scalar polynomials the weighted cyclic shifts supply it for both nonzero factors at once.
Word chains are exact through all sizes.

The free potential carries the output factor \(m\), matching projective root mass \(1/(mn)\) per root.
The Laplacian removes the scalar, and the limiting probability has full finite mass.
For the everywhere exact polynomial realization, bounded convergence of each bounded continuous test gives weak convergence of the means.
Normalized Gaussian noise preserves each required positive energy by the phase-independent Gaussian contribution.
The Taylor approximation needs just one sufficiently small deterministic sequence, available under the conclusion for each sequence.
The bounded centered kernel gives all stated finite positive moments with the errors set to zero off the specified events.
Ordinary potentials retain the scalar logarithmic moment criterion, and the polynomial power conclusions retain their additional hypotheses.
This finding covers each fixed factorization or realization at its stated scope.
It supplies no general sum-of-products theorem or completion of the full exploratory Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C557 v1 statement](../../claims/Yin_C_F0557_v1.md#statement) | All fixed scalar, square and realization conclusions under the given laws. |
| [Finding](#finding) | [C557 v1 strict](../../claims/Yin_C_F0557_v1.md#strict) | Strict block hypothesis, normalization, sheets and field-invertible sizes. |
| [Finding](#finding) | [C557 v1 argument](../../claims/Yin_C_F0557_v1.md#argument) | Subsequence quantifiers and both deterministic conjugations. |
| [Finding](#finding) | [C557 v1 equations](../../claims/Yin_C_F0557_v1.md#equations) | Two scalar equations, output spaces, coefficient scale and (6). |
| [Finding](#finding) | [C557 v1 thresholds](../../claims/Yin_C_F0557_v1.md#thresholds) | Gap, projected spaces, both targets and many-column tests. |
| [Finding](#finding) | [C557 v1 first](../../claims/Yin_C_F0557_v1.md#first) | Original graph, common corner, thirteen axes and recovery. |
| [Finding](#finding) | [C557 v1 columns](../../claims/Yin_C_F0557_v1.md#columns) | Full stretch, exceptional sites, phase fitting and skew contradiction. |
| [Finding](#finding) | [C557 v1 second](../../claims/Yin_C_F0557_v1.md#second) | Retained product law, reflected error, transport and recovery. |
| [Finding](#finding) | [C557 v1 schedule](../../claims/Yin_C_F0557_v1.md#schedule) | Fixed-stage constants and tests, dimensions, area and inverse approximation. |
| [Finding](#finding) | [C557 v1 conclusion](../../claims/Yin_C_F0557_v1.md#conclusion) | Lifting, signed minors, top coefficient assembly and all consequences. |
| [Finding](#finding) | [F0013 v2 input-model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, variances, Lindeberg condition and diagonal truncation. |
| [Finding](#finding) | [F0012 v4 axis-a-lindeberg](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question and arbitrary cross-size coupling. |
| [Finding](#finding) | [F0012 v4 axis-b-operators](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed outputs and rational domains. |
| [Finding](#finding) | [F0012 v4 axis-c-modes](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential and moment scope relative to the exploratory contract. |
| [Finding](#finding) | [C393 v1 statement](../../claims/Yin_C_F0393_v1.md#statement) | Additional hypotheses and power ranges for polynomial outputs. |
| [Finding](#finding) | [C551 v1 statement](../../claims/Yin_C_F0551_v1.md#statement) | Exact and projective events for the prescribed square expressions. |
| [Finding](#finding) | [C551 v1 criterion](../../claims/Yin_C_F0551_v1.md#criterion) | Degree, rank and proportionality assumptions retained. |
| [Finding](#finding) | [C551 v1 argument](../../claims/Yin_C_F0551_v1.md#argument) | Inheritance by factors and constancy of strict diagonal tuples. |
| [Finding](#finding) | [C551 v1 triangular](../../claims/Yin_C_F0551_v1.md#triangular) | Finite triangular sums, both residuals, lifting and regularization. |
| [Finding](#finding) | [C551 v1 factor](../../claims/Yin_C_F0551_v1.md#factor) | Rank and degree allocation and the single-mark auxiliary determinant. |
| [Finding](#finding) | [C551 v1 noise](../../claims/Yin_C_F0551_v1.md#noise) | Substitution, realization and transfer of the fixed expression classes. |
| [Finding](#finding) | [C550 v1 statement](../../claims/Yin_C_F0550_v1.md#statement) | Original normalized strict setup and scope of the comparison. |
| [Finding](#finding) | [C550 v1 argument](../../claims/Yin_C_F0550_v1.md#argument) | Elimination with omitted columns in both orientations. |
| [Finding](#finding) | [C550 v1 threshold](../../claims/Yin_C_F0550_v1.md#threshold) | Bounded inverse evaluation on a positive-area set. |
| [Finding](#finding) | [C550 v1 pivots](../../claims/Yin_C_F0550_v1.md#pivots) | Restricted cofactors, projected remainders and rank-two bounds. |
| [Finding](#finding) | [C550 v1 first](../../claims/Yin_C_F0550_v1.md#first) | Skew height and the central-coordinate lower bound. |
| [Finding](#finding) | [C550 v1 second](../../claims/Yin_C_F0550_v1.md#second) | Restricted transport, visibility, compression and original inverse. |
| [Finding](#finding) | [C550 v1 lifting](../../claims/Yin_C_F0550_v1.md#lifting) | Comparison of full and scalar norms after enlarging spaces. |
| [Finding](#finding) | [C550 v1 minors](../../claims/Yin_C_F0550_v1.md#minors) | Degree and singular law requirements for the parity calculation. |
| [Finding](#finding) | [C526 v1 statement](../../claims/Yin_C_F0526_v1.md#statement) | Energy normalization, event conventions and potential modes. |
| [Finding](#finding) | [C526 v1 strict](../../claims/Yin_C_F0526_v1.md#strict) | Fixed energy cutoff on deterministic subsequences. |
| [Finding](#finding) | [C526 v1 assembly](../../claims/Yin_C_F0526_v1.md#assembly) | Block weights, noise energy and the route to root and Taylor limits. |
| [Finding](#finding) | [C546 v1 argument](../../claims/Yin_C_F0546_v1.md#argument) | Grid, full projections and estimate outside the gap. |
| [Finding](#finding) | [C546 v1 pivots](../../claims/Yin_C_F0546_v1.md#pivots) | Additional tests, cofactor lower bounds and rank-two expansion. |
| [Finding](#finding) | [C546 v1 plan](../../claims/Yin_C_F0546_v1.md#plan) | Measurable disk requirements for both improvements. |
| [Finding](#finding) | [C546 v1 selection](../../claims/Yin_C_F0546_v1.md#selection) | Failure intersections and exterior probability bounds. |
| [Finding](#finding) | [C546 v1 matching](../../claims/Yin_C_F0546_v1.md#matching) | Relative wedge threshold, common scales and label exceptions. |
| [Finding](#finding) | [C546 v1 second](../../claims/Yin_C_F0546_v1.md#second) | Score, contraction and error in the reflected column. |
| [Finding](#finding) | [C546 v1 second-recovery](../../claims/Yin_C_F0546_v1.md#second-recovery) | Annulus transfer and scaled symmetric response. |
| [Finding](#finding) | [C546 v1 finish](../../claims/Yin_C_F0546_v1.md#finish) | Area and dimension sums, exterior squares and deterministic intervals. |
| [Finding](#finding) | [C525 v1 cube](../../claims/Yin_C_F0525_v1.md#cube) | Single-coordinate deletion and disjoint supports. |
| [Finding](#finding) | [C525 v1 scale](../../claims/Yin_C_F0525_v1.md#scale) | Common heights and normalized singular column ratios. |
| [Finding](#finding) | [C525 v1 recovery](../../claims/Yin_C_F0525_v1.md#recovery) | Weighted subtraction and unforced column in each orientation. |
| [Finding](#finding) | [C441 v1 statement](../../claims/Yin_C_F0441_v1.md#statement) | Candidate representation, cuts and directed increments. |
| [Finding](#finding) | [C442 v1 statement](../../claims/Yin_C_F0442_v1.md#statement) | Designation at present marks and exterior mass of the cube. |
| [Finding](#finding) | [C502 v1 statement](../../claims/Yin_C_F0502_v1.md#statement) | Original sites, arbitrary correction ranges, visibility and tails. |
| [Finding](#finding) | [C523 v1 statement](../../claims/Yin_C_F0523_v1.md#statement) | Source norms and original full-column recovery. |
| [Finding](#finding) | [C523 v1 selection](../../claims/Yin_C_F0523_v1.md#selection) | Packet fractions, scores, pools and ordered alternatives. |
| [Finding](#finding) | [C523 v1 recovery](../../claims/Yin_C_F0523_v1.md#recovery) | Two-column threshold, residual and dimension requirements. |
| [Finding](#finding) | [C523 v1 labels](../../claims/Yin_C_F0523_v1.md#labels) | Response transfer for algebraic expressions on sheets. |
| [Finding](#finding) | [C523 v1 wedge](../../claims/Yin_C_F0523_v1.md#wedge) | Visibility of normalized combinations and use of the first column. |
| [Finding](#finding) | [C500 v1 oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Uniform normed-target area cost. |
| [Finding](#finding) | [C554 v1 argument](../../claims/Yin_C_F0554_v1.md#argument) | Law-dependent diagonal and polynomial factors in the tolerance. |
| [Finding](#finding) | [C555 v1 statement](../../claims/Yin_C_F0555_v1.md#statement) | Complex output enlargement, visibility, cutoff and candidate graph. |
| [Finding](#finding) | [C555 v1 visibility](../../claims/Yin_C_F0555_v1.md#visibility) | Exposure of enlarged sites and preservation of product marks. |
| [Finding](#finding) | [C556 v2 statement](../../claims/Yin_C_F0556_v2.md#statement) | Quantifiers, conjugated allowance, rank, exceptional sites and measurability. |
| [Finding](#finding) | [C556 v2 rank](../../claims/Yin_C_F0556_v2.md#rank) | Scale multiplier and joint area test. |
| [Finding](#finding) | [C424 v1 statement](../../claims/Yin_C_F0424_v1.md#statement) | Definition of strict expansion. |
| [Finding](#finding) | [C424 v1 flag](../../claims/Yin_C_F0424_v1.md#flag) | Matrix-unit irreducibility for the constant-tuple argument. |
| [Finding](#finding) | [C473 v1 proof](../../claims/Yin_C_F0473_v1.md#proof) | Four deletions per comparison with the reference. |
| [Finding](#finding) | [C473 v1 responses](../../claims/Yin_C_F0473_v1.md#responses) | Two response identities and four further deletions. |
| [Finding](#finding) | [C473 v1 transfer](../../claims/Yin_C_F0473_v1.md#transfer) | Fixed exceptional axes before annulus transfer. |
| [Finding](#finding) | [C492 v1 statement](../../claims/Yin_C_F0492_v1.md#statement) | Uniform annulus bounds on algebraic sheets. |
| [Finding](#finding) | [C522 v1 statement](../../claims/Yin_C_F0522_v1.md#statement) | Admissible menus and fixed positive fraction of leaves. |
| [Finding](#finding) | [C524 v1 statement](../../claims/Yin_C_F0524_v1.md#statement) | Initial projections for deterministic principal changes. |
| [Finding](#finding) | [C524 v1 heights](../../claims/Yin_C_F0524_v1.md#heights) | Grid radii and rate for the original good fraction. |
| [Finding](#finding) | [C549 v1 statement](../../claims/Yin_C_F0549_v1.md#statement) | Exposure and tightness conventions for the scalar preparation. |
| [Finding](#finding) | [C544 v1 statement](../../claims/Yin_C_F0544_v1.md#statement) | Skew norm and directional two-by-two determinant. |
| [Finding](#finding) | [C544 v1 argument](../../claims/Yin_C_F0544_v1.md#argument) | Rank allowance at the signed graph comparison. |
| [Finding](#finding) | [C544 v1 compression](../../claims/Yin_C_F0544_v1.md#compression) | Remaining factors for a rank-two test. |
| [Finding](#finding) | [C509 v1 statement](../../claims/Yin_C_F0509_v1.md#statement) | Two strict comparison cutoffs for the same spaces. |
| [Finding](#finding) | [C527 v1 statement](../../claims/Yin_C_F0527_v1.md#statement) | Affine data and common substitutions. |
| [Finding](#finding) | [C527 v1 realization](../../claims/Yin_C_F0527_v1.md#realization) | Schur realization, free injectivity and weighted shifts. |
| [Finding](#finding) | [C510 v1 statement](../../claims/Yin_C_F0510_v1.md#statement) | Exact and projective domain definitions. |
| [Finding](#finding) | [C510 v1 comparison](../../claims/Yin_C_F0510_v1.md#comparison) | Common field sheets and normalization of the free potential. |
| [Finding](#finding) | [C510 v1 noise](../../claims/Yin_C_F0510_v1.md#noise) | Deterministic summable Taylor approximation. |
| [Finding](#finding) | [C517 v1 proof](../../claims/Yin_C_F0517_v1.md#proof) | Nonzero numerator including degree loss and full mass of the weak limit. |
| [Finding](#finding) | [C517 v1 perturbations](../../claims/Yin_C_F0517_v1.md#perturbations) | Gaussian coupling and Taylor conditional mean. |
| [Finding](#finding) | [C517 v1 modes](../../claims/Yin_C_F0517_v1.md#modes) | Centered kernel and scalar condition in all stated modes. |

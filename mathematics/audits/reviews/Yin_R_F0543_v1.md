---
author: Yin
---

# Full projection from index \(r+1\) and the affine residual with \(r\) terms

## Finding

At 2026-12-26T03:18 UTC an isolated agent acting for Yin independently checked the entire statement and argument of the [rank cutoff](../../claims/Yin_C_F0540_v1.md#statement), including the ordinary estimates and the consequences for affine realizations.
The reviewer had no part in proof development and received the fixed candidate, task scope and access to the necessary fixed mathematical inputs.
No proposer discussion or earlier review conclusions entered this inspection.

**The argument establishes the stated conclusions.**
I checked the following interfaces with the established inputs at their indicated scopes.
I did not re-audit the full chains proving those inputs.
The result gives a criterion under (L-off) and (D-trunc) in each coupling.
Whether the centered residual vanishes for general arrays remains open.
This finding concerns only the part of the exploratory contract addressed by that criterion.

### Pivots and admissible comparisons

Invertible channel changes preserve dimensions of subspaces and of their tuple images, so the normalized tuple remains strictly expanding away from the finite exclusions.
The ranges of the Schur correction and of its adjoint lie in \(\mathcal J\otimes\mathbb C^q\) because the two off-diagonal site blocks of each Hermitian input are adjoints.
Transposition conjugates the ranges.
The deterministic change of the principal block preserves the order of exposure and the degree bound for bordered minors, including the empty block case.

For \(N-j\) pivot coordinates the scaled adjugate columns use minors of order \(N-j\), and their residuals use order \(N-j+1\).
Bordering by all principal coordinates eliminates the poles.
The grid oscillation cost per index is \(O(n^{1/1000-1/400+1/2500})\), still vanishing after the factor \(O(b^{61})\).
The common principal determinant cancels in the ratio of consecutive exterior norms, whose logarithmic errors from maximum entries are \(O_q(b^2)\).
This gives (5) with the indicated sign and (6) at the score \(t=v_j-v_{j-1}\).
These steps of the rank-one construction use no rank hypothesis.

Submean at the selected point gives mean deficit at most \(18w\) on \(D\).
Thus the loss for \(|p|<e^{-100w}\) is at most \(0.18\) in relative area, leaving a point after the half-disk exclusion for polynomial tests.
The first \(r\) transpose columns there have minimum stretch at least \(|p|\) and normalized residual at most \(e^{-t+101w}<e^{-b^4}\).
Undoing normalization in the determinant costs at most \(100rw\) in logarithm.
This proves (7) with the claimed constant and exceptional count.
Only disks of vanishing total area were discarded by bounded overlap.

The remaining marks within \(\mathcal V\) have the conditional product law because its choice uses only the already exposed entries.
The eligible cuts are known before those marks.
Equal binary labels have zero forbidden matching probability.
With at least \(0.9n\) available sites and at most \(n/100\) failures, one can select passing centers of the required size.
The two alternatives have scores at least \(t\), and each has its own passing determinant at the chosen center.
Their pivots need not agree.
The polynomial site conclusion in area is required only on the realized array.

### Recovering all \(j\) columns

For each choice of \(r+1\) columns, the signed minors give \(R_i a_i=0\), even at a rank drop.
Consequently the reflected part of every change at \(i\) kills \(Z'a_i\) because the active channel matrix is \(\operatorname{diag}(I_r,0)\).
The two residuals in (6) bound the remaining row change paired with the alternative transpose frame.
Multiplying by the adjugate of the transposed site block bounds the product of each resulting scalar sum and the determinant by \(e^{-t+O_r(w)}\).
The disk of radius \(4\operatorname{rad}(D_1)\) at a passing point covers \(2D_1\) and lies in \(D^+\) eventually.
Hence the nonnegative log deficit of that determinant averages \(O_r(w)\) on every radius-\(\operatorname{rad}(D_1)\) disk centered in \(D_1\).
Submean for the sum yields the same exponential bound there without pointwise division at zeros.

The distinguished weight costs at most \(3n\) on division.
The signs and at most \(2k\) other eligible positions give polynomially many possible lists before the marks, with the opposite signs for the prediction convention.
The common pool and the direction \(a_i\) meet the graph hypotheses, since a fixed subset gives one direction at a center for all its comparisons.
There are at most \(2^{O(n)}\) partitions and orientations, absorbed by \(e^{-c n b_n}\).

At the stronger pivot threshold the frame \(Z'B^{-1}\) has residual below \(e^{-b^4}\).
The signed minors transform by \(\det(B)B^{-1}\), of least stretch equal to the product of the \(r\) smallest singular values of \(B\).
Thus composing any unit functional with this map leaves norm at least \(|p|^r\).
The normalized minor combination is covered by the degree-\(r\) polynomial test because its monomials from distinct deleted columns are disjoint.
The resulting lower bound \(e^{-b^3}|p|^r>e^{-g/2}\) supplies the simultaneous direction hypothesis with room in the exceptional count.
This works for \(r=1\) and \(r=q\) as well.

The graph conclusion at \(t-g\) gives errors \(e^{-t+11g}\) in every first-channel column on the same leaves.
In scalar recovery the uncorrected residual modulo the allowed range is at most \(\|LZ'\|\).
The factor \(e^{O(b^2)}\) is absorbed by the next \(g\).
Summing the \(O(n^{12/100})\) dimensions per family over \(O(n^{2/100})\) families costs less than \(n^{3/20}\) eventually.
The common coordinate axes are paid for once per chart and orientation.

Rational approximation of each additional space uses uniform boundedness of the columns on the disk at a fixed size and the slack to \(e^{-t+14g}\).
The area test on points satisfying the pivot, inverse and polynomial conditions is Borel by countable choice and integration.
The conditional failures are summable after the disk and index counts.
This transfers the implication to every coupling through the one-size laws, without a probability rate for the eventual polynomial or scalar tests.
The polynomial exceptional area is removed once.
The remaining relative loss is \(O_r(h^{r+2}(n^{-\rho}+w/g))=o(1)\), and \(O(n^{1/100+3/20}h^{r+2})=o(n)\) extra dimensions suffice.
Every column occurs in a subset when \(j\ge r+1\).
The nonpivot rows bound the coefficient norm for a unit vector by \(|p|^{-1}\), and \(3w+15g+\log\sqrt j<n/b^4\) eventually.
This proves (2) in both orientations.

### Singular subspaces and the choice of spaces

For any paired bases the bad projection case gives \(s_{j+1}\le2E/a_j\) and nested spans give \(c_j\le2E c_{j+1}\).
In the other case the inverse on the complementary span after projection costs at most \(a_{h+1}+\sum_{i=j+1}^h c_i\).
The resulting recurrence has logarithmic bound \(n/b^3+O(b^2)+h\log(2E(h+2))\le n/b^2\) by the ordinary tail.
The same tail applies at a fixed regular point with the stated exclusions.
Even if a tie crosses \(h\), its loss is only \(O(b^2)\), so the first \(h\) vectors in each orientation suffice for every choice of bases.

Both projections give each of the leading \(r\) inverse terms a factor at most \(e^{2n/b^2}/a_{r+1}^2\).
Removing \(i-1\) terms has rank cost at most \(i-1\).
Bounding the next terms through \(h\) individually and the remaining tail in operator norm gives (4).
Removing \(r\) terms and using just one projection gives (10) after the auxiliary principal change, whose inverse block error is at most one off vanishing area.
On returning to original coordinates, channel matrix units include the images of the left space and the adjoint images of the conjugated transpose space needed on the right.
Their fixed dimension factor and bounded channel norms on regular compact sets permit the stated exhaustion, since \(h/b^2\to0\).

For each pair of dimensions, rational spans are dense and the truncated integral is continuous in the two projections by dominated convergence.
The pathwise spaces in (11) make the infimum vanish by tightness.
A countable \(1/n\)-minimization uses only the one-size data and retains (11) because the density is bounded below on bounded disks.
The common spaces therefore precede the quantifier over all permitted \(X,Y\).

### Determinant and Brown comparisons

Both omitted-site inclusions reduce the inverse to its ordinary block, and either extra inclusion controls singular value \(r+1\) by (11).
The nonnegative difference \((J_h-J_r)/n\) tends to zero in area on all sheets.
The two exterior estimates on \(J/n\) give a centered exponential bound for their difference by Hölder's inequality.
The fixed exponent criterion upgrades this to all stated norms, also controlling intervening cutoffs by domination.
The strict comparison supplies all larger sublinear cutoffs and the same minor normalization and scalar replacement.

In the affine identity the noisy blocks contribute \(q_\alpha l(M_\alpha(s))\) with the prescribed minor terms added and the residual subtracted.
The leading coefficient accounts for the finite-root potential even with degree loss.
The centering and weak convergence implications therefore apply unchanged, including exact sizes and the case of no noisy blocks.
For the stated measurable spaces the centered errors with the size event are single-size statistics.
Summability excludes infinitely many violations by the union bound on tails.
If the series diverges, independence across sizes makes the probability of avoiding every violation in a tail zero by the product formula.
This proves the equivalence for all couplings without conditioning on a rare size event.
The noisy comparison uses each prescribed deterministic sequence separately, and the Taylor transfer uses summable weak-distance errors for its selected sequence only.

**Source scope.**
The fixed results below supply the substantive inputs.
The further steps use elementary linear algebra, submean estimates and measure and probability arguments.
I found no missing substantive source for this deduction.
This review makes no separate claim about the bibliography of the underlying proofs or completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rank cutoff](../../claims/Yin_C_F0540_v1.md#statement) | Complete statement, space and sheet quantifiers, comparison and affine consequences. |
| [Finding](#finding) | [Ordinary estimates](../../claims/Yin_C_F0540_v1.md#ordinary) | Normalized hypotheses, both orientations, all indices in (2)–(4) and fixed points. |
| [Finding](#finding) | [Complete argument](../../claims/Yin_C_F0540_v1.md#argument) | Entire proof through the final criterion, including the two determinant tests. |
| [Finding](#finding) | [Pivot witnesses](../../claims/Yin_C_F0540_v1.md#columns) | Score, grid, normalization and admissibility of (7). |
| [Finding](#finding) | [Star changes](../../claims/Yin_C_F0540_v1.md#stars) | Reflected column cancellation, holomorphic bounds, alternatives and menus. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0540_v1.md#recovery) | Exterior transformation, graph, scalar reconstruction, measurable transfer, dimension and area budgets. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0540_v1.md#projection) | Descent for arbitrary paired bases, singular values, auxiliary change and original coordinates. |
| [Finding](#finding) | [Measurable choice](../../claims/Yin_C_F0540_v1.md#measurable) | Borel minimization and convergence for both projected inverses. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0540_v1.md#criterion) | Local norms, all cutoffs, affine events, summability, noise and Taylor transfer. |
| [Finding](#finding) | [Exploratory contract](../../tasks/Yin_T_F0012_v4.md#contract) | Scope of the general Brown questions and limits of the criterion. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original laws and quantifiers over couplings. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, centering, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Dimension conditions and transpose invariance. |
| [Finding](#finding) | [Field hypothesis](../../claims/Yin_C_F0493_v1.md#statement) | Regular evaluations of the strict tuple. |
| [Finding](#finding) | [Regular charts](../../claims/Yin_C_F0492_v1.md#statement) | Branches, generators and degree convention. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Exposure, ranges in both orientations and tail from index \(h+1\). |
| [Finding](#finding) | [Site construction](../../claims/Yin_C_F0502_v1.md#ordinary) | Determination of omitted coordinates and deterministic size control. |
| [Finding](#finding) | [Tail estimates](../../claims/Yin_C_F0502_v1.md#tail) | Area and single-point conclusions with frozen correction. |
| [Finding](#finding) | [Polynomial tests](../../claims/Yin_C_F0539_v1.md#statement) | Widths \(r,r+1\), degree \(r\), no sources and both orientations. |
| [Finding](#finding) | [Measurable tests](../../claims/Yin_C_F0539_v1.md#area) | Borel failure and simultaneous conclusions outside vanishing area. |
| [Finding](#finding) | [Schur conventions](../../claims/Yin_C_F0524_v1.md#statement) | Deterministic change, invertibility and singular basis conventions only. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0524_v1.md#heights) | Radii, common good points and comparison of consecutive heights. |
| [Finding](#finding) | [Local oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Estimate (4) for the vector of minors with maximum norm. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0504_v1.md#heights) | Degree, elimination and scaled columns, independently of the rank threshold. |
| [Finding](#finding) | [Adjugate identity](../../claims/Yin_C_F0435_v1.md#pivot) | Nonpivot rows and orders of column and residual minors only. |
| [Finding](#finding) | [Ordered changes](../../claims/Yin_C_F0524_v1.md#columns) | Scaling, exposure, binary label and scalar submean step. |
| [Finding](#finding) | [Mark law](../../claims/Yin_C_F0441_v1.md#statement) | One color, candidates, cut probabilities and weight bounds. |
| [Finding](#finding) | [Label test](../../claims/Yin_C_F0471_v1.md#statement) | Deterministic equality and the forbidden matching bound in (1). |
| [Finding](#finding) | [Alternatives](../../claims/Yin_C_F0523_v1.md#selection) | Size and cut hypotheses, common pool, ordered scores and differences (3). |
| [Finding](#finding) | [Graph observation](../../claims/Yin_C_F0522_v1.md#statement) | One direction per center, menus, thresholds, coordinates and family dimensions. |
| [Finding](#finding) | [Graph probability](../../claims/Yin_C_F0522_v1.md#count) | Uniform direction and leaf count scope for the partition union. |
| [Finding](#finding) | [Leaf spaces](../../claims/Yin_C_F0522_v1.md#fixed) | Common prediction space for all coordinates on each family. |
| [Finding](#finding) | [Ordinary recovery](../../claims/Yin_C_F0523_v1.md#statement) | First-channel estimate (2), common coordinate axes and level-independent spaces. |
| [Finding](#finding) | [Recovery measurability](../../claims/Yin_C_F0523_v1.md#proof) | Available sites and Borel choice of axes. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0524_v1.md#transfer) | Rational approximation, event measurability and summability across sizes. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_F0524_v1.md#projection) | Two projection cases and inverse tail, applied down to \(r+1\). |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0509_v1.md#statement) | Noisy block, allowed exterior data, minor convention and cutoffs at least \(h\). |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic perturbation and inverse error (5) for invertible full matrices. |
| [Finding](#finding) | [Norm comparison](../../claims/Yin_C_F0509_v1.md#norm) | Uniform event, subsequences and scalar replacement. |
| [Finding](#finding) | [Exterior estimates](../../claims/Yin_C_F0508_v1.md#statement) | Prescribed minors and centered bounds for the two cutoffs with variable spaces. |
| [Finding](#finding) | [Sheet maximum](../../claims/Yin_C_F0506_v1.md#statement) | Common centering and the fixed exponent convention for all sheets. |
| [Finding](#finding) | [Fixed exponent](../../claims/Yin_C_F0506_v1.md#limit) | Sums and passage from area to finite disk norms. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0510_v1.md#statement) | Realization, event definitions, centered residual and equivalences. |
| [Finding](#finding) | [Block assembly](../../claims/Yin_C_F0510_v1.md#comparison) | Weights and signs, degree deficit and exact event. |
| [Finding](#finding) | [Centered potentials](../../claims/Yin_C_F0510_v1.md#centering) | Weak limits, unit mean, oscillation and unconditional summability. |
| [Finding](#finding) | [Input noise](../../claims/Yin_C_F0510_v1.md#noise) | Prescribed sequences and summable approximation for the first Taylor form. |

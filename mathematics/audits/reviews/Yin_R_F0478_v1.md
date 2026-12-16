---
author: Yin
---

# Isolated first singular directions with no upper bound on the loss

## Finding

At 2026-12-15T23:09 UTC an isolated Codex reviewer independent of proof development checked the [statement](../../claims/Yin_C_F0474_v1.md#statement) and complete argument of the [corner candidate](../../claims/Yin_C_F0474_v1.md#decision-corner-candidate).
The review began with the candidate, the applicable rules, the Task and the mathematical inputs below, without earlier findings, development discussion or strategy notes.
The reviewer checked the cited results at their interfaces and formed the findings before checking the existing input decisions.
The separate review of the ordered response lemma retains responsibility for its internal proof.

**Mathematical conclusion.** The argument proves both simultaneous approximation bounds under the displayed isolation condition, with the stated extra area allowance and no upper height restriction.
This is an intermediate estimate for the additive model.
It leaves open the broader convergence and classification questions of F0012 v4.

**Sources.** The fixed project inputs cover the substantive results used here.
The candidate's ledger reference gives motivation only and was outside the inspection.
I found no additional external theorem requiring identification in the new argument.

### Freezing the disk and selecting the cube

The ordinary estimates need only the norm and positive logarithm bounds on the bulk and a vanishing rank fraction for the remainder.
The exclusion chooses its deletion fraction from the noise rectangle alone, so one may choose the additional fixed cutoff afterwards.
The added rank is at most \(M_0n/\log C\).
This leaves the original Schur complement, force sites and marks unchanged.
The bad spectral set is fixed conditional on the deformation since the energy minimizer is deterministic.
The disks discarded at this step have total area at most four times the grid overlap bound times \(\omega\).

On each remaining disk the intersection of good points with the complement of the bad set has relative area at least \(3/4-b^{-60}\) for every failing configuration with the required data.
Area integration therefore supplies the same \(z_0\) for mass at least \(n^{-5}/2\) under the assumed failure lower bound.
The gap gives simplicity and \(s_1\le e^{-an+2w}\), so the one-vector estimates apply to both orientations.
At each fixed tolerance their lower coordinate bound \(c e^{-b^3}/\sqrt n\) exceeds \(e^{-b^4}\) eventually.
Taking the tolerances to zero slowly gives the uniform exceptional count and leaves mass at least \(n^{-6}\).
Polynomial suprema, measurable singular bases and countably many rational spans suffice for the failure event.
Approximating a fixed span after projecting off the fixed axes preserves any strictly positive uniform slack, however small at that size.

The graph constants preceding \(m',k,r_*\) depend only on the source and cut parameters, so the subsequent fixed force and normalization tests can use the full support bound.
For either designation the restrictions of mass \(n^{-8}\) retain at least \(n^{-9}\) after imposing those tests and the finite mark estimates.
The successive exposures use only previously determined sets.
Thus averaging selects a fiber with mass at least \(n^{-10}\) under its original interior product law.
The designated cube retains all its specified outgoing marks at each corresponding corner.
Fixing which corner minimizes the loss costs at most a factor \(2^{m'}\) in exterior mass.
Switching the axes once preserves their disjoint supports and both nonempty differences.
The minimum is taken separately for each member before this restriction, so the resulting common base need only satisfy \(t_x\ge t\) within its own cube.

### Normalization and the two annuli

In the scaled adjugate the leading term uses the bilinear product \(y\widetilde y^{\mathsf T}\), since the right vector of the transpose is the conjugate of the left singular vector up to phase.
At a regular diagonal position its leading modulus is at least \(e^{-w-2b^4}\), and the error is at most \(e^{-t_x+h_{2,x}+4w}\).
Consequently the corresponding principal cofactor times \(|\det H|\) has log modulus within \(2w\) of \(v_{1,x}\).
Deleting \(j\) compares all corners and deleting \(i\) at the fixed base compares all regular members of an exterior star.
Together these comparisons allow \(4w\) in the common scale, even if the scores have arbitrarily large differences.
In particular \(v_{0,x}=v_{1,x}-t_x\) gives the determinant bound with the base score.
At the base, \(F_2\) controls every minor of order \(N-2\) multiplied by \(\det H\), hence every entry of the scaled lower adjugate after rescaling.
Division by the scaled central cofactor costs at most \(e^{4w}\) and gives \(\|Y^{-1}\|\le e^{h_2+8w}\).
The scaled minors extend as bordered polynomials, also when the eliminated block is empty.

Within the regular part of a star the central data and multiplier are common and the changes in \(Y\) are constant off-diagonal row and column increments.
The polynomial \(dH'_{ii}\) deletes the varying star and the base bound \(h_2\le(t-an)/2\) gives its required growth.
Regularity and the central ratios give both lower bounds at \(z_0\).
Thus the outer annulus supplies uniform label estimates for each forbidden ordered pair.
Separating irregular members by a third label preserves this property.
The ordered implication needs only these pairwise bounds, with no simultaneous sampling over all stars or heights.
Both orientations have a certificate on some common member since \(2n^{-B_*-2}<2^{-m'}n^{-B_*}\) eventually.
Under the contrary usable-site hypothesis, removing the \(o(n)\) sites outside \(V_*\) leaves enough sources.

The quadratic comparisons cost at most \(e^{4w}\) upon reverting to the member's own scale.
Subtracting the two alternatives and dividing by the distinguished weight gives the signed pool wedge with at most \(12+12\) lost axes fixed throughout \(D_1\).
On the inner annulus law and in disk area, the mean deficit of \(d\) from the upper log bound \(4w\) is \(O(w)\) by its lower bound at \(z_0\).
The lost mass at threshold \(-l\) is \(O(b^{-15})\).
The central coordinate controls the first coefficient of \(P_q\), while the force off the center controls the second by \(|d|\|c_q\|n^{-3}\).
Hence the basis changes and their inverses cost \(e^{o(n)}\), including at \(z_0\).
The two row norm exceptions and the directional exception fit the graph tolerances, since \(n-|V_*|=o(n)\).
The wedge estimate after normalization is at most \(e^{-t/2+2\delta n+o(n)}\), so \(t/2-3\delta n\ge n/b^3\) is admissible.
The polynomial consequence uses the inner law restricted to mass above \(0.9\) and gives the required space on the full disk.
The two enlargements multiply to \(n^{1/400}\).
Normalization of \(p_0\) costs at most \(e^l\) on the retained points and division of its normalized residual by \(s_2\) costs at most \(e^{h_2+2w}\).
The resulting line error is at most \(e^{-t/2-an/2+o(n)}\).
The total omitted fraction is below \(1/b\), and the transpose uses the reversed weights with the same estimates.
This contradicts failure at that base even if the winning axes differ.

### Both designations and cancellation

From \(\rho n^2\) large ordered pairs, removing the irregular and unavailable sites loses \(o(n^2)\) pairs.
Fewer than \(\rho n/3\) remaining rows of degree at least \(\rho n/3\) would leave at most \(2\rho n^2/3\) pairs.
The marked cut from these rows to \(V_0\) supplies a fixed positive fraction of \(b_n n\) designations.
At the selected base the large partners of \(j\) pass the diagonal test because the scaled central cofactor is at most \(e^{4w}\).
This contradicts the bound with \(s=\rho/10\).
Taking \(\rho\) down in steps with \(\delta\) fixed gives the uniform \(o(n^2)\) bound, and counting degrees gives \(G_0\).
At the second designation the discarded endpoints cost at most \(6(\beta/40)b_n n\) ordered marks.
The surviving marks retain the ratio violation at every corner where designated.

At the selected base the disjoint nonzero increments and the central coordinate give an inverse polynomial norm lower bound for every unit combination of the augmented response columns.
For the augmented inverse columns the lower-block residual has norm one.
Both supports fit \(r_*\), so the one-vector estimate supplies visibility on \(0.9n\) sites for each combination.
The total of at most \(12n\) separation losses leaves at least three axes with at most \(0.02n\) losses each.
After imposing regularity at the eight corners, deleting the changed positions and removing their large partners at the prescribed corners, more than \(0.9n\) common sites remain.

The lower block of the inverse is \(H'+fg/s(x)\).
Expanding its two-site principal determinant and multiplying by \(s(x)\) gives exactly the four linear terms and the quadratic inverse term in the candidate.
Dividing the small minor by the central cofactor uses that corner's own normalization.
The common \(Y\) allows the base inverse bound in all equations, with errors controlled by
\[
 -t+2h_2\le-an,\qquad -t/2+\delta n+h_2\le-(a/2-\delta)n .
\]
The regular ratios cost \(e^{o(n)}\) in division.
For weights annihilating the two lists at \(l\), the sum of the weights and the last two individual weights recover all three weights by a bounded linear map.
Thus a unit choice retains a nonvanishing coefficient norm and visibility forces \(|H'_{ll}|\le e^{-\delta n/2+o(n)}\).
The remaining relation \(H'_{li}/P_i=-H'_{il}/R'_l+O(e^{-\delta n/2+o(n)})\) enters the increment equation with the plus sign on \((b_p)_l/R'_l\).
Visibility of the inverse columns bounds the full coefficient norm at the same precision.
At any \(l\in J_p^0\) both increments have negative sign and \(R'_l\) agrees with \(R_l/R_j\) up to an exponentially small error.
The polynomial reciprocal weight bound then contradicts the fixed positive discrepancy in (5).

### Exclusion and common spaces

Increasing finite lists of rational cut tests and decreasing fixed discrepancy thresholds leave positive mass at each sufficiently late step, since \(n^{-6}-n^{-8}\) dominates \(n^{-8}+o(n^{-8})\).
The exclusion is imposed only when its deterministic energy hypothesis holds.
The marked ratio result subsequently ensures that hypothesis eventually and the regular-site median gives \(|\mu_n|\le e^{o(n)}\).
After the prescribed trimming, the additional \(o(n)\) deletions lose \(o(1)\) of the trimmed squared norm by the cap.
The surviving norm is at least \(e^{-b^3}/2\), and the missing fraction fits \(\delta_0\).
Both lifts have zero eliminated residual and their scaled ordinary residuals vanish by \(t\ge an\).
On \(I\) the phase error is at most \(\max_{i\in I}|\mu_n R_i-p_i^{(n)}|\) since \(\|y_I/c\|=1\).
The exclusion permits arbitrary coordinates off \(I\), so these vectors contradict it at the fixed \(z_0\).

A failure of uniformity for every small fixed rank fraction would furnish a violating deterministic subsequence with rank fraction tending to zero.
The resulting \(n^{-5}\) bound is summable over the grid and sizes and requires no independence across sizes.
For each orientation the lifted distance is unchanged since \(E\supset T\), and \(J=E\setminus S_0\) fits the allowance at \(\theta=10\eta\).
The additional dimension exponent \(1/100+\log_4 3+1/10\) is strictly below one.
The common axes and remaining dimensions thus fit \(25\eta n\) eventually.
The loss \(e^{O(b^2)}\) from removing the varying axes and the replacement of \(t\) by \(\ell_1\) fit the remaining \(\tau n/2\).
Intersection leaves at least \(1-2/b\) of each disk for the two simple directions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0474_v1.md#statement) | All hypotheses, disk omissions, dimensions, both orientations and precision. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0474_v1.md#proof) | Complete argument beginning with conditional single-disk failure, good points and regularity. |
| [Finding](#finding) | [Minimum corner](../../claims/Yin_C_F0474_v1.md#cube) | Choices, exposures, probability and switching axes. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_F0474_v1.md#scale) | Principal minors, uniform fiber bounds, ratios and inverse. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0474_v1.md#matching) | Both annuli, ordered alternatives, force and polynomial recovery. |
| [Finding](#finding) | [Designations](../../claims/Yin_C_F0474_v1.md#pairs) | Both counts, three-corner cancellation and actual ratio violation. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_F0474_v1.md#phase) | Exclusion, uniform rank fraction, summability and common axes. |
| [Finding](#finding) | [Additive model](../../claims/Yin_C_F0472_v1.md#statement) | Independent bulk splitting, raw heights, grid and simultaneous disk estimates. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0451_v1.md#disks) | Disk sizes, number and overlap only. |
| [Finding](#finding) | [Ordinary estimates](../../claims/Yin_C_F0460_v1.md#sites) | Distinct drift cutoffs, site construction and conditional probability bounds. |
| [Finding](#finding) | [Forces and normalization](../../claims/Yin_C_F0450_v1.md#statement) | Support, visibility, trimming and basis changes in both orientations. |
| [Finding](#finding) | [Independent marks](../../claims/Yin_C_F0441_v1.md#statement) | Product law, cut and incident counts, weights and energy. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_F0458_v2.md#statement) | Energy condition, bad set, deletion fraction, residuals and cap. |
| [Finding](#finding) | [Exclusion constants](../../claims/Yin_C_F0458_v2.md#proof) | Choice of deletion fraction independently of the drift bound. |
| [Finding](#finding) | [Disk test](../../claims/Yin_C_F0454_v1.md#proof) | Failure test and measurability conventions. |
| [Finding](#finding) | [Ordered implication](../../claims/Yin_C_F0471_v1.md#statement) | Label condition, order, two certificates and wedge thresholds. |
| [Finding](#finding) | [Graph conventions](../../claims/Yin_C_F0438_v1.md#statement) | Order of constants, row and directional tests. |
| [Finding](#finding) | [Move conventions](../../claims/Yin_C_F0430_v1.md#statement) | Signed pool list and oriented weight ratios. |
| [Finding](#finding) | [Central selection](../../claims/Yin_C_F0454_v1.md#selection) | Conditional exposure and fixed central data. |
| [Finding](#finding) | [Designated cube](../../claims/Yin_C_F0442_v1.md#statement) | Designations, disjoint differences and probability under the exterior law. |
| [Finding](#finding) | [Ordered responses](../../claims/Yin_C_F0473_v1.md#statement) | All hypotheses, permission relation, uniform labels and fixed exceptional axes. |
| [Finding](#finding) | [Cofactor columns](../../claims/Yin_C_F0454_v1.md#exterior) | Column formulas and residual test. |
| [Finding](#finding) | [Annular estimates](../../claims/Yin_C_F0469_v1.md#statement) | Inner law and disk deficit from the central lower bound. |
| [Finding](#finding) | [Wedges](../../claims/Yin_C_F0445_v1.md#wedges) | Subtraction of alternatives and determinant scaling. |
| [Finding](#finding) | [Polynomial consequence](../../claims/Yin_C_F0471_v1.md#columns) | Restricted parameter law, central tests, precision and dimensions. |
| [Finding](#finding) | [Pair counts](../../claims/Yin_C_F0454_v1.md#pairs) | Two designation procedures with the new member-dependent normalization. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0454_v1.md#change) | Two-site identity, three corners and inverse visibility. |
| [Finding](#finding) | [Phase selection](../../claims/Yin_C_F0454_v1.md#phase) | Slow thresholds, cap and scaled lifts. |
| [Finding](#finding) | [Marked ratios](../../claims/Yin_C_F0441_v1.md#ratios) | Deterministic phase minimizer, median and exceptional sites. |
| [Finding](#finding) | [Common axes](../../claims/Yin_C_F0457_v1.md#statement) | Conditional site tests and assertion 3 for both lifted families. |
| [Finding](#finding) | [Task context](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Relation to the operator question only, with no completion assessment. |

---
author: Yin
---

# Independent review of the lift from a scalar Schur complement to all channels

## Finding

At 2026-12-26T05:49 UTC I completed an independent mathematical review for Yin of the [candidate dated 2026-12-26T05:43](../../claims/Yin_C_F0558_v1.md#decision-lift-candidate).
I worked in a separate context outside proof development, with the fixed statement and proof, the specified Task and dependency passages and the directly linked input estimates needed to check them.
I received no development discussion, author defense or prior finding on this candidate.

**Verdict.** I find the implication from (1) and (2) to both assertions of (3) proved as stated, with no outstanding gap in this argument.
For each fixed tuple and \(a>0\), this covers every sample subsequence and every sample-dependent \(0<\theta\le e^{-an}\) under any coupling across sizes.
The fit controls the noise coefficients \(j\ge1\) and retains the displayed drift correction.
It gives no common choice across spectral levels and does not settle planar convergence in Axis A.
I checked the cited project results at their uses and the extensions of their estimates here, without re-auditing the complete proofs of the earlier Claims.

### Scales, repairs and independent rectangles

At fixed rank and exponent tolerances the tests can be made Borel.
In the October 2002 text of Coste, printed p. 28, I checked the definition with real parameters, Theorem 2.6 and its deduction by projection and complementation.
I accept this form of quantifier elimination without rechecking the underlying projection theorem.
For example, after splitting complex coordinates, rank conditions use minors and norm bounds use positive semidefinite inequalities.
A lexicographic minimum over a nonempty compact witness set has a graph and coordinate sublevel sets given by real formulas.
The test \(\nu_\theta(E)\le r\) allows equality at the \((r+1)\)-st largest singular value of \(E\), and a decreasing positive sequence handles a zero endpoint.

If the simultaneous pathwise assertion fails with positive probability, there is an event of positive probability on which one fixed rational output tolerance fails at arbitrarily late sizes for each input fraction \(1/j\).
Successive deterministic intervals can capture one such failure apiece on that event up to summable omissions, giving one deterministic \(o(n)\) rank allowance to contradict.
The same tail argument permits the intermediate deterministic rates.
Resampling at a single size includes the earlier good tests in each repeated event.
A lower bound \(p\) on its probability gives at least \(p^k\) for \(k\) conditional copies by Jensen, so polynomial lower bounds survive and the new rectangle failures can be subtracted.
This use of summability requires no independence across sizes.

For \(q=1\) the drift vanishes and all active signs are negative, so (2) gives (3) directly.
For \(q>1\), deleting one output loses at most the dimension gained on each proper nonzero input space.
In the replaced-row pencil the last outputs already suffice on these spaces, and on full input the noise images span the last channels while the drift supplies the nonzero first row.
Hence free log finiteness excludes a zero atom for both auxiliary and replaced-row tests.
Restrictions to fixed positive fractions retain both truncation conditions after rescaling, with the inverse change in the noise coefficients.
The finite covering in the replacement row applies before inversion, where the Lipschitz bound is one.
Cutting the diagonal and raising the small singular values cost \(o(n)\) in rank.
Indeed \(\breve D(\breve D^{-1}-D^\dagger)=I-DD^\dagger+(D-\breve D)D^\dagger\), so even an arbitrarily large original pseudoinverse presents no norm requirement.

In (4) the lower count for each row direction loses at most the codimension of \(Q\).
After removing the high right singular space and the preceding adjoint rows, a positive fraction remains for sufficiently small \(\epsilon,\alpha\).
The joint noise margin then gives a positive lower bound uniformly in the channel direction.
The truncated centered row has fourth moment sum \(O(\eta_n^2)\), and only paired indices contribute to the off-diagonal variance, which is \(O(1/n)\) by the bounded projected operator norm.
The discarded row variance is uniformly small outside a deterministic sublinear set.
Polarization uses finitely many directions.
Successive conditioning thus excludes a fixed fraction of failed groups faster than any power.
On the polynomial input tests, a linear number of exponentially small singular values would contradict the Gram determinant lower bound for successful groups.
For a subcell, block elimination transfers this count through the repaired auxiliary Schur inverse, and the identity rows remove the remaining first-coordinate columns.
A subsequent projection costs only its codimension in rank.
Unit witnesses on many bad sites would be orthogonal in row coefficient space, with at most a \(\sqrt n\) loss on their span, proving the claimed uniformity in \(\Pi\).

### Three fillings and the site comparisons

With the negative transpose repair the old lower left block is \(-Z^{\mathsf T}\), so the two summands in \(\Delta\) have the same sign.
At the largest threshold, projecting away the two transposed \(Z_\perp\) ranges kills the first terms of both Schur corrections.
A truncated right inverse of the two stacked row systems isolates the remaining \(X_{0,\perp}^{\mathsf T}\breve D_{I,0}^{-\mathsf T}\) after projection.
Subtracting the two representations of \(X_{0,\perp}^{\mathsf T}\) and applying a left inverse modulo small rank for the three concatenated systems gives \(B_1\simeq B_2\simeq0\).
The right inverse for \(X_{0,\perp}\) now bounds the inverse cost of \(G_\perp\) off \(o(n)\) directions, which may be repaired.
Equation (5) gives the triangular extension fixing all first columns.
Repeating at the common threshold and isolating either diagonal coefficient in the difference of the two resulting quadratic forms gives the old skew estimate in (6).
Only the member attaining the largest threshold needs to contradict the assumed failure.

The two mask restrictions for a bad cut act on disjoint site sets.
Each retains a positive fraction of the high directions with probability bounded below by the expected trace calculation.
Refreshing the selected column sites against \(H\) leaves the opposite rows unchanged.
The right inverse for the common and two refreshed row groups isolates the offending block, contradicting the retained count at the larger threshold.
The penalized minor has order \(o(n)\) by the inverse entry bound.
Its completion can be large in norm but contributes only its rank.
Singular comparison in both directions controls the remaining diagonal blocks and their inverses outside \(o(n)\) sites.
The first-column discrepancies have disjoint supports, so they can be corrected at the relative scale on the retained sites.

The maximal-volume rows of the rank error in (8) give coefficients bounded by one.
Projecting off both row systems at their sites leaves (10) with only a polynomial multiplier and fixes \(\Pi\) before the other rows are tested.
The possible site sets cost \(\exp(o(n))\).
On the selected fiber, the lower median half yields a product of individual fit probabilities at least \(\exp(-o(n))\) under the original remaining law.
Thus one can take a typical row with probability of a fit tending to one.
The tilted pair uses the product law before weighting.
Each endpoint density has mean one and second moment at most \(4\eta_n^2/m_{il,j}\), so averaging over independent positions gives variance \(O(\eta_n^2)\).
On the further projection the changed entry disappears from both orientations, and (4) bounds the difference of the fitted maps by \(\theta_*e^{o(n)}\).
Subtracting on \(\Pi\) gives the factor \(\sigma_j\bar\Delta/\Delta\), losing at most \(n\) on division.
One ordinary fit independent of the choices works by averaging over positions and finitely many colors.
The coordinate medians preserve the bound up to a constant by the diameter estimate on the successful directions.
The upper median half transfers (9) to an actual failing member, which is impossible.

### Old equations and a common pair

The stacked left inverse of the noise coefficients gives \(T_l\) from (9).
The lower row stretch of \(U'_l\Pi\) justifies cancellation in (11), including the common first row.
The marked coefficient then forces \(p_{ld}\) to equal one up to the relative error.
Restoring the directions removed by \(\Pi\) and using the old skew estimate gives (12) on the original sample.

For (13) the repaired equation for \(P'_{H,H}U'\) has a pure rank correction, so \(P'_{H,H}u\) vanishes exactly outside \(J\) after imposing the stated linear constraints.
Their common solution space has dimension at least \(|J|-o(n)\).
Opposite perturbations of unsaturated coordinates justify the lower count of saturated entries at a maximizer.
The second range of the exterior estimate permits the empty eliminated set and the adaptive \(F_l\).
The initial \(r_l\) is at least one, and the site lost in passing from \(a_{l-1}\) to \(a_l\) has norm at most \(r_l\).
The product of \(1+C_0/l\) over the indicated interval is bounded for each fixed \(\beta,\mu\).
Consequently normalization costs at most a fixed multiple of \(N^{-1/2}\) and the final cap follows from \(a_l\ge c l r_l^2\) with a constant independent of \(\beta\).
The width-one covariance test allows unrestricted erased inputs.
The capped diagonal residual tends to zero by the truncated squared sum.
With cap \(L_\mu/\sqrt N\), removing one cell \(C\) costs at most \(L_\mu^2|C|/N\) in covariance norm, so the partition can be fixed before decreasing \(\beta\).

For the frozen test take the operator \(P'_{H,H}\), freeze the edges at \(C\) and choose the fresh columns in the capped set outside \(C\cup J\).
Removing the missing output rows reduces the projection rank by at most \(q|J|\), absorbed by taking \(\beta\) small relative to the rank tolerance.
The projected covariance still has a linear number of real directions at the required fixed scale, including for singular real row covariances.
The clipping bound has exponential failure at each fixed erasure fraction and is charged only once.
The Gaussian bound allows any prescribed exponential rate before choosing the cross fraction.
It pays for the filter list since the constraint is linear in the fixed number of real coordinates of \(G\), with at most \(n\) prescribed phase lists and full input norm \(e^{o(n)}\).
The filter introduces no lower bound on the positive threshold.
Restoring at most \(2q|J|\) rows and then decreasing the fixed tolerance proves (13).

After multiplication by \(G^{-1}\), (11) gives the prescribed off-diagonal system at the relative scale, with arbitrary diagonal blocks.
The training and independent difference rectangles have exponential failure for each fixed loss by the copied-column estimate.
Both the cut and matching tests lose only a square root in probability under conditional resampling.
The matching and switch errors remain exponentially small, enough for all the deterministic typical phase lists.
This proves the almost-sure use of the relative row comparison by decreasing fixed tolerances.

Finally the noise basis gives \(D_l\) and its inverse bounded on the good sites.
Transposing its noise relation and applying the joint margin makes \(T_lD_l^{-\mathsf T}\) common up to the relative error.
In a noise-free channel entry the remaining test is diagonal, so subtraction of a good reference test propagates the phase ratios across drift edges without dividing by the fitted drift.
On noise edges the two ratios agree by the two noise relations.
Strict expansion implies connectivity, and a nonzero marked entry fixes the common ratio.
Substitution of the reference pair in (14) leaves precisely the drift and signed input differences in (3).
The restoration cost \(2q|I|+o(n)\) fits any fixed final rank tolerance by choosing \(\alpha\) first, and a countable sequence of tolerances gives the stated conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0558_v1.md#statement) | Full implication (1)–(3) for fixed coefficients, any coupling and all admissible positive thresholds on sample subsequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0558_v1.md#argument) | Whole proof through (14) and the return to (3), including deterministic rates, repairs and the scalar case. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0558_v1.md#rectangle) | Replaced-row counts, projected row concentration and simultaneous fillings. |
| [Finding](#finding) | [Old blocks](../../claims/Yin_C_F0558_v1.md#old) | Subcell elimination and all projections of sublinear codimension. |
| [Finding](#finding) | [Three fillings](../../claims/Yin_C_F0558_v1.md#three) | Signs, conditional copies, truncated inverses and both conclusions of (6). |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_F0558_v1.md#cuts) | Masking, refreshing, disjoint pivots, conditioning and first columns. |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0558_v1.md#validation) | Pivot fibers, threshold median, tilted replacements and one common fit. |
| [Finding](#finding) | [Site maps](../../claims/Yin_C_F0558_v1.md#maps) | Local cancellation, marked color and (12) on the original data. |
| [Finding](#finding) | [Forcing](../../claims/Yin_C_F0558_v1.md#forcing) | Constrained vector, cap, covariance, frozen comparison with missing outputs and (13). |
| [Finding](#finding) | [Constant pair](../../claims/Yin_C_F0558_v1.md#constant) | Almost-sure row comparison, phase ratios and both conclusions after restoration. |
| [Finding](#finding) | [Model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, off-diagonal Lindeberg condition and truncated diagonal negligibility. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope comparison with the planar question only. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Coste, October 2002, Theorem 2.6 on printed p. 28, for semialgebraic tests and compact choices. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Proper subspace inequality and full image. |
| [Finding](#finding) | [Noise margins](../../claims/Yin_C_F0424_v1.md#pairs) | Both joint kernel bounds and duality. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0548_v1.md#argument) | Auxiliary dimension inequality alone. |
| [Finding](#finding) | [Free finiteness](../../claims/Yin_C_F0385_v17.md#statement) | Absence of a free kernel when there is no shrunk space. |
| [Finding](#finding) | [Weak laws](../../claims/Yin_C_F0397_v1.md#weak) | Singular counts, tails and positive-fraction restrictions. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0414_v2.md#pivot) | Disjoint minor and rank completion at a relative scale. |
| [Finding](#finding) | [Weighted differences](../../claims/Yin_C_F0414_v1.md#directions) | Mass, typicality and coordinate medians with conjugated orientation. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0502_v1.md#ordinary) | Equation (4) on the full complement for the transposed inputs. |
| [Finding](#finding) | [Second range](../../claims/Yin_C_F0416_v1.md#choice) | Uniformity over eliminated sets, including the empty set, and fixed-fraction probability bounds. |
| [Finding](#finding) | [Capped arrays](../../claims/Yin_C_F0411_v1.md#flat) | Width one, arbitrary values on erased sites. |
| [Finding](#finding) | [General drift](../../claims/Yin_C_F0417_v2.md#flat) | Covariance margin and erasure fraction independent of the cap. |
| [Finding](#finding) | [Summability](../../claims/Yin_C_F0539_v1.md#whitening) | Fixed-width comparison with common input tests. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0399_v1.md#flat) | Old image, erasure cost and noise trace with drift. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0399_v1.md#cross) | Matching actual real covariances, row comparisons and net costs. |
| [Finding](#finding) | [Frozen constraints](../../claims/Yin_C_F0417_v2.md#frozen) | Transpose and general drift in the relative count. |
| [Finding](#finding) | [Old outputs](../../claims/Yin_C_F0409_v1.md#test) | Equation (5) with the further missing output rows. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0409_v1.md#comparison) | Arbitrary fixed exponential rate and list costs. |
| [Finding](#finding) | [Clipped images](../../claims/Yin_C_F0408_v1.md#input) | Third estimate for adaptive inputs on disjoint rectangles. |
| [Finding](#finding) | [Clipping rate](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 at each fixed row fraction. |
| [Finding](#finding) | [Filter](../../claims/Yin_C_F0409_v2.md#filter) | All positive scales and parameters, using the full norm bound. |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_F0414_v2.md#statement) | Uniform relative conclusion over diagonal blocks and scales. |
| [Finding](#finding) | [Wide rectangles](../../claims/Yin_C_F0414_v1.md#rectangle) | Exponential estimates at fixed losses, including independent differences. |
| [Finding](#finding) | [Row concentration](../../claims/Yin_C_F0398_v1.md#proof) | Equation (6) on a single zero-diagonal color. |
| [Finding](#finding) | [Copies](../../claims/Yin_C_F0398_v1.md#spread) | Triangle clipping and copied-row pattern costs. |
| [Finding](#finding) | [Training cut](../../claims/Yin_C_F0414_v2.md#cuts) | Conditional square for the selected cut. |
| [Finding](#finding) | [Validation rate](../../claims/Yin_C_F0414_v2.md#validation) | Matching, switching and comparison in the two orientations. |
| [Finding](#finding) | [Connectivity](../../claims/Yin_C_F0421_v3.md#connectivity) | Constant matrices from noise and drift entries and the marked phase. |

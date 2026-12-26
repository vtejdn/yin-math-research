---
author: Yin
---

# Independent review of the projections for a signed transpose defect

## Finding

**I found no mathematical gap** in the [statement](../../claims/Yin_C_F0582_v1.md#statement) or the [complete argument](../../claims/Yin_C_F0582_v1.md#argument) of Yin_C_F0582_v1 at the decision dated 2026-12-26T09:50.
This finding supports the two capped estimates, the two conditional comparisons and the prescribed rank specialization at their stated scopes.
There is no outstanding repair condition for this version.

I performed this initial review on 2026-12-26T09:58 UTC as a separate Codex agent for Yin, with no role in the proof's development.
I received the fixed candidate, its specified inputs and the review instructions.
I checked the argument against the linked mathematical statements, relevant proofs and definitions without consulting development discussions, author defenses or other review findings.
The fixed input results are used at their proved scopes.
I checked their application here and the adaptations below, without undertaking a new independent audit of their entire ancestry.

### Scope and preparation

Strict expansion has the regular-sheet meaning of the ordinary estimates, with full image on the whole channel space and strict dimension growth on each nonzero proper subspace.
The input scaling gives second moment \(1/n\) on each strict upper entry.
Deterministic simultaneous diagonal unitary conjugation preserves the within-size independence, Hermitian reflection, moduli and diagonal assumptions.
The assertions concern a fixed sign, basis, deterministic rank allowance and fixed channel coordinates, with finite menus allowed.
The ordinary estimates require field invertibility of the changed \(H,L\).
The comparisons use sizes of field invertibility of the original \(M\).

The lower quantile \(u_n\) satisfies \(\mathbb P(\epsilon_n<u_n)\le n^{-4}\), including in the presence of atoms.
On a matching, a changed block and its signed transpose give two copies of its singular values.
For each numerical coefficient the difference of two successful choices is within \(2u_n\) of rank at most \(2j_n\).
Thus the assignments with \(\epsilon_n\le u_n\) have Hamming diameter at most \(2d j_n=o(n)\) on the separated matching.
An exponentially small probability on a linear matching would contradict \(\mathbb P(\epsilon_n\le u_n)\ge n^{-4}\), for either sign.

The failed fixed-center blocks off \(I\) have both endpoints in \(P_*\), so the rank cost there is at most \(q p_n\).
The remaining error has norm at most \(2nu_n\) per coefficient.
This explains the number of left singular directions used before the off-diagonal exposure and gives (6) by compression and the bounded basis evaluations.
Only \(P_*\cap A\) is needed when selecting \(T\).
The enlarged site argument applies to the resulting translations, while the Schur correction still has its original column and adjoint ranges in \(\mathcal J\otimes\mathbb C^q\).

The smaller candidate probability \(b_n/n\) gives the claimed bound on edges discarded by testing both candidates.
The losses in expected eligible edges are \(o(n^2)\), leaving the fixed positive cut margins.
After the marks on the discarded pairs are exposed, every retained choice passes its center test.
Consequently \(P_*\), the enlarged range and the additional site exclusions can all be fixed while preserving the product law on the remaining marks.
The trace estimate for the enlarged range gives the required projection bound on each union of boundedly many source blocks.
Quantile, invertibility and point tests are imposed on members of this product.
A bounded number of switches costs \(O(u_n)\) in each numerical coefficient, hence also for the maximum singular statistic.
In particular a passing base with \(\epsilon_n=0\) forces \(u_n=0\) and zero error on its cube.

### Heights and selection of the primary cube

For the initial estimates above \(r\), the reflected change still vanishes on the kernel of the observed rows.
The witness adjugate leaves the factor \(B\) on the other sum, removable by its bounded inverse on the chart.
The estimates in the other orientation use \(B^{\mathsf T}\).
The ordinary tail and these estimates use the original site ranges.

A complementary minor multiplied by \(\det H\) is a bordered minor even for different row and column sets.
This also gives a polynomial expression for \((\det H)(\operatorname{adj}L-\operatorname{adj}L^{\mathsf T})\).
The zero vector can be omitted from oscillation estimates.
For each other height the exceptional area at threshold \(w\) is \(O(n^{1/1000-1/400+1/2500})\), still vanishing after the factor \(b^{60}\).
The minor maximum and exterior norm differ logarithmically by \(O_r(\log n)\).
Their consecutive orders justify the \(3w\) errors.
When (7) fails, either the capped exponent is small or the next projection suffices by monotonicity of the cap.
At \(a=1\) the latter comparison uses \(m_1/2\le m_2+50\alpha n+O(w)\) in the absence of the required gap.
Under the first alternative of (4) it uses \(m_1/2\le m_2+\delta n/2\).

At the specified point the nonprincipal deletion supplies the full order-\(2r\) height on all but an arbitrarily small fraction of triples.
Its hypotheses concern the realized array with the original correction ranges.
Intersecting its successful triples with the available triples preserves the absolute bound on exclusions.
The two order-\(a\) leading determinants dominate the principal cofactor because the remaining exterior operator norm relative to the leading product is at most \(s_a/s_{a+1}\).
The site tests apply at the point, and averaging controls the varying-point requirement at the designated site with loss small compared with \(2^{-m'}\omega\).

Starting with tested failure probability above \(n^{-6}\), the cuts and freezing allow a remaining mass \(n^{-8}\).
The three-site trial costs at most \(n^3\) in the choice of sites, and the two auxiliary stars can be fixed by averaging.
The stated packet length makes the collision probability negligible compared with \(n^{-11\cdot 2^{m'}}\).
The resulting exterior event of mass at least \(n^{-12\cdot 2^{m'}}\) has all three stars fixed except for the common primary axes.
Hence the borders are common over exterior members and the deleted matrix is common over primary corners.

Both groupings use scalar Boolean polynomials of degree at most \(2k\).
The sign basis bounds the square of the maximum by the mean square times the number of monomials, polynomial in the initial dimension.
The box argument therefore allows two successive restrictions with fixed final dimension, preserving disjoint nonempty changes.
The zero angular polynomial places no restriction.
Fixing the grouping and reversal costs only a constant factor.
Choosing the maximum of \(v_{a-1}^\nu\) at zero gives \(t^\nu\ge t-O_r(w)\).
The numerical switch bound gives \(\epsilon_n^\nu\le C\epsilon_n\), so \(m_*^\nu\ge m_*-O_r(w)\).
Cramer's rule and the two bordered orders yield (10), with one factor of \(d_*\) per minor.
Submean at the designated point then bounds the relative area cost of the lower tests on \(d_*\) and the scaled pivots by \(O(w/g_0)\) for any fixed positive threshold coefficient.

### The two leading lines

The difference between the rank-one term and its transpose has norm \(s_1^{-1}\chi\), as is seen by a unitary congruence sending the first unit vector to the first coordinate.
The rest has norm at most \(2s_2^{-1}\).
Thus (8) holds in both directions, including a zero adjugate difference.
When \(\chi\ge e^{-3m_*/4}\), passing from the two leading columns to an isometry costs at most \(\sqrt 2/\chi\).
After (6) the residual modulo the enlarged space is at most \(e^{-m_*/4+O(w+\log n)}\), below \(e^{-b^4}\).
The determinant test on that isometry gives (9) and minimum stretch at least \(e^{-b^3}\) for the two-row restriction on the joint plane.

The normalized lift at each corner has residual \(|\det S^\nu/p(S^\nu)|\) at \(a=1\).
Using that corner's \(v_0^\nu\) and second singular value bounds its error from the corresponding leading line by
\[
 e^{-t^\nu+u^\nu+o(n)}\le e^{-t^\nu/2-50\alpha n+o(n)}.
\]
The shared first coordinate one and the upper bounds on the lifts control both normalizations.
Below the threshold for (9), phase alignment gives the additive \(e^{-m_*/2+o(n)}\) error of (11).
Above it the restricted difference controls the full difference up to the lift errors.
For a large base angle, (8) and (9) give the lower bound on the second-coordinate difference at the specified point.
The grouping propagates it there by comparing the numerator and pivot separately.
The upper estimate on \(\chi^\nu\) in (8) forces the corresponding lower height on that same corner, and the reverse estimate then gives the lower angle at its other good points.
The errors have exponential slack even if \(m_*/n\) diverges.
This proves (12) and permits zero additive allowance there.
For a small base angle (8) excludes the second alternative of (4) and allows the positive-sign sum to recover the two columns at half precision.

### Regularization, comparison and observation

For the common equation the disjoint positive forces have minimum stretch at least \(c/n\) on the active slots and vanish on the inactive ones.
Multiplying the transpose equation by \(\tau\) matches the forces within \(O(u_n)\).
With \(\xi=\alpha/10\) the error \(Cn\epsilon_n\) is at most \(e^{-5\xi n}\beta\).
The source test therefore tolerates the common scaling and truncates at \(e^{-2\xi n}\beta\) with residual at most \(e^{-2\xi n}\) off the sources modulo the enlarged space.
All widths, degrees and source counts here are fixed before the large-size limit.

The trace gradient follows by differentiating \(q_{lj}/p\) at \(S_x\) and multiplying by \(e^{2\rho}p(S_x)^2\), with polynomial continuation.
The observed degree is at most \(4k\).
For \(j\ne l\) the two active coordinates separately control the coefficients of the two rank-one maps.
At \(j=l=1\) the first coordinate of \(\lambda h+\mu h'\) controls \(\lambda+\mu\).
Subtracting \((\lambda+\mu)h\) on the active slots then controls \(\mu\,\pi_{\rm act}(h'-h)\), so (11) or (12) applies to the lifted combination.
This gives the regularized test with allowance zero except in the small-angle case, where \(\eta=\sqrt\beta\) yields \(\beta/(\beta+\eta)\ge\sqrt\beta/2\).
In returning from the truncated lists the exterior perturbation is relative to the product wedged with the tested functional, so it remains valid at this smaller scale.
The two positive tags are available from the active force prescriptions.
All fixed powers of the submean reciprocal costs can be made smaller in total than \(e^{g_0/100}\) including the other losses, since \(w+b^4=o(g_0)\).

The square-free quadratic part for the auxiliary derivative comes from the alternative alone.
The \(p_1+1\) coefficient maps and the derivative exclusions use at most \((p_1+2k+2)R^2\) forms.
The eight rectangular response lists fit the stated linear count.
The further deletion is common to all observed corners, and the remaining kernel has dimension at least \(2r^2\).
Testing all possible deletions on the alternative allows the chosen deletion to depend on the comparison.
The resulting common active matrix unit has error at most \(e^{o(n)}\beta'\) in the second list.

At each annulus radius the weighted overlap is bounded by the product of a count \(O((R_{\rm ann}/r_E)^2)\) and a density weight \(O((r_E/R_{\rm ann})^2)\), where \(r_E\) is the fine disk radius.
The passing parameter and site fractions thus give the claimed regular centers on each available disk.
Equality of labels and the score \(m_*\) give alternatives with \(\beta'\le\beta\) and common passing mass at least \(1/2\) separately with the base.
The union cost \(O(n^{2/100-B_2})+\exp(O(n)-c n b_n)\) is smaller than the retained mass even after the grouping.
The event and labels may depend on the marks, while the pool menus are fixed before those marks.

On each passing comparison the polynomial tested at the base corners is bounded by \(e^{-t+o(n)}\) by (10).
The two resolvent identities and the common unit give the desired active entry modulo the base observations and an error \(e^{o(n)}\beta\).
The changed exterior slots agree in the ambient order because all three primary stars were frozen.
Replacing \(v_0\) by \(\tau u_0^{\mathsf T}\) costs \(O(u_n)\) before the bounded response factors.
Thus (15) uses the same scalar row weights in both terms after removing \(B\).
Its upper estimate follows from the actual exterior product and needs no angular lower test on the annuli.

The volume is a norm of a polynomial in fixed generators on a fixed ambient row ball for each member.
It is positive even for dependent lists by the regularizing block.
The fine oscillation loss at \(g_0/100\) is \(O(b^6 n^{-1/200+1/2500})=o(1)\).
This gives the direction condition after division by \(G_E\zeta\).
That divisor is constant in the spectral variable, and the selected column combinations use polynomial numerators.
Annulus transfer therefore applies to each alternative separately, with logarithmic cost \(o(n)\) independent of the height.
Subtraction on \(E_1\) followed by the factor at most \(3n\) gives the prescribed graph test with the stated \(\alpha n\) slack.

### Recovery and limits

At zero the distinct-coordinate observations separate the two lifts with only subexponential cost.
For a large first angle the extra division costs at most \(e^{m_*/2+o(n)}\) by (12).
For a small first angle the graph error uses \(\beta/\zeta=\sqrt\beta\), and halving the sum incurs at most the additional half-precision difference error.
Each observation uses its own linear prediction space and leaf set.
The original recovery inequality applies to each lift in its own orientation since its full residual for \(L\) or \(L^{\mathsf T}\) is at most \(e^{-t+o(n)}\).
The additional dimensions per disk are \(O(n^{1/10+6/100})\), within the stated budget.

The identity in the first \(a\) common slots supplies minimum stretch at least one before projection.
The gap gives minimum stretch at least \(1/2\) after projection onto the leading plane.
For the remaining part, the induction and tail have logarithmic cost at most \(\alpha n+(u-\lambda_n)^++o(n)\).
Since \(t\ge u\), subtracting \(t\) gives at most \(-m_*+\alpha n+o(n)\).
This suffices for the disk assertion with slack in both norm and area, permitting rational approximation.
Ties are covered by the final tied index or the ordinary tail.

The fixed-point probability bound is summable after integration, Markov's inequality and the \(O(n^{1/100})\) disk count.
The eventual and vanishing-area tests used in the intersection require no conditional probability estimates.
Bounded overlap and countable choices of tolerances and compact exhaustions give the asserted area and dimension conclusions for arbitrary couplings.
The disk failure event can be tested on the original array, so the use of auxiliary marks requires no coupling hypothesis across sizes.

For the comparison, both additional inclusions refer to the enlarged ordinary spaces in this proof, with the input space conjugated and the omitted axes included.
Discarding the first term of the paired expansion bounds the second decreasing singular value of the compression.
The remaining normalized positive log is at most \((\ell_2-\lambda_n)^+/n+o(1)\) in area.
For the positive sign, the two projected vector norms multiply to bound the first term by \(e^{\ell_1-m_1+2\delta n}\), as needed under the first premise.
The principal inverse approximation adds at most one off vanishing area, and the channel images and subsequent restrictions preserve the required bounds.
For the optional measurable choice, the extra truncated statistic is continuous in the two projections at fixed dimensions almost everywhere in the level, as needed for countable approximation.
The difference of the cutoff sums divided by \(n\) tends to zero in area under the corresponding premise.
The centered exponential estimates and the fixed exponent criterion give the asserted finite local powers with the sheet maximum.
The minor normalization gives a single scalar per size with limit comparison to \(q\,l(M(s))\).
These pathwise implications persist along the qualifying subsequences.

Finally, on the prescribed field-rank event each fixed evaluation has rank at most \(h_n\), so inversion of the basis evaluation matrix bounds each coefficient rank by \(d h_n\).
On the rank event a retained nonzero scalar change then gives \(wC=\tau\bar w C^{\mathsf T}\) eventually almost surely.
Transposing twice gives symmetry or alternation, so a fixed congruence splitting off the radical suffices, with the preparation taken in the resulting coordinates.
A finite menu uses only finite intersections and sums of spaces.

### Sources and limits

I found no missing substantive source input in this deduction.
The earlier exact symmetric comparison identifies the comparison case, and its coordinate argument supplies the congruence step.
The other nontrivial inputs used here are the fixed project results below.
This review makes no separate claim about primary-source proofs, the uncapped large-error regime, cancellation for the negative sign outside (4), or completion of the planar Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed defect](../../claims/Yin_C_F0582_v1.md#statement) | Full hypotheses and conclusions (1)–(5), including the sublinear rank case, subsequences and finite menus. |
| [Finding](#finding) | [Ordinary preparation](../../claims/Yin_C_F0582_v1.md#argument) | Entire proof from numerical preparation to the final determinant comparisons, including both signs. |
| [Finding](#finding) | [Induction](../../claims/Yin_C_F0582_v1.md#disk) | Height tests, complementary cases and the first angle. |
| [Finding](#finding) | [Active rows](../../claims/Yin_C_F0582_v1.md#angle) | Two-row visibility and minor choices. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0582_v1.md#primary) | Three-site cube, finite parameters and event sizes. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0582_v1.md#heights) | Comparable pivots, reversal, scaled minors and lifted residuals. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_F0582_v1.md#angles) | Propagation between corners and spectral points in (11)–(12). |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_F0582_v1.md#regularization) | Truncation, force errors, tags and direction precision. |
| [Finding](#finding) | [Fine disks](../../claims/Yin_C_F0582_v1.md#fine) | Auxiliary prescriptions, labels, score and volume normalization. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0582_v1.md#transfer) | Common weights, analytic combinations and annulus estimates. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0582_v1.md#recovery) | Column separation, original ranges and dimension cost. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_F0582_v1.md#area) | Projected complement, summability, both cutoffs and norm convergence. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence, (L-off), (D-trunc) and coupling. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope comparison with Axis A only. |
| [Finding](#finding) | [Principal approximation](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic change, frozen ranges and true inverse error. |
| [Finding](#finding) | [Projected comparison](../../claims/Yin_C_F0540_v1.md#statement) | Cutoff at the least active rank, spaces, normalization and modes. |
| [Finding](#finding) | [Exact forms](../../claims/Yin_C_F0574_v1.md#statement) | Comparison with the previous exact symmetric case. |
| [Finding](#finding) | [Numerical preparation](../../claims/Yin_C_F0545_v1.md#statement) | Output space and permitted enlargement. |
| [Finding](#finding) | [Switches](../../claims/Yin_C_F0545_v1.md#argument) | Quantile, disjoint block perturbations and Hamming count. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_F0545_v1.md#centers) | Endpoint count, range approximation and eligible cut margins. |
| [Finding](#finding) | [Site schedule](../../claims/Yin_C_F0545_v1.md#sites) | Timing of omitted-site selection and original estimates. |
| [Finding](#finding) | [Enlarged test](../../claims/Yin_C_F0545_v1.md#visibility) | Homogeneous observations with extra translations. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Candidate probabilities, increments and cut estimates. |
| [Finding](#finding) | [Available sites](../../claims/Yin_C_F0523_v1.md#proof) | Projection bound, force estimate and fixed range. |
| [Finding](#finding) | [Coordinate change](../../claims/Yin_C_F0574_v1.md#argument) | Symmetry or alternation and fixed congruence. |
| [Finding](#finding) | [Initial projections](../../claims/Yin_C_F0540_v1.md#ordinary) | Ordinary singular planes above the active rank. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_F0502_v1.md#statement) | Ordinary hypotheses and logarithmic cutoff in both orientations. |
| [Finding](#finding) | [Marked block](../../claims/Yin_C_F0571_v1.md#argument) | Removal of the invertible factor in the star calculation. |
| [Finding](#finding) | [Disk event](../../claims/Yin_C_F0571_v1.md#disk) | Borel choices, qualification and slack. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0524_v1.md#heights) | Minor heights, singular ratios and exceptional areas. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Integrated local estimate with dimension-independent constants. |
| [Finding](#finding) | [Fixed leaves](../../claims/Yin_C_F0523_v1.md#statement) | Common axes, original recovery inequality and dimension bound. |
| [Finding](#finding) | [Trace gradient](../../claims/Yin_C_F0576_v1.md#columns) | Ratio derivative and the two normalized lift cases. |
| [Finding](#finding) | [Boolean derivative](../../claims/Yin_C_F0570_v1.md#statement) | Uniform polynomial bound and common deletion after fixed exclusions. |
| [Finding](#finding) | [Rectangular responses](../../claims/Yin_C_F0574_v1.md#change) | Dimensions, linear arguments and excluded forms. |
| [Finding](#finding) | [Three-site trial](../../claims/Yin_C_F0579_v1.md#trial) | Frozen auxiliary stars, packet count and common borders. |
| [Finding](#finding) | [Ordered changes](../../claims/Yin_C_F0523_v1.md#selection) | Labels, comparisons, score order and signed pool. |
| [Finding](#finding) | [Marked observations](../../claims/Yin_C_F0522_v1.md#statement) | Graph event, polynomial directions, families and errors. |
| [Finding](#finding) | [Menus](../../claims/Yin_C_F0566_v1.md#choices) | Fixed graph parameters and prior specification. |
| [Finding](#finding) | [Nonprincipal minor](../../claims/Yin_C_F0579_v1.md#different) | Deletion of two different auxiliary blocks with original ranges. |
| [Finding](#finding) | [Resolvent identities](../../claims/Yin_C_F0576_v1.md#change) | Both response orders and the same base observation lists. |
| [Finding](#finding) | [Pivot](../../claims/Yin_C_F0571_v1.md#primary) | Leading cofactor, Boolean grouping and scaled minors. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0504_v1.md#heights) | Polynomial degree for separate row and column selections. |
| [Finding](#finding) | [Common prescription](../../claims/Yin_C_F0580_v1.md#statement) | Active slots, common unit errors and regularized row bounds. |
| [Finding](#finding) | [Source equations](../../claims/Yin_C_F0580_v1.md#forces) | Common forces, singular truncation and residual threshold. |
| [Finding](#finding) | [Active columns](../../claims/Yin_C_F0580_v1.md#application) | Cofactor representation with unequal auxiliary coordinates. |
| [Finding](#finding) | [Difference volume](../../claims/Yin_C_F0580_v1.md#argument) | Uniform common prescriptions on restricted subspaces. |
| [Finding](#finding) | [Weighted overlap](../../claims/Yin_C_F0566_v1.md#area) | Summation of the finer annulus losses. |
| [Finding](#finding) | [Ambient volume](../../claims/Yin_C_F0576_v1.md#statement) | Functional extension, supremum and tagged row construction. |
| [Finding](#finding) | [Annulus law](../../claims/Yin_C_F0492_v1.md#statement) | Supremum bound with arbitrary scalar coefficients. |
| [Finding](#finding) | [Zero coefficient](../../claims/Yin_C_F0571_v1.md#recovery) | Use of scalar predictions for unforced columns. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_F0571_v1.md#area) | Joint failure estimate and countable dimension allowances. |
| [Finding](#finding) | [Channel transfer](../../claims/Yin_C_F0540_v1.md#projection) | Conjugated input projection and channel images. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0540_v1.md#measurable) | Countable selection for truncated singular statistics. |
| [Finding](#finding) | [Exterior estimates](../../claims/Yin_C_F0508_v1.md#statement) | Moving spaces, scalar replacement and centered exponential bounds. |
| [Finding](#finding) | [Norm criterion](../../claims/Yin_C_F0506_v1.md#limit) | Upgrade for differences with a fixed exponential moment. |
| [Finding](#finding) | [Sheet convention](../../claims/Yin_C_F0493_v1.md#statement) | Definition of the coefficient regime only. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Dimension convention in (1) only. |
| [Finding](#finding) | [Site polynomial convention](../../claims/Yin_C_F0539_v1.md#statement) | Homogeneous coefficient normalization, widths and quantifiers. |

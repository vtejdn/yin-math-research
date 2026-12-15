---
author: Yin
---

# Independent review of elimination and restoration with arbitrary fixed drift

## Finding

At 2026-12-15T18:45 UTC a separate agent outside proof development checked the complete [strict expansion claim](../../claims/Yin_C_F0417_v2.md#statement) and its proof from the [rectangular estimate](../../claims/Yin_C_F0417_v2.md#flat) through the [first-index test](../../claims/Yin_C_F0417_v2.md#signed), in the candidate dated 2026-12-15T18:42 UTC.
The initial review used the candidate, the Task scope, applicable rules and the necessary mathematical inputs, including the earlier monic arguments that the candidate modifies.
The reviewer received no development dialogue, proposer defense or prior review conclusions.
I find all three assertions proved at the stated scope, including singular or zero drift.
This is an intermediate result for [F0012](../../tasks/Yin_T_F0012_v4.md#contract).
It gives estimates in probability and leaves the full Task conclusions and completion review open.

### Uniform expansion and erasures

For \(q>1\) a common noise kernel line has image of dimension at most one under the full tuple, contrary to strict expansion.
Annihilators give strict expansion for the transpose and hence the adjoint, and for \(q=1\) nonzero noise suffices.
Compactness therefore supplies both joint margins even when the set of active indices varies in the first two assertions.

For the normalized covariance \(Q\) at width \(d\), evaluation on a unit column vector has squared mass \(1/d\).
The part in the estimate \(Q\preceq \pi_E+1_p/(4pd)\) coming from the scalar error contributes at most \(1/(4d)\), since evaluation is a contraction in dimension \(p=qd\).
This puts the leading plane in the compact class of the amplified expansion result.
Equality of the image and input dimensions there would require a common right kernel for a proper plane.
The case \(p=1\) follows directly from the unit Gram condition.

At tier \(h\), projecting away the whole old image of the plane and all the specified erasures leaves at least half the old site count in trace on the \(h+1\) leading coefficient directions, counted with site multiplicity.
The extra column ranges in the extended test cost \(O(qdg p_N |T|)=o(N)\) dimensions.
After removal of the high left spaces the squared drift contribution is at most \(9g\) times the noise contribution by the projected identity and Hilbert–Schmidt Cauchy–Schwarz.
Thus a positive linear noise trace survives without any lower bound on \(D\).
For each fixed erasure and eliminated set the cross group avoids both, so the old projections use no cross entries.
The union over choices covers random erasures without conditioning on them.
The cross summands and real covariances are unchanged, including when the real covariance is singular.
The fixed-dimensional comparison takes the size large at each fixed cap, leaving the rank, net and erasure tolerances independent of that cap.

### Ordinary elimination and restoration

The two exterior inequalities involve only the inputs and prescribed output spaces.
Only the first range is used to select \(T\), using the initial sites, independent specifications and data at the reserved rows.
The full exterior bound in the second range holds for every eligible \(T\) on a common event and need never be conditioned on.
In the first range the sources and bounded deletions miss the tested rows, and in the second they fit in the enlargement of the test set.
Both range inclusions for the correction are needed to supply unrestricted inputs on \(T\) in the two orientations.
The exterior output is bounded by the residual plus \((\|D\|+\sup_{i\in I}\|V_i\|)\) times the exterior norm on ordinary sites.
The resulting constant factors preserve \(C_\eta\log N=o(N)\) and \(C_\eta m/N=o(1)\) in the recurrence.
At width one the dual margin detects a channel direction for the Gaussian selection.
At fixed width the retained Gram eigenvalues are at least \(e^{-o(N)}\), so whitening preserves exponential accuracy and the minimizing exchange gives the cap.
The added diagonal then has squared error bounded by a fixed multiple of \(N^{-1}\sum_{i\in I}\|V_i\|^2\).
This checks the joint assertions also for arbitrary permitted added outputs and the adjoint.

After revealing the auxiliary data and edges meeting \(A\cup T\), the remaining edges inside \(O\setminus A\) retain their independent laws.
The drift never enters the restored row on old columns.
In reverse deletion the ratio of the small-value threshold to the \(q\)-th power of the visibility threshold is \(O(\exp((-1/2+(q+1)\gamma)t))\), which tends to zero with the specified \(\gamma\).
The scalar test allows the frozen translation directly.
The list bound is summable from \(l_q\), and the extra term in the normalized threshold sum is \(O(C_\eta m/N)\) apart from the arbitrarily small summable allowance.
This gives the asserted tail with the original revelation rule on \(K\).
The spread implications alone require only the range conditions.

Splitting the singular directions of \(K\) above one keeps the enlarged matrix polynomially bounded on the norm events.
The correction on each admissible prefix uses a right inverse of the restricted frame, so the exact last equation costs at most twice the residual.
The opposite frame bound in the top equation prevents the ordinary norm from dropping below inverse polynomial size.
Consequently the count at every fixed positive exponent on each of finitely many prefixes is at most \(l_q-1\) with high probability, even allowing infinite losses among those indices.
This is the only use of the total-loss hypothesis in the original cut argument.
An independent cut avoids the finitely many losses with arbitrarily small probability cost.
The linear observations bound the next count by \(|k-q|\) at current count \(k\), hence by \(q\) after the stated number of steps.
The \(2q\)-site experiment then excludes a second exponential loss at each fixed prefix.
Lifting a Schur vector never decreases its norm, so the finitely many indices before \(l_q\) starting at two contribute \(o_{\mathbb P}(N)\) in total.
For \(q=1\) the original tail already starts at two.

### Records, graph parity and frozen constraints

Dropping the unrestricted error costs a decrease of the exponential tolerance.
The deletion permutation avoids the sparse endpoints and preserves the frame lower bounds on the events used.
With provisional default records on unrevealed edges the trial old matrix is frozen and agrees with the actual one on those events.
The positive conditional failure argument uses the full fresh laws, without conditioning on default values, small singular values or transpose signs.
The channel change preserves the containing output space, and both joint margins persist for \(CB_j\).
Thus the separate finite count, pair and symmetry arguments apply with the same restrictions on total dimension.
In the isotropic extension a spare direction permits either vertical parity.
In skew sign the large invertible skew block adds an even number of coordinates, so exclusion in even size forces the full graph test and \(q|O|+h_0\) odd.
This reasoning includes an empty graph and gives no general first-index exclusion in odd skew size.

For the frozen list the old projection kills the image of the actual constraint subspace.
Its rank lower bound \(\delta N-q|J|-3q\tau N-o(N)\) is unchanged, and the projected old norm is bounded by the low input and diagonal bounds plus \(\|D\|\).
The small sampled cross group still supplies a covariance lower bound proportional to the sampling fraction by the dual margin.
The Gaussian exponent can therefore pay for the enlarged exponential list before fixing the cap.
The relative filter is zero on the unrestricted columns and its discretization error against the remaining vector is \(O(N e^{-2N})\).
Its norm on that vector is controlled by the original constraint residual divided by twice the positive threshold.
This keeps the simultaneous conclusion for arbitrary parameters and all positive thresholds, with the same proof on conjugated arrays for transpose and on adjoint coefficients for adjoint.

### First index for a Schur complement

The two restored sites can be fixed deterministically by averaging the membership and frame costs.
The full old pencil still includes \(T\).
Consequently the original array tests can be imposed on this deterministic restriction before selecting frozen data of positive conditional failure probability.
The old second-index bound leaves count zero or one after subsequence extraction.
Count zero contradicts the paired experiment, and at one the offsets do not enter the highest degree coefficients forcing the probe test.
The ordinary corrections extend exactly through the invertible eliminated block on both sides, leaving only polynomially amplified residuals.
The product minimization uses the two ordinary masses separately and controls both caps without bounding either extension on \(T\).

The two retained unit masses and width-one estimates give covariance lower bounds independent of the erasure fraction and cap.
At fixed cap the \(o(N)\) omitted positions cost \(o(1)\) in covariance.
A positive limiting \((q+1)\)-st eigenvalue would yield \(q+1\) independent probe draws with uniformly positive volume with positive probability, contradicting the probe test after the subexponential changes of scale.
The limiting Schur complement is therefore zero since the lower block is uniformly invertible.
Multiplication by \(\bar\theta\) and conditional averaging give \(\bar\rho_{ai,j}\) in the regression, with the transpose acting on the conjugated left vector.
The joint lower bound makes the stacked left inverse bounded and the family \(T_i(G)\) uniformly Lipschitz on a fixed ball independent of the cap.

Only active colors enter the site test, with their fixed set and positive lower norm bounds.
The real scaling at \(n=N-2\) preserves the prediction maps, strict expansion and the array hypotheses.
Restriction and extension of the phases cost \(O(1/N)\) in \(d_N\), and boundedness on the normalized pairs gives the same error in \(r\).
The old minimum is thus greater than \(c/2\) for large sizes on the separation event.
Choosing accuracy \(c/2\), then the erasure fraction and then its fixed cap respects the order of the two-sided test.
The two residuals and prediction error tend to zero, contradicting that lower bound.
This removes the first loss under (2) for the specified Schur complement.

### Source scope

The new drift arguments use project results and direct finite-dimensional estimates.
I found no missing external input for these changes.
I checked the unchanged uses of [scalar Lindeberg convergence](../literature/Chi21/Yin_U001.md#lindeberg-array) on positive-variance projections, [linear concentration](../literature/BCH24/Yin_U001.md#section-by-section-verification) on independent row entries, [matching rank](../literature/MNV16/Yin_U001.md#matching-rank) on a real projection of the polynomial in independent signs, and [skew pairing](../literature/You61/Yin_U001.md#skew-congruence) at their recorded scopes.
The review uses these accepted inputs without a fresh audit of their original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Strict blocks](../../claims/Yin_C_F0417_v2.md#statement) | All three assertions, independent specifications, event and subsequence meanings, active sets and limits. |
| [Finding](#finding) | [Rectangular estimates](../../claims/Yin_C_F0417_v2.md#flat) | Complete argument through the signed test, including amplified expansion, old projection, fixed caps and extra directions. |
| [Finding](#finding) | [Elimination and restoration](../../claims/Yin_C_F0417_v2.md#spread) | Both ranges, visibility, joint spread, deletion, enlargement, count reduction and second-index tail. |
| [Finding](#finding) | [Sparse records](../../claims/Yin_C_F0417_v2.md#records) | Trial conditioning, symmetry exclusions and common-pair parity. |
| [Finding](#finding) | [Frozen constraints](../../claims/Yin_C_F0417_v2.md#frozen) | Cross comparison and relative count in all three orientations. |
| [Finding](#finding) | [First index](../../claims/Yin_C_F0417_v2.md#signed) | Conditional selection, corrected vectors, regression and two-sided separation. |
| [Finding](#finding) | [Array assumptions](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, reflection, normalization, off-diagonal Lindeberg and diagonal truncation where required. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Full tuple hypothesis, signed distances and active-color restrictions. |
| [Finding](#finding) | [Ordinary elimination](../../claims/Yin_C_F0416_v1.md#statement) | Permitted data and corrections, spread and tail quantifiers. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0416_v1.md#visibility) | Stacked norms, two constants, Gaussian selection and width-one test. |
| [Finding](#finding) | [Additional outputs](../../claims/Yin_C_F0419_v1.md#statement) | Source sets, lists, diagonal terms, both orientations and conjugations. |
| [Finding](#finding) | [Second index](../../claims/Yin_C_F0417_v1.md#statement) | Ordinary tail and the actual Schur setting of the separation test. |
| [Finding](#finding) | [Recorded tests](../../claims/Yin_C_F0420_v1.md#statement) | Singular estimates, both transpose tests and the common-pair conclusion. |
| [Finding](#finding) | [Records](../../claims/Yin_C_F0420_v1.md#data) | Independent specifications, allowed edge data, rare endpoints and event bounds. |
| [Finding](#finding) | [Relative count](../../claims/Yin_C_F0409_v2.md#statement) | List and polynomial scope, arbitrary positive thresholds and cap order. |
| [Finding](#finding) | [Two-sided test](../../claims/Yin_C_F0408_v2.md#statement) | Two covariances, residuals, common cap, prior maps and separation conclusion. |
| [Finding](#finding) | [Noise margins](../../claims/Yin_C_F0424_v1.md#pairs) | Both kernels, duality and compactness including scalar channels. |
| [Finding](#finding) | [Added terms](../../claims/Yin_C_F0411_v1.md#flat) | Erasures, unrestricted inputs and prescribed output ranges in the rectangular estimate. |
| [Finding](#finding) | [Repeated copies](../../claims/Yin_C_F0404_v1.md#flat) | Gram normalization and the common right kernel test at a tier. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0424_v1.md#amplification) | Uniform eigenvalue gain for the full tuple acting on left factors. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0399_v1.md#flat) | Tier nets, trace lower bound and drift removal with high spaces deleted. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0399_v1.md#cross) | Real covariance comparison and parameter order for fixed caps. |
| [Finding](#finding) | [Extended frames](../../claims/Yin_C_F0419_v1.md#frames) | Extra rank, old measurability, erasures and exchange for the cap. |
| [Finding](#finding) | [Site choice](../../claims/Yin_C_F0416_v1.md#choice) | Reserved and full exterior inequalities and their information requirements. |
| [Finding](#finding) | [Additional directions](../../claims/Yin_C_F0419_v1.md#exterior) | Witness combination with auxiliary outputs and both scales. |
| [Finding](#finding) | [Compatibility](../../claims/Yin_C_F0419_v1.md#compatibility) | Retention of ordinary exterior estimates and fresh laws for restoration. |
| [Finding](#finding) | [Joint spread](../../claims/Yin_C_F0416_v1.md#joint) | Gram lower bound, source erasure, exchange and return to the original frame. |
| [Finding](#finding) | [Reverse deletion](../../claims/Yin_C_F0416_v1.md#deletion) | Frozen offsets, low projections, scalar case and summable tail. |
| [Finding](#finding) | [Enlargement](../../claims/Yin_C_F0417_v1.md#border) | Singular split at one, lifting, restricted frames and empty border. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0417_v1.md#adjust) | Last equation, ordinary lower norm, singular counts and source tests. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0417_v1.md#restore) | Deterministic prefixes, fresh rows, cut and pair count reduction. |
| [Finding](#finding) | [Restoration hypotheses](../../claims/Yin_C_F0410_v1.md#statement) | Two joint margins, conditional border laws and replacement of the total-loss bound by fixed counts. |
| [Finding](#finding) | [Recorded spread](../../claims/Yin_C_F0420_v1.md#spread) | Error removal, prefix erasures and ordinary polar frames on both sides. |
| [Finding](#finding) | [Default records](../../claims/Yin_C_F0420_v1.md#restore) | Trial matrices, conditional count estimates, observation and symmetry arguments. |
| [Finding](#finding) | [Isotropic extension](../../claims/Yin_C_F0420_v1.md#extension) | Full graph condition and parity choice with a spare direction. |
| [Finding](#finding) | [Graph realization](../../claims/Yin_C_F0420_v1.md#relation) | Bounded border, lifted residual and contribution of the vertical dimension. |
| [Finding](#finding) | [Cross group](../../claims/Yin_C_F0409_v1.md#test) | Sampled mass, frozen ranges, projected old norm and dimension. |
| [Finding](#finding) | [Exponential comparison](../../claims/Yin_C_F0409_v1.md#comparison) | Covariance lower bound, Gaussian exponent, clipped errors and list cost. |
| [Finding](#finding) | [Relative filter](../../claims/Yin_C_F0409_v2.md#filter) | Restriction to bounded coordinates and simultaneous rational discretization. |
| [Finding](#finding) | [Old equations](../../claims/Yin_C_F0417_v1.md#signed) | Lifts through the eliminated block, product minimization and weighted probe regression. |
| [Finding](#finding) | [Probe test](../../claims/Yin_C_F0407_v1.md#statement) | Necessity for a single old small value and the zero-count exclusion. |
| [Finding](#finding) | [Paired experiment](../../claims/Yin_C_F0410_v1.md#pair) | Fixed offsets, omitted sites, gap extraction and the surviving rank identity. |

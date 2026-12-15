---
author: Yin
---

# Brown limits for arbitrary entry directions under the off-diagonal Lindeberg condition

## Finding

At 2026-12-15T16:26 UTC an isolated Codex reviewer for Yin independently checked the entire [probability and mean theorem](../../claims/Yin_C_F0406_v4.md#statement) and its proof.
I had no role in developing the proof.
I received the candidate, its mathematical inputs and the applicable scope and rules, without development discussion, defenses or earlier review conclusions.
I formed my findings before checking the decisions on the input Claims.
I checked the clarified wording that both sequences in the regularization assertion are integer valued, as in the cited statement.

**Mathematical conclusion.**
The argument proves all the stated conclusions, including the endpoint \(kr=2\) in mean absolute error.
It applies to a fixed realization with unrestricted entry directions and arbitrary cross-size coupling.
The main diagonal hypothesis is the normalized logarithmic sum tending to zero in probability.
The expectation upgrades and slow regularization have the additional raw diagonal moment hypothesis.
This resolves the stated probability and mean cases of [F0012](../../tasks/Yin_T_F0012_v4.md#contract).
It gives no general fixed-level estimate, almost-sure assertion, necessity classification or exact finite evaluation theorem for a merely injective free denominator.
This review does not assess completion of that Task.

### Reduction and sampling

The monic flag excludes only the fixed finite spectrum at zero input and reduces constant diagonal blocks to identities.
A nonconstant irreducible block has both joint kernel margins, also for one channel, where at least one coefficient is nonzero.
Compact exhaustion keeps these margins uniform.
A lower bound on a failure probability at an independent area level persists on some fixed positive-area patch after passing to a subsequence.
Each of the finitely many sign distances can be assumed convergent.
For \(|x|\le1\), \(|x-\sigma|^2\le2(1-\sigma\Re x)\).
Thus two vanishing distances disagreeing on a color force the pairwise phase ratios in that color to approach \(-1\) in mean square, impossible since their average including the diagonal is a squared absolute mean.
The common phase criterion applies on the subsequence at levels where no sign of limiting distance zero gives equivalent tuples.
One can fill omitted dimensions for this criterion with independent uniform fourth roots of unity divided by \(\sqrt N\) and zero diagonals, keeping every sign distance bounded below there.
Hence the lower bound must persist on the equivalence set.
Inverting its intertwiner gives (5) in the required orientation.
Uniqueness up to scalar gives the transpose sign, and the Borel selection and exhaustion allow both that sign and the bounds on \(S^{\pm1}\) to be fixed.

The first conjugation realizes twice the minimizing loss in expected normalized squared Hilbert–Schmidt norm.
The two row selections use Markov's inequality on the deterministic tail and defect arrays before sampling.
Intersecting the finitely many row and color restrictions removes only \(o(n)\) old positions.
Scaling entries by \(\sqrt{N/n}\) and coefficients reciprocally preserves the old matrix and every border entry.
For a retained centered entry \(w_0\) after scaling, an independent difference has second absolute moment \(2/n\).
The lower cutoff loses at most \(n^{-2}\), and the upper cutoff loses \(o(1/n)\) by the two tail bounds and independence.
The weighted phase error has numerator bounded by \(2\mathbb E|w_0-\sigma_j\bar w_0|^2\).
Consequently the chosen medians tend to one uniformly on the retained positions.
Under the second conjugation the weight stays unchanged and the direction at \(a\) becomes \(u_i\theta\).
The extra pairwise defect is controlled in squared mean by a constant times \(N^{-1}|u_i^2-u_l^2|^2\) per edge.
Its sum is \(o(N)\), and the first-color phases now equal one exactly.
Both changes are deterministic and common to all colors.

### The conditional gap and graph

Conditioning on the level, old inputs and two-site internal block leaves the entries from each new site to the old sites mutually independent across positions, colors and new sites.
A lower bound \(p\) gives probability at least \(p/2\) of conditional probability at least \(p/2\).
The second-index estimate works on the deterministic old restriction using the original pencil scaling in the compression estimates.
The spread and normalization tests use only the old data and the level.
In particular, the separate covariance bounds in (8) of the earlier selection use the erasure, swap and single-vector rectangular estimates without its sign-separation hypothesis.
The covariance upper bound in (7) follows from trace one on the retained set.
Summable budgets for those fixed tests and a slowly increasing initial segment leave uniformly positive probability.
Smaller rational exponents and tolerances give the required real spread tests by monotonicity.

A sequence violating every uniform positive bottom gap could be chosen with subexponential inverse cost, contradicting the pair estimate at \(k=0\).
Thus \(k=1\) applies, including at an exactly zero bottom value.
Here \(B_j^{\mathsf T}\bar W_i=\tau\sigma_j K_j z_i\), so swapping coordinates and using \(S,\tau\) changes the paired observations only by uniformly controlled invertible maps and the common scaling.
The repeated enumeration of reciprocal integer thresholds is valid.
If no exponent worked uniformly, the selected sequence would revisit each \(1/m\) infinitely often with success probability at least its fixed \(\delta_m>0\).
For \(1/m\) below the exponent given on that sequence, these successes are contained in the event whose probability tends to zero.

For fixed small \(\epsilon\), spread gives positive probabilities separately for the \(Z\) and \(X\) bases with inverse cost \(e^{\epsilon n}\).
Averaging over the first basis gives one choice for which the conditional success probability on adding a column is at most the unconditional probability divided by the basis probability.
The ratio of the two column volumes bounds the next distance to its span by \(C e^{-(c_0-q\epsilon)n}\).
Applying \((I,-G)\) loses at most another \(C e^{\epsilon n}\).
On a further \(X\)-basis, the product of \(G\) with the corresponding \(Z\)-matrix is then invertible by perturbation.
Multiplying its inverse on the left by that bounded \(Z\)-matrix bounds \(G^{-1}\).
Taking \(\epsilon\) to zero sufficiently slowly gives deterministic subexponential bounds while preserving a fixed error exponent.

Averaging over the finite colors and uniform positions gives the \(3/4\) directional test outside \(o(n)\) sites.
For a nonzero comparison vector the successful phases lie in a set of diameter at most twice the tolerance divided by its norm.
After undoing the rotation, each coordinate median lies in the corresponding coordinate interval since the good mass exceeds half.
Nearest-circle projection costs at most twice the box diameter relative to a successful point.
This also handles ties, and a zero comparison vector needs no phase choice.
The uniformly bounded joint left inverse now gives (10) by substitution and summation.
The two residuals follow from \(Ay=S M_0Y\) and \(Uz=\tau M_0^{\mathsf T}\bar W\).

### Simultaneous row tests and exclusion

The bounded truncated-square average tends to zero in expectation by (1) and \(\min(x^2,1)\le C\log(1+|x|)\).
The transpose uses conjugated Hermitian inputs with the same conditions.
Take \(v_0\le a_0\) in (10).
Dividing by \(r\) costs at most \(e^{\alpha n/3}\), so both the residual and the local output off \(F\) meet the site test at exponent \(v_0/2\).
The right factor \(S^{-\mathsf T}\) converts \(v\) to \(z/r\).
Erasure removes at most \(L^2 |F|/n\) in covariance norm.
The parameter is finite dimensional with a uniformly bounded linear dependence, and the erased output space has dimension \(q|F|\).
The simultaneous implication for each fixed exception fraction therefore yields (11) with a common positive exponent by slowly decreasing the fraction.

For a cell \(I\) the covariance loss is at most \(L^2|I|/n\), below \(\kappa/2\) for the stated partition.
For every fixed center and set \(F\), the listed matrix uses only incident edges, diagonals and independent specifications.
Projection kills the part of \(A_{I,:}(\mathcal T z-y)/r\) coming from \(F\), including when \(F\) meets \(I\).
The other part costs at most \(\|A\|e^{-v_0 n}/r\).
The center error is bounded by the mesh times \(C\|A\|e^{\alpha n/3}\).
These bounds give the stated \(e^{-v_0 n/2}\) output, small compared with any fixed positive multiple of \(e^{-v_0 n/4}\).
All centers and sets together cost \(e^{O(n)}\).
The row exclusion is applied to that whole list at each fixed \(\delta\) before letting \(\delta\) decrease.
Removing the projection adds rank at most \(q|F|\).
The bounded right change, mesh error and subexponential left multiplication preserve (12) at \(v_0/8\).

For the replacement by \(V\) the error off the exceptional columns has norm bounded by a polynomial factor times \(e^{-v_1 n}\|G^{-1}\|\sum_j\|W_j\|\).
The remaining columns cost \(o(n)\) in rank.
The row theorem uses \(\sigma_j\overline{(W_j)_{il}}\) and \(p_{lj}(W_j)_{il}\) in the two rows, with precisely the column phase in the second.
Its phase, mean-defect and horizontal kernel bounds hold after reciprocal scaling, and its simultaneous diagonal freedom permits the data-dependent completion.
Returning from \(V\) costs the same rank and norm errors.
The common channel implication applies because \(K_j^{\mathsf T}=\tau\sigma_j K_j\) and \(p_{i1}=1\).
It supplies invertible \(T,G'\) with subexponential costs in both directions and gives the drift \((G')^{-1}ST-S\) with the full signed defects, including the diagonals.
Taking the union of exceptional sets and reducing the exponent gives both doubling tests with the same \(T,G',y,z\), since \(U=\tau A^{\mathsf T}\) and \(\|z\|\) is bounded.
All rank, norm and exceptional-set allowances can be made deterministic.
Each high-probability test was imposed in the ambient law before intersecting the positive-probability frozen sets.
The final existence event uses only the level and old data, so adding the internal frozen variables cannot enlarge its probability.
The doubling exclusion on the restriction of codimension two gives the contradiction.

### Transfer and sources

The last-value estimate together with the second-index sum handles every fixed logarithmic list.
Markov's inequality makes the area of a fixed-tolerance violation small in probability, and the tight disk \(L^2\) bound controls its integral by Cauchy–Schwarz.
The triangular inverse comparison uses this whole initial list and the positive tails of upper blocks.
The output disk bound controls the discarded area.
Subsequence extraction for (1) and the integrated errors permits the pathwise criterion, with integer radii and exponents sufficing by restriction and Hölder.
Bounded weak tests give convergence of the means.
Under the raw moment assumption the normalized diagonal squared norm has expectation \(O(1)\) before averaging over sites.
The expected second-power tails transfer by rank truncation at growth \(k\) and exterior powers to the endpoint \(2/k\).
This gives the test conclusion by truncation and bounds every fixed moment of the positive log integral, yielding uniform integrability for the potential errors.

At each fixed positive reciprocal integer the affine enlarged denominator has Schur complement \(Q^*Q+tI\).
The free limits depend only on the realization and semicircular tuple.
The finite lists of expected errors for each integer \(j\) can therefore be bounded by \(1/j\) for all \(N\ge N_j\), using increasing deterministic thresholds.
Taking the largest eligible index proves the assertion for every allowed deterministic integer choice.
Higher integer log powers control all the stated test tails.
No simultaneous almost-sure event or summability is needed.

**Source completeness.**
The fixed project results below supply the substantive inputs at the indicated interfaces.
I checked those interfaces and the relevant arguments, taking established earlier results at their stated scopes without a fresh audit of all underlying proofs.
For the pair argument I also checked the recorded Theorem 1.6 of Meka, Nguyen and Vu against the use of independent fair signs after conditioning on the copies and thinning.
A real or imaginary projection retains a growing matching at fixed degree, and after scaling the projected interval fits inside one of length one.
I used the existing source inspection without reviewing the original proof.
I found no unresolved source or attribution issue in the candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_F0406_v4.md#statement) | All hypotheses, quantifiers, output and mean modes, growth endpoint and slow integer regularization. |
| [Finding](#finding) | [Signed patch](../../claims/Yin_C_F0406_v4.md#axes) | Complete last-value reduction, sign uniqueness, level selection and transpose form. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_F0406_v4.md#phase) | Both site choices, weighted medians, second conjugation and deterministic bounds. |
| [Finding](#finding) | [Old data](../../claims/Yin_C_F0406_v4.md#old) | Conditional law, positive probabilities, countable selection, gap and uniform probe exponent. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_F0406_v4.md#graph) | Both bases, volume, inverse cost, medians and equations (9)–(10). |
| [Finding](#finding) | [Frozen tests](../../claims/Yin_C_F0406_v4.md#frozen) | Both applications to the transpose, list size, erasures, projection and thresholds. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_F0406_v4.md#finish) | Row replacement, phase orientation, common maps and all simultaneous doubling hypotheses. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0406_v4.md#limits) | Integrated logarithmic criterion through all probability, expectation and regularization conclusions. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, edge moments, Lindeberg and diagonal truncation. |
| [Finding](#finding) | [R1](../../claims/Yin_C_F0394_v4.md#statement) | Fixed affine realization, normalized traces and residual criterion along subsequences. |
| [Finding](#finding) | [Tails](../../claims/Yin_C_F0394_v4.md#proof) | Diagonal implications, singular convergence and uniform positive tails. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0394_v4.md#compression) | Borel exhaustion, constant blocks and disk estimates (7)–(8). |
| [Finding](#finding) | [Corner](../../claims/Yin_C_F0394_v4.md#transfer) | Triangular inverse comparison (10) and grouping of initial values. |
| [Finding](#finding) | [Potential criterion](../../claims/Yin_C_F0394_v4.md#limits) | Clipping, weak convergence and moment transfer. |
| [Finding](#finding) | [Integer scales](../../claims/Yin_C_F0406_v1.md#star) | Exact meaning of the earlier regularization modes and integer choices. |
| [Finding](#finding) | [Prefixes](../../claims/Yin_C_F0406_v1.md#prefix) | Scaling, norm, disk and small-compression estimates. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0406_v1.md#selection) | Deterministic good rows, spread budgets and rational tests. |
| [Finding](#finding) | [Output](../../claims/Yin_C_F0406_v1.md#limits) | Sufficient full list, subsequence argument, expectation upgrades and diagonal choice of scales. |
| [Finding](#finding) | [Second index](../../claims/Yin_C_F0406_v2.md#statement) | Direction-free logarithmic sum and block criterion. |
| [Finding](#finding) | [Two sites](../../claims/Yin_C_F0406_v2.md#pair) | Earlier prefixes and conditional sampling at two sites. |
| [Finding](#finding) | [Erasure](../../claims/Yin_C_F0406_v2.md#normalize) | Separate exterior masses and cap through the swap inequality. |
| [Finding](#finding) | [Forms](../../claims/Yin_C_F0406_v2.md#exact) | Borel intertwiner, inverse bound and transpose sign only. |
| [Finding](#finding) | [Common phase](../../claims/Yin_C_F0406_v3.md#statement) | Distance identity and exclusion on the separated part of a subsequence. |
| [Finding](#finding) | [Separate covariance](../../claims/Yin_C_F0406_v3.md#selection) | Estimate (8) under residual hypotheses alone. |
| [Finding](#finding) | [Paired probes](../../claims/Yin_C_F0407_v1.md#statement) | Old gap at zero or one direction, fresh laws and conditional implication (3). |
| [Finding](#finding) | [Bases](../../claims/Yin_C_F0407_v1.md#witnesses) | Positive lower probabilities for each individual observation basis. |
| [Finding](#finding) | [Direction law](../../claims/Yin_C_F0405_v1.md#signs) | Difference cutoffs, weighting and normalization. |
| [Finding](#finding) | [Mass](../../claims/Yin_C_F0402_v1.md#statement) | Uniform denominator in (2). |
| [Finding](#finding) | [Constraints](../../claims/Yin_C_F0409_v1.md#statement) | Transpose, independent level, fitted subspaces and singular count (3). |
| [Finding](#finding) | [Site constraints](../../claims/Yin_C_F0409_v1.md#sites) | Estimate (7) with unrestricted erased coordinates and a parameter ball. |
| [Finding](#finding) | [Stacked systems](../../claims/Yin_C_F0414_v1.md#statement) | Both orientations and arbitrary diagonal completions on one fixed partition. |
| [Finding](#finding) | [Channel maps](../../claims/Yin_C_F0415_v1.md#statement) | Joint deterministic rank and vector conclusions with a fixed first phase. |
| [Finding](#finding) | [Doubling](../../claims/Yin_C_F0413_v1.md#statement) | All hypotheses of the simultaneous exclusion at a uniform level on the old restriction. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0394_v2.md#growth) | Universal inverse growth and rank comparison for a specified exponent. |
| [Finding](#finding) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Expected second-power tail control under the moment bound. |
| [Finding](#finding) | [Centered potential](../../claims/Yin_C_F0393_v1.md#kernel) | Bounded centered kernel and all powers of the positive log integral. |
| [Finding](#finding) | [Free regularization](../../claims/Yin_C_F0394_v3.md#tikhonov) | Enlarged affine denominator and free limiting potentials, weak law and log powers. |
| [Finding](#finding) | [Matching theorem](../literature/MNV16/Yin_U001.md#matching-rank) | Recorded real multilinear interval statement used within the paired probe proof. |

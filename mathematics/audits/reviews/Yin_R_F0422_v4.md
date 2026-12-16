---
author: Yin
---

# Independent review of Brown convergence with truncated diagonal negligibility

## Finding

At 2026-12-15T18:23 UTC I independently checked the full [F0418 v4 candidate of 2026-12-15T18:20](../../claims/Yin_C_F0418_v4.md#decision-truncated-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my initial findings from the candidate, the necessary mathematical inputs, the Task scope and applicable rules before consulting the earlier findings on those inputs.
I received no strategy notes, development dialogue or proposer defenses.
I rechecked the final display in the transfer argument with the additive \(o(N)\) from the change of sites retained in its middle line.

The proof establishes (2), both equivalences for ordinary potentials and the assertion for every permitted deterministic regularization schedule.
The limits in probability allow arbitrary coupling across sizes.
The unconditional moment conclusion concerns the centered error.
This is an intermediate finding for [F0012 v4](../../tasks/Yin_T_F0012_v4.md#contract), with no almost-sure assertion, general exact evaluation for injective free denominators or Task completion verdict.

### Common sites and block labels

The first average in (1) is \((N-1)/(2N)\) times the raw (L-off) average for \(N>1\).
The second is exactly (D-trunc).
The independent diagonals can have arbitrary means or lack first moments.
For the union of the large diagonal sites the expected fraction is bounded above by the sum of the second averages.
Off this union the site diagonal of the pencil is bounded, and its normalized squared sum is at most a fixed multiple of the empirical truncated averages on each bounded coefficient patch.
Markov's inequality gives the required two negligibility statements.
The Schur correction is determined by the level, diagonals and revealed edges, and Hermitian reflection places both ranges in the allowed column spaces.
The extended lists preserve the ordinary spread and second-index tests with these original range and revelation hypotheses.

Every polynomial has the unit triangular word realization, including constant and affine outputs with trivial auxiliary ports.
On a restriction to \(u\) sites, the determinant of the affine linearization is the determinant of the restricted denominator times the characteristic determinant of the restricted evaluation.
The leading coefficient in the level is nonzero by R1, as is the monic normalization away from the spectrum at zero input.
The product of the diagonal block determinants is thus nonzero almost everywhere, simultaneously over the finitely many site sets for a fixed sample.
This handles the data-dependent restrictions and implies invertibility over the algebraic field for the eliminated block.
The empty determinant is one.

The field flag specializes to a composition flag with all multiplicities.
If \(B_j^{\rm alg}=P^{-1}B_j^{\rm num}P\), the Schur complements transform by the same similarity on the surviving sites.
Their least singular values differ by factors between \(\kappa(P)^{-1}\) and \(\kappa(P)\), giving the stated additive bound after clipping the negative logarithm.
The measurable matching and the finitely many condition numbers depend only on the level.
Their logarithmic sum divided by \(N\) vanishes in probability by almost-everywhere finiteness, without any integrability assumption.
Fixing the same selection rule at the two levels preserves exchangeability even when the numerical permutation varies.

The two inverses for different eliminations have identical compressions to the common sites.
At an exponentially small first value the compressed rank-one term has norm at least the inverse first value times \(e^{-o(N)}\), since each bottom vector retains that much norm after removing \(o_{\mathbb P}(N)\) sites by spread.
The remaining norm is at most \(e^{o(N)}\) by the second index.
Reversing the comparison and letting the fixed exponential cutoff decrease gives the normalized loss comparison even for unbounded normalized losses.
One can exhaust the disk by fixed patches before taking this limit.
Thus a failure of the two-level criterion persists at a smaller fixed tolerance on the prepared extraction.
If the absolute value of the sum exceeds a fixed positive multiple of \(mN\) with probability bounded below, a finite union bound gives one fixed block with absolute difference at least \(cN\) with probability bounded below on a further subsequence.
Identity blocks give zero, and interchanging the levels gives the orientation in (3).

### One skew form and one rational formula

For the first level one may first discard arbitrarily small area to bound the similarity cost and restrict to finitely many numerical patches and labels.
One fixed label and patch retain positive lower probability on a subsequence, and the numerical loss there is at least \(cN/2\) for large \(N\).
Keeping just this one-level loss bound and the matching restrictions can only increase the probability.
Changing the ambient uniform law to that of the patch multiplies the probability of the retained event by a fixed area ratio.
This meets the hypotheses of the prepared obstruction.
The resulting distance condition depends on the active colors and the entry laws alone.
The form changes to \(P^{\mathsf T}S^{\rm num}P\), preserving skew symmetry and the specified signs.
By the field rank and transpose-sign tests, existence on that positive-area set implies a solution over \(K\) with the same sign on every remaining sheet.
The dimension \(q\) is even.

The sum of the images of the active \(B_j\) is nonzero and invariant, hence full.
Multiplication by the invertible \(S\) gives a field basis among the columns of the \(K_j\).
At zero shifts the drift equation gives \(G_*=SR_*S^{-1}\), so the other equations force \(R_*\) to commute with every \(B_j\).
Over the algebraic closure an eigenspace is invariant, so the pair is scalar.
The normalization \((R_*)_{11}=1\) therefore completes a fixed selection of equations to a nonsingular system over \(K\).
The averaged solution uses transposition, and its value at zero is the identity pair.
Thus the formula for \(C\) is rational in the shifts over \(K\).
After removing poles of the rational coordinates, the field norm of each nonzero determinant or transformed entry excludes only finitely many additional base points.
Compactness above \(E\) gives all the required margins and uniform invertibility for sufficiently small shifts.
These choices are made once for the labeled block.

The numerical patch was used to deduce a deterministic property of that block and subsequence.
On this subsequence (3) itself still has the original positive lower probability.
Requiring both levels in \(E\) costs at most twice the relative area discarded from the disk.
Conditioning just on this product region leaves independent uniform levels independent of all arrays.
Consequently the original exponent \(c\) is available in the algebraic coordinates.

### Transfer and conditioning

The relative obstruction permits events involving the other level.
Its second elimination uses the prescribed joint law of \(\theta=t(T_0;w)e^{\epsilon N/2}\) with the inputs and coefficients.
The cutoff and gauge are deterministic, the shifts and extra spaces use the diagonals and deterministic data, and the reserved row construction uses the allowed edge records.
None observes the realized threshold or either level.
Thus the sample, both site sets, shifts and gauge as a tuple are independent of the two levels.
The positive-probability subevents in (4) need no such independence.

Conditional on admissible sample data, the two evaluations use the same field expressions in the same parameters.
With \(h\) the common denominator for \(C\), multiplying each minor by \(h^{k+1}\det M_{T,T}\) clears both signed terms by the same factor.
The bordered orders use \(q|T|\) eliminated rows and at most \(k+1\le q|T|+1\) further rows.
The empty order ensures a nonzero family on each side of the ratio, including when \(T\) is empty.
The degree bound is \(O(1+|T|)\) independently of the entries.
The common logarithmic normalization cancels between levels, so the conditional mean absolute log difference divided by \(N\) is at most \(C_E(1+|T|)/N\).
Restrict first to \(|T|\le\delta N\), use Markov and then let \(\delta\) decrease to zero.
Failures of the small-shift or ordinary-size requirements have vanishing probability.
This proves (5) in the ambient law before intersecting with any selected subevent.

At \(w'\) the ordinary part has polynomial norm with high probability by the diagonal bound and the off-diagonal squared Frobenius expectation \(N-1\) per color.
The correction factors through \(q|T|\) coordinates and has rank at most \(k\).
The signed inequality applies in even positive dimension \(q|O|\), and passing from \(s_1(A(w'))\) to \(t(T;w')\) costs at most the bounded inverse multiplier norm, enlarged to one if necessary.
No graph approximation at \(w'\) is needed.
Write \(x_v=\log^-t(T_0;v)\).
On the retained subevents outside vanishing probability, (6), the inverse comparison and (5) give
\[
   x_{w'}\ge -\log\rho_{w'}-O(\log N)-o(N)
           \ge -\log\rho_w-o(N)
           \ge x_w-\epsilon N-o(N).
\]
The last step uses (4) and \(t(T_0;w)<1\).
Each of the finitely many errors in probability admits a deterministic vanishing relative bound off a set of vanishing probability.
Their intersection with the retained events still has positive lower probability, contradicting (3).
The two-level criterion therefore applies on every disk.

### Limits and source scope

Weak convergence in probability gives the asserted convergence of the means by boundedness on each bounded continuous test.
The centered scalar kernel is continuous in \(L^p(D_\rho)\) and vanishes there at infinity, so its integrated map on probabilities is bounded and continuous.
This gives every positive moment of the centered norm error.
The ordinary and centered errors differ by a constant of norm \((\pi\rho^2)^{1/p}|\ell(\mu_N)-\ell(\mu)|\).
The two triangle inequalities and the stated power bound work also for \(0<r<1\), with no assumed moment bound on the ordinary error.

The Schur complement of the lower \(-I\) in the enlarged denominator is \(Q^*Q+tI\), invertible at every finite Hermitian tuple for \(t>0\).
The free weak limit at zero and finiteness of the target logarithmic moment are used only at the free input.
In particular the fixed-law finite-array conclusions of F0394 v3 and the pathwise diagonal log condition of F0394 v4 are unnecessary here.
For each fixed \(j\), boundedness of the weak metric gives the required expectation bound eventually.
With increasing \(N_j\), every allowed deterministic sequence eventually satisfies \(N\ge N_{j(N)}\).
The expected weak distance to the target is then bounded by \(1/j(N)+d_{\rm w}(\mu_{1/j(N)},\mu)\), which tends to zero.
The bounded kernel argument and constant comparison apply again with this same schedule for all indicated exponents.

I found no outstanding source or attribution issue in the new proof.
I checked the applications against the earlier independent findings for the [criterion](Yin_R_F0422_v1.md#finding), [skew obstruction](Yin_R_F0422_v2.md#finding), [relative estimate](Yin_R_F0422_v3.md#finding), [signed minors](Yin_R_F0426_v1.md#finding) and [field comparison](Yin_R_F0427_v1.md#finding).
The latter covers the field and composition-factor inputs at their recorded depth.
I also checked the [affiliated identity](Yin_R_F0398_v1.md#finding), [free regularization](Yin_R_F0398_v3.md#finding) and [kernel](Yin_R_F0397_v1.md#power-tests) interfaces, including the recorded [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [matrix-substitution criterion](../literature/GGOW20/Yin_U001.md#ggow20-u001).
This review uses the accepted supporting results at their inspected scopes without re-auditing their full antecedent chains or the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0418_v4.md#statement) | All hypotheses, fixed operators, normalizations, convergence modes, equivalences and schedules. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0418_v4.md#criterion) | Entire proof beginning with the two-level reduction, flag, extraction, sign and form. |
| [Finding](#finding) | [Uniform choices](../../claims/Yin_C_F0418_v4.md#bounds) | Field basis, fixed subsystem, uniform margins and compact product region. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0418_v4.md#comparison) | Both levels, joint independence, all estimates and the contradiction retaining both errors. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0418_v4.md#limits) | Centered norms, scalar equivalences, deterministic schedules and affiliated targets. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, centering, normalization and both averages. |
| [Finding](#finding) | [R1](../../claims/Yin_C_F0394_v4.md#statement) | Universal finite Hermitian domain, matrix polynomial realization and trace conventions. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_F0418_v1.md#statement) | Common sites, principal determinant, paired levels and weak and centered conclusions. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0423_v1.md#flag) | Specialization, multiplicities, Borel similarity, signed solutions and transpose signs. |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0418_v2.md#preparation) | Countable patch extraction and site choice before level draws. |
| [Finding](#finding) | [Inverse comparison](../../claims/Yin_C_F0418_v3.md#intersection) | Comparison on the same sample for both switches of sites without a sign restriction. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0416_v1.md#statement) | Initial sites, ordinary diagonals, both correction ranges and spread. |
| [Finding](#finding) | [Second index](../../claims/Yin_C_F0417_v1.md#statement) | Complementary inverse norm at exponential scale. |
| [Finding](#finding) | [Additional lists](../../claims/Yin_C_F0419_v1.md#compatibility) | Original spread, fresh laws and restoration under the extended construction. |
| [Finding](#finding) | [Necessary form](../../claims/Yin_C_F0418_v2.md#obstruction) | Positive lower probability, exponential test and compatible skew form on a further subsequence. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_F0418_v2.md#statement) | Active colors, distance and transpose convention. |
| [Finding](#finding) | [Channel margins](../../claims/Yin_C_F0415_v2.md#statement) | Column basis, inverse bound and nonzero entries after congruence. |
| [Finding](#finding) | [Square subsystem](../../claims/Yin_C_F0421_v2.md#canonical) | Rank at zero, normalization, transpose averaging and rational bounded multiplier. |
| [Finding](#finding) | [Area estimate](../../claims/Yin_C_F0423_v1.md#statement) | Fixed formulas, compact region, all sheets and uniformity in coefficients. |
| [Finding](#finding) | [Relative obstruction](../../claims/Yin_C_F0418_v3.md#statement) | Event involving another level, second elimination, gauge, shifts and upper ratio bound. |
| [Finding](#finding) | [Threshold law](../../claims/Yin_C_F0418_v3.md#selection) | Use of the law before drawing the scale and preservation of the input laws. |
| [Finding](#finding) | [List construction](../../claims/Yin_C_F0421_v2.md#preparation) | Dependence of additional sites and recorded directions. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_F0412_v2.md#statement) | Deterministic gauge and use of diagonals and deterministic data alone for shifts. |
| [Finding](#finding) | [Signed ratio](../../claims/Yin_C_F0422_v1.md#statement) | Empty orders and universal least singular value inequality for even size. |
| [Finding](#finding) | [Cleared minors](../../claims/Yin_C_F0423_v1.md#minor) | Common factor, order and conditional area bound for the two levels. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_F0394_v3.md#tikhonov) | Enlarged affine denominator and free weak limit only. |
| [Finding](#finding) | [Affiliated evaluation](../../claims/Yin_C_F0394_v3.md#proof) | Injectivity and Brown probability with finite positive logarithmic moment. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Bounded continuous map into each finite local norm and constant difference. |

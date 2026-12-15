---
author: Yin
---

# Independent review of the common diagonal unitary condition for a last singular value

## Finding

At 2026-12-15T15:37 UTC I independently checked the [F0406 v3 candidate](../../claims/Yin_C_F0406_v3.md#decision-gauge-candidate) for Yin, from the definitions through the probability and operator conclusions.
I was an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, its mathematical inputs, the [Task scope](../../tasks/Yin_T_F0012_v4.md#contract) and the applicable rules before consulting the inputs' selected reviews.
I received no development dialogue, prior verdict on this argument or proposer defense.
I checked the clarification that the earlier exact symmetry condition includes the skew diagonals.

The proof establishes (3) under (2), the necessary subsequence condition for failure, both examples and the stated extensions, using [F0408 v1](../../claims/Yin_C_F0408_v1.md#statement) as a separate input.
I checked its precise hypotheses, conclusion and application here.
At 2026-12-15T15:39 UTC I confirmed that its [separate independent review](Yin_R_F0412_v1.md#finding) covers that same estimate, including the order of its quantifiers.
These results leave open the general case of approximate simultaneous axes with equivalent tuples and do not complete F0012.

### The two tests and recovery of the phases

For the changed entry \(\widetilde X_{j,il}\), one has \(N\mathbb E[(\widetilde X_{j,il})^2]=\bar\lambda_i\lambda_l\rho_{il,j}\).
Consequently the expected squared transpose error of this entry is \(2(1-\Re(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j}))/N\).
Both orientations occur in the Hilbert–Schmidt norm, exactly as in \(d_N\).
Vanishing of \(r\) gives a nonzero intertwiner whose range is invariant under all \(B_j\), hence the range is full.
For the examples, each term dominates \(1-|\rho_{il,j}|\).
With a fixed oblique direction, twice the cost on a pair is the squared distance to the sign.
If the average vanished on a subsequence, averaging the sum of three errors over increasing triples would give a triple with all errors tending to zero.
Cancellation of the three site phases then forces \(e^{2i\phi}=\sigma_j\), which is excluded.

Expanding the energy of F0408 gives (5) with the conjugate of \(\rho_{il,j}\) in front of \(Q\).
The squared norm of the change on replacing that coefficient by its unit direction is bounded by the variance term since \((1-|\rho|)^2\le1-|\rho|^2\), also at zero.
The reverse pair uses the reciprocal direction.
The continuous minimum of the joint error in (6) therefore has integral tending to zero under the product empirical laws, including an \(O(1/n)\) cost for diagonal pairs.
Boundedness gives compactness and preserves the positive second moment in a limit.
The minimum vanishes everywhere on the product support, including \((S,S)\) even when \(S\) is a non-atomic support point.

For nonzero \(S\) the first equation at \((S,S)\) gives invertibility by the same range argument.
The second forces signs because \(S B_j^{\mathsf T}\ne0\) for each active color.
For arbitrary \(T\) in the support, both products of \(TS^{-1}\) with \(B_j\) equal \(\alpha_j\sigma_j B_j\).
An eigenspace of \(TS^{-1}\) is then invariant, so \(T=\lambda S\), and one active color gives \(|\lambda|=1\).
This also covers \(q=1\).
The squared distance to this compact orbit has empirical mean tending to zero.
The bounded coefficients, matrices and pseudovariances allow substitution of nearest orbit points in (5) with vanishing average error by Cauchy–Schwarz.
The resulting factors \(2\|S B_j^{\mathsf T}\|_{\rm HS}^2\) are all positive, giving one set of phases for every color.
Normalizing \(S\) gives the vanishing coefficient cost.
The subsequence argument gives (4) and its uniform positive energy consequence under the fixed mass and separation bounds.

### Conditioning, erasure and normalization

The logarithmic diagonal hypothesis implies (D-trunc) since the bounded truncated average is dominated by a constant times the logarithmic average and thus tends to zero in mean.
The Borel exhaustion may use increasing sets with margins decreasing to zero and \(N_0\) increasing.
A patch omitting a fraction of \(E\) smaller than half a positive lower failure probability retains a positive lower bound.
Deleting two deterministic good sites changes only \(O(N)\) bounded terms in the phase sum besides the normalization, with restriction and extension valid for every phase vector.
The scaling multiplies \(r\) by \(n/N\) and preserves the pseudovariances, (L-off) and diagonal negligibility in the reduced model.

Freezing the level, principal arrays and internal new block leaves the two fresh rows to the old sites independent with the required cutoff.
The event at \(e^{-bN}\) implies the one at \(e^{-bn}\).
The earlier prefix bound on \(s_2\) permits at most one exceptional singular value and F0407 with one pair excludes zero exceptional values under persistent conditional failure.
With one exception the stacked columns differ from its test only by a unitary permutation, including when the old least value is zero.

The common erasure proof through the swap in F0406 v2 applies the exterior estimate to two stacks with coefficients \(B_j,B_j^*\) and the same Hermitian arrays.
It requires no signed transpose relation.
The compressed lower bound gives \(r_1,r_2\ge e^{-\alpha n/3}\) for all allowed swaps under residuals at most \(e^{-2\alpha n}\).
Minimizing the product of the two squared masses thus gives one fixed cap for both normalized vectors at each chosen erasure fraction.
Their exterior squared norms equal one.
The separate rectangular tests with one column yield a common \(\kappa>0\) independent of the cap and fraction.
Conjugating the adjoint test gives the required covariance for \(v\) and the residual for \(M_0^{\mathsf T}\).

The tests can be imposed before knowing the gap by using residual implications at every small rational exponent.
Each compression fraction can be made small enough for its allocated probability loss.
For fixed level the functions (9) depend only on deterministic coefficients and laws, with uniform Lipschitz and size bounds on each integer ball by the joint kernel margin.
The F0408 events hold simultaneously for the possible fitted parameters and erased sets, with failure tending to zero after integrating over the independent level.
Taking successively longer finite lists with summable small budgets leaves a positive probability set of frozen data with conditional failure bounded below.
This avoids conditioning a probability estimate on a fitted parameter or requiring simultaneous success for all levels.

### Probe covariance and order of the estimates

For each fixed erasure fraction, discarding \(o(n)\) sites costs \(o(1)\) in the covariance sums by the cap.
The two diagonal blocks have lower bounds from \(\kappa\) and the joint margins for \(B_j\) and \(B_j^{\mathsf T}\).
Their upper bounds follow from the two unit exterior masses, independently of the cap.
If the \((q+1)\)-st eigenvalue stayed bounded away from zero along a subsequence, at each draw a unit vector in the leading space orthogonal to the previous draws would have expected squared pairing bounded away from zero.
The fixed bound on the probe norm gives a fixed positive conditional chance of a pairing bounded away from zero.
Multiplication of the successive distances and the upper norm bound give a positive lower singular bound with positive probability.
Undoing the rescaling retains at least a constant times \(e^{-\alpha n/3}/\sqrt n\), exceeding \(e^{-c_0n}\) eventually, contradicting F0407.

Thus every limit has rank \(q\) with invertible lower block.
The mean squared fitting error is the trace of the Schur complement and tends to zero.
The bound on \(\Sigma_{12}\Sigma_{22}^{-1}\) is independent of the cap.
For a centered fresh entry the untruncated difference has second absolute moment \(2/n\) and second moment \(2\rho_{ai,j}/n\).
Both cutoff losses are \(o(1/n)\) uniformly on good sites by the row bound and the lower cutoff \(1/n\).
Multiplication by \(\bar\theta\) before conditional averaging therefore gives \(\bar\rho_{ai,j}+o(1)\) in the second component.
The factor \(n\) in the squared probe cancels the uniform site average up to \(1+o(1)\).
The finitely many colors, omitted sites and bounded left inverse then give the claimed fit with (9).

Fixing the parameter radius and \(\kappa\) first fixes the mass bound in F0408.
The deterministic argument gives a strictly positive energy threshold at that mass and separation \(d/2\).
Choose \(1/l\) below it, then an admissible fixed erasure fraction, then an integer dominating its cap.
Both full residuals and the exterior fit tend to zero at these fixed choices.
The selected implication in F0408 gives the contradictory upper bound \(1/l\).

### Quantifiers, consequences and sources

Along any subsequence with failure bounded below one may further take limits of the finitely many \(d_N(A,\sigma)\).
If the minimum of these limits plus the corresponding \(r(B(w),\sigma)\) were positive almost everywhere, the same proof on that subsequence would exclude failure.
Thus at least one fixed sign vector gives a zero limit and zero coefficient cost on a set of positive area.
This is necessary only.
The exact symmetry alternative of v2 requires the full matrices, including zero skew diagonals, whereas \(d_N\) only tests off-diagonal entries.

Combining the last value with the earlier list and tight planar \(L^2\) control supplies the integrated loss for the triangular comparison.
The blockwise test therefore gives weak convergence in probability, weak convergence of the means and all finite local potential norms in probability.
The raw diagonal moment hypothesis remains in force for the expectation upgrades, including the growth restriction \(kp\le2\) on power tests, and for the slow deterministic integer schedules with injective free denominator.
The latter use the enlarged test separately at each fixed regularization.
No almost-sure limit or exact finite invertibility for a general injective free denominator follows here.

I found no missing substantive external source in the new reasoning.
For the unchanged inputs I checked the applicable coverage in the earlier reviews of [the reduction](Yin_R_F0410_v2.md#finding), [the probability and limit arguments](Yin_R_F0410_v1.md#finding), [spread](Yin_R_F0408_v1.md#finding), [weighted directions](Yin_R_F0409_v1.md#finding) and [pair restoration](Yin_R_F0411_v1.md#finding).
I used those proofs at their reviewed scopes without a fresh audit of their external sources.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common phases](../../claims/Yin_C_F0406_v3.md#statement) | Both tests, exact hypothesis and joint probability conclusion, failure quantifiers and operator consequences. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_F0406_v3.md#examples) | Average deficit and the obstruction on increasing triples for a fixed oblique angle. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0406_v3.md#algebra) | Entire proof through the limit transfer, including the energy expansion, product support, irreducibility and uniform separation. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0406_v3.md#selection) | Patch, reduced data, conditional failure, gap, common erasure, marginal tests and countable selection. |
| [Finding](#finding) | [Fitting](../../claims/Yin_C_F0406_v3.md#fit) | Probe law, rank, Schur complement, regression, parameter order, subsequence necessity and transfer. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_F0406_v2.md#statement) | Model, one remaining value and joint probability sufficiency. |
| [Finding](#finding) | [Alternatives](../../claims/Yin_C_F0406_v2.md#classes) | Three blockwise tests, full skew symmetry and precise mode restrictions. |
| [Finding](#finding) | [Freezing](../../claims/Yin_C_F0406_v2.md#pair) | Compact exhaustion, two good sites, conditional laws and gap at the earlier prefix. |
| [Finding](#finding) | [Two masses](../../claims/Yin_C_F0406_v2.md#normalize) | Lower bounds and product minimization through the cap without joint covariance or axis assumptions. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0406_v2.md#limits) | Integrated loss, R1 output, moment hypotheses and regularization. |
| [Finding](#finding) | [Schedules and modes](../../claims/Yin_C_F0406_v1.md#star) | Exact growth exponents, expectation modes and deterministic integer choices. |
| [Finding](#finding) | [Prefixes](../../claims/Yin_C_F0406_v1.md#prefix) | Normalization, norm control and compressed lower bounds. |
| [Finding](#finding) | [Countable tests](../../claims/Yin_C_F0406_v1.md#selection) | Good sites and deterministic selection with summable failure costs. |
| [Finding](#finding) | [Output](../../claims/Yin_C_F0406_v1.md#limits) | Triangular comparison and passage to means and slow regularization. |
| [Finding](#finding) | [Rectangular estimate](../../claims/Yin_C_F0404_v1.md#flat) | Single-column marginal thresholds for both adjoints independent of the cap. |
| [Finding](#finding) | [Mass after erasure](../../claims/Yin_C_F0404_v1.md#forcing) | No-source lower bound outside every permissible erasure. |
| [Finding](#finding) | [Swap](../../claims/Yin_C_F0404_v1.md#choice) | Stacked inputs, exterior norms and simultaneous cap. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0405_v1.md#signs) | Truncated difference weighting and second moment without any direction deficit. |
| [Finding](#finding) | [Pair test](../../claims/Yin_C_F0407_v1.md#statement) | Old hypotheses, exclusion at zero exceptions and necessary singular test with one exception. |
| [Finding](#finding) | [Site relation](../../claims/Yin_C_F0408_v1.md#statement) | Energy normalization, parameter family, exceptional set, residuals, uniformity and order of constants, assuming the stated estimate. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, Lindeberg and truncated diagonal conditions. |

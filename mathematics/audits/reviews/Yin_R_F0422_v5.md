---
author: Yin
---

# Independent review of rational evaluations with a generically invertible numerator at zero

## Finding

At 2026-12-15T18:34 UTC I independently reviewed the full [F0418 v5 candidate of 2026-12-15T18:29](../../claims/Yin_C_F0418_v5.md#decision-projective-candidate) for Yin.
I worked in an isolated Codex context outside proof development.
I formed my initial findings from the candidate, necessary mathematical inputs, Task scope and rules before consulting the earlier findings on those inputs.
I received no development dialogue, strategy notes or proposer defenses.
I flagged the distinction between all sizes and sufficiently large sizes in the projective paragraph and checked the clarified text against the all-size principal determinant argument already in the candidate.

The proof establishes all three assertions and the potential statements under (1).
The quantifier on the positive perturbation scale is per deterministic sequence under arbitrary cross-size coupling.
The exact-event conclusion is an intersection estimate, with the conditional conclusion along sequences where the success probabilities stay bounded away from zero.
There is no general lower bound on those probabilities here.
This is an intermediate result for [F0012 v4](../../tasks/Yin_T_F0012_v4.md#contract), leaving the broader denominator, almost-sure and growth questions outside this finding.

### Affiliated and finite determinants

A shrunk coefficient subspace for \(Q\) would put its free image in a smaller trace dimension, contradicting injectivity by polar decomposition.
The affine dichotomy gives finite \(l(Q(s))\).
The positive logarithmic class in the normalized matrix amplification permits the inverse, the rectangular products embedded in the larger corner and the sum defining \(R(s)\).
The determinant of each Schur shear is one by sign conjugacy to its inverse and multiplicativity.
The weights of the two diagonal corners are \(m/(m+h)\) and \(h/(m+h)\), giving (3) with the Brown potential and finite \(\ell(\mu)\).
At an exact finite evaluation the corresponding identity is
\[
      mN U_{\mu_N}(w)=\log|\det L_w(W)|-\log|\det Q(W)|.
\]
In particular the highest possible coefficient of the numerator is \((-1)^{mN}\det Q(W)\) at degree \(mN\), by expansion in the first \(mN\) diagonal positions.
For the inverse example the zero-input numerator determinant is one.

In the auxiliary GUE model a noisy block has an active planar law and a constant block without shrinkage is invertible.
Thus the fixed-law theorem gives a witness for the denominator at every sufficiently large size, for instance by choosing one sample path of eventual invertibility.
The determinant is a polynomial in the real Hermitian coordinates and has a null zero set at each such size.
For the numerator (1) supplies a witness at **every** size on **every** physical principal set for each regular level.
The empty determinant equals one.
Fubini and the finite union over sets at fixed size justify the conclusion for random eliminations, even when their selection uses the entries.
Left normalization and a common channel flag commute with site restriction.
The determinant factors into the diagonal determinants times the constant determinant to the number of sites, so every factor is invertible almost everywhere there.
This argument imposes no condition on the denominator of a restriction.

The drift is invertible for the original pencil at a regular level and is identity for each normalized factor.
The same Gaussian argument therefore permits a finite intersection of determinant limits at that level.
Dividing the finite factorization by \(N\) in logarithms gives (4), including all channel multiplicities.
Only fixed-level conclusions are used here.

### Singular logarithms and the bordered determinants

On each compact patch the input conditions give bounded ordinary diagonal blocks with sum of squared norms \(o_{\mathbb P}(N)\), by the truncated averages and Markov's inequality.
They also bound the expected fraction of initial exceptional sites by a quantity tending to zero.
The common choice with all colors is allowed by adjoining zero coefficients for inactive colors.
The cross terms of \(K\) use only revealed edges, and reflection puts both ranges in the prescribed channel spans.
For fixed level the full pencil has the free weak singular limit.
Integrating bounded deviation probabilities gives the comparison at an independent uniform level.
Zero padding and the correction together cost at most \(3q|T_0|\) in rank.
In bounded clipped tests the smaller dimension and deletion of the first loss therefore have vanishing cost after division by \(N\).
The normalization of the free integral is \(q\) on this scale.

The second-index bound controls the remaining negative excess without a bound on \(H^{-1}\).
Write \(P=M_{O,O}\) and \(k=q|T_0|\), restricting to \(|O|\ge N/2\).
By [the perturbation inequality (7)](../../claims/Yin_C_F0398_v2.md#proof), the sum of the top \(k\) positive logs of \(L\) differs from \(J^+(K)\) by at most \(k\log 2+\sqrt{k}\|P\|_{\rm HS}=o_{\mathbb P}(N)\).
Here the entire off-diagonal squared Hilbert–Schmidt expectation per color is \(N-1\), and the ordinary diagonals are bounded.
Beyond \(k\) the decreasing singular values are bounded by those of \(P\) at indices reduced by \(k\).
The positive excess above log height \(b\) is therefore at most \(\|P\|_{\rm HS}^2\sup_{t>e^b}(\log t)/t^2\).
The free clips converge at each regular level by finite logarithmic parts.
These estimates justify (5), with sign \(-x\), also when \(T_0\) is empty.
An identity block has all terms zero.

Maximizing the exterior norms over orders through the rank allowance gives \(\exp J^+(K)\) by multiplying precisely the singular values above one.
At each order the exterior operator norm is at most the corresponding exterior dimension times the largest absolute coordinate minor of that order.
With \(d=q|O|\), the bound \(\log\binom dr\le r\log(ed/r)\) for \(r>0\) is \(o_{\mathbb P}(N)\) uniformly over the admitted orders.
The order zero contributes no loss.
Schur complementation of the border gives \((-1)^r\det H\det K_{I,J}\) and the border size bounds the degree by \(2q|T_0|\).
The empty order is nonzero in the field by almost-everywhere invertibility for the fixed sample.
The area estimate uses a common normalization for the family at both levels, uniformly in its cardinality and coefficient magnitudes.
Conditional on the sample with \(|T_0|\le\delta N\), its normalized two-level error in mean is \(O_E(\delta+1/N)\) on a common compact region \(E\) of positive area.
Markov's inequality, followed by \(\delta\downarrow0\) and exhaustion, proves cancellation of the combined term without taking moments of either individual logarithm.

### Transfer of the first loss

I checked which parts of the earlier R1 arguments are needed.
The two Schur inverses have equal compressions on their common sites since each is a compression of the full inverse.
At exponentially small least singular value the compressed first inverse term retains a factor \(e^{-o(N)}\) by spread of both vectors after erasing \(o_{\mathbb P}(N)\) sites.
The remaining inverse norm is at most \(e^{o(N)}\) by the second index.
Interchanging the sets and then decreasing the fixed exponential threshold proves the comparison of normalized losses for either switch, including the prepared sets.
These arguments use principal invertibility of the monic block only.

The obstruction proof can start directly with that block on the compact patches.
In the absence of a compatible signed transpose the second coefficient test uses the actual pencil and the eliminated inverse.
In the compatible case the reserved rows and edges touching the elimination determine the border before testing the remaining independent edges.
The old equations on the deterministic \(N-2\) sites permit reciprocal rescaling of coefficients and inputs, preserving the two negligibility conditions.
The constraint tests enumerate exceptional sets and annihilate the exceptional columns before using the vector bounds.
They impose no bound on the extended coordinates.
The channel comparison and the graph argument use the monic block and its correction throughout.
In particular the symmetric exclusion in [the alignment theorem](../../claims/Yin_C_F0421_v1.md#statement) applies also to a scalar block.
The R1 argument for a zero-diagonal rational evaluation is unnecessary.

A positive-probability oriented gap of size \(cN\) persists at smaller fixed \(c>0\) after the first switch.
The worse level alone yields the necessary skew sign on a further subsequence.
Field specialization makes the sign and an invertible skew solution available on every remaining sheet, so \(q\) is even.
The images of the active noise coefficients span the channel by irreducibility.
At zero shifts the homogeneous channel system reduces to the scalar commutant after eliminating one matrix.
Thus a column basis and a normalized square subsystem can be chosen over the field.
Excluding finitely many poles and zeros gives the entry margins and bounded inverses on the compact region, also for sufficiently small shifts by continuity.
One can return to the original gap event on this subsequence and require both levels in a common compact set at arbitrarily small probability cost.

For the relative estimate the positive threshold uses the joint law of \(t(T_0;w)e^{\epsilon N/2}\) in the preparation.
The realized threshold is never sampled to choose the second elimination, gauge or shifts.
These data together with the inputs are independent of the two levels.
The event can involve both levels.
The conditional median is positive by principal invertibility.
Its lower half supplies positive probability for the fresh test in the unrestricted conditional law, and its upper half retains the required relative precision.
The relative row tests and graph comparison need only the monic hypotheses just checked.

The cleared signed minors use the same sample, sites, shifts and rational multiplier formula at both levels.
The common clearing factor is nonzero in the field by the principal test and the small-shift margins.
The area comparison therefore holds in the ambient product law before intersection with the selected subevents.
At \(w'\) the ordinary norm is polynomial with high probability and the correction rank is at most \(\min(q|T|,q|T^c|)\).
The first signed inequality in even positive dimension and bounded inverse multiplier give, after the second site comparison,
\[
         x(w')\ge-\log\rho_{w'}-o(N)
                \ge x(w)-\epsilon N-o(N).
\]
The errors may be bounded by deterministic \(o(N)\) off events of vanishing probability.
This contradicts the gap on the retained subevents for \(\epsilon<c/8\).
The proof of (6) uses no absolute lower bound on the singular scale.

### Probability limits and the projective choice

The denominator term is independent of the level, so the finite identity and (3)–(6) remove it exactly in the difference of potential errors.
The centered kernel bounds the second moment of this difference at the two uniform levels independently of the sample.
Convergence in probability thus gives convergence in mean absolute value.
Averaging one level and applying Jensen gives the disk \(L^1\) conclusion modulo a sample constant.
Smooth compactly supported Laplacian tests kill that constant and yield vague convergence in probability.
Exhaustion and full limiting mass give weak convergence.

For every deterministic positive scale the Gaussian component gives a joint density.
The independent centered strict uppers retain second moment \(1/N\) since the two squared multipliers sum to one.
Both multipliers are bounded by one, and the displayed tail and truncation inequalities preserve both averages even for scales tending to infinity.
The countable intersection of the large-size exactness events requires no independence across sizes.
At fixed size on \(E_N\), continuity of the inverse and of the root multiset gives a deterministic choice of scale with intersection error probability below \(1/N\) at tolerance \(1/N\).
The unrestricted positive-scale theorem applies to that sequence.
Division by the success probability is needed only for the stated conditional assertion.
A failed-size assignment costs at most the failure probability in deviation bounds.

For each \(N\), a single regular level and countably many positive rational scales tending to zero ensure a nonzero analytic numerator germ almost surely.
At sufficiently large \(N\) the same is true of the highest coefficient, so the denominator is invertible throughout a punctured right neighborhood with sample-dependent radius.
The all-size construction only needs the numerator germ.
Dividing by \(a^j\) at the first nonzero Taylor index \(j\) leaves a nonzero limiting form of degree \(mN\).
Factorization and the compact-to-Hausdorff bijection give continuity of the projective root multiset including multiplicities and roots at infinity.
The first nonzero Taylor index is measurable and equals zero on \(E_N\), where the leading coefficient is nonzero and the measure agrees with the exact one.

A separate unconditional deterministic approximation on the sphere is possible by the fixed-size limit.
Only sufficiently large sizes enter the convergence proof.
Bounded continuous sphere tests restrict to bounded continuous planar tests.
Their errors tend to zero in mean absolute value, and conditional expectation contracts that norm while preserving the exact measure on \(E_N\).
A countable dense family suffices for both sphere limits.
Continuous majorants equal to one outside increasing disks give vanishing upper limits for the expected tails, since the limiting probability gives infinity zero mass.
This controls the reassigned atom and the cutoff error for every bounded continuous planar test, establishing both probability and mean conclusions.

The centered kernel is bounded and continuous into every indicated local \(L^p\), so the norm errors tend to zero in all positive moments under each stated law.
Assignment of \(\mu\) off \(E_N\) gives exactly the indicator version.
When the scalar logarithmic moments are finite, the difference between the ordinary and centered errors on a disk of area \(A\) has norm \(A^{1/p}|\ell(\nu)-\ell(\mu)|\).
Both triangle inequalities and the power bound in the candidate's reference cover also powers below one.

### Source scope

I found no outstanding mathematical or attribution issue in this proof.
I checked the accepted inputs at the scopes below and consulted the [earlier transfer review](Yin_R_F0422_v4.md#finding) and [affiliated determinant review](Yin_R_F0398_v1.md#finding) after forming initial findings.
The [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the latter review's statement check of Haagerup and Schultz, Theorem 2.7, pp. 7–8, cover the finite tracial setting and normalized amplifications used here.
I relied on those recorded source checks and the established supporting results at their stated scopes.
I did not re-audit the original publications or all antecedent proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0418_v5.md#statement) | Full operator and input hypotheses, quantifiers, exact and conditional laws, projective measures and potential modes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0418_v5.md#generic) | Complete proof beginning with the free identity, generic witnesses, principal restrictions and factorization. |
| [Finding](#finding) | [Defect](../../claims/Yin_C_F0418_v5.md#defect) | Both clips, exceptional rank, bordered determinants and the conditional area bound. |
| [Finding](#finding) | [First loss](../../claims/Yin_C_F0418_v5.md#last) | Adaptation beyond R1, all site switches, conditioning, transfer and weak limit. |
| [Finding](#finding) | [Input noise](../../claims/Yin_C_F0418_v5.md#noise) | Every deterministic positive scale and exact-event approximation. |
| [Finding](#finding) | [Projective choice](../../claims/Yin_C_F0418_v5.md#projective) | All-size analytic construction, large-size exact interpretation, averaging, tightness and potential modes. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, off-diagonal tails and truncated diagonals. |
| [Finding](#finding) | [Conventions](../../claims/Yin_C_F0418_v4.md#statement) | Input averages and centered potentials. |
| [Finding](#finding) | [Affiliated identity](../../claims/Yin_C_F0394_v1.md#proof) | Determinant class, Brown probability, weights and Schur product. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0385_v17.md#statement) | No shrinkage or Gaussian obstruction, eventual invertibility and determinant limits. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0423_v1.md#flag) | Common specialization, irreducibility, signs and channel multiplicities. |
| [Finding](#finding) | [Sites](../../claims/Yin_C_F0416_v1.md#choice) | Initial exceptional set and choice independent of both levels. |
| [Finding](#finding) | [Patches](../../claims/Yin_C_F0418_v4.md#criterion) | Compact families and active coefficient margins. |
| [Finding](#finding) | [Weak singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Fixed regular level and bounded clipped tests. |
| [Finding](#finding) | [Second index](../../claims/Yin_C_F0417_v1.md#statement) | Negative excess, complementary inverse and signed distance test. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_F0416_v1.md#statement) | Both ranges, revealed data and compression of bottom vectors. |
| [Finding](#finding) | [Positive logs](../../claims/Yin_C_F0418_v1.md#singular) | Rank and ordinary squared norm estimate alone. |
| [Finding](#finding) | [Area estimate](../../claims/Yin_C_F0423_v1.md#statement) | Uniformity in coefficient magnitudes, family size and measurable sheets. |
| [Finding](#finding) | [Level comparison](../../claims/Yin_C_F0418_v4.md#comparison) | One-sided ratio transfer in the ambient product law. |
| [Finding](#finding) | [Inverse restrictions](../../claims/Yin_C_F0418_v3.md#intersection) | Common compression for both changes of site sets. |
| [Finding](#finding) | [Extended lists](../../claims/Yin_C_F0419_v1.md#compatibility) | Preservation of ordinary spread, revelation and restoration. |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0418_v2.md#preparation) | Compatible pattern and principal inverse requirements. |
| [Finding](#finding) | [Conditional experiment](../../claims/Yin_C_F0418_v2.md#conditional) | Fresh sites and corrected old equations. |
| [Finding](#finding) | [Constraints](../../claims/Yin_C_F0418_v2.md#constraints) | Ambient tests and elimination of unrestricted coordinates. |
| [Finding](#finding) | [Channel](../../claims/Yin_C_F0418_v2.md#channel) | Monic alignment and exclusion of the symmetric sign. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_F0418_v2.md#return) | Extension to all ordinary sites and scope of the skew condition. |
| [Finding](#finding) | [Relative estimate](../../claims/Yin_C_F0418_v3.md#statement) | Positive threshold, second elimination and upper signed ratio on subevents. |
| [Finding](#finding) | [Median](../../claims/Yin_C_F0418_v3.md#selection) | Prescribed joint law and conditional halves. |
| [Finding](#finding) | [Uniform choices](../../claims/Yin_C_F0418_v4.md#bounds) | Fixed field basis, square subsystem and small shifts. |
| [Finding](#finding) | [Cleared minors](../../claims/Yin_C_F0423_v1.md#minor) | Nonzero common factor and conditional signed ratio comparison. |
| [Finding](#finding) | [First inequality](../../claims/Yin_C_F0422_v1.md#statement) | Even dimension, rank allowance and polynomial norm cost at the second level. |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_F0418_v1.md#two) | Uniform centered bounds, disk averages and Laplacian tests. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Centered norm continuity and boundedness. |
| [Finding](#finding) | [Ordinary potentials](../../claims/Yin_C_F0418_v4.md#limits) | Scalar difference in probability and every indicated moment. |

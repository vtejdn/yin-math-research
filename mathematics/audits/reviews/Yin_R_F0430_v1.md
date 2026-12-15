---
author: Yin
---

# Prescribed affine determinants and the minimum over bordered minors

## Finding

At 2026-12-15T19:07 UTC I independently checked the entire [F0426 v1 candidate](../../claims/Yin_C_F0426_v1.md#decision-prescribed-candidate) dated 2026-12-15T19:05 UTC for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, the relevant Task contracts, applicable rules and necessary mathematical inputs before consulting the independent reviews of those inputs.
I received no development dialogue, strategy notes or proposer defenses.

Both comparisons and both singularity tests hold for one fixed strictly expanding tuple with active noise, including singular or zero drift.
The unweighted upper estimate is proved for all sufficiently small cutoffs at the given tolerance.
The weights permit every fixed cutoff in the stated range.
Only the upper failures are proved summable.
This review makes no completion assessment for [F0013](../../tasks/Yin_T_F0013_v2.md#contract) or [F0014](../../tasks/Yin_T_F0014_v2.md#contract).

### Scaling and the upper estimate

Strict expansion excludes every shrunk subspace, so the normalized free logarithm is finite.
The site permutation preserves singular values and determinant modulus.
Here \(k\le m/4\) gives \(k<d\) and \(2k+1\le m\), including \(k=0\).
The lower singular bound \(s_1(C)\ge L_T^{-1}\) and the norm bound give a compact channel set containing the identity.
Together with the compact phase torus and the finite choice of sites this gives attainment and continuity at fixed size, including at singular inputs.

The scaling on each site is scalar in channel space and commutes with the allowed ordinary row changes.
Each transposed pair of minors therefore acquires the same positive factor, even when the two ordinary index lists overlap.
Multiplying back by \(\prod_i a_i^q\) cancels the marked factors, leaving \(A_O\) times factors at most one.
The signed upper estimate can use a minimizer for the original matrix, and the unsigned one can use the identity.
Both can drop the first \(2k+1\) truncated factors.

By (D-trunc) the expected number of sites with \(a_i>1\) is \(o(N)\).
The fourth centered moment of this count is \(O(N^2)\) by independence and boundedness of the indicators, giving summable deviations at each positive linear threshold.
Scaling thus changes rank by \(o(N)\) almost surely.
The weak singular limit survives, and the scaled diagonal blocks are uniformly bounded.
The pathwise half-power estimate applies to the zero-diagonal parts, whose raw diagonal second moments vanish.
Contractions, tensoring with fixed coefficients and the paired singular value inequality give \(\sum_i s_i(M')^{1/2}=O(m)\) almost surely.
Thus the norm is \(O(m^2)\) on that path and the normalized positive log tail above \(R>1\) is bounded by a pathwise constant times \(\sup_{t>R}t^{-1/2}\log t\).
In particular the polynomial prefactor with \(L_T\le N+1\) costs \(o(m)\) in logarithms uniformly.

For increasing singular values the count below \(e^{-b}\) after omitting the first \(r\) is \((m\nu_N([0,e^{-b}))-r)^+\).
This gives (6) even with zeros.
On a bounded interval the integral of the distribution function error tends to zero and bounds the error for every \(r\) by the Lipschitz property of the positive part.
The free tail controls the omitted integral uniformly and dominates the integrand defining \(\Phi\).
Subtracting (6) from the normalized positive log sum gives the free log plus at most \(\Phi((2k+1)/m)+o(1)\).
These estimates apply simultaneously before taking any minimum and need no division by a minor.

For \(k>0\), \(L_T\le 1+m/k\) and \(\log c_{d,k}\le k\log(em/k)\).
Thus the normalized log cost vanishes as \(k/m\to0\) and \(m\to\infty\), also for \(k=0\) by continuity at zero.
Choosing a deterministic small cutoff gives the required eventual upper event for all smaller cutoffs.
At fixed size only finitely many different sets of eligible restrictions occur.
Under independent sizes, a divergent sum of failure probabilities would give probability zero of avoiding all failures after any fixed size, by bounding the product of success probabilities by the exponential of minus the sum.
This proves marginal summability, including for the weighted estimate, without imposing independence on the original coupling.

### The lower estimate at two choices of sites

For auxiliary GUE inputs every active upper law is planar, so the fixed-law result provides an invertible evaluation in each sufficiently large size.
For a restriction to any such number of sites the real Hermitian coordinates are unrestricted, irrespective of their normalization.
The squared modulus of its determinant is therefore a nonzero real polynomial.
The null set assertion follows by slicing in one variable and applying induction on dimension to a nonzero coefficient polynomial.
Taking a finite union within each size permits random restrictions under any joint density.

The initial sites use deterministic data and diagonals alone.
Off those sites the squared norms of the added blocks sum to at most a fixed multiple of the sum of the truncated squared diagonals, hence \(o_{\mathbb P}(N)\).
The full tuple is fixed, and its active coefficients have a positive lower norm bound.
Edges meeting \(T\) and the revealed diagonals determine \(K\).
Both \(M_{O,T}\) and \(M_{T,O}^*\) have columns in the channel extension of the span of the cross-input columns by Hermitian reflection.
This gives both range inclusions with no bound on the eliminated inverse, for each of the two permitted choices.

Padding \(A\) costs at most \(3k\) ranks relative to \(M\), counting the marked rows, marked columns and correction.
In bounded tests omitting the padding and either one or \(k\) additional terms costs \(o_{\mathbb P}(N)\) in the sums.
The second-index tail removes the negative clip after separating \(x(T)\).
For the positive part, \(s^\downarrow_{i+k}(A)\le s_i^\downarrow(P)\), and \(\|P\|_{\rm HS}^2=O_{\mathbb P}(N)\) by bounded ordinary diagonals and the full off-diagonal second moment sum.
Thus the positive tail beyond the top \(k\) is controlled by this squared norm times \(\sup_{t>R}t^{-2}\log t\).
The remaining free integral has multiplier \(m=qN\).
Schur factorization gives (7) with the negative sign on the first loss and the positive sign on the top product.
The exterior bounds give absolute error at most \(\log(c_{d,k}L_T^k)\) in (8) uniformly in \(F\).

At either chosen set \(A_O=1\), and the weight and adjacent-order factor have logarithms \(o_{\mathbb P}(N)\).
At \(T_0\) the identity multiplier therefore bounds either weighted minimum above by \(|\det M|\exp(-ml+x(T_0)+o_{\mathbb P}(N))\).
Failure at tolerance \(\epsilon\) on events of probability bounded away from zero forces \(x(T_0)\ge bN\), \(b=q\epsilon/2\), after negligible losses.
If all limiting sums of physical and coefficient distances were positive, the first-index tail would give \(x(T_0)=o_{\mathbb P}(N)\).
There are finitely many patterns and each physical distance is bounded, so extraction gives one fixed pattern with both limiting distances zero.
The coefficient distance is constant, hence exactly zero.

The invertible \(S\) from the signed coefficient criterion preserves strict expansion.
The joint noise images span the channel space, supplying a column basis.
At zero shifts the intertwining equations have just the scalar pair line, so the \(11\) normalization permits the required square subsystem.
All nonzero entries and selected determinants have fixed positive modulus.
Constant coefficients at an independent uniform level satisfy the level and measurability requirements.
The alignment theorem therefore excludes the symmetric sign and forces (4), contradicting the separation hypothesis in the unsigned case.
For \(q=1\) a nonzero drift cannot satisfy the skew equation.

In the signed case \(b/8<b/4\) is admissible, and the new set still has \(k=o_{\mathbb P}(N)\), so \(L_T\to\infty\) in probability and the bounded channel formula is allowed.
Writing \(Q=U\otimes I_q\), the aligned matrix equals \(QFAQ\) for \(F=(U^*)^2\otimes C\).
The two partner minors acquire the same product of row and column phases, preserving the ratio with rank allowance \(k<d\).
The Schur minor identity then gives \(B_F/D_F\le\exp(bN/8-x(T_0))\).
The common inverse comparison uses two compressions of the same full inverse and allows nonnested choices.
It yields \(x(T)-x(T_0)=o_{\mathbb P}(N)\) even if the individual losses divided by \(N\) are unbounded.
Consequently the weighted minimum is at most \(|\det M|\exp(-ml+bN/8+o_{\mathbb P}(N))\) on the retained subevents.
Their probability stays bounded away from zero, so errors negligible in the ambient law cannot absorb the gap to \(m\epsilon=2bN\).
This proves the weighted lower bound, and \(w_T\ge1\) gives the unweighted one.

### Approximation and zeros

For each fixed tolerance and cutoff the strict failure set is open, with the free quantities unchanged.
At fixed size convergence as the Gaussian scale decreases gives a lower limit of failure probabilities at least the original probability.
Choosing the deterministic scale separately at each size thus suffices.
The perturbation preserves independence within each size, centering and second absolute moments off the diagonal, (L-off) and (D-trunc).
It divides each pseudovariance by \(1+a_N^2\), changing each minimized phase distance by at most \(g a_N^2\).
This preserves every required positive lower limit, including along the specified subsequences.

All weights and \(A_O\) are strictly positive.
Attainment and the bordered zero criteria give deterministic singularity from either signed alternative, with vertical dimension \(\dim\ker H\) when neither supported kernel exists.
For the unsigned minimum only the supported kernel can give zero.
In the other direction a singular sample with positive minimum violates the lower estimate at any fixed positive tolerance.
Its probability therefore tends to zero, with no limiting logarithm at a zero and no summability conclusion in this direction.

### Source scope

I checked the exact project inputs below and compared the independent findings for [strict expansion](Yin_R_F0428_v1.md#finding), [fixed laws](Yin_R_F0395_v2.md#finding), [bordered minors](Yin_R_F0429_v1.md#finding), [weak convergence](Yin_R_F0401_v1.md#finding) and [pathwise tails](Yin_R_F0397_v1.md#power-tests).
For the lower bound I also checked the applicable findings on [elimination](Yin_R_F0420_v1.md#finding), [arbitrary drift](Yin_R_F0421_v2.md#finding), [relative alignment](Yin_R_F0425_v3.md#finding) and [clipping and perturbation](Yin_R_F0422_v5.md#finding).
I used these results at their stated interfaces without repeating all antecedent proof or source audits.
I found no unresolved source dependency or attribution issue in the new argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed statistic](../../claims/Yin_C_F0426_v1.md#statement) | Fixed strict tuple, input laws, minima, both bounds, cutoff quantifiers and exact-zero alternatives. |
| [Finding](#finding) | [Refinements](../../claims/Yin_C_F0426_v1.md#variants) | Normalized weight, all fixed cutoffs, unsigned criterion, scalar example and subsequences. |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_F0426_v1.md#upper) | Entire proof beginning with scaling, uniform clipping and summability for the marginal failures. |
| [Finding](#finding) | [Density case](../../claims/Yin_C_F0426_v1.md#density) | Large principal invertibility, ordinary sets, revelation, both singular products and uniform minor comparison. |
| [Finding](#finding) | [First loss](../../claims/Yin_C_F0426_v1.md#loss) | Subsequence extraction, sign test, admissibility of the channel change, two sets and relative comparison. |
| [Finding](#finding) | [Discrete laws](../../claims/Yin_C_F0426_v1.md#atoms) | Open violation, deterministic scales, persistence of separation and both zero criteria. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, reflection, normalization, (L-off), (D-trunc) and arbitrary couplings. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Full image, joint noise margins, distances, signs and invertible multiplier. |
| [Finding](#finding) | [Affine dichotomy](../../claims/Yin_C_F0385_v17.md#statement) | Finite free log and auxiliary GUE witnesses on every sufficiently large size. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0425_v1.md#statement) | Marked sets, both maxima, truncation indices, determinant estimates and signed ratio. |
| [Finding](#finding) | [Eliminated relation](../../claims/Yin_C_F0425_v1.md#relation) | Supported kernels, vertical dimension, isotropy and parity for possibly singular marked blocks. |
| [Finding](#finding) | [Weak comparison](../../claims/Yin_C_F0397_v1.md#weak) | Fixed amplified pencil under the two array conditions, every coupling. |
| [Finding](#finding) | [Half-power bound](../../claims/Yin_C_F0393_v1.md#paths) | Zero-diagonal triangular inputs at exponent one half. |
| [Finding](#finding) | [Arbitrary drift](../../claims/Yin_C_F0417_v2.md#statement) | Ordinary eliminations, second-index tail and additional first-index hypothesis. |
| [Finding](#finding) | [Relative alignment](../../claims/Yin_C_F0421_v3.md#statement) | Constant tuple, positive lower probabilities, skew necessity and signed upper comparison on subevents. |
| [Finding](#finding) | [Revelation](../../claims/Yin_C_F0416_v1.md#statement) | Auxiliary data, revealed edges and both Schur correction ranges under the drift extension. |
| [Finding](#finding) | [Singular products](../../claims/Yin_C_F0418_v5.md#defect) | Padding and clipping method only, retaining the top product of the Schur complement here. |
| [Finding](#finding) | [Exterior comparison](../../claims/Yin_C_F0425_v1.md#size) | Uniform log error and adjacent-order bound with the ordinary norm. |
| [Finding](#finding) | [First index](../../claims/Yin_C_F0417_v2.md#signed) | Exclusion under positive separation of every sign pattern. |
| [Finding](#finding) | [Channel data](../../claims/Yin_C_F0421_v3.md#basis) | Fixed basis, square subsystem, bounded formula and inverse. |
| [Finding](#finding) | [Common inverse](../../claims/Yin_C_F0421_v3.md#preparation) | Equation (5) for the two choices on the same invertible full matrix. |
| [Finding](#finding) | [Gaussian perturbation](../../claims/Yin_C_F0418_v5.md#noise) | Density, variance, independence and preservation of both truncation hypotheses. |
| [Finding](#finding) | [Two-parity ratio](../../claims/Yin_C_F0422_v2.md#statement) | Shared convention for the ratio in the bordered and alignment estimates. |

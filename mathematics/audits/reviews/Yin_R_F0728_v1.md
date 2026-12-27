---
author: Yin
---

# Full equations for sparse signed inputs in the Moore–Penrose comparison

## Finding

At 2026-12-27T09:24 UTC an isolated review agent for Yin independently checked the complete [candidate dated 2026-12-27T09:19](../../claims/Yin_C_F0724_v1.md#decision-full-signed-candidate), including the separate paired-row test.
The reviewer had no role in developing the argument and received the fixed candidate, its specified mathematical inputs, the Axis B convention and the applicable rules without development discussion or previous findings.
I checked the uses of the fixed results below, including their required definitions and intermediate estimates.
The review takes the underlying array, channel and determinant results at their cited scopes and does not repeat the proofs of all their antecedents.

**Verdict.** The proof establishes the stated convergence under (A), (L-off), zero diagonals, exact signs and either of the two additional hypotheses.
I found no gap requiring repair.
The conclusion includes the single event for weak convergence for a fixed realization, the means and the centered finite-power assertions.
It leaves unrestricted Axis B, uncentered potentials and arbitrarily slowly diverging Bernoulli degrees outside this finding.

### The two ranges of exterior estimates

For two independent draws conditional on the same record, the unconditional second moment of their difference is twice the mean conditional variance, hence at least \(2c\).
The bound \(4C^2n^{1-\delta}\) on its square gives probability at least \(c n^{\delta-1}/(4C^2)\) of reaching \(\sqrt c\) in modulus.
The first qualifying index is unchanged by interchanging its draws.
After this interchange the two possible sums are separated by at least \(\sqrt c\,n^{3/2}\) for a coefficient exceeding \(L_n\), in either orientation.
The square of allowed components has diameter \(4\sqrt2\).
Independence across pairs now gives (B) even for heterogeneous records with zero conditional variance on some outcomes.
The independent complex Gaussian term permits the same constant lower bound for a single large coefficient by its density.

In the second range the expected failure count on copied rows is bounded below by a constant times \(\min(n,\lceil s/\sqrt{d_n'}\rceil d_n')\).
This dominates \(s\sqrt{d_n'}\) up to constants throughout the stated range, including \(s=1\).
In the first range the corresponding bound is linear in \(n\).
The strict coefficient violations survive rational approximation, so the first sample may select a witness before drawing the independent copy.
For a fixed pattern on both copies, each failed second row with a passing first row forces one of the two orderings.
The small contraction used to count patterns only has to preserve these component tests.
Thus the first union costs \(O(\Delta\log(1/\Delta)n)+o(n)\) in logarithms, whereas the second costs \(O(s\log n)\) including bounded source sets.
The latter estimate depends on having already bounded the Gaussian right side on **all** sites.
Both failure series converge without any assumption between sizes.

### Quotients and source terms

In the two orientations the unbordered equations acquire terms from \(UV^*\) and \(\bar V U^{\mathsf T}\), respectively.
Their scalar columns come from the independent full prefixes of \(U,\bar V\), also after channel changes.
Zero diagonals ensure the signed transpose on the entire square.
Restricting to \(O\) gives exactly the allowed corrections for the scalar test.
The construction with freely weighted omitted columns in the earlier obstruction has no such requirement at the omitted sites.

The trace copies absorb the arbitrary observing row into the inputs.
On omitting \(T\cup P\) the finite vector estimate preceding inverse extraction applies on \(\lfloor(1-\Delta/3)n\rfloor\) good observations.
The deterministic initial interval in \(T\) accommodates each independent group of Gaussian columns in an auxiliary letter.
The first noise quotient is then bounded outside the allowed exceptions, and the observation controls the common noise kernel by minimality.
On the resulting good sites the remaining left side costs \(O(n^{5/2})\) in norm.
The first exterior test therefore controls the full Gaussian coefficients of (3) and leaves only \(O(n/d_n')\) exceptional sites for the noise images.

For a common noise kernel \(K\), the maps to the quotient by \(L_0 K\) factor through the input quotient by \(K\).
The substitution restricts to an isomorphism on the removed part, so iterating preserves invertibility and carries the bounded images to the final quotient.
The full equations now allow testing every row off the current \(F\cup P\), including earlier omissions.
The bound \(n^4H\) absorbs the drift, the noise from outside \(F\) and the bounded Gaussian term.
Joint injectivity and the second exterior test leave at most \(C_4 s/\sqrt{d_n'}\) exceptions at cost \(L_n^4H\).
The stated fixed number of steps suffices, and an empty final quotient needs no iteration.

When all strict factors carry noise, the amplified substitution takes the reduced output row space onto the reduced input row space.
Its inverse blocks carry input rows back to output rows.
The normalized generators preserve input rows, so the left multiples giving identity restrict to this pair, including the signed transpose and repeated copies.
This proves joint injectivity already on the first reduction.
Otherwise reverse substitution introduces only bounded terms and words of bounded length acting on \(e_l\) for \(l\in P\).
The restored source terms may have unbounded coefficients.
Splitting by value and orientation gives \(n^{o(1)}\) common integer rows with entries at most \(n^{t_0}\), since both the word length and the support bound are fixed.

### Normalization and conditional sampling

In the quantile construction each initial deletion lowers the span dimension.
Choosing \((D+1)\delta_0<\min(\Delta/8,\beta/4)\) preserves the target by annihilators and permits (5) for each row and letter.
Replacing one maximizing row at a time gives the lower quantile bound, hence a positive covariance lower bound after removing the small fraction of centers and leaves.
The shear on \(\operatorname{ran}Y'\oplus\mathbb C^r\) still has determinant one.
The product of the final determinant and all squared distances at dimension drops dominates the squared volume of an independent integer column family by reverse adjoining and Cauchy–Binet.
This is at least one, including for the empty family.
Consequently the logarithmic budget is \(O(K_n\log n+\log L_n)=o(n^{\kappa'})\), and the leverage deletions cost \(o(n)\) sites even when \(\nu=0\).
Sampling a fixed small fraction without replacement preserves a fixed share of the covariance because each normalized site has weight \(O(t_n)\).
This yields (7) with the required restriction on \(\mathscr U\).

For prescribed sets the fresh entries occupy disjoint unordered pairs.
The primary sources can be free variables on their bounded support, and every assigned secondary edge lies in the old square.
Thus no selection event has to be conditioned on.
The record can even be reduced to the offset alone by conditional expectation.
The real covariance cutoff leaves \(LL^*\ge(1-2r n^{-4a})I_r\) over the complex numbers.
Multiplying the two scaled list bounds by the amplitude in (A) gives \(O(n^{-3a})\).
The weighted quadratic summands are therefore \(O(n^{-6a})\), with total expectations bounded and the kept form bounded below in expectation on the unit sphere.
The resulting row estimate costs \(\exp(-c' n^{6a})\) per bad row at fixed lists, sufficient for the stated net after allowing a small fraction of exceptions.

Conditional symmetrization gives the Gaussian characteristic function bound up to frequencies of order \(n^{3a}\).
The Gaussian majorant at scale \(d_*'\asymp n^a\) has negligible tail beyond that range.
Conditional centering and the small summands also give the logarithmic coordinate bounds by exponential moments.
With \((d_*')^R\) copies, the expected occupancy per enlarged grid cube is bounded, and the binomial tail at \(\lceil(\log n)^2\rceil\) pays for the polynomial grid.
At mesh \(n^{-4}\) the sum perturbation is \(O(n^{1-\delta/2-4})\), smaller than the cube slack and the discarded-coordinate tolerance.
The probability of failure on a fixed positive fraction of rows at net points beats every \(\exp(-B_1 n\log n)\) after both unions.
This uniformity allows the actual lists to depend on the sampled entries.

### Counting and the actual changes

Only the original witness needs the full equations.
After correction, the old errors belong to \(\mathscr U\), where applying \(\eta_n^{-1}A\) still leaves exponentially small errors since \(\nu<1\).
The complex right inverse of \(L\) gives the claimed \(O(n^{-2a}\log n)\) displacement from real centers.
At each corrected site and level independent variations along the normalized target vector change all \(b\) failure coordinates freely.
These variations preserve every leaf response and can be canceled in the old equations through \(P_0\).
The exposed offsets add \(D|J_1|\) variables and leave the old rank estimate intact.
The equations are common to the words, and only the center polynomials use the designated samples.
The product of the interpolation degree with the displacement divided by the logarithmic scale is \(O(n^{-a})\).
Hence the evaluation rank estimate and multiplication by powers of the independent equations give the residual coefficient of \(\log d_*'\)
\[
      -h c_*|S|+D\delta_1 n+(2D+R g_0)|J_1|+o(n).
\]
Fixing the packet length before \(h\) and taking the last fractions sufficiently small pays the leaf cost once across the levels.
Each word alone realizes the conditional law, so averaging and charging the failed tables proves the summable estimate.

The extra full equations are finite linear constraints in the single-level existence test.
The product area argument therefore applies before the conditional sections, with one assignment per site and a separate allowable loss for each.
At a retained alternative the primary list is unchanged, and equal nullities give exactly the same border as at the base.
Both responses of its actual inverse satisfy (1).
The common direction kills \(uG_{t'}\beta\) and \(\alpha G_{t'}v_0\), so the two resolvent expansions leave exactly the terms using \(\alpha G_{t'} I_i\) and \(\pi_i G_{t'}\beta\).
The reflection sign gives the linked target in the reversed orientation too.
No full-equation test on an interpolated inverse or probability estimate conditional on a successful section is required.

With \(A_n=\lfloor\sqrt n\rfloor\) and \(B_*=12\), the disk failure probabilities on the goodness and prescription event remain summable after the logarithmic probe count.
The additional dimension is \(o(n)\), and \(g l_n/(n\log A_n)\) diverges.
The probe and signed determinant arguments thus retain the common compression and the actual Moore–Penrose evaluation, including singular sizes.
The empty nonconstant list needs no derivative test.
The centered logarithmic kernel is bounded and continuous into every finite disk \(L^p\) space after removing its scalar at infinity.
Subtracting the unit disk mean removes this scalar, so weak convergence gives the centered limits and bounded convergence gives the moment and mean assertions.

### Bernoulli and truncation checks

For \(p\in[n^{-1+\delta},1/2]\) the absolute standardized values are at most \(p^{-1/2}\).
Two values per parameter suffice, or the noisy-factor alternative permits arbitrary parameter counts.
For the general truncation example, with complement \(E\), the second moment lost on centering the retained part is \(|\mathbb E(Y\mathbf 1_E)|^2/\Pr(E^c)\le\Pr(E)/\Pr(E^c)=o(1)\).
This gives (A) at unit scale.

For common \(p=d_n/n\), the difference test gives the initial \(O(1/p)\) exceptions since the squared amplitude is at most \(1/p\).
Disjoint ordered pairs within the complementary intervals give at least \(n/3\) independent trials.
The probability \(|\mathcal L|p(1-p)^{2g_0s-1}\) is bounded below by a constant times \(|\mathcal L|p\) since \(sp\le C_2\) and \(p\le1/2\).
The resulting exponent \(s\sqrt{d_n}\) absorbs all set choices.
Same-side subtraction cancels every centering term even for imaginary letters, leaving a contribution exceeding \(n^{11/2}H\) against \(2n^4H\).
At \(d_n=\log\log n\) the expected isolated count diverges and the two-site ratio tends to one because only the common edge was counted twice.
This disproves that auxiliary test in this range and gives no spectral counterexample.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Yin_C_F0724_v1 statement](../../claims/Yin_C_F0724_v1.md#statement) | Array and realization hypotheses under either alternative, convergence modes, truncation and Bernoulli specializations. |
| [Finding](#finding) | [Yin_C_F0724_v1 argument](../../claims/Yin_C_F0724_v1.md#argument) | Whole proof of the signed extension through the actual alternatives. |
| [Finding](#finding) | [Yin_C_F0724_v1 system](../../claims/Yin_C_F0724_v1.md#system) | Full equations at omitted sites, both Gaussian lists and the stacked target image. |
| [Finding](#finding) | [Yin_C_F0724_v1 exterior](../../claims/Yin_C_F0724_v1.md#exterior) | One-row separation, copied rows and both uniform bounds. |
| [Finding](#finding) | [Yin_C_F0724_v1 shrink](../../claims/Yin_C_F0724_v1.md#shrink) | First trace estimate, final quotient iteration and the noisy-factor case. |
| [Finding](#finding) | [Yin_C_F0724_v1 integer](../../claims/Yin_C_F0724_v1.md#integer) | Reverse substitution and common integer generators for all observed rows. |
| [Finding](#finding) | [Yin_C_F0724_v1 normalization](../../claims/Yin_C_F0724_v1.md#normalization) | Quantiles, augmented determinant and the fresh rectangle. |
| [Finding](#finding) | [Yin_C_F0724_v1 table](../../claims/Yin_C_F0724_v1.md#table) | Record variance, conditional sampling, occupancy and net bounds. |
| [Finding](#finding) | [Yin_C_F0724_v1 comparison](../../claims/Yin_C_F0724_v1.md#comparison) | Rank surplus, word probability, area test and use on the actual inverses. |
| [Finding](#finding) | [Yin_C_F0724_v1 pairs](../../claims/Yin_C_F0724_v1.md#pairs) | Common-parameter row subtraction and the isolated-vertex limitation. |
| [Finding](#finding) | [Yin_T_F0012_v4 axis-b-operators](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Output normalization, singular finite evaluations and the affiliated free inverse. |
| [Finding](#finding) | [Yin_C_F0715_v1 statement](../../claims/Yin_C_F0715_v1.md#statement) | Signed array and realization conventions with the candidate's new raw hypotheses. |
| [Finding](#finding) | [Yin_C_F0628_v1 actions](../../claims/Yin_C_F0628_v1.md#actions) | Three diagonal groups and their strict factors. |
| [Finding](#finding) | [Yin_C_F0681_v1 statement](../../claims/Yin_C_F0681_v1.md#statement) | Normalization, mean probabilities and centered potential modes. |
| [Finding](#finding) | [Yin_C_F0719_v1 limit](../../claims/Yin_C_F0719_v1.md#limit) | Scope of the ordinary omitted-column obstruction. |
| [Finding](#finding) | [Yin_C_F0681_v1 targets](../../claims/Yin_C_F0681_v1.md#targets) | Full Gaussian prefixes, signed identity drives, target and drift images. |
| [Finding](#finding) | [Yin_C_F0715_v1 levels](../../claims/Yin_C_F0715_v1.md#levels) | Translated levels, disjoint failure sites and exact corrections. |
| [Finding](#finding) | [Yin_C_F0719_v1 setup](../../claims/Yin_C_F0719_v1.md#setup) | Scalar target bound after removing the bounded sources. |
| [Finding](#finding) | [Yin_C_F0719_v1 rectangle](../../claims/Yin_C_F0719_v1.md#rectangle) | Copied rows, rational witnesses and hyperplane count. |
| [Finding](#finding) | [Yin_C_F0715_v1 cap](../../claims/Yin_C_F0715_v1.md#cap) | Fixed trace pair through the first good-site estimate only. |
| [Finding](#finding) | [Yin_C_F0719_v1 quantile](../../claims/Yin_C_F0719_v1.md#quantile) | First quotient bound and the unrestricted ordinary correction comparison. |
| [Finding](#finding) | [Yin_C_F0622_v1 reconstruct](../../claims/Yin_C_F0622_v1.md#reconstruct) | Finite evaluation, successive kernel quotients and triangular recovery. |
| [Finding](#finding) | [Yin_C_F0643_v1 actions](../../claims/Yin_C_F0643_v1.md#actions) | Identity as left multiples of noises on the amplified signed tuple. |
| [Finding](#finding) | [Yin_C_F0719_v1 gram](../../claims/Yin_C_F0719_v1.md#gram) | Quantile basis, leverage deletion and reverse volume bound. |
| [Finding](#finding) | [Yin_C_F0719_v1 normalize](../../claims/Yin_C_F0719_v1.md#normalize) | Subsampling sites, whitening and the target restriction. |
| [Finding](#finding) | [Yin_C_F0719_v1 table](../../claims/Yin_C_F0719_v1.md#table) | Real decomposition and variance estimates with the new weights. |
| [Finding](#finding) | [Yin_C_F0719_v1 sums](../../claims/Yin_C_F0719_v1.md#sums) | Small boxes, logarithmic tails and simultaneous table test. |
| [Finding](#finding) | [Yin_C_F0681_v1 packets](../../claims/Yin_C_F0681_v1.md#packets) | Packet length, label preservation and equal border width. |
| [Finding](#finding) | [Yin_C_F0719_v1 count](../../claims/Yin_C_F0719_v1.md#count) | Offset variables, Jacobian, evaluation rank and word probabilities. |
| [Finding](#finding) | [Yin_C_F0681_v1 area](../../claims/Yin_C_F0681_v1.md#area) | Product area with restricted single-level witnesses. |
| [Finding](#finding) | [Yin_C_F0715_v1 conclusion](../../claims/Yin_C_F0715_v1.md#conclusion) | Order of choices and the ordered comparison after prescription. |
| [Finding](#finding) | [Yin_C_F0681_v1 prediction](../../claims/Yin_C_F0681_v1.md#prediction) | Both resolvent identities and their common direction. |
| [Finding](#finding) | [Yin_C_F0681_v1 filters](../../claims/Yin_C_F0681_v1.md#filters) | Probe parameters, dimension and derivative estimates. |
| [Finding](#finding) | [Yin_C_F0681_v1 determinants](../../claims/Yin_C_F0681_v1.md#determinants) | Common compression, signed determinant comparison and passage to the limit. |

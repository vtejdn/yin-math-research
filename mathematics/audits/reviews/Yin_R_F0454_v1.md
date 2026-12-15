---
author: Yin
---

# A common choice of eliminated sites for scalar Schur complements

## Finding

At 2026-12-15T21:20 UTC I independently checked the full [F0450 v1 candidate of 2026-12-15T21:18 UTC](../../claims/Yin_C_F0450_v1.md#decision-sites-candidate) for Yin.
I was an isolated Codex reviewer with no part in developing the proof.
I first checked the candidate, Task scope and necessary mathematical inputs without earlier review conclusions, development dialogue or proposer defenses.
I then compared the selected findings on the inputs at the scopes described below.

The argument proves (2), the additional force bound under the norm test, (3) for one or two linearly independent columns, and (4).
For a fixed coefficient list, one choice of sites works for each fixed \(R,\kappa,r\) with the stated probability bounds.
The probability estimate applies to the simultaneous implications, with a separate eventual almost-sure assertion for the norm test.
The integrated conclusion leaves the first \(\lceil200\log n\rceil\) losses uncontrolled.
This review gives no completion verdict on F0012.

### Choosing the sites

A large combined diagonal requires an active diagonal of modulus greater than \(1/\sum_j |c_j|\).
By (D-trunc) the initial indicators have total mean \(o(n)\), and independence gives a tail at \(m/2\) bounded by \(\exp(-m/2+o(n))\) for fixed fractions.
For the first range of (5) the tested rows into each support \(F\) use disjoint unordered pairs, with at least \(\sigma n/2\) rows available.
The copied-row exponent is a negative multiple of \(\sigma n\), which absorbs the support and pattern cost for small enough \(\theta\).
The leakage test at a fixed fraction of \(\sigma n\) has exponential failure.
The Gaussian combination of disjoint violations is a deterministic implication on these events.
In particular the first admissible set uses only the initial data and the edges touching \(A\), by the countable matrix tests in F0416.

For \(l>m\), every tested support has size at most \(6l\).
The row estimate for the scalar test on the full exterior has error \(O_g(\eta_n/\sqrt{l/n})=o(1)\) uniformly at fixed \(\theta\), where \(\eta_n\) is the error in F0398 v1 (6).
Choosing the radius as a small fixed multiple of \(\sqrt{l/n}\) therefore gives the required small probability on the good rows.
The full exterior has order \(n\) with an absolute lower fraction, so the logarithm of the pattern and support count plus \(\log n\) fits the sign exponent with linear slack for small fixed \(\xi_*\).
Leakage at a fixed fraction now gives a scalar energy bound proportional to \(l\) independently of the two fractions.
After normalizing a violating test to \(v_l=1\), a common Gaussian column gives at least \(l\) sites of stacked second moment at least one.
At each the chance of squared length at least \(1/4\) is at least \(1-e^{3/4}/4\) by F0399, hence the chance of at least \(l/10\) successes is bounded below by a fixed positive constant by expectation alone.
The expected exterior energy would be below \(c_* l\), contradicting the scalar test for small \(c_*\).
This verifies the exponential rate for the second range simultaneously over the sets, without using it in their selection.

The fixed-fraction rates permit delaying each step until all three schedule requirements hold for every subsequent size at those fractions.
Since \(c_\sigma\) is independent of \(\theta\), the extra condition \(\theta(1+c_\sigma^{-1})\to0\) is compatible.
This gives every fixed polynomial failure exponent, without needing a rate in either truncation hypothesis.
The two projections are Borel by ordered orthogonalization, and their traces are at most \(|T|\) each.
Thus \(n-|V_0|\le |A|+(1+8r_n)2m=o(n)\) on success.
For each allowed \(J\), the restricted projection columns have Hilbert–Schmidt norm at most \(\sqrt{r/r_n}/2\le1/2\) eventually.
Writing \(f=Sv\) gives \(\|Qf\|\le\|f\|/2+\delta_n\|v\|\), while \(1-Q\) kills the Schur correction.
With the input norm test, \(\|P\|\le n^2+1+R\), sufficient for the stated force bound.
The test fails with probability at most \((n-1)n^{-4}\) by the off-diagonal second moments.
The transpose projection and its conjugate cover the transpose and adjoint, including the zero correction for empty \(T\).

### The residual and the chosen columns

The lift gives the exact residual on \(O\) and permits unrestricted input values on \(T\).
The stacked length at each ordinary site equals the modulus there since \(\sum_j|c_j|^2=1\), also for the conjugate coefficients of the adjoint.
The first range misses \(J\) and in the second range \(l+r\le4l\) eventually, so the enlarged test still has \(l\)-th length \(u_l\).
The exterior energy is at most \((1+2(1+R)^2)\sum_{i>l}u_i^2+2\delta_n^2\|v\|^2\).
This proves (6) and its transpose version by conjugation.
The logarithm of the product in (6) through \(m_0\) is \(O_R(b^2)\), and \(\exp(O_R(b^2))\delta_n^2=o(1)\).
Absorption gives \(\|v\|\le e^{b^3}a(v)\) and deals with zero trimmed length.
The last half of the iteration lies entirely in the second range eventually.
Its bounded product and (6) at \(m_0\) give both bounds in (7) with fixed constants.

The compact scalar families for \(M,M^*\) satisfy the two coefficient conditions in F0428 by nonzero noise.
The erasure allowance precedes the cap and the detectable fraction.
Thus one can take \(\xi<\min(\xi_*,\kappa/10)\) small enough for \(2m+m_0+r\) sites to fit.
After division by \(a(v)>0\), erasing the additional \(J\) costs at most \(r(C')^2/n\) in squared norm.
The retained squared norm is at least \(1/4\), of which at most \(1/16\) can come from moduli below \(1/(4\sqrt n)\).
The fixed cap then supplies a fixed positive fraction above this scale.
The residual on the retained rows is at most \(e^{b^3}\delta_n=o(1)\).
Those rows suffice because both the principal and the small-coordinate residual tests of F0428 avoid the initial erased set, as checked in F0439.
The exponential failure for these fixed parameters is compatible with every fixed \(B\).
The upper count follows from (7), and the zero vector satisfies both strict counts.

For the column change write \(U=\sqrt n H_0\).
The trimmed length \(a(Zu)\) is a finite minimum of continuous homogeneous lengths.
The two ball bounds in the candidate follow from (2) and full column rank.
Radial contraction and rational approximation therefore give the same positive determinant supremum with strict feasibility, so selecting the first tuple above half that supremum is Borel.
Column replacement yields \(\|H_0^{-1}u\|_\infty\le2a(Zu)\).
This proves the inverse bound and the directional lower bound on \(a(ZUw)\).
The union of two half lists costs at most \(m_0\) sites, proving the upper bound by (7).
The feasible column bounds give \(\|U\|\le\sqrt{2n}e^{b^3}/s_{\min}(Z)\) and \(\|ZU\|\le\sqrt{2n}e^{b^3}\), within the asserted limits.
Outside at most \(2m_0\) sites both scaled columns have fixed caps by (2).
Applying (2) to each unit combination gives the lower count with its own exceptional sites, as required.

### Detectable rows and reverse restoration

For an isometry with \(d\) columns the squared residual in the exterior estimate is at most \(d e^{-2t}\).
Row lengths are at most one and their squares sum to \(d\), giving \(f(\lfloor d/2\rfloor)\ge d/2\).
If iteration is needed, its logarithmic cost is bounded by a fixed multiple of \(\log(en/d)\) plus a fixed multiple of \((1+c_\sigma^{-1})\log^+(4m/d)\) from the first range.
Otherwise monotonicity gives the same lower bound without a cost.
Increasing the constants in (8) makes the cost at most \(\alpha t\) and permits subtraction of \(d e^{-2t}\), giving \(s^2\ge d e^{-\alpha t}/4\).
Equation (6) at \(m_*\) now gives the cap \(C''s/\sqrt n\), since \(d e^{-2t}=O(s^2)\).
Taking \(\alpha t\ge\log(16n/d)\) ensures \(n e^{-2\alpha t}\le s^2/4\).
The cap bounds the additional loss on \(A\) by \(o(s^2)\), leaving at least \(s^2/2\) on detectable rows outside \(A\).
Thus \(\beta>0\) is fixed independently of the step, dimension and level.

For \(k>h\) the level at \(k/2\) suffices for every surviving dimension \(d\ge k/2\) by monotonicity.
Imposing vanishing on previous sites on the left and through the current site on the right costs at most \(\lfloor k/2\rfloor\) dimensions on either side.
Previously chosen sites cannot qualify again.
Dividing the projected error \(e^{-t}+e^{-t/2}\) by the current left coordinate of modulus at least \(e^{-\alpha t}\) gives (9).
On the right the restriction to \(P'\) is isometric and preserves the residual bound on those rows.
Distance to the low projection is at most \(e^{-t/2}\), less than \(e^{-\alpha t}/2\) for the chosen large \(C_0\).
Testing a separate unit vector attaining each visible coordinate proves (10).

For fixed \(z\) the count bounds the intersection of the violation with the simultaneous events and existence of the inverses.
In particular one must leave invertibility of the full matrix out of the conditioning.
The first two revelations fix \(O\), the Schur correction wherever defined, and the terms touching \(A\), preserving the independent laws of unordered edges inside \(O\setminus A\).
For each prescribed list, the final principal matrix and subsequent reverse restorations determine \(Q'\) and (10) before either direction of a current fresh edge is revealed.
The good rows are deterministic, since the combined off-diagonal entries have second moment \(1/n\) and inherit (L-off) by the fixed finite sum.
For the Gaussian test of F0398 v1 (7), at least \(\beta n\) fresh coordinates have coefficient standard deviation at least \(e^{-\alpha t}/2\).
The frozen part gives only a translation conditional on the Gaussian.
At relative radius \(u=4e^{-(1/2-2\alpha)t}\), averaging over the Gaussian gives a bound \(O_\beta(\sqrt u+\eta_n)\) conditional on the previously revealed data.
Choosing \(C_0\) and then \(n\) large makes this at most \(\beta/4\).
This argument never conditions on the original singular spaces or on the common success events.

The product bound over each list and the lower branching count on a violation give probability at most \(2^{-\lfloor k/2\rfloor}\) for the intersection.
Summing over \(k>h\) costs \(O(n^{-100\log 2})\), sufficient for \(O(n^{-60})\).
The common failures are summable separately.
The finite spectra are null in the disk for every sample, and the tests use Borel spectral projections and finite lists.
Integration and Markov at area \(n^{-10}\) thus give summable errors under any coupling.

### Integrated loss and sources

The decreasing singular values of the compression \(S^{-1}\) are bounded termwise by those of \(M^{-1}\).
The combined diagonal has almost surely vanishing average truncated square by independent bounded concentration on each active color and the fixed finite sum.
The coarse estimate F0398 v2 (10) applies before either extra diagonal regime in that Claim.
Its positive singular and eigenvalue log sums both agree with the total positive diagonal log up to \(O_R(n\log n)\) by the norm test and the component matching argument.
The negative eigenvalue logs have uniformly bounded individual disk \(L^2\) norms.
Thus the normalized cost on the exceptional area is \(O_R(n^{-5}\log n)\) by Cauchy–Schwarz.
On the complement the first logarithm in (8) gives a decreasing integrable majorant in \(k/n\) with vanishing excess as \(L\to\infty\).
The second contributes at most \(8 C_\sigma m/n=o(1)\) before the fixed disk area factor.
Integer radii cover every bounded disk, proving (4).

I found no unresolved source dependency for this argument.
I used [Bai, Cui and Hu, arXiv v2, (4.8)–(4.10) and Lemma 4.1](../literature/BCH24/Yin_U001.md#section-by-section-verification) through the recorded inspection and the Hermitian adaptations in the fixed inputs.
I compared the independent findings on [row tests](Yin_R_F0402_v1.md#finding), [leakage](Yin_R_F0403_v1.md#finding), [the two ranges and restoration](Yin_R_F0420_v1.md#finding), [spread](Yin_R_F0432_v1.md#finding), [basis selection](Yin_R_F0436_v1.md#finding), [restricted residuals](Yin_R_F0443_v1.md#finding) and [large diagonals](Yin_R_F0402_v2.md#finding).
I used those results at the interfaces above without a fresh audit of the original publication or of unrelated conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common sites](../../claims/Yin_C_F0450_v1.md#statement) | All quantifiers, orientations, test probabilities, force and column bounds. |
| [Finding](#finding) | [Choice and argument](../../claims/Yin_C_F0450_v1.md#choice) | Entire proof from the two fractions and filtration through the area estimate. |
| [Finding](#finding) | [Integrated losses](../../claims/Yin_C_F0450_v1.md#tail) | Almost-sure excess after the stated logarithmic count for every coupling. |
| [Finding](#finding) | [Trimming](../../claims/Yin_C_F0450_v1.md#trim) | Lift, residuals, fixed cap, spread and measurable column bounds. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0450_v1.md#restoration) | Detectable rows, left and right dimensions, conditional list counts and summability. |
| [Finding](#finding) | [Area](../../claims/Yin_C_F0450_v1.md#area) | Inverse compression, exceptional cost and both logarithmic terms. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, reflection, normalized moments and both averaged conditions. |
| [Finding](#finding) | [F0012 Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the scalar intermediate result. |
| [Finding](#finding) | [Two ranges](../../claims/Yin_C_F0416_v1.md#choice) | Exterior estimates, dependence of constants and first admissible set. |
| [Finding](#finding) | [Reserved rows](../../claims/Yin_C_F0432_v1.md#proof) | Exponential rate and eligible data for the first range. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Simultaneous clipping and stacked Gaussian witness. |
| [Finding](#finding) | [Support projection](../../claims/Yin_C_F0439_v1.md#proof) | Projection exclusion and extension to small exterior residuals. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_F0428_v1.md#statement) | Compact scalar families, erasure budget and order of constants. |
| [Finding](#finding) | [Restricted residuals](../../claims/Yin_C_F0439_v1.md#spread) | Residual needed only on the retained rows. |
| [Finding](#finding) | [Basis](../../claims/Yin_C_F0432_v1.md#basis) | Column replacement, joint upper bound and dense selection. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0416_v1.md#visibility) | Two harmonic sums and width-dependent initial mass. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0416_v1.md#deletion) | Scalar principal restoration with translated terms. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0398_v1.md#proof) | Good rows and the Gaussian test on fresh sublists in (6)–(7). |
| [Finding](#finding) | [Coarse logarithms](../../claims/Yin_C_F0398_v2.md#proof) | Equation (10) without either extra diagonal regime or smoothing. |

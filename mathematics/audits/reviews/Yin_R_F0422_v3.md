---
author: Yin
---

# Relative precision of the odd skew obstruction

## Finding

At 2026-12-15T18:11 UTC an isolated Codex reviewer for Yin checked the complete [F0418 v3 argument](../../claims/Yin_C_F0418_v3.md#intersection) and its stated inputs at the candidate revision of 2026-12-15T18:08 UTC.
The reviewer took no part in developing the proof and formed the initial findings from the candidate, its mathematical inputs, the Task scope and applicable rules before consulting any earlier assessments.
No development dialogue, strategy notes or proposer defenses were supplied.

Both comparisons follow at their stated scopes.
The signed ratio is obtained on subevents of positive lower probability along a further subsequence, using a second elimination.
The comparison of normalized losses applies to each pair of admissible eliminations on the same sample and needs no skew form.
This review checks the use of the cited claims at their indicated interfaces, including [relative alignment](../../claims/Yin_C_F0421_v2.md#statement).
Each input retains its own proof and assessment.
This finding does not assess completion of [F0012](../../tasks/Yin_T_F0012_v4.md#contract).

### Comparison of the inverses

I used the independent uniform planar level of the [patch setting](../../claims/Yin_C_F0418_v2.md#obstruction).
At each size and fixed input there are finitely many principal site sets.
For each of them the exceptional levels for the characteristic determinant form a null set, and invertibility of the triangularized pencil implies invertibility of each diagonal block.
This gives simultaneous invertibility even for the random restrictions.
Empty ordinary sets cost vanishing probability.

Write \(t_0=t(T_0)\), \(t=t(T)\) and \(J=O_0\cap O\).
The inverse block formula gives the same compression on \(J\) for both inverses.
On \(t_0\le e^{-\alpha N}\), the compressed first term has norm \(t_0^{-1}\|Y_J\|\|W_J\|\).
For any sufficiently small fixed \(\delta>0\), both norms are at least \(e^{-\delta N}\) outside vanishing probability by the two spread tests and \(|T|=o_{\mathbb P}(N)\).
The detected sites for the two vectors can be different.
The remainder has norm at most \(e^{o(N)}\) by the second index, so taking \(2\delta<\alpha\) permits subtraction and then a slowly decreasing \(\delta\).
Thus \(N^{-1}\log^-t\ge N^{-1}\log^-t_0-o(1)\) there.
Below the cutoff \(\alpha\) on the normalized loss the one-sided discrepancy is at most \(\alpha\).
Reversal and then \(\alpha\downarrow0\) give (2), including when the losses themselves are unbounded after normalization.
In particular \(t/t_0=e^{o(N)}\) in both directions on the specified events after discarding vanishing probability.

### The conditional scale

The law of \(\theta=t_0e^{\epsilon N/2}\) is available before choosing \(T\).
The construction uses the large diagonal sites and the prescribed law, so it preserves the fresh edge laws even if \(T_0\) depends on those edges.
The sum of the expected squared row norms of each frame is its expected dimension, \(o(N)\) by the dimension bound and boundedness after division by \(N\).
This allows two deterministic good rows protecting the enlargement and the full correction space together.
The second phase rotation uses the weighted medians at the first of these rows, preserving the mean discrepancy estimate and giving \(p_{i1}=1\).

For frozen data with conditional event probability at least \(c>0\), each side of the conditional median, including equality, has probability at least \(c/2\) in the original conditional law when intersected with the event.
Positivity and the upper bound \(e^{-bN/2}\) follow from invertibility and the imposed comparison rates.
On the lower side the lift to the enlargement preserves the residual while increasing or preserving the input norm.
This supplies the probability premise for the independent two-site experiment.
The upper side retains \(t_*\le t\), which is the direction needed for all subsequent errors.
No independence of the event from the fresh entries or any other variables is required.

The countable spread and old normalization tests can be imposed on increasing finite lists with total failure budget smaller than the retained lower probability.
The old second-index and offset bounds then allow the relative two-site test with size parameter \(N\).
At each fixed exponent an obstruction to uniformity would select a deterministic sequence of frozen data violating that test.
A slow diagonal choice gives the two bounds at \(t_*e^{o(N)}\) with no lower exponential cutoff on \(t_*\).

### Both systems at relative precision

The ordinary correction subtracts a bounded right inverse applied to the last residual, and its adjoint version uses the other frame.
The remaining error costs at most a polynomial factor before exact extension on \(T\).
In particular no estimate multiplies an error by the eliminated inverse.
The transformed probe column has the claimed signs since \(B_j^{\mathsf T}S^{\mathsf T}=-\sigma_j K_j\).
The volume ratio costs \(e^{q\delta N}\) and passing to the graph costs another \(O(e^{\delta N})\).
For the separate first-projection basis, the resulting error times its inverse cost tends to zero when \((q+2)\delta<b/2\).
The positive basis probabilities at each fixed \(\delta\) allow averaging first and decreasing \(\delta\) afterwards.
The median box estimate and the stacked left inverse give (4) with only a further polynomial cost, including summation over sites.

The original old equations use \(n=N-2\) deterministic sites with reciprocal real rescaling of the coefficients and entries.
This preserves the product and the compact margins.
After cap normalization, \(M_0^{\mathsf T}v\) still has error \(t_*e^{o(n)}\), and removing one sufficiently small cell costs at most \(|J|L_0^2/n<\kappa/2\) in covariance.
The two polynomial tests enumerate at most a fixed multiple of \(2^n\) sets and use a fixed number of real parameters.
Their coefficients use only allowed frozen data.
The simultaneous threshold conclusion permits \(t_*\) to depend on other data.
For each fixed excess fraction its reciprocal tolerance is constant, so diagonal selection keeps the total threshold multiplier subexponential.

In the first test each exceptional site block contributes at least one singular value to the count, giving (5) after enlarging \(F\).
In the second test the projections remove both the original and cut ranges on \(F\), including after any sitewise input transformation.
Thus the outputs use the original residuals and only the bounded columns off \(F\) for the error in (4).
The norm bound on \(v_{F^c}\) suffices regardless of its values on \(T\).
Undoing the projections costs at most \(4q|F|\) in rank and removing the channel factors costs \(e^{o(n)}\) in norm.
This gives (6) in the ambient probability estimates without conditioning on \(T\).

### Return to the full graph

The replacement on good columns uses (5) times bounded polynomial input norms and the subexponential inverse of \(G\).
The remaining columns cost \(o(n)\) in rank.
The stacked comparison allows all the resulting diagonal blocks and thresholds simultaneously, and the channel implication uses the imposed nonzero entry margins and the phase normalization.
Restoring the large diagonals and the two sites changes only \(O(q|T|+q)\) rows and columns.
The normalization by \(\|y_I\|\) costs a polynomial factor.
Hence the full defect count and the restricted vector estimates meet the alignment hypotheses with deterministic sublinear rank allowances, since
\[
           t_*e^{o(N)}\le t_0e^{o(N)}\le\theta\le e^{-bN/2}.
\]
The protected frame supplies the full ordinary graph conclusion in the deterministic gauge.
The skew form forces even channel dimension, the ordinary part has polynomial norm and the correction factors through \(q|T|\) coordinates.
Both signed minor estimates therefore apply with the stated \(k\), even if the correction has arbitrarily large norm.
Bounded invertibility of \(C\) gives \(\min(1,s_1(A))\ge t_0e^{-o(N)}\) there.
The upper bound is \(t_0e^{\epsilon N/2+o(N)}\), leaving enough margin for (1).

For source completeness, the nontrivial inputs to this argument are the fixed project results identified below.
I found no additional external assertion requiring verification in this version.
The review does not repeat the source audits internal to the supporting results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0418_v3.md#statement) | Both comparisons, patch, choice of sets and probability quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0418_v3.md#intersection) | Entire proof from the common inverse through the signed ratio. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0418_v3.md#selection) | Choice by the joint law, conditional median and uniform probe conclusions. |
| [Finding](#finding) | [Equations](../../claims/Yin_C_F0418_v3.md#rows) | Adjusted vectors, relative errors, caps and both polynomial tests. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_F0418_v3.md#finish) | Channel estimates, rank costs and full graph comparison. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_F0418_v2.md#statement) | Monic factors, active colors and sign convention. |
| [Finding](#finding) | [Patch](../../claims/Yin_C_F0418_v2.md#obstruction) | Uniform independent level on the fixed patch. |
| [Finding](#finding) | [Subsystem](../../claims/Yin_C_F0421_v2.md#canonical) | Fixed normalized equations and bounded rational channel formula. |
| [Finding](#finding) | [Common map](../../claims/Yin_C_F0415_v2.md#statement) | Entry margins, uniform threshold and vector test. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0416_v1.md#statement) | Two-sided spread and negligible exceptional sets. |
| [Finding](#finding) | [Second index](../../claims/Yin_C_F0417_v1.md#statement) | Subexponential complementary inverse. |
| [Finding](#finding) | [Extended lists](../../claims/Yin_C_F0419_v1.md#compatibility) | Preservation of elimination, conditioning and restoration. |
| [Finding](#finding) | [Invertibility](../../claims/Yin_C_F0418_v1.md#statement) | Characteristic determinants on all principal restrictions. |
| [Finding](#finding) | [Gauge](../../claims/Yin_C_F0412_v2.md#gauge) | Deterministic choice independent of the realized threshold. |
| [Finding](#finding) | [Signed minors](../../claims/Yin_C_F0422_v1.md#statement) | Even size, rank allowance and both polynomial bounds. |
| [Finding](#finding) | [Alignment](../../claims/Yin_C_F0421_v2.md#statement) | Joint law, deletion hypotheses, relative distance and odd vertical dimension. |
| [Finding](#finding) | [Correction space](../../claims/Yin_C_F0421_v2.md#ordinary) | Dimension and full frame before deterministic site selection. |
| [Finding](#finding) | [Two sites](../../claims/Yin_C_F0418_v2.md#preparation) | Trace costs, phases and mean discrepancy. |
| [Finding](#finding) | [Conditional experiment](../../claims/Yin_C_F0418_v2.md#conditional) | Frozen tests and conditional independence before event restriction. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0417_v1.md#restore) | Fresh entries, offsets and old second index with normalization by \(N\). |
| [Finding](#finding) | [Old constraints](../../claims/Yin_C_F0418_v2.md#constraints) | Old size, cap and covariance after cell removal. |
| [Finding](#finding) | [Signed test](../../claims/Yin_C_F0417_v1.md#signed) | Exact extension, norm retention and capped vectors. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0417_v1.md#border) | Lift and control of the extra coordinates. |
| [Finding](#finding) | [Relative two-site test](../../claims/Yin_C_F0407_v2.md#statement) | Old value and extra probe at every positive median scale. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0417_v1.md#adjust) | Linear residual cost and inverse polynomial ordinary norms. |
| [Finding](#finding) | [Probe bases](../../claims/Yin_C_F0407_v1.md#witnesses) | Separate positive probabilities for both projections. |
| [Finding](#finding) | [Graph recovery](../../claims/Yin_C_F0406_v4.md#graph) | Relative volume losses and rotated median estimate. |
| [Finding](#finding) | [Frozen families](../../claims/Yin_C_F0409_v2.md#statement) | Simultaneous polynomial parameters, erased columns and unrestricted positive thresholds. |
| [Finding](#finding) | [Noise blocks](../../claims/Yin_C_F0418_v2.md#channel) | Replacement and reversal on the two cut systems. |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_F0414_v2.md#statement) | Simultaneous diagonal blocks and all required scales. |

---
author: Yin
---

# Packet relations and site-diagonal maps at one regular evaluation

## Finding

At 2026-12-26T10:11 UTC a separate agent acting for Yin independently checked the entire statement and argument of the [packet candidate](../../claims/Yin_C_F0583_v1.md#decision-packets-candidate) dated 2026-12-26T10:01.
The reviewer had no role in the development and received the fixed candidate, its specified mathematical inputs, the relevant Task scope and the review instructions in isolation.
No prior findings, development discussion or author responses were used.

**Verdict.** Under the stated hypotheses (1) and (2) imply (3) with the claimed quantifiers, including zero threshold.
I found no remaining mathematical gap requiring repair for this implication.
The conclusion allows singular multipliers and gives a lower bound for blocks of only the second multiplier.
It supplies neither a classification by phases nor planar convergence.

### Probability, normalization and the two lists

If failures occur infinitely often with positive probability at a fixed width and source bound, this persists after imposing any finite set of almost-sure eventual tests.
Summability of \(n^{-4}\) then gives arbitrarily large individual sizes with failure probability at least \(n^{-4}\).
Taking sizes sufficiently late at successive widths absorbs each fixed source count, net constant and basis dimension.
The parameter cost divided by \(nh\) is at most \(2qb/h+b^2h/n\), so the width requirement precedes the source bound.
No independence between sizes enters.
For repetitions the event includes the earlier tests, and Jensen's inequality is applied to its conditional probability before any conditioning on success.

The diagonal cut costs \(o(n)\) in rank by bounded concentration, and the second moment bound for the squared off-diagonal Hilbert–Schmidt norm gives a summable tail at norm \(n^2\).
On a deterministic restriction of size \(N\) proportional to \(n\), variance normalization introduces the factor \(\sqrt{N/n}\) in the coefficients.
The two truncation conditions persist and tightness permits replacement by its positive limit in singular measure.
Strict expansion excludes a shrunk space after this rescaling, so free finiteness and weak convergence justify the low-rank inverse repairs even at sizes with an exact kernel.
The transpose formula for \(V\) retains the signed conjugate entries on each disjoint rectangle.
The argument needs no quantitative rate from the mean-square comparison in (1).

On the first \(qb\) packets the determinant uses distinct formal entries of \(qb^2\) ordinary columns.
Orthonormalization preserves the output condition, since a correction on an isometry extends by its adjoint.
Both inverse substitutions and the upper singular bounds cost \(e^{o(n)}\).
Thus (2) and the unit normalization force both coefficient rows to have subexponential lower bounds on the retained sites.
Deleting sites until the copy span is stable costs at most \(\eta n/8\) sites.
At each size the order statistic in every unit direction is then uniformly positive by compactness, enough for coercivity since \(cd<\eta/(8b)\).
Differentiation gives (4), and \(T_iP^*CC^{-1}P=T_i\) for the original rows shows that the only factor on the error is \(\lambda_i\).
The trace loss \(2dcn\) leaves the required number of rows of \(S\).

### The count from one equation

For each enumerated omission and source choice the output space is known before revealing the fresh rectangle.
Projection loses \(o(n)\) rows in rank.
On the capped blocks the polynomial displacement proof works at a small fixed sublevel by choosing the displacement first and then the sublevel and coefficient net.
Consequently every eligible \(H\) retains a positive covariance margin in every direction, even though the exceptional sites can depend on that direction.

The maximum-volume rows permit corrections of total Hilbert–Schmidt norm \(O_{q,b}(\sqrt h\,n^{3/2}\theta/u)\) before undoing \(P_1\).
The allowed multiplier in \(u\) makes the change in \(Z\) at most \(n^{-2}\).
Variation of the two lists with \(P_1\) fixed and invertible gives \(kh\) independent complex differentials despite the mixing of packets.
The corrected cross coordinates remain free in these equations and are absent from the affine output.
Only the first list generates the fresh Gaussian rows.
Their complex covariance has the two required bounds after scaling by \(1/\sqrt{s}\), including when the real covariance is singular.
The additional variables for the second list are included in \(q(b+d)nh\).
After subtraction of \(kh\), the remaining dimension is below the output dimension by at least \(\epsilon nh/3\) with the stated order of choices.
The old high singular spaces cost \(o(n)bh\), and the cross net costs \(O_h(s\log(1/s)n)\) in log cardinality at fixed mesh factor.
This leaves the regular-locus estimate applicable for every enumerated choice.
The repaired coordinate rows in (5) account for \(q(b+d)|I|\) singular values since the transformed threshold tends to zero, giving (6).

### Erasures, relative stretch and source transport

In the tall rectangle argument the coefficient of \(n\log L\) in the log pattern bound is at most \(2g\lambda_*\), strictly below the gain \(1/4\) from the tested columns.
The copies therefore pay for all subsets before the small-disk radius is fixed.
The right channel factor is bounded below, with at most \(q\) times the scalar rank loss.
Removing the rank error in (7) and the bad rectangle directions forces a lower bound on \(U_{F^c,:}\) outside \(o(n)\) directions for each \(F\).
The Gaussian kernel estimate beats \(2^n(3n^5)^{2\rho n/100}\) at every fixed \(\rho>0\), so all these lower bounds hold together on one subspace at a further polynomial cost.
The case of a source domain smaller than the codimension allowance permits the zero subspace.

For the subsequent erasure the number of ordinary erased sites lies between \(\lfloor\gamma n\rfloor\) and \((\gamma+\lambda_0)n\).
Thus the exterior estimate at \(\lfloor\gamma n/2\rfloor\) controls at least one of the additional sites, with \(\gamma\) small enough for its second range.
The determinant swap gives the cap, and the cut diagonal contributes \(o(1)\) on retained sites by the cap and (D-trunc).
The covariance and polynomial proofs allow unrestricted old columns on the erased set.
Their dimension allowances depend on the fixed widths and exceptional fractions, which can all be chosen for \(m\le bN_0\) before the cell size is chosen.

For (8) restriction to the inverse images of the good subspace costs \(o(n)\) dimensions.
A relation at maximal deficient rank would force the image of one nonzero combination of the maps into a space of dimension below \(ml\).
At full rank the bound on the derivative of the exterior product and a coefficient group of norm at least \(1/\sqrt l\) give \(s_{\min}(F(z_*))\ge 2^{-ml}u/\sqrt l\).
In orthonormal coordinates a unit change of one entry of the square observation thus costs at most \(e^{o(n)}/u\).
The corresponding directional derivative is its cofactor.
This comparison with the determinant coefficient norm preserves one power of \(u\) without any condition number bound on the maps.

In the deletion before (9) the singular counts are taken on the current restricted domain, carrying each restriction forward as specified in the argument.
This matters because subtracting all earlier losses from an unrestricted count at the last step could exhaust that count.
The stack remains isometric on at least half the initial dimension.
At the first surviving step the discarded terms cost at most \(u^2 e^{o(n)}\), so (8) makes the surviving coefficients \(o(1)\) off fewer than \(cn/2\) sites, contradicting (4).
The retained columns of \(T(B_d)_{:,H}\) then account for \(qd|H|-o(n)\) singular values in (6) orthogonally to the fitted residual.
The same truncated inverse compares the fits on nested sets.
Enlarging small column sets separately for the two row pieces covers all disjoint cuts.
The scaled pivot has order \(o(n)\) because its least singular value exceeds the common cut threshold.
Only the resulting diagonal blocks need norm control, which follows by singular comparison after removing \(o(n)\) blocks.

### Conditional fit and validation

Complementary repairs and block elimination give the Schur inverse identities modulo rank \(o(n)\).
The lifts depend only on entries outside the refreshed square.
In (11) each member is divided by its own positive threshold before the successive deletions.
The coefficient projection may vary with size.
Removing all right error spaces first leaves the positive singular counts for (8) intact.
On good sites a right inverse of \(\mathcal B_i\) turns the common \(qb\)-dimensional row bound into the squared Hilbert–Schmidt bound \(qb+o(1)\).
Summation using (4) gives \(cm\le qb+cN_0/(8b)+o(1)\).
Hence some member block of \(I-P\) has inverse norm at most two.
Only exact maps of the other members receive the unrestricted threshold ratios in (12), and the error is multiplied by the fitted member's own threshold.

For (13), on the complement of the high right singular space of \(JF\) the second filter preserves that complement and has minimum stretch above \(1/2\).
Intersecting with the high space of \(CF\) and taking the inverse image under the filter gives the claimed count above \(1/4\).
The bounded rational products have positive denominators for \(u>0\), so the sign count costs \(e^{O(n)}\) uniformly over all coefficients and scales.
After projection off earlier output rows and the current shift, the coefficient matrix still has squared Hilbert–Schmidt norm of order \(n\).
The truncated row variance estimate then gives failure \(o(1)\) per good row before imposing the polynomial norm test.
The resulting probability bound pays for every representative, and the successful row volume rules out the proposed exponential singular loss.

The three labels act independently on the two disjoint original site sets.
Shrinking the third set after the mask leaves enough rows for (13) while the projection in (14) loses fewer than a quarter of the retained directions.
The \(L,K\) block of the effective first equation and all Schur translations are fixed before refreshing \(L,J\).
The projection therefore removes the adaptive diagonal term exactly.
For each possible fitted member the other members specify a fixed-dimensional family independently of that member's new rectangle.
The joint input margin retains a positive singular fraction in some common output channel at scale \(\theta e^{\xi n/3}\).
The loss \(\xi/6\) in (13) still contradicts (14), and the exponentially small exceptions are negligible against the joint polynomial probability.

The cell and pair versions of (15) agree on each smaller square after multiplication by the repaired inverse there, up to the allowed errors.
The finitely many off-diagonal rectangles then give (16) with a single diagonal \(R_0\).
The exponential bound on \(\theta\) separates the error in (10) from the lower stretch on the selected rows of \(S\).
Dividing the resulting \(\eta n/16\) singular count for \(D\) by \(qb\) and then by \(b^2\) leaves the stated margin for a single copy pair.
Restoring cut diagonals costs only rank.
At fixed size the block count and the upper bound on the next singular value are closed conditions on a compact norm ball, giving the zero-threshold assertion.

### Source scope

I checked the cited project results and proof mechanisms at the uses below, with no outstanding source mismatch identified.
I used the recorded statement of Coste's Theorem 2.6 for real formulas with parameters.
For selections one can project successively onto a single real coordinate and choose the first feasible rational in a fixed enumeration whenever one exists.
Otherwise the nonempty semialgebraic projection is finite, so its least point suffices.
These tests are Borel by the same elimination theorem.
This review accepts the fixed inputs at their cited scopes and does not re-audit their entire antecedent chains or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0583_v1.md#statement) | All assumptions, quantifiers and conclusions in (1)–(3), including arbitrary coupling, source order and zero threshold. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0583_v1.md#argument) | Whole argument through (16) and the final selection, including the probability and precision conventions. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0583_v1.md#weights) | Separate observations and the copy covariance in (4). |
| [Finding](#finding) | [Frozen equations](../../claims/Yin_C_F0583_v1.md#frozen) | Uniform rank count (5) and elimination to (6). |
| [Finding](#finding) | [Source spaces](../../claims/Yin_C_F0583_v1.md#source) | Every admissible lift in (7), simultaneous erasures and fixed sublevels. |
| [Finding](#finding) | [Relative stretch](../../claims/Yin_C_F0583_v1.md#copies) | Maximal volume and cofactor estimates in (8). |
| [Finding](#finding) | [Successive deletions](../../claims/Yin_C_F0583_v1.md#trim) | Subsequence separation at arbitrary scales. |
| [Finding](#finding) | [Source transport](../../claims/Yin_C_F0583_v1.md#transfer) | Injectivity, nested comparisons and the first diagonal map in (9)–(10). |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_F0583_v1.md#lifts) | Both identities in (11) and their dependence on the entries. |
| [Finding](#finding) | [Repetitions](../../claims/Yin_C_F0583_v1.md#repetitions) | Common row space, trace sum and fit (12) with unequal thresholds. |
| [Finding](#finding) | [Independent rectangle](../../claims/Yin_C_F0583_v1.md#random) | Uniform control in (13) for unbounded parameters and all positive scales. |
| [Finding](#finding) | [Disjoint cuts](../../claims/Yin_C_F0583_v1.md#diagonal) | Conditional test (14) and assembly in (15)–(16). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0583_v1.md#conclusion) | One common pair, lower site count, restoration and compactness. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar question only. |
| [Finding](#finding) | [Array definition](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, variances, (L-off) and (D-trunc). |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Omitted sites, source positions and output ranges. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0502_v1.md#ordinary) | Second range on the enlarged erasure. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0502_v1.md#spread) | Inverse Gram cost for ordinary columns. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Definition and absence of shrunk spaces. |
| [Finding](#finding) | [Joint margins](../../claims/Yin_C_F0424_v1.md#pairs) | Both noise orientations, including order one. |
| [Finding](#finding) | [Free finiteness](../../claims/Yin_C_F0385_v17.md#statement) | The free log is finite without a shrunk space. |
| [Finding](#finding) | [Weak laws](../../claims/Yin_C_F0397_v1.md#weak) | Singular counts and positive-proportion restrictions. |
| [Finding](#finding) | [Polynomial observations](../../claims/Yin_C_F0539_v1.md#statement) | Separate ordinary frames in both orientations. |
| [Finding](#finding) | [Whitening](../../claims/Yin_C_F0539_v1.md#whitening) | Minimizing erasure and cap. |
| [Finding](#finding) | [Displacement](../../claims/Yin_C_F0539_v1.md#cross) | Fixed sublevels and unrestricted erased columns. |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_F0417_v2.md#flat) | Repeated channels with drift on the retained frame. |
| [Finding](#finding) | [Scalar test](../../claims/Yin_C_F0552_v1.md#statement) | Scope of the prior counting argument. |
| [Finding](#finding) | [Tube bound](../../claims/Yin_C_F0552_v1.md#argument) | Independent differentials and the dimension deficit. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_F0552_v1.md#rows) | Singular lower bound for selected rows. |
| [Finding](#finding) | [Fresh rows](../../claims/Yin_C_F0552_v1.md#cross) | Conditional affine output and free cross variables. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Uniform net displacement cost. |
| [Finding](#finding) | [Coupling](../../claims/Yin_C_F0399_v1.md#cross) | Fixed-dimensional real Gaussian comparison. |
| [Finding](#finding) | [Wide rectangle](../../claims/Yin_C_F0414_v1.md#rectangle) | Scalar stack and trace argument. |
| [Finding](#finding) | [Copied columns](../../claims/Yin_C_F0553_v1.md#argument) | Pattern count and permutation gain for all sets. |
| [Finding](#finding) | [Pivot](../../claims/Yin_C_F0414_v2.md#pivot) | Disjoint minor estimate for rectangular site blocks. |
| [Finding](#finding) | [Filters](../../claims/Yin_C_F0409_v2.md#filter) | Rational representatives and boundary points. |
| [Finding](#finding) | [Rank conventions](../../claims/Yin_C_F0558_v1.md#argument) | Fixed tolerances and polynomial-probability repetitions. |
| [Finding](#finding) | [Row estimate](../../claims/Yin_C_F0558_v1.md#rectangle) | Truncation, conditional variance and row volume. |
| [Finding](#finding) | [Masks](../../claims/Yin_C_F0558_v1.md#cuts) | Retention on disjoint site sets. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Coste, Theorem 2.6, for finite tests and measurable choices. |

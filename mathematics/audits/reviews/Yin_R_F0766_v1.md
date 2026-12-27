---
author: Yin
---

# Singular evaluations with arbitrary Hermitian entry laws on noisy layers

## Finding

At 2026-12-27T13:57 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of [the candidate dated 2026-12-27T13:50](../../claims/Yin_C_F0762_v1.md#decision-arbitrary-entries-candidate).
The reviewer took no part in development and received the fixed candidate, its indicated supporting materials and the review instructions without proposer discussion, defense or earlier review conclusions.
The review checks the changed arguments and uses the fixed results at the interfaces below.
It does not independently reprove their unchanged antecedents.

**Verdict.** The proof supports the stated conclusions.
The result concerns a fixed affine realization with injective free denominator and noise on every strict layer in all three groups, including the constant types.
It allows singular samples at any frequency.
It gives weak convergence in probability, convergence of the mean probabilities and the stated centered local norm and moment limits.
It leaves open the broader Task, in particular almost sure convergence and removal of the noisy-layer hypothesis.
I found no mathematical gap requiring repair.

### Conditional laws and validation

The assertions in probability and the moment assertions use only one-size laws.
Thus one can realize the diagonals independently of all upper records and pass from any subsequence to one on which the average of the truncated diagonal squares tends to zero almost surely.
On a fixed such path, if the average summed over the letters is \(a_n\), a cutoff \(a_n^{1/4}+1/n\) loses at most \(n\sqrt{a_n}\) sites eventually.
Reassignment to zero there changes each fixed pencil by sublinear rank.
All ordinary rows retain their actual diagonal, and calculations with the unmodified inverse still have the omitted columns available.

For two independent copies \(Y,Y'\) of an upper entry, the second moment of their difference is \(2/n\).
The discarded upper tail of the squared difference above \(2\gamma_n\) is bounded by four times the sum of the two squared tails above \(\gamma_n\), by selecting the larger modulus.
The discarded lower tail costs at most \(n^{-2}\).
The averaged hypothesis and a slowly decreasing cutoff give the required mass uniformly outside a set of vanishing pair density.
Even for an atomic law the coordinate median test applies.
Indeed, concentration of more than three quarters of the tilted directions in a small disk forces each median into the corresponding coordinate interval.
Unit projection costs at most twice the distance to a unit direction, including a tie at zero.
This is the discrepancy test used on disjoint rectangles.
The training and validation argument is simultaneous in the site weights, so it remains valid when those weights use the entire sample.

In the notation of (3) the coefficient multiplying the conjugated entry is \(\sigma_j u_k(C,T B_j)\).
Unsigned validation therefore gives precisely \(q^0_{ik,j}=\sigma_j a^0_{ik,j}\).
The triangle argument for these deterministic ratios needs only conjugate reversal and the majority rule.
Its small-solution alternative and its comparison with a common reference both give absolute error.
Consequently the two common forms and the right-inverse replacements hold even when the solution norms grow.
No measured equation has been evaluated on an array projected onto the median directions.

### Joint fit and the drift

At a matched position, swapping two unordered complex samples changes just one coordinate of the restricted row.
After division by that complex change the test is the same distance to a complex row span.
The trace bound, polynomial count on real and imaginary parameters, and fresh-copy cover estimate are unaffected.
The representatives and failed endpoints thus have the stated bounds.
Hermitian reflection gives \(F_j^{\mathsf T}=-\sigma_jF_j\), centering and the pointwise bound \(2|W_{j,ik}|\).
These suffice for the split into symmetric and skew parts and the small squared norm of the representatives at small cutoffs.
The bounded-ball basis argument gives the simultaneous estimate for arbitrary diagonal and coefficient vector, with no inverse bound on the limiting \(P\).
The bounded residuals have the required tails.
For the remaining \(F_j\), the expected squared Hilbert–Schmidt norm is at most \(4n\), so the sum of the first \(k=o(n)\) positive singular logarithms is \(o_{\mathbb P}(n)\) by concavity.

On substituting the common forms into \(V(Z^\sharp)R-DP(W^\sharp)\), the actual same-site noise term is
\(\sum_j(\sigma_j-1)h_j(i)w_{j,i}d_j\).
It adds to \(-b_i\) on this side of the equation.
Thus the diagonal tested against \(F(d)\) has exactly the sign in (4).
The fit also contributes \(\sum_j(\sigma_j-1)h_j(i)(C_j)_{ii}d_j\) to \(b_i\).
The drift with \(c_j(i)=w_{j,i}+(C_j)_{ii}\) cancels both terms.
For positive signs \(w_{j,i}\) is still needed in reconstructing the center.
Indeed the plus block has site matrix \(W_j^\circ-C_j+\operatorname{diag}(c_j)=W_j^\sharp\).
In the other block
\[
 H_j(W_j^\circ-C_j)H_j^{-1}+(F_j-D_j)H_j^{-1}
    +\sigma_j\operatorname{diag}(c_j)
 =\sigma_j(W_j^\sharp)^{\mathsf T}.
\]
This uses ordinary transpose even for complex fitted shifts.
The fit allowance can follow the rank costs through (4) because the signs, site unitaries and raw observation lists precede it.
After conditioning, all added profiles are fixed for the second preparation.

### Incident observations and the two experiments

For an incident phase list, exclude its one specified site from the fresh sets and expose its records.
The remaining rectangle retains the original independent unordered pairs.
The extra old coordinates and rank losses are bounded and the possible site and color labels cost a polynomial factor.
This works for both source variation and the input filter.
The localized estimate still uses the noise injection on the unobserved set.
The information lost there in the observation is never charged as a fixed positive fraction of rank in the intertwining identity.
On returning to the second equation the phase multiplies a zero prediction for these lists.
For a nonzero prediction the phase is deterministic and only the prescribed small set of centers needs exposure.
Thus the unbounded rows have the same finite-dimensional output preparation.
The ordinary equation at linear precision retains its diagonal exactly.
The fixed-threshold tests permit the small diagonal, and the exterior recurrence uses only its boundedness on retained sites.

The two candidate constructions are used under their separate marginal laws.
Within either construction, the candidate tests precede its own surviving marks.
An original failure sum \(o(n)\) costs \(o(n^2)\) pairs in probability by the \(O(n)\) domination, with the smaller outer bound of order \(n/b_n\) on the tilted draw.
This loss concerns the extra tests on eligible positions.
The outer magnitude test itself only needs the fixed positive eligibility probability and the cut bounds.
The exterior marks keep their product law because the exterior calculation never conditions on success of the internal interpolation.

For every passing change with \(|d|\ge1/(3n)\), subtraction gives ratio error at most \(\min(2,6nt_j)\).
At a primary leaf the ratio is \(q(\bar d)\) from the exterior experiment.
The weighted pure minus target controls its replacement without dividing an unmeasured row by a small number.
At a root the ratio is \(q(d_{ir,v})\) from the internal experiment.
The left multiples with \(\operatorname{diag}(0,\omega_v B_v)\), summed by the local output identity, give the corresponding weighted bound for that color.
The full row of \(P\) uses the pure minus multiple with \(\Gamma\), where the remaining phase has modulus one.
Only after these tests are the scalar functions extended to all prescribed roots by their deterministic profiles.
When \(t_j=0\) the corresponding discrepancy is exactly zero.

The primary profile representation and rank count therefore use the same fixed lists.
In the interpolation correction, the residual map factors through the actual sublinear rank remainders on each of finitely many channels and axes.
Drop the scalar equations on the sites of maximum-volume pivot columns and use those columns to cancel the entire exceptional image.
The coefficients cost at most the number of columns times the largest prescribed correction, and the number of discarded sites is sublinear.
The remaining coefficients are polynomially bounded on the retained rows, since the reassigned axes can be omitted from both sides of the old system.
Sublinear full nullity suffices for the old variable count.
The two extra leaf records are old for each reverse assignment.
The factor \(C/(n b_n)\) times the present indicator offsets the \(O(n^2)\) choices with mark probability \(b_n/n\) per row.

### Physical derivative and comparison

In (38) of the line-law proof the reflected secondary increment is \(\bar d_{ik}\) and the opposite drive contributes the sign \(\sigma_j\).
Dividing by \(d_{il}\) and multiplying by \(h_j(i)/q(d_{il})\) fixes the first contraction.
The required correction on the second has modulus at most \(6n\omega_j\).
The weighted estimate at the same exchange pays for it with a polynomial loss, including the zero-cutoff case by taking no correction.
The replacement coefficients then use only two exposed records and deterministic data.
The contraction on the removed leaf extends to every leaf via (39) and the profiles \(1,h_k,\bar h_k\).
Both endpoint observations now use deterministic phases.
The common label for the compared border widths is still valid because a star change has rank at most \(2q\) on the denominator irrespective of its entry directions.
The assembled directions precede the Gaussian probes.
Thus the single-tuple test requires only the original polynomial number of tests and retains the derivative exponent \(O(n/(\log n)^6)\).

The stack estimate can use separate ordinary omissions, including the reassigned axes.
In the Gaussian projection the high left directions and the columns indexed by the erased set are those of \(W^\circ_j\).
The columns restricted to rows disjoint from the erased set agree with the corresponding physical columns.
The diagonal on ordinary rows contributes a bounded term in the quotient recurrence.
The profile tests and adjoint sources work because the list is closed under conjugation.
The excluded kernel images with these multipliers suffice on both sides without invariance of the final exclusion under each multiplier.
All kernels, the completion and the inverse comparison concern the original tuple.

For a square \(M\) compressed by deleting \(r\) dimensions on each side, the decreasing singular values of the compression lie between \(s_i(M)\) and \(s_{i+2r}(M)\) by restriction and the rank bound for the output loss.
This transfers the retained lower tail from an ordinary compression to the full reassigned copy, increasing the bottom cutoff by at most \(2r\).
The full positive tail follows from the zero-diagonal second moments and bounded shifts.
Replacing the omitted bottom values by ones gives an invertible copy with both tails controlled.
Left multiplication by the bounded change with bounded inverse preserves these controls and preserves the determinant modulus by its diagonal idempotent formula.
After zero extension the rank discrepancy is at most the number of replacements plus twice the additional deleted dimension.
The same interlacing bounds give the retained logarithmic sum up to \(o(n)\).
No such tail estimate is needed for an original excluded diagonal entry.

The common real compression kills the residual output ranges and preserves transpose.
The complementary square has sublinear nullity by triangularity on the constant layers, the completion rank and the dimension loss.
Hence for positive active order \(a\), the initial matrix \(X\) has nullity \(o(n)\) and rank at least \(2a\) eventually on the comparison events.
The derivative test on the initial balls bounds the rank-\(2a\) maximum there.
Real isometric lifting of site matrices preserves their norms, ranks and transposes, so this bound passes to the final compression.
For the same two half-weighted slots the stack estimate reduces sublinear ranks to logarithmic rank at logarithmic cost \(o(n)\).
The remaining cost is \(O((1+n/(\log n)^6)\log n)=o(n)\).
The empty active list uses the empty comparison directly.

Only sublinearly many entries of each surviving complementary permutation can meet excluded axes or lie outside the constant diagonal blocks.
Their sizes may be arbitrary.
The reference formulas have a single bounded-degree clearing, and the additional determinant factors have modulus one.
Thus the degree estimate giving a common additive scalar survives on the original completion.
Its Schur determinant factor is \(\det(Q+F_0)\det(R_n-z)\), with \(F_0\) the partial isometry between the actual kernels.
The first factor is independent of \(z\).
The free identity uses output normalization \(1/m\), matching \(1/(mn)\) at finite size.

Integration of the pointwise probability bounds on compact sets gives vanishing exceptional area in probability.
Along further subsequences the centered kernel bound gives local uniform integrability after subtracting the disk mean.
Taking differences cancels the common scalar, and the distributional Laplacian gives vague convergence to a probability, hence weak convergence.
The bounded centered disk norms give every finite positive moment limit, and bounded continuous tests give the mean weak limit.
Integration of the conditional error probabilities on the further diagonal subsequences uses bounded convergence and recovers the original one-size conclusions under every coupling.

**Source scope.** The supporting fixed arguments supply the non-elementary inputs at the uses below.
I found no additional unresolved source requirement in this extension.
This finding covers neither the original proofs of external inputs nor a completion review of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim](../../claims/Yin_C_F0762_v1.md#statement) | Exact realization, flags, array hypotheses, coupling and all conclusions. |
| [Finding](#finding) | [Phase separation](../../claims/Yin_C_F0762_v1.md#argument) | Conditional paths and deterministic weighted medians. |
| [Finding](#finding) | [Linear fit](../../claims/Yin_C_F0762_v1.md#fit) | Whole-entry swaps, joint coordinates and bounds for actual changes. |
| [Finding](#finding) | [Measured equations](../../claims/Yin_C_F0762_v1.md#transfer) | Both transfers, incident lists, signed diagonal identity, paths and full ordinary recovery. |
| [Finding](#finding) | [Changes](../../claims/Yin_C_F0762_v1.md#records) | Directions, interpolation, exchange, prediction and derivative. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0762_v1.md#volume) | Stack, outliers, retained products, ranks and limiting statements. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Pseudoinverse evaluation at a fixed realization and the scope of convergence. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg condition, truncated diagonals and coupling. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0628_v1.md#actions) | Three groups and simultaneous individual actions on noisy types. |
| [Finding](#finding) | [Line-law result](../../claims/Yin_C_F0761_v1.md#statement) | Structural assumptions and conclusions carried over, with free normalization. |
| [Finding](#finding) | [Diagonal conditioning](../../claims/Yin_C_F0722_v1.md#diagonal) | Subsequence selection and initial omitted sites only. |
| [Finding](#finding) | [Direction median](../../claims/Yin_C_F0584_v1.md#switch) | Tilt, cutoffs and swap discrepancy bound. |
| [Finding](#finding) | [Unsigned test](../../claims/Yin_C_F0674_v1.md#sites) | Applicability without phase concentration. |
| [Finding](#finding) | [Sign and phases](../../claims/Yin_C_F0756_v1.md#gauges) | Triangle choice and absolute two-site estimate. |
| [Finding](#finding) | [Joint estimate](../../claims/Yin_C_F0756_v1.md#statement) | Quantifiers, ranks, diagonal and change thresholds. |
| [Finding](#finding) | [Swaps](../../claims/Yin_C_F0756_v1.md#matching) | Disjoint matched coordinates and deterministic failure bounds. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_F0756_v1.md#coordinates) | Symmetry, deterministic approximation and actual residuals. |
| [Finding](#finding) | [Preparations](../../claims/Yin_C_F0758_v1.md#regular) | Order of allowances, menu sizes, masks and record laws. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_F0758_v1.md#transport) | Source and measurement conventions and absolute errors. |
| [Finding](#finding) | [Transfers](../../claims/Yin_C_F0758_v1.md#argument) | Localization, projection, filter and right multiplication. |
| [Finding](#finding) | [Measured column](../../claims/Yin_C_F0683_v1.md#transport) | Actual source variation and linear precision. |
| [Finding](#finding) | [Validation](../../claims/Yin_C_F0671_v1.md#validation) | Sample-dependent site weights on disjoint rectangles. |
| [Finding](#finding) | [Incident list](../../claims/Yin_C_F0631_v1.md#row) | Permissible one-site data. |
| [Finding](#finding) | [Common forms](../../claims/Yin_C_F0758_v1.md#forms) | Signed relation, right inverses and drift test. |
| [Finding](#finding) | [Paired maps](../../claims/Yin_C_F0758_v1.md#paths) | Weighted estimate, flip, transport and center. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0758_v1.md#full) | Translated equations, sparse splitting and endpoint estimates. |
| [Finding](#finding) | [Linear families](../../claims/Yin_C_F0683_v1.md#thin) | One common output space with prescribed diagonals. |
| [Finding](#finding) | [Two classes](../../claims/Yin_C_F0700_v1.md#statement) | Observation and translation hypotheses with small diagonal. |
| [Finding](#finding) | [Reference paths](../../claims/Yin_C_F0759_v1.md#frames) | Idempotents, bounded reverse paths and profile expansion. |
| [Finding](#finding) | [Primary groups](../../claims/Yin_C_F0760_v1.md#packets) | Common representation independent of directions. |
| [Finding](#finding) | [Outer candidates](../../claims/Yin_C_F0441_v1.md#sampling) | Mixture, cut bounds and lower magnitude. |
| [Finding](#finding) | [Internal candidates](../../claims/Yin_C_F0631_v1.md#fresh) | Displaced differences, dominance and exposure. |
| [Finding](#finding) | [Direction count](../../claims/Yin_C_F0760_v1.md#count) | Two separate corrections, full coefficient rows and drift. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0760_v1.md#correction) | Low-rank cancellation, old variables and reverse weights. |
| [Finding](#finding) | [Nullity](../../claims/Yin_C_F0626_v1.md#variables) | Full unbordered rank and losses on deletion. |
| [Finding](#finding) | [Contractions](../../claims/Yin_C_F0761_v1.md#derivative) | Signs, reflected changes and correction at the same exchange. |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_F0755_v1.md#menu) | Records visible at the prescribed centers and the dimension cost. |
| [Finding](#finding) | [Common member](../../claims/Yin_C_F0761_v1.md#comparison) | Width agreement, preassembled directions and Gaussian test. |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_F0761_v1.md#limit) | Actual completion, simultaneous ranks, free identity and passage to area. |
| [Finding](#finding) | [Profile stack](../../claims/Yin_C_F0757_v1.md#statement) | Changes, slots, exclusions and singular value statistic. |
| [Finding](#finding) | [Exterior test](../../claims/Yin_C_F0705_v1.md#exterior) | Zero-diagonal terms and ordinary omissions. |
| [Finding](#finding) | [Gaussian profiles](../../claims/Yin_C_F0757_v1.md#gaussian) | Projection onto the complement of high directions and omitted columns. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_F0705_v1.md#visibility) | Bounded diagonal terms and observed norms. |
| [Finding](#finding) | [Source equations](../../claims/Yin_C_F0757_v1.md#sources) | Kernel images and their adjoint multipliers. |
| [Finding](#finding) | [Stack transfer](../../claims/Yin_C_F0757_v1.md#transfer) | Old data in deletion, Gaussian widths and further compressions. |
| [Finding](#finding) | [Retained products](../../claims/Yin_C_F0627_v1.md#ordinary) | Cutoffs, two logarithmic tails and clipped limit. |
| [Finding](#finding) | [Sitewise changes](../../claims/Yin_C_F0759_v1.md#changes) | Active modulus-one determinants, profiles and common clearing. |
| [Finding](#finding) | [Minor degrees](../../claims/Yin_C_F0707_v1.md#minors) | Exceptional axes, triangular counting and remaining constant entries. |
| [Finding](#finding) | [Level estimate](../../claims/Yin_C_F0707_v1.md#levels) | Degree after clearing and common scalar. |
| [Finding](#finding) | [Centered potentials](../../claims/Yin_C_F0510_v1.md#centering) | Disk means, kernel bound and weak convergence. |
| [Finding](#finding) | [Rank criterion used in the comparison](../../claims/Yin_C_F0690_v1.md#statement) | Definitions and numerical hypotheses of (1)–(7) for the two slots. |
| [Finding](#finding) | [Physical matrix](../../claims/Yin_C_F0707_v1.md#observations) | Initial inverse compression and nullity test used by the line-law comparison. |
| [Finding](#finding) | [Actual completion](../../claims/Yin_C_F0627_v1.md#comparison) | Schur determinant and normalization. |
| [Finding](#finding) | [Free determinant](../../claims/Yin_C_F0627_v1.md#assembly) | Flag identity and empty active list. |

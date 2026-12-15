---
author: Yin
---

# Exclusion of aligned singular vectors by a partial doubling

## Finding

At 2026-12-15T16:14 UTC I completed an independent check of the full proof of the [F0413 v1 candidate dated 2026-12-15T16:10](../../claims/Yin_C_F0413_v1.md#decision-doubling-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, the Task scope, the applicable rules and the mathematical inputs without earlier review conclusions, strategy notes, proposer discussion or defenses.
I then compared the independent findings on [R1 compressions](Yin_R_F0398_v4.md#finding), [prefixes and good sites](Yin_R_F0410_v1.md#finding), [restoration](Yin_R_F0414_v1.md#finding), [spread](Yin_R_F0415_v1.md#finding) and [defects](Yin_R_F0416_v1.md#finding) at their unchanged interfaces.

The proof establishes that the joint event (1)–(2) has probability tending to zero for every stated \(b,r_n,p_n\), including on the allowed subsequences and deterministic restrictions.
It permits the witnesses to depend on the level and the arrays.
The conclusion concerns the independent uniform level on the patch and the simultaneous hypotheses.
It gives no exclusion at a prescribed level or for a small singular value alone and leaves [F0012](../../tasks/Yin_T_F0012_v4.md#contract) open.

### Channels and the second tuple

On a subsequence of positive failure probability, (2) supplies the required probability bound for F0412 with \(H=G^{-1}ST-S\).
The active \(K_j\) have uniform upper and positive lower norm bounds and are jointly independent of the inputs.
The diagonal log condition gives (D-trunc) by bounded convergence in probability of the truncated averages.
The matching, range and shift arguments use no exact off-diagonal variance normalization.
The deterministic conjugation preserves independence, centering, moduli and reflection, with the mean defect hypothesis imposed in the chosen coordinates.
The diagonal log sum bounds the largest diagonal log, and the off-diagonal squared Hilbert–Schmidt norm has expectation \(O(n)\).
Thus deterministic subexponential bounds suffice outside vanishing probability.

Subtracting \(G(H+\sum_j(1-\sigma_j)d_jK_j)\) from \(DT-G\widetilde D\) gives \(\sum_j d_j(K_jT-GK_j)\), so F0412 (3) and the original residuals give (3) here.
For an exact solution at zero shift, \(T\) commutes with every \(B_j\), so any eigenspace of \(T\) is invariant and must be the full space.
This forces \(G=T\) scalar, also for \(q=1\).
Compactness gives a positive lower bound on the scalar line's orthogonal complement, stable under the uniformly vanishing shifts.
The inverse bounds in (1) give a lower bound \(p_n^{-1}\) on the original pair norm, so the bottom singular value is exponentially small and the projection coefficient onto its unit right singular vector has modulus at least \(p_n^{-1}/2\) eventually.
The orthogonal error is exponentially small by the second singular value bound.

The interchange sends the individual residuals to their transposes times \(-\tau\sigma_j\) and \(-\tau\), respectively.
The antisymmetric part of the unit pair therefore has exponentially small residual and is perpendicular to the scalar line.
Averaging preserves the approximation and gives uniformly invertible matrices since the unit pair approaches the scalar line.
The new pair is measurable from the level and diagonals alone.
The scalar absorbed into \(z\) costs at most a subexponential factor, and (2) was needed only for the original witnesses.
Those can be selected before the reserve draw by the compact tests in the proof, since the inverse bounds keep the feasible domain away from singular matrices.

The constant term in \(A_2T-G\tau A_1^{\mathsf T}\) equals \(DT-G\widetilde D\) up to the noise residuals multiplied by \(-\sigma_jd_j\).
The remaining terms involve the same residuals and subexponentially bounded inputs.
Since \(G=T^{\mathsf T}\), right multiplication by \(T^{-1}\) after left multiplication by \(G^{-1}\) gives the second identity in (5).
For the difference of the tuples, Hermitian reflection and the transpose sign give \(\overline{W_j^{(1)}-W_j^{(2)}}=-\sigma_j(W_j^{(1)}-W_j^{(2)})\).
Together with \(K_j^*=\tau\sigma_j\bar K_j\) this makes the adjoint difference \(-\tau\) times the entrywise conjugate.
Hence the same conjugation-invariant space, exceptional output sites and exponential error work on both sides, also after restriction.

### Choosing the retained coordinates

Conditional on the original data and witnesses, the avoidance failure on the size bounds costs at most \(l_n\) times the sum of the three exceptional counts divided by the number of good ordinary sites.
This tends to zero by the choice of \(l_n\).
On avoidance every violating edge survives in \(B\), so \(P_B=P\).
Computing \(P_B\) from \(B\) even on failure keeps the selection independent of the reserved cross entries.
The enlarged output space uses only the diagonals and edges touching \(I\) and costs at most \(4g|I|\) additional dimensions.

For a remaining size \(m\sim N\), rescaling by \(\sqrt{N/m}\) gives variance \(1/m\).
The averaged tail at any fixed cutoff is bounded by \(N(N-1)/(m(m-1))\) times the original average at half the cutoff.
This is uniform in the independently chosen reserve.
The exterior estimate holds simultaneously for all allowed starting sets and its recurrence constants are uniform in the fixed fraction.
Successive sufficiently late size intervals thus allow the stated decreasing fractions and size constraints without inspecting the level or the reserved cross entries.

For \(h=y-Tz\), write \(A_1h=A_1y-A_2Tz-(A_1-A_2)Tz\).
The term from the reserve columns of \(A_1h\) is exponentially small by avoidance of \(F\).
The columns from \(I\) land in the enlarged space.
After multiplication by \(S^{-1}\), (6) puts the remaining outputs in the prescribed space and on the starting set up to exponential error.
The unbounded diagonal terms are supported there as well.
The exterior tail after removing at most \(r_n\) further sites is exponentially small by (1).
The polynomial loss in F0411 (5) preserves a fixed positive exponent, proving (7) without using \(F\) in the construction.

The discarded component of \((y,Tz)\) has norm \(\|\pi_{(I\cup T_0)^c}h\|/\sqrt2\).
Projection retains norm at least \(1-o(1)\), and the operator norm loss is subexponential.
The real isometry of retained coordinates intertwines exchange, so the off-diagonal transpose relation of (5) survives compression.
For \(\tau=-1\), invertible skew \(S\) requires even \(q\), giving even dimension regardless of the added sites.

### The tests at earlier restrictions

Along a further subsequence the diagonal condition holds almost surely.
The two copies together have the upper-tail bound F0394 v4 (6) by singular restriction, transposition and the bounded shifts.
At dimension \(v\le2n\) the R1 inverse rank comparison applies to the compressed Hermitian inputs, even though the copies are dependent.
For each space fixed across levels, F0394 v4 (8) uses exactly \(mv\) eigenvalue centers with \(m\) the realization's output size.
Their total disk \(L^2\) cost divided by \(n\) is \(O(v/n)\).
The positive terms divided by \(n\) have one pathwise bound uniform in the space and vanish for \(v\le\eta n\) in the iterated limit.
The bounded output change adds at most \(O(v/n)\) to the normalized loss.
Conditional Markov estimates capped at one therefore give tightness with the same bound for every fixed deletion count \(u\), as required by the supremum after the limsup in F0410 (1).
The small-space estimate follows by the same truncation and bounded convergence after taking the pathwise limsup.
These bounds use the joint law before intersecting with the failure event.

For the untransformed monic compression, the ordinary plus block differs from the first tuple by half the difference with negative sign, and the ordinary rows of the retained minus columns use half the difference with positive sign.
The adjoint uses the corresponding adjoint difference with \(S^{-*}\) on the input.
Thus (6) and the enlargement at \(I\) give F0411 (1) for both operators with zero auxiliary arrays.
Outside \(T_0\) the bounded diagonal drift has total squared norm \(o(n)\) in probability by (D-trunc).
The prescribed space and coefficients are fixed independently of the ordinary edges, whereas \(T_0\) may depend on them.
The smaller test spaces retain all additional coordinates and depend on the arrays and reserve alone.
Their dimensions are at most \(2\theta |O_u|+o(n)\), giving F0411 (2) from the small-space estimate.
The bounded transformation in (8) preserves both spread tests.
With \(k=|O|\), the residual threshold \(e^{-2ak}\) is at most \(e^{-2a(k-u)}\), while the visibility threshold \(e^{-a(k-u)}\) is at least \(e^{-ak}\).
The exceptional list budget only decreases and halving the visible fraction absorbs the fixed deletion, including for the empty list.

### Restoring the reserve

For every fixed \(u\) and \(h\in\{1,2,2q\}\), eventually \(u+h\le l_n\).
The preliminary freezing fixes all extra coordinate choices and the common eligible set.
Removing \(T_0\) and the \(o(k)\) exceptions in each of the finitely many rows and colors leaves \(k-o(k)\) old sites.
Freezing all entries except the eligible edges then fixes the old restriction.
No eligibility decision uses avoidance, the witnesses or the success event.
The remaining unordered edges thus have their original independent laws, with reflection if the row order reverses.
After scaling by \(\sqrt{N/k}\) their second moments are \(1/k\), and increasing the cutoff as stated preserves the uniform tail estimate.

Only plus coordinates occur at either end of each fresh edge.
Its row and reflected column have the same channel coefficient \(\sqrt{k/N}\,G^{-1}K_j\), with both joint margins uniform by irreducibility, compactness and (4).
The median corrections are frozen, and avoidance makes the total replacement error at most \(O(\sqrt n\,e^{-bn/2})\) for fixed \(h\).
The offsets and the new principal block are frozen functions with subexponential norm outside vanishing probability by the input and median bounds.
This gives F0410 (3)–(5) before conditioning on any success, with the approximation required only on the indicated event.
The restrictions are nested and \(k/n\to1\).
The two transpose conclusions of F0410 at \(u=0\) therefore contradict (9) on an event of probability bounded below.

### Source scope

The new steps use the project results at the interfaces below and elementary finite-dimensional and probability estimates.
I found no unresolved substantive source use or attribution in the candidate.
I did not repeat the external proof audits underlying the accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0413_v1.md#statement) | All array, level, sign, coefficient, restriction, witness and subsequence quantifiers in (1)–(2). |
| [Finding](#finding) | [Channel choice](../../claims/Yin_C_F0413_v1.md#canonical) | Defect application, uniform gap, measurable choice, transpose averaging and rescaling. |
| [Finding](#finding) | [Two tuples](../../claims/Yin_C_F0413_v1.md#copies) | Both identities in (5), output range, adjoint signs and restrictions in (6). |
| [Finding](#finding) | [Reserve](../../claims/Yin_C_F0413_v1.md#reserve) | Avoidance, independent selection of doubled sites and the single-vector estimate (7). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0413_v1.md#double) | Retained norm, projected residual, exchange, transpose and skew parity in (8)–(9). |
| [Finding](#finding) | [Tests](../../claims/Yin_C_F0413_v1.md#bounds) | Uniform logarithmic bounds, small spaces, both spread tests and fixed deletions. |
| [Finding](#finding) | [Restored edges](../../claims/Yin_C_F0413_v1.md#fresh) | Conditional product laws, common positions, offsets, approximation and final contradiction. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, reflection, scaling and both truncation conditions. |
| [Finding](#finding) | [R1 blocks](../../claims/Yin_C_F0406_v1.md#statement) | Monic block setup and convergence in probability of the diagonal log averages. |
| [Finding](#finding) | [Prefixes](../../claims/Yin_C_F0406_v1.md#prefix) | Rescaling, subsequences and Markov estimates in the level. |
| [Finding](#finding) | [Good sites](../../claims/Yin_C_F0406_v1.md#selection) | First line of (4) for all active colors outside uniformly negligible row exceptions. |
| [Finding](#finding) | [Positive tails](../../claims/Yin_C_F0394_v4.md#proof) | Equation (6), direct sums, rank bounds and restrictions to physical subspaces. |
| [Finding](#finding) | [Characteristic polynomial](../../claims/Yin_C_F0394_v4.md#compression) | Compact margins and (8) for the same Hermitian compression at every level. |
| [Finding](#finding) | [Inverse growth](../../claims/Yin_C_F0394_v2.md#growth) | Dimension-independent Hermitian norm and rank comparisons for the R1 pivot. |
| [Finding](#finding) | [Defects](../../claims/Yin_C_F0412_v1.md#statement) | Hypotheses, uniform estimates (3), exceptional sites, common range and restriction. |
| [Finding](#finding) | [Median edges](../../claims/Yin_C_F0412_v1.md#matching) | Original scaling, deterministic medians and the exceptional edge test. |
| [Finding](#finding) | [Real shifts](../../claims/Yin_C_F0412_v1.md#shift) | Deterministic vanishing bounds and dependence only on diagonal data. |
| [Finding](#finding) | [Exterior](../../claims/Yin_C_F0411_v1.md#exterior) | Simultaneous starting sets and the inputs to the measurable choice. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0411_v1.md#recurrence) | Equation (5) for one vector, uniform polynomial loss and allowed errors. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_F0411_v1.md#statement) | Both output formulas, additional dimensions, common small compression and list quantifiers. |
| [Finding](#finding) | [Output change](../../claims/Yin_C_F0411_v1.md#transform) | Bounded channel transformation and exchange on both sides. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0410_v1.md#statement) | All event, restriction, tightness, spread and conditional border hypotheses and both cases of (7). |

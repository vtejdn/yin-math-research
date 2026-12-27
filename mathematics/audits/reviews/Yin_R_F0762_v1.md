---
author: Yin
---

# Recovery from observations on almost all sites in the two orientations

## Finding

At 2026-12-27T13:27 UTC an isolated Codex reviewer for Yin checked the [candidate of 2026-12-27T13:22](../../claims/Yin_C_F0758_v1.md#decision-paired-sites-candidate) in full.
The reviewer had no part in development and received the fixed candidate, its specified mathematical inputs and the review remit without proposer discussion, prior findings or author defenses.
The review worked back from (22) and checked the argument forward, including the applicability of the cited results where their original final conclusions have stronger hypotheses.

The argument **establishes the implication from (9) to (22)** in probability at a prescribed regular level, including the fixed allowance for missing observations, the two force conventions and the linear error bound.
For each admissible witness the exceptional roots in \(J_0\) number \(o(n)\).
At a remaining root the two bounds hold for every site of \(O\) and every product within the fixed expression bounds.
I find no outstanding mathematical gap or further condition for this Claim.
Recovery of a specified direction by actual changes and the limit in the broader Task remain outside this finding.

The fixed project inputs below supply the substantive results used, with the restrictions and extensions checked here.
I found no missing direct source for the candidate.
I did not re-audit all earlier proofs or their underlying literature.

### The two individual systems

The stable ideal contains identity on each side.
The lift from diagonal factors is invertible modulo a strictly triangular ideal, so multiplicities and extensions do not obstruct it.
In the amplified algebra the normalized drift is an auxiliary unit minus normalized noises.
Splitting off the first or last noise gives the two spans before (9).
In particular the dual system has jointly injective noises even without the observation.
On block rows the substitution sends the terminal rows to the input rows by right multiplication by the original substitution.
Thus the normalized row orbit of \(t\), starting with identity, spans the full input row space.
These properties persist on the regular compacts and hold also on the first side.

For a row \(\ell\) on the first stack the list \(C\mapsto\ell Cx_i\) solves the corresponding numerical dual equations with the same allowed site spaces.
This gives a direct check on using the individual estimate of F0683 outside its later single-type argument.
On a fixed positive observed fraction take the observed and unobserved classes in F0700.
Each input plane has at least its dimension in its own output by substitution.
A nonzero observed plane in the observation kernel has strict gain, since equality would give an invariant amplified plane annihilated by the cyclic row.
If only the unobserved plane is nonzero, its noise contributes to the other class.
The exterior argument therefore applies with the full dual input norm, including on constant noisy layers.
Applying this estimate to \(\ell=\rho C\) first for annihilators of \(S_x\) and then for extensions of its dual coordinate rows verifies the multiplier bound without any conditioning of the chosen basis.
The same estimates give the fresh-column counts on each small source cell by taking the observed fraction below the cell fraction and using the first noise span.

### Restricting observations and transporting the equations

For localization choose the tall rectangle fraction \(\xi\) first.
Use the vector test on \(\ker t\) with the detected site fraction fixed in terms of \(\xi\).
This permits a fixed bound on \((|H|+|J_0^c|)/n\) before the proposed positive rank loss \(\delta n\) is chosen.
Indeed a positive multiple of \(n\) site blocks of an isometry with Hilbert–Schmidt norms bounded below would give, by a Gaussian combination, a positive fraction above a fixed threshold with positive probability.
The fraction can be fixed independently of the threshold by the second and fourth moments.
The expected squared residual on the complement remains \(o(n)\) after projection into \(\ker t\) there, since one can exclude the high input directions on the restricted array.
If \(\ker t=0\) the observation already gives the needed small norm on that complement.

Enlarging \(H\cup J_0^c\) by the remaining large blocks leaves a support of size at most \(\xi n\) carrying all but \(o(n)\) squared mass.
The stacked noise images there have bounded operator norm and squared mass at least a constant times \(\delta n\).
The rectangle permits a discarded rank fraction sufficiently small relative to \(\delta\) at this same \(\xi\).
Deleting high output directions on the complement costs \(o(n)\) further dimensions.
The rectangle hence forces order \(n\) squared mass against an \(o(n)\) residual and exterior contribution.
This proves the restricted localization with \(\eta_0\) independent of the rank accuracy.

In the first transfer the projected-away space on \(J_0\) lies in the restricted observed inverse range plus the repair, omitted, sparse and supplementary ranges and \(Z_0\).
The added dimension is sublinear because restricting the observation removes no extra equations on the unobserved rows.
For a fixed menu remove its exposed centers from the fresh rectangle.
The projection uses only old data, and the restriction and the choice of a prediction add at most an exponential count at each fixed tolerance.
For an old system with \(r\) equations dropped per fresh row in \(I\), the variable count is at most \(r|I|+O(|J_1|)+o(n)\) with \(J_1\) the fresh columns.
A positive singular fraction would impose a positive multiple of \(n\) independent further equations.
The resulting deficit times \(\log L\) in the interpolation count pays the fixed exponential cost by taking degree \(L\) large before making the fresh column fraction small.

For \(M=\|s^a\|>\theta e^{4096h}\), the threshold \(u_0=(\theta/M)e^{1024h}\) gives a correction costing at most \(n^{O(1)}e^{-1024h}\) in abstract source coordinates.
The actual variations have zero fresh inputs and their outputs are the designated directions with these small coefficients.
Their absolute sizes never enter interpolation.
The restricted localization suffices for the subset comparison and for the Schur lift since its inverse factor is tight in singular values.
Above \(1/n\) the filter costs at most \(n\) and misses identity by at most \(n^2u_0\).
Below that cutoff only rank is charged.
The filter uses the restriction on both sides and no longer needs the prediction.
The disjoint rectangle recovers the requisite lower singular count directly from the noises, even on entirely unobserved rows.
The loss \(e^{8h}n^{O(1)}\) consequently still yields an absolute bound linear in \(\theta\) after restoring \(M\).
The small-\(M\) zero choice has the announced precision.
Subtracting the two right actions leaves zero restricted observation up to this precision.
On each cell localized inversion first controls the diagonal output difference, then inversion of the full equation controls the input difference.
This verifies (11) also for mixtures of zero and nonzero choices.

### Common forms and the maps between sites

Every nonzero difference on one edge has precisely the signed phase ratio in (12).
The validation with unrestricted weights is homogeneous, and its unsigned version requires no closeness to a constant phase.
F0756 applies to the whole fixed matrix of values on basis pairs.
This gives a common form on both ends of each letter at absolute precision.
The two noise spans reconstruct the maps from those values using bounded right inverses.
Errors on exceptional sites cost rank even after multiplication on either side by one letter.

With \(d=d(C,T)\), the noise contribution in the full intertwining difference is \(F(d)\), so the drift difference in the order \(v-u\) is the diagonal fitted to \(F(d)\).
The fit gives \(P d\) small and the diagonal \(\sum_j(\sigma_j-1)h_j(i)c_j(i)d_j\) up to the stated errors.
The shift in \(v-u\) contributes exactly the opposite sum.
There is no inversion of \(P\).
For the deterministic exceptional set, the half-maximal volume bases of bounded truncations each require at most \(k r\) removed sites.
At fixed size a subsequence with the same removed set covers all finite coefficient choices, and scaling gives the same set at every tolerance.

For \(N_{j,ik}\) the second component cancels the phase at \(k\) and supplies that at \(i\).
For \(\Gamma_{b,ik}\) it gives row \(b\) of \(P d\) up to bounded multiples of the errors.
On reversal the second part of \(\sum_j P_{bj}h_j(k)^{-1}N_{j,ki}\) is exactly the second part of \(\Gamma_{b,ki}\).
The common row sign therefore gives the stated flip.
The functional in (17) annihilates the kernel of \(P\) by (4), also when \(\omega_j=0\).
The shifted drift is fixed by algebraic transpose and exchange even for complex shifts.
The flipped substitution differs by a bounded combination of local noises, and the ratio and its inverse are uniformly bounded, giving the bounded polynomial expression for the reversed inverse.
In the bilinear identity one inserts the plus inverse on the auxiliary column and the minus inverse on the auxiliary row.
Selecting a column and a row yields the same block indices on both sides.
Moving successive factors thus uses only bounded channel maps.
Finally the correction in (19) contributes \((E_j)_{ik}/h_j(k)\) on \(B_j\), which changes the second coefficient of the shifted letter to \(\sigma_j(W_j-C_j)^{\mathsf T}_{ik}\).
Restoring both drifts gives the physical pencil, with the low rank term retained.

### Recovering all sites and the sparse parts

The exact profiles put the errors of (10)–(11) used in (20) in fixed-dimensional linear families.
The unrestricted coefficients are allowed in F0683.
Deleting columns in the deterministic erasure costs only omitted ranges on \(O\), with the specified phase multipliers, and a diagonal error on these columns restricts to zero.
Thus the projected estimates still act on inputs from \(O_0\).
For each \(k,j\), applying the terminal conversion to \(V_j^+s\) gives \((T_k A_j)\cdot s\).
The measured first equation, the multiplier bound and the polynomial letter norm therefore bound the coordinates of \((f_i^+)^{[T_k]}\).
The first sparse projection test separates those coordinates by a bounded linear map on the site index.
The zero-sparse case needs no such splitting.
Applying (11) to the bounded coordinate lists and using \(\sum_kQ_kT_k=I\) gives (20).
Extending the terminal conversion from its common domain by one projection leaves each translated column in the enlarged space, regardless of the norms of its coefficients.

The error in \(tw\) on the good observed rows is measured modulo \(\operatorname{diag}(\bar p_i)Z_0\).
After deleting the exposed centers and sparse or translated coordinate sites there remain enough observations to select half the sites.
The preceding two-class gain and joint noise injectivity justify the augmented observation in F0716.
This gives smallness outside a fixed small fraction.
On the original \(O\) the exterior recurrence uses (20) without any prediction and restores all discarded sites of \(O\).
Its factors \(1+O(\log n)/l\) cost at most \(e^{O((\log n)^2)}\).
Projecting the sparse sum off the translations loses at most a fixed factor by the second projection test.
This proves (21).
For (22) the input product moves from \(l\) to \(r\) with coefficients of \(s_l\) bounded by one.
For the force product the resulting plus evaluation is
\(\sum_k f^+_{{\rm sp},l}(T^+_{rl} Q_k T_k)=f^+_{{\rm sp},l}(T^+_{rl})\).
Only the already controlled coordinates multiply the error at the root.
If \(S_x=0\), the measured first force and both its separated components vanish and the second estimate follows from the same recovery.

### Choices and exposure

The first ordinary construction precedes the deterministic rank schedules.
It can use the sublinear Gaussian widths since the denominator nullity estimate requires only free injectivity and the array hypotheses.
At each stage the masked probes vanish on that stage's reserved rows.
On the full exterior range the copied-row estimate pays for the \(2^n\) possible indicator masks by increasing the copy count before shrinking the upper fraction.
The cap and projected row estimates likewise allow fixed exponential list sizes, counting common input failures once.
Consequently the mask of \(O_1\) need not be known in the first preparation.
The second reserve can contain the first by delaying the second stages.
The first omissions are covered by the simultaneous support tests and are determined from the earlier reserve and auxiliary data.
The rank schedule for (14) is independent of the size of the subsequent omissions.

In the exterior trial the marked letter is tested with the other colors exposed.
Marginal domination costs \(O(n/b_n)\) for either candidate, so a summed failure probability \(o(n)\) loses \(o(n^2)\) pairs in probability.
The internal single-letter test permits even the \(O(n)\) domination there.
After the marks on discarded edges and edges meeting the reserves or omissions are revealed, the remaining candidates pass in both states.
The endpoint and availability decisions thus use no retained mark.
This uses marginal estimates on original members and separate conditional sampling given actual entries, with no conditioning of a fresh rectangle on successful observations or changes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C F0758 v1 statement](../../claims/Yin_C_F0758_v1.md#statement) | Exact hypotheses and endpoint conclusion at the prescribed level. |
| [Finding](#finding) | [C F0758 v1 transport](../../claims/Yin_C_F0758_v1.md#transport) | Observation (9), force restrictions, algebra and precision of (10)–(11). |
| [Finding](#finding) | [C F0758 v1 argument](../../claims/Yin_C_F0758_v1.md#argument) | Restricted localization, source and input transfers, and right actions. |
| [Finding](#finding) | [C F0758 v1 forms](../../claims/Yin_C_F0758_v1.md#forms) | Validation, profile replacement, joint diagonal comparison and regular sites. |
| [Finding](#finding) | [C F0758 v1 paths](../../claims/Yin_C_F0758_v1.md#paths) | Shifts, flip, bounded composition, (17)–(19) and residual rank. |
| [Finding](#finding) | [C F0758 v1 full](../../claims/Yin_C_F0758_v1.md#full) | Transformed forcing and recovery of both estimates for every retained site. |
| [Finding](#finding) | [C F0758 v1 regular](../../claims/Yin_C_F0758_v1.md#regular) | Rank schedules, probes, availability, incident records and exposure. |
| [Finding](#finding) | [T F0012 v4 axis-b-operators](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational evaluation setting only. |
| [Finding](#finding) | [C F0722 v1 statement](../../claims/Yin_C_F0722_v1.md#statement) | Affine realization, free injectivity and noisy flags only. |
| [Finding](#finding) | [C F0756 v1 gauges](../../claims/Yin_C_F0756_v1.md#gauges) | Choice of signs and phases and the absolute matrix estimate (8). |
| [Finding](#finding) | [C F0756 v1 statement](../../claims/Yin_C_F0756_v1.md#statement) | Joint fit (2), decomposition (3), threshold and change bounds (4). |
| [Finding](#finding) | [C F0653 v1 signed](../../claims/Yin_C_F0653_v1.md#signed) | Three-group coordinates with opposite flags and arbitrary signs. |
| [Finding](#finding) | [C F0688 v1 algebra](../../claims/Yin_C_F0688_v1.md#algebra) | Individual channel spaces and their amplified products. |
| [Finding](#finding) | [C F0643 v1 actions](../../claims/Yin_C_F0643_v1.md#actions) | Identity in the stable ideal for noisy strict layers. |
| [Finding](#finding) | [C F0683 v1 regular](../../claims/Yin_C_F0683_v1.md#regular) | Noise spans, dual substitution and cyclic row. |
| [Finding](#finding) | [C F0683 v1 transport](../../claims/Yin_C_F0683_v1.md#transport) | Individual counts, basis coordinates and transfer of right multiplication. |
| [Finding](#finding) | [C F0671 v1 transport](../../claims/Yin_C_F0671_v1.md#transport) | Absolute precision through interpolation, filter and disjoint cuts. |
| [Finding](#finding) | [C F0755 v1 menu](../../claims/Yin_C_F0755_v1.md#menu) | Prescribed prediction spaces, exposed centers and menu size. |
| [Finding](#finding) | [C F0631 v1 transport](../../claims/Yin_C_F0631_v1.md#transport) | Old system, projected source variation and subset comparison. |
| [Finding](#finding) | [C F0631 v1 observability](../../claims/Yin_C_F0631_v1.md#observability) | Repaired inverses and localization on small cells. |
| [Finding](#finding) | [C F0495 v1 omissions](../../claims/Yin_C_F0495_v1.md#omissions) | Vector estimate with erased row and column sets. |
| [Finding](#finding) | [C F0583 v1 source](../../claims/Yin_C_F0583_v1.md#source) | Uniform tall rectangle for the enlarged support. |
| [Finding](#finding) | [C F0670 v1 transport](../../claims/Yin_C_F0670_v1.md#transport) | Variation of abstract sources in actual solution lists. |
| [Finding](#finding) | [C F0631 v1 inputs](../../claims/Yin_C_F0631_v1.md#inputs) | Schur lift, fresh rectangle and assembly on the full array. |
| [Finding](#finding) | [C F0671 v1 validation](../../claims/Yin_C_F0671_v1.md#validation) | Arbitrary weights and absolute validation threshold. |
| [Finding](#finding) | [C F0674 v1 sites](../../claims/Yin_C_F0674_v1.md#sites) | Validation before phase alignment. |
| [Finding](#finding) | [C F0653 v1 flip](../../claims/Yin_C_F0653_v1.md#flip) | Change of substitution and channel memberships. |
| [Finding](#finding) | [C F0707 v1 paths](../../claims/Yin_C_F0707_v1.md#paths) | Bounded reversal of inverse blocks. |
| [Finding](#finding) | [C F0683 v1 move](../../claims/Yin_C_F0683_v1.md#move) | Auxiliary row and column identity for the inverse. |
| [Finding](#finding) | [C F0683 v1 sites](../../claims/Yin_C_F0683_v1.md#sites) | Ordinary preparation, enlarged spaces, exterior recovery and exposed trial. |
| [Finding](#finding) | [C F0683 v1 thin](../../claims/Yin_C_F0683_v1.md#thin) | Projected error for arbitrary coefficients of fixed linear families. |
| [Finding](#finding) | [C F0683 v1 common-equation](../../claims/Yin_C_F0683_v1.md#common-equation) | Terminal maps, translated columns and sparse decomposition. |
| [Finding](#finding) | [C F0716 v1 rectangle](../../claims/Yin_C_F0716_v1.md#rectangle) | Observation modulo a prescribed space after exposing centers. |
| [Finding](#finding) | [C F0700 v1 statement](../../claims/Yin_C_F0700_v1.md#statement) | Two-class dimension condition and numerical vector estimate. |
| [Finding](#finding) | [C F0419 v1 exterior](../../claims/Yin_C_F0419_v1.md#exterior) | Two exterior ranges and reserve dependence. |
| [Finding](#finding) | [C F0419 v1 direction](../../claims/Yin_C_F0419_v1.md#direction) | Copied-row count with an extra mask union. |
| [Finding](#finding) | [C F0700 v1 cap](../../claims/Yin_C_F0700_v1.md#cap) | Choice of copy count and dimension allowance in the vector test. |
| [Finding](#finding) | [C F0623 v1 certificates](../../claims/Yin_C_F0623_v1.md#certificates) | Sublinear Gaussian width schedule for the denominator. |
| [Finding](#finding) | [C F0631 v1 fresh](../../claims/Yin_C_F0631_v1.md#fresh) | Marginal law and size of internal candidate changes. |

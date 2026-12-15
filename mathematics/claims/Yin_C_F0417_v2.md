---
author: Yin
---

# Ordinary elimination and the second singular value with arbitrary fixed drift

<a id="statement"></a>
## Strictly expanding diagonal blocks

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) with centered strict upper entries of second absolute moment \(1/N\), and let \(X_j\) be their zero-diagonal parts.
Use fixed channel size \(q\) and number of colors, and tuples
\[
         (D,B_1,\ldots,B_g)
\]
in a compact family satisfying [strict expansion](Yin_C_F0424_v1.md#statement) with at least one active noise coefficient in every tuple.
The tuples are part of the independent specifications in the tests below.
In the coefficients of the site-diagonal terms below \(V_i\) denotes the **added** diagonal block.
In particular \(D\) is allowed to be zero throughout.
The following extensions hold, keeping the other hypotheses, quantifiers, probability meanings and data restrictions of the indicated results.

1. The [ordinary elimination](Yin_C_F0416_v1.md#statement) including the two ranges of its [visibility estimate](Yin_C_F0416_v1.md#visibility), the joint spread with sources and the negative log tail from index \(l_q\) holds for
\[
           L=D\otimes1_{|I|}+\operatorname{diag}_{i\in I} V_i
                         +\sum_j B_j\otimes (X_j)_{I,I}-K .
\]
   Thus \(T_*\) and the site blocks are independent of the off-diagonal data, \(|T_*|=o_{\mathbb P}(N)\), and the added blocks off the initial set are bounded with negligible normalized squared sum in probability.
   Use the same revelation rule and both range conditions on \(K\), with no bound on its norm.
   This extends also to the [larger site construction and spread](Yin_C_F0419_v1.md#statement) for the uncorrected operator with added outputs, including its compatibility with the original restoration estimates.
2. For \(I=O=T^c\) the [second-index estimate](Yin_C_F0417_v1.md#statement) holds,
\[
       \lim_{b\to\infty}\limsup_N
            \mathbb P\left\{ N^{-1}\sum_{i\ge2}
                         (\log^-s_i(L)-b)^+>\epsilon\right\}=0
                                    \qquad(\epsilon>0),                 \tag{1}
\]
   with the \(s_i\) in increasing order.
   The bounded enlargement with identity multiplier, ordinary correction, deletion list and restoration estimates in that proof hold with this drift.
   For the [recorded enlargements and common-pair test](Yin_C_F0420_v1.md#statement) both conclusions hold with this drift in the ordinary operator in the [data specification](Yin_C_F0420_v1.md#data), including the even total dimension requirement for skew exclusion and the parity of the sum of the ordinary and vertical dimensions.
3. For the full pencil
\[
                     M=D\otimes1_N+\sum_j B_j\otimes W_j
\]
   assume (D-trunc) and the tuple independent of all entries, with the active set fixed and the active norms uniformly bounded below.
   The [relative frozen constraint count](Yin_C_F0409_v2.md#statement) holds with this pencil, including for its transpose and adjoint.
   For \(L\) its Schur complement on \(O\), assume \(T_*\) contains all sites with any diagonal magnitude above one, and \(M_{T,T}\) is invertible almost surely or outside vanishing probability.
   In (1) the sum may start at one under the additional test
\[
              \min_\sigma\left(d_N(\sigma)+
                 r((D,(B_j)_{j\ {\rm active}}),\sigma)\right)\ge c>0     \tag{2}
\]
   with probability tending to one, using the distances in [the two-sided site test](Yin_C_F0408_v2.md#statement).
   In using the elimination with fixed inactive letters one can keep all letters in the set and range constructions.

The tests may be used on subsequences.
We do not extend the earlier first-index test based on a skew channel multiplier to arbitrary odd total dimension.

<a id="flat"></a>
## Repeated channel columns

The [positive joint noise margins](Yin_C_F0424_v1.md#pairs) hold uniformly for both orientations, by compactness and nonvanishing of the noise tuple.
For the [rectangular estimate with added terms](Yin_C_F0411_v1.md#flat), replace \(Y\) in the residual (6) there by \(D Y\) in the drift term only.
We verify that the same lower bound (7) holds.

Use the covariance tiers and erasure test from [the repeated-copy argument](Yin_C_F0404_v1.md#flat).
At width \(d\), flatten a channel block to dimension \(p=qd\) and divide by \(\sqrt d\) as there.
If \(p=1\) the conclusion follows by normalization alone.
Otherwise at any proper leading \(h\)-plane \(E\) with next covariance eigenvalue at most \(1/(4pd)\), the equality \(\sum_{i\notin F}Y_i^*Y_i=1_d\) gives
\[
                    \sum_{Y\in\mathcal B_E}\|Yv\|^2\ge1/(2d)
                                            \quad(\|v\|=1)
\]
for an orthonormal basis of the plane.
Indeed the covariance is bounded above by \(\pi_E+1_p/(4pd)\) and the evaluation map at \(v\) has norm at most one.
The [amplified expansion bound](Yin_C_F0424_v1.md#amplification) now gives a fixed positive lower bound on the \((h+1)\)-st decreasing eigenvalue of
\[
              \mathcal D\pi_E\mathcal D^*
                   +\sum_j\mathcal B_j\pi_E\mathcal B_j^*
\]
for left multiplications by the drift and the noise coefficients.
Choose the tier nets within this closed set of planes.

The [unamplified old projection](Yin_C_F0399_v1.md#flat) already allows general drift.
At the amplified tier, apply it with the last displayed margin.
The projection kills the full image of \(E\) on the old sites and the high input singular directions, as well as the erased rows, the images of unrestricted columns and the added output spaces in the rectangular estimate.
For clarity, the trace from the drift on \(E\) is bounded by a fixed multiple of the noise trace because after projection
\[
   P(\mathcal D\pi_E\otimes1)
                   =-\sum_j P(\mathcal B_j\pi_E\otimes X_{j,{\rm old}}).
\]
In the sum replace the old inputs by their parts up to singular value three, since the removed left spaces include the high parts in all channels.
Taking squared Hilbert–Schmidt norms bounds the drift contribution by \(9g\) times the sum of the squared norms of \(P(\mathcal B_j\pi_E\otimes1)\).
The total rank removed is at most \(h\) times the number of old sites plus less than half that number for sufficiently small erasure and cross fractions.
The margin therefore gives the same positive linear lower bound on noise trace as in that proof.
Neither this argument nor the [cross-row comparison](Yin_C_F0399_v1.md#cross) uses an inverse of \(D\).
The projected old norm uses only bounded \(D\), and the independent cross rows contain no drift.
The Gaussian estimate with full real covariances, mesh choices and erasures thus have the same costs, with fixed constants adjusted by the uniform bounds.
This proves the rectangular estimate for every fixed cap, with the erasure fraction and lower bound independent of that cap.
It applies also to the adjoint tuple by duality.

For the [extended rectangular test](Yin_C_F0419_v1.md#frames) one removes the further old column ranges and their conjugates multiplied by the listed diagonal unitaries, retaining the same erasure of the recorded endpoints.
They are known on the old rows for each fixed choice of erased and eliminated sites with cross group outside the erasures.
The extra rank is \(o(N)\) and the extra number of choices is \(\exp(o(N))\), exactly as there.
The margin and covariance argument just given absorb these costs.

<a id="spread"></a>
## Ordinary spread, counts and the enlarged matrix

We specify how the proofs transfer beyond the rectangular estimate.
The [choice of sites](Yin_C_F0416_v1.md#choice) and the [version with additional directions](Yin_C_F0419_v1.md#exterior) use only off-diagonal input inequalities and the prescribed lists.
No drift enters and the [compatibility with the original selection](Yin_C_F0419_v1.md#compatibility) is preserved.
For the [visibility recurrence](Yin_C_F0416_v1.md#visibility) use the same stacked inputs \(B_j Z_i\) and represent the ordinary correction by the additional input coordinates on \(T\).
Their ordinary stacked norms above and below are controlled by the uniform joint bounds.
The exterior output on the tested rows equals the residual minus \((D+V_i)Z_i\) in each block, bounded in squared norm by a fixed multiple of the exterior squared mass plus the squared error.
This gives (7)–(9) there with changed constants and the same dependencies on the two fractions.
The Gaussian selection yielding (10) uses the other joint margin and the width-one rectangular test just proved, with \(V_i\) negligible on capped retained sites.
For [joint spread](Yin_C_F0416_v1.md#joint), and for the [extended frames](Yin_C_F0419_v1.md#frames), the same exterior bound after multiplying on the right by the inverse Gram square root gives the same exchange inequality for the site cap.
The width-\(d\) rectangular estimate then applies with drift \(D\) and the permitted output terms.
This proves both spread statements, also for the adjoint by the two joint margins.

In the [deletion count](Yin_C_F0416_v1.md#deletion) the new row tested on old columns has exactly the same random coefficients and frozen offsets as before.
The drift acts only at that site's own column.
The projection for the old rows and the low-space argument use the actual old matrix and the visibility estimate, so the same proof gives the tail from \(l_q\).
For the [bounded enlargement](Yin_C_F0417_v1.md#border) take the identity multiplier.
The construction depends only on the correction and represents \(L\) as the same Schur complement.
In [correcting the singular vectors](Yin_C_F0417_v1.md#adjust) the ordinary part before the correction still has polynomial norm outside negligible events, by bounded drift and diagonals and the second moments of the off-diagonal entries.
Thus the correction is still linear in the residual with a polynomial cost and preserves the ordinary inverse-polynomial lower norm.
All range conditions, including for a bounded number of deleted sites, are unchanged.

Use the [restoration list and count reduction](Yin_C_F0417_v1.md#restore).
The bounded drift appears only in the frozen internal block, and the [restoration hypotheses](Yin_C_F0410_v1.md#statement) use both noise margins without a drift condition.
The good rows, conditional entry laws and the offsets keep the indicated bounds.
The initial count at the fixed positive exponent at each required prefix is at most \(l_q-1\) outside vanishing probability by the tail just proved and the enlargement comparison.
Hence the same common gap selection and one-site steps give count at most \(q\), followed by the paired restoration with \(2q\) sites giving the second-index bound at every fixed prefix.
By lifting and the tail from \(l_q\) this proves (1).
In this application only the second-index part of the restoration proof is used.

<a id="records"></a>
## Sparse records and graph extension

For the [recorded enlargement](Yin_C_F0420_v1.md#spread) first remove the unrestricted exponentially small error as there.
The norm and prefix estimates use bounded drift, the same singular bounds on the extra columns and rows after erasing a bounded number of sites, and the extended spread just proved.
In the adjoint equation the bounded invertible output change is absorbed in the ordinary vector as there.
All remaining permitted outputs stay in the channel extension of the listed physical space, also under this channel change.
The [conditioning argument](Yin_C_F0420_v1.md#restore) uses default records only to form the old data independently of the fresh incident edges.
Neither the good permutation test nor this use of default records changes with the drift.
The restored random coefficients are \(C B_j\) with positive joint margins by bounded invertibility of the channel multiplier \(C\).
The internal block is frozen.
The separate count argument there uses the dual joint margin to choose a color for each output direction, followed by the same linear and pair tests.
It therefore proves the second-index assertion and both transpose tests with the same parity requirement on the total dimension.
The [isotropic extension](Yin_C_F0420_v1.md#extension) and its [bounded border](Yin_C_F0420_v1.md#relation) then give the common-pair conclusion unchanged.
In those steps the ordinary operator enters through its sign, subexponential norm and the preceding enlargement tests.
The necessary skew parity is \(q|O|+h_0\) odd for vertical dimension \(h_0\).

<a id="frozen"></a>
## Frozen constraints on the original pencil

In the [selection of a cross group](Yin_C_F0409_v1.md#test) the zero-diagonal input estimates are independent of the coefficients.
Projection of the old part still has bounded norm once the high spaces and the sites with large diagonals are removed, by boundedness of \(D\).
The projection kills the full image under the actual old operator of the prescribed constraint subspace.
The dimension cost is the same.
The [exponential comparison](Yin_C_F0409_v1.md#comparison) needs only the adjoint joint margin for its lower complex covariance bound, since no drift appears on the cross edges.
For the transpose and adjoint use the corresponding joint margins.
The [relative filter](Yin_C_F0409_v2.md#filter) discretizes only the testing families, not the operator \(M\), and uses the preceding estimates with the same rank and residual tolerances.
It follows that all the conclusions and parameter choices of [the relative count](Yin_C_F0409_v2.md#statement) hold.

<a id="signed"></a>
## The first index in the absence of compatible signs

Suppose the first negative log divided by \(N\) fails to vanish in probability under (2).
Repeat the [signed test after elimination](Yin_C_F0417_v1.md#signed) through the construction of the site prediction.
To make explicit the hypotheses in that argument, a small first singular value lifts to the bounded enlargement, whose second value at each required prefix has the lower bound \(e^{-o(N)}\) in probability by the preceding argument.
The conditional two-site experiment uses only the two joint noise margins, offsets and the joint spread with sources.
Thus on an extracted sequence of frozen data of positive conditional failure probability the old first value is exponentially small and the [probe conclusion](Yin_C_F0407_v1.md#statement) at count one applies with the same offsets as in [the paired experiment](Yin_C_F0410_v1.md#pair).
The enlarged bottom vectors can again be corrected on the ordinary coordinates and extended through the eliminated block to give the original two residuals with polynomial cost.
No norm of the extension is used.

For the original old equations the two separate normalizations and the cap in the signed test use the transferred exterior recurrence and the bounded site drift.
The width-one rectangular result above supplies both covariance margins independently of that cap.
The probe covariance computation is unchanged, since the probes involve \(B_j,B_j^{\mathsf T}\) alone and both joint margins hold.
It gives on the capped sites the prediction \(u_i=T_i(G)v_i\) up to an error tending to zero in total squared norm, with
\[
     T_i(G)=\left(\sum_j B_j^*B_j\right)^{-1}
                          \sum_j\bar\rho_{ai,j} B_j^* G B_j^{\mathsf T}.
\]
Here \(a\) is the first restored site and \(\rho_{ai,j}=N\mathbb E[(W_j)_{ai}^2]\).
As in that computation the bounded parameter \(G\) is the upper right covariance block times the inverse lower right block.
The covariance comparison for \(q+1\) independent columns forces the prediction error to vanish because a positive \((q+1)\)-st eigenvalue would supply a basis of that size with positive probability at the fixed cap.
The omitted \(o(N)\) positions cost vanishing covariance at every fixed cap.

Impose the new [two-sided site test](Yin_C_F0408_v2.md#statement) in the old data for this uniformly bounded Lipschitz family on a fixed parameter ball.
The old sites are a deterministic restriction, so this unconditioned high probability test can be imposed in the frozen selection.
Rescale the \(n=N-2\) old inputs to second moments \(1/n\) by the real factor \(\sqrt{N/n}\), multiplying all noise coefficients by the reciprocal and leaving \(D\) fixed.
This preserves strict expansion and uniform margins, as well as the hypotheses on the array.
The family \(T_i\) is unchanged.
Omitting two sites changes each physical distance by \(O(1/N)\) by restriction and extension of phases.
The real scaling changes \(r\) uniformly by \(O(1/N)\) on the normalized pairs.
Use accuracy \(c/2\) in the site test, then a sufficiently small fixed erasure fraction for the two normalizations and finally its fixed cap.
The normalized residuals still tend to zero because the normalizations cost at most \(e^{o(N)}\).
Thus the site test contradicts (2).
This proves the assertion at index one.

## Current assessment

[Selected decision](#decision-strict-reviewed)

## Assessment history

### Decision strict-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:42 |
| status | open |
| reason | Amplified expansion replaces the invariant-subspace argument. The restored random rows use only the two noise margins and the drift enters their frozen blocks. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict blocks](#statement) | Ordinary spread, negative tails, relative constraints, recorded borders and the first-index criterion. |
| argument | [Rectangular estimates](#flat) | Full proof starting with the margin for the repeated-column covariance. |
| support | [Ordinary elimination](#spread) | Both exterior ranges, fixed widths, singular counts and restoration. |
| support | [Recorded enlargement](#records) | Revelation requirements and total parity. |
| support | [Frozen constraints](#frozen) | Projection norms, covariance and the relative filter. |
| support | [First index](#signed) | Old equations and the signed coefficient test. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry model, centering, second moments and truncations. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Strict dimension condition on both sides. |
| dependency | [Ordinary elimination](Yin_C_F0416_v1.md#statement) | Revelation, diagonal and range conditions and the conclusions being extended. |
| dependency | [Visibility estimate](Yin_C_F0416_v1.md#visibility) | Recurrence, visibility and dependence on the two fractions. |
| dependency | [Larger site construction and spread](Yin_C_F0419_v1.md#statement) | Specification lists, physical outputs, sources and conjugations. |
| dependency | [Second-index estimate](Yin_C_F0417_v1.md#statement) | Second-index conclusion and the Schur setting. |
| dependency | [Recorded enlargements and common-pair test](Yin_C_F0420_v1.md#statement) | Two singular tests, transpose conditions and graph conclusion. |
| dependency | [Data specification](Yin_C_F0420_v1.md#data) | Allowed records, conjugation and norm bounds. |
| dependency | [Relative frozen constraint count](Yin_C_F0409_v2.md#statement) | All quantifiers in the relative count. |
| dependency | [The two-sided site test](Yin_C_F0408_v2.md#statement) | Distances and conclusion for different site maps on the two sides. |
| dependency | [Positive joint noise margins](Yin_C_F0424_v1.md#pairs) | Trivial joint kernels and compact bounds. |
| dependency | [Rectangular estimate with added terms](Yin_C_F0411_v1.md#flat) | Added translates, sources and capped repeated columns. |
| dependency | [The repeated-copy argument](Yin_C_F0404_v1.md#flat) | Leading covariance plane and its right kernel margin. |
| dependency | [Amplified expansion bound](Yin_C_F0424_v1.md#amplification) | Uniform rank gain including the drift. |
| dependency | [Unamplified old projection](Yin_C_F0399_v1.md#flat) | Projected trace inequality with arbitrary drift. |
| dependency | [Cross-row comparison](Yin_C_F0399_v1.md#cross) | Real covariance, independent Gaussian comparison and nets. |
| dependency | [Extended rectangular test](Yin_C_F0419_v1.md#frames) | Projection cost for further directions and Gram normalization. |
| dependency | [Choice of sites](Yin_C_F0416_v1.md#choice) | Both ranges of the exterior estimate. |
| dependency | [Version with additional directions](Yin_C_F0419_v1.md#exterior) | Additional outputs and combination of witnesses. |
| dependency | [Compatibility with the original selection](Yin_C_F0419_v1.md#compatibility) | Independent unused edges after site selection. |
| dependency | [Joint spread](Yin_C_F0416_v1.md#joint) | Fixed-width whitening, exchanges and source sites. |
| dependency | [Deletion count](Yin_C_F0416_v1.md#deletion) | Tail from a bounded index with frozen offsets. |
| dependency | [Bounded enlargement](Yin_C_F0417_v1.md#border) | Border using singular directions with large singular values. |
| dependency | [Correcting the singular vectors](Yin_C_F0417_v1.md#adjust) | Correction linear in the residual and ordinary norm retention. |
| dependency | [Restoration list and count reduction](Yin_C_F0417_v1.md#restore) | Deletion list, gap selection and paired restorations. |
| dependency | [Restoration hypotheses](Yin_C_F0410_v1.md#statement) | Permitted offsets and the two noise margins. |
| dependency | [Recorded enlargement](Yin_C_F0420_v1.md#spread) | Erasing a bounded number of sites from a recorded enlargement. |
| dependency | [Conditioning argument](Yin_C_F0420_v1.md#restore) | Default records, fresh laws and two transpose tests. |
| dependency | [Isotropic extension](Yin_C_F0420_v1.md#extension) | Isotropic extension with a choice of parity when there is a spare direction. |
| dependency | [Bounded border](Yin_C_F0420_v1.md#relation) | Bounded realization and ordinary plus vertical dimension. |
| dependency | [Selection of a cross group](Yin_C_F0409_v1.md#test) | Constraint image projection and old norm bound. |
| dependency | [Exponential comparison](Yin_C_F0409_v1.md#comparison) | Full covariance and exponential list allowance. |
| dependency | [Relative filter](Yin_C_F0409_v2.md#filter) | Relative count for all parameters and thresholds. |
| dependency | [Signed test after elimination](Yin_C_F0417_v1.md#signed) | Passage to original old equations, cap and bounded probe regression. |
| dependency | [Probe conclusion](Yin_C_F0407_v1.md#statement) | Necessary probe estimate at old count one. |
| dependency | [The paired experiment](Yin_C_F0410_v1.md#pair) | Transfer with offsets in the two-site experiment. |

### Decision strict-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:47 |
| status | proved |
| reason | Amplified strict expansion supplies the required rank gain in the projected comparison. The two-sided site maps allow the signed coefficient test also when the drift is singular. Independent inspection confirms the three extensions and the stated parity restriction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict blocks](#statement) | Ordinary spread, negative tails, relative constraints, recorded borders and the first-index criterion. |
| argument | [Rectangular estimates](#flat) | Full proof starting with the margin for the repeated-column covariance. |
| support | [Ordinary elimination](#spread) | Both exterior ranges, fixed widths, singular counts and restoration. |
| support | [Recorded enlargement](#records) | Revelation requirements and total parity. |
| support | [Frozen constraints](#frozen) | Projection norms, covariance and the relative filter. |
| support | [First index](#signed) | Old equations and the signed coefficient test. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry model, centering, second moments and truncations. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Strict dimension condition on both sides. |
| dependency | [Ordinary elimination](Yin_C_F0416_v1.md#statement) | Revelation, diagonal and range conditions and the conclusions being extended. |
| dependency | [Visibility estimate](Yin_C_F0416_v1.md#visibility) | Recurrence, visibility and dependence on the two fractions. |
| dependency | [Larger site construction and spread](Yin_C_F0419_v1.md#statement) | Specification lists, physical outputs, sources and conjugations. |
| dependency | [Second-index estimate](Yin_C_F0417_v1.md#statement) | Second-index conclusion and the Schur setting. |
| dependency | [Recorded enlargements and common-pair test](Yin_C_F0420_v1.md#statement) | Two singular tests, transpose conditions and graph conclusion. |
| dependency | [Data specification](Yin_C_F0420_v1.md#data) | Allowed records, conjugation and norm bounds. |
| dependency | [Relative frozen constraint count](Yin_C_F0409_v2.md#statement) | All quantifiers in the relative count. |
| dependency | [The two-sided site test](Yin_C_F0408_v2.md#statement) | Distances and conclusion for different site maps on the two sides. |
| dependency | [Positive joint noise margins](Yin_C_F0424_v1.md#pairs) | Trivial joint kernels and compact bounds. |
| dependency | [Rectangular estimate with added terms](Yin_C_F0411_v1.md#flat) | Added translates, sources and capped repeated columns. |
| dependency | [The repeated-copy argument](Yin_C_F0404_v1.md#flat) | Leading covariance plane and its right kernel margin. |
| dependency | [Amplified expansion bound](Yin_C_F0424_v1.md#amplification) | Uniform rank gain including the drift. |
| dependency | [Unamplified old projection](Yin_C_F0399_v1.md#flat) | Projected trace inequality with arbitrary drift. |
| dependency | [Cross-row comparison](Yin_C_F0399_v1.md#cross) | Real covariance, independent Gaussian comparison and nets. |
| dependency | [Extended rectangular test](Yin_C_F0419_v1.md#frames) | Projection cost for further directions and Gram normalization. |
| dependency | [Choice of sites](Yin_C_F0416_v1.md#choice) | Both ranges of the exterior estimate. |
| dependency | [Version with additional directions](Yin_C_F0419_v1.md#exterior) | Additional outputs and combination of witnesses. |
| dependency | [Compatibility with the original selection](Yin_C_F0419_v1.md#compatibility) | Independent unused edges after site selection. |
| dependency | [Joint spread](Yin_C_F0416_v1.md#joint) | Fixed-width whitening, exchanges and source sites. |
| dependency | [Deletion count](Yin_C_F0416_v1.md#deletion) | Tail from a bounded index with frozen offsets. |
| dependency | [Bounded enlargement](Yin_C_F0417_v1.md#border) | Border using singular directions with large singular values. |
| dependency | [Correcting the singular vectors](Yin_C_F0417_v1.md#adjust) | Correction linear in the residual and ordinary norm retention. |
| dependency | [Restoration list and count reduction](Yin_C_F0417_v1.md#restore) | Deletion list, gap selection and paired restorations. |
| dependency | [Restoration hypotheses](Yin_C_F0410_v1.md#statement) | Permitted offsets and the two noise margins. |
| dependency | [Recorded enlargement](Yin_C_F0420_v1.md#spread) | Erasing a bounded number of sites from a recorded enlargement. |
| dependency | [Conditioning argument](Yin_C_F0420_v1.md#restore) | Default records, fresh laws and two transpose tests. |
| dependency | [Isotropic extension](Yin_C_F0420_v1.md#extension) | Isotropic extension with a choice of parity when there is a spare direction. |
| dependency | [Bounded border](Yin_C_F0420_v1.md#relation) | Bounded realization and ordinary plus vertical dimension. |
| dependency | [Selection of a cross group](Yin_C_F0409_v1.md#test) | Constraint image projection and old norm bound. |
| dependency | [Exponential comparison](Yin_C_F0409_v1.md#comparison) | Full covariance and exponential list allowance. |
| dependency | [Relative filter](Yin_C_F0409_v2.md#filter) | Relative count for all parameters and thresholds. |
| dependency | [Signed test after elimination](Yin_C_F0417_v1.md#signed) | Passage to original old equations, cap and bounded probe regression. |
| dependency | [Probe conclusion](Yin_C_F0407_v1.md#statement) | Necessary probe estimate at old count one. |
| dependency | [The paired experiment](Yin_C_F0410_v1.md#pair) | Transfer with offsets in the two-site experiment. |
| review | [Independent review](../audits/reviews/Yin_R_F0421_v2.md#finding) | Ordinary and extended spread, second-index restoration, relative constraints and the first-index criterion. |

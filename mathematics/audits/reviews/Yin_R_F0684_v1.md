---
author: Yin
---

# Independent review of recovery on all ordinary sites

## Finding

At 2026-12-27T04:05 UTC an isolated agent acting for Yin checked the full statement and argument of [Yin_C_F0680_v1](../../claims/Yin_C_F0680_v1.md#statement), including the general finite map hypotheses.
The reviewer had no part in developing the proof and received the fixed candidate, its specified mathematical inputs and the review instructions without development discussion or previous findings.
The verdict is affirmative for (2) on the stated regular compact sets, with one space for all spectral points for each choice of the sample and \(I,S,U,Z'\).
I found no unresolved mathematical gap in this use of the fixed inputs.
The review checks their applicability and the changes to the cited arguments.
It does not independently certify the entire ancestry of those results or assess completion of either Task.

### Preparation and independence

Work at each size conditional on the jointly independent auxiliary data, including the diagonals.
The diagonal counts at any fixed positive cutoff follow separately from (D-trunc) by concentration of independent bounded indicators.
For each fixed pair of fractions in the exterior construction, the finite multiplier list costs a fixed number of coefficients per omitted site, and the independent space costs \(o(n)\) further parameters.
The two copied-row bounds retain exponential room by first choosing the upper fraction small and then the switching fraction sufficiently small relative to the reserved fraction and the list.
The combination of witnesses in the first range uses the ordinary coefficient at each selected site in its own witness, where the additional columns have no input at that site.
Independent Gaussian coefficients for distinct witnesses preserve this variance even if later witnesses use the same site in both orientations.
The concentration test treats an entry and its conjugate together, so it requires no independence between them.

At each stage one can delay the start so the fixed exponential tails summed from that size are at most \(2^{-k}\) at stage \(k\), the deterministic size bounds fit, \(m_n\) diverges and \(1+c_l^{-1}\le C\log n\).
The summable size failures are charged separately.
The earlier interval fits in \(A\) by this same choice.
The first test uses only edges meeting \(A\), the earlier omissions available there, the auxiliary specifications and \(P_*\cap A\).
The second test is simultaneous over all admissible \(T\).
Thus extra independent columns masked to vanish on the deterministic \(A\) leave the first choice unchanged and can enter the second test at their actual dimension.
The estimates use no conditioning on success of a sample-dependent mask.
Conjugating the exterior inputs and translations and absorbing the fixed signs preserves the estimates under the stated closure condition.
The signed conjugate arrays satisfy the original moment and independence assumptions as well.
For finitely many tests under the joint auxiliary independence hypothesis, one may take the union of the initial omissions, endpoint sets and multiplier lists and the sum of the auxiliary spaces.
Summability suffices under arbitrary coupling across sizes and on deterministic subsequences.

### The first inverse

The removal \(T_1=T\cup P_*\cup S\) leaves room in \(I\) for \(\lceil\rho n\rceil\) observed sites.
For fixed \(T_1\) the coordinate term on \(P_*\) disappears on retained rows.
On the rows used to bound the maximum input, the restriction of the free space is known after freezing their rectangle to \(T_1\).
The unordered pairs to the large input sites \(F_0\) are disjoint from those frozen pairs.
Only the span on the tested rows is needed, so no basis chosen using other rows needs to be conditioned on.
For each parameter vector the same translation is used in each copy of a row.
The output forms are homogeneous in the joint parameters, while the boundaries at positive thresholds are affine hyperplanes.
This is the sense needed for the common contraction in the copied-row count.
The extra real dimension is \(o(n)\), the lower count still comes entirely from \(F_0\), and the leakage estimate applies to inputs off \(F_0\cup T_1\).

For the second rectangle, the new column group misses \(F_0\cup T_1\).
Consequently both orientations of the free columns on the old rows are known from the old principal arrays and the independent data.
Removing their projected span costs \(o(n)\) dimensions.
With fictitious type zero on \(T_1\), the weight is \(|J|/n\in[\rho,1-\rho]\).
The constant kernel dimensions and injectivity of \(D'_0\) on \(K\) give continuous projections onto \(K^\perp,\ker T'\) and \((D'_0 K)^\perp\).
Compactness gives uniform lower stretches on the required complements.
In a limit of maps and test planes of fixed dimensions every positive eigenvalue of the limiting image Gram matrix is eventually counted at thresholds tending to zero.
The strict weighted inequality therefore gives a uniform positive margin, sufficient for the extra removal.
The enlarged projection still annihilates the old plane images and the high singular directions, so the drift trace is bounded by \(9g\) times the projected noise trace as before.
For each fixed choice of sets, the rectangle from old rows to new columns retains its original independent entry laws.
The capped row comparison and net bounds are uniform at these fixed sizes and stretches.
Taking the union over \(T_1\) costs \(\exp(o(n))\), before substituting the actual omissions.

With \(G\) a standard complex Gaussian vector, \(\mathbb E\|\mathcal A[\mathcal A^\dagger,t\pi_{\ker\mathcal A}]G\|^2=\operatorname{rank}\mathcal A=O(n)\) for each fixed sample.
The vector test on the \(v\) blocks alone therefore gives the stated inverse outside \(R_0\) by the cited second moment argument.
It requires no recovery of the free parameters.
The maps in the variable coupling system meet the compactness conditions with fixed added observation columns.
For the minimal system with zero joint noise kernel over the field, the noise rows span the full row space over that field.
Their evaluations recover every channel after the fixed finite exclusions, giving the required left inverse after projection off the finite kernel.

In the lift, projecting \(Yy_i\) off \(K\) preserves the noise terms and removes only drift in \(D'_0K\) at unobserved sites.
The identity multiplier supplies the missing columns from \(T_1\cap O\), and the free variables also subtract the image of the entire translation.
The sparse rows have been removed.
Spanning by channel matrix units before and after the inverse handles \(Z,u\) and the bounded left inverse of \(\pi_{K^\perp}Y\), with the fixed site projections retained.
This yields (3) without bounds on the nearest summands.
The substitution \(y=Fx\) follows from \(B_jF=EH_j\) and \(\ell F=a\), with the same matrix unit enlargement for an original extra space.
It controls the image under \(F\) without requiring injectivity of \(F\).

### Exterior recovery and the common space

For \(l=\lceil |R|/2\rceil\le m_n\) the reserved rows miss \(S\) because \(S\subset O\setminus A\).
For \(l>m_n\) the set \(R\cup S\) has between \(l\) and \(3l\) sites and padding by zero preserves the \(l\)-th largest block norm.
The initial bound on \(|R|\) keeps \(l\) below the upper endpoint throughout.
In both cases zero extension removes the exterior input term and columnwise minimization over the restricted translation space gives exactly (4).
The tested rows miss \(R\), so no diagonal enters \(H_R\).

Here \(\|H_R[H_R^\dagger,t\pi_{\ker H_R}]\|_{\rm HS}^2=\operatorname{rank}H_R\le n\).
Choosing \(t\) to exceed the block threshold on every nonzero kernel block leaves fewer than \(l\) exceptional sites in total, including the large inverse blocks.
On the others \(H_R^\dagger H_R\) restricts to the identity and the restricted inverse norm is at most \(\sqrt{|R|n/(c_l l)}\).
Thus the new set has size strictly less than half the previous size.
In (5) the same \(u_0\) is used at every step.
The projected error is bounded by \(\epsilon+C(1+n^3)\delta\), since the sparse forces miss the rows and all translations vanish under projection.
The norm bound on \(W_{j,O,O}\) follows from the diagonal cutoff and the summable \(O(n^{-3})\) tail at \(n^2\) for the off-diagonal Hilbert–Schmidt norm.
The bounded channel inverse and the restricted exterior inverse give the stated \(C n^6\) step bound and hence the indicated precision after \(O(1+\log n)\) steps.

By Cauchy–Binet the lower stretch of the stacked noise maps bounds the largest full column minor away from zero.
For each level one fixed choice works at every step.
There are only finitely many formulas, and inversion by the multiplication matrix in the fixed extension gives bounded rational coordinate degrees for each nonzero minor inverse.
Each update is linear in the formal pair \((v_0,u_0)\), with a fixed list of scalar functions including the products of inverse and coefficient entries.
One update introduces at most one common denominator from that list and one from the multiplication table.
With denominator \(p^{2s}\) after \(s\) steps the numerator degrees are \(O(s)\), also for retained entries.
The coefficient matrices over all basis elements and minor choices therefore contribute at most \(O(1+s)(\dim V_0'+\dim U)\) dimensions.
If the base denominator vanishes while the selected minor is nonzero on the given sheet, that formula extends locally on this sheet.
The same inclusion follows by a limit in the closed sum of images, even at an isolated point of the chosen compact set, since the algebraic inclusion holds in the punctured chart.
This gives (2) for every sheet point and leaves zero additional dimension when \(U=Z'=0\), including on \(S\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0680_v1.md#statement) | All quantifiers of (2), the preparations, the substitution and the signed and masked variants. |
| [Finding](#finding) | [Finite hypotheses](../../claims/Yin_C_F0680_v1.md#criteria) | Compact family, weighted inequality, map identities, degrees and both applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0680_v1.md#argument) | Whole argument from the two rectangular tests through the final dimension bound. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_F0680_v1.md#initial) | Free columns, nearest representatives and the level-independent space in (3). |
| [Finding](#finding) | [Exterior iteration](../../claims/Yin_C_F0680_v1.md#exterior) | Both ranges, projections, kernel blocks, recovery and accumulated precision. |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_F0680_v1.md#dimension) | Uniform minor choice across steps, coordinate degrees and extension to every regular point. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off), (D-trunc) and arbitrary cross-size coupling. |
| [Finding](#finding) | [Singular evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the observation estimate as an input to the singular evaluation question. |
| [Finding](#finding) | [Output spaces](../../claims/Yin_C_F0419_v1.md#statement) | Auxiliary specifications, endpoint exposure and two orientations. |
| [Finding](#finding) | [Directional test](../../claims/Yin_C_F0419_v1.md#direction) | Uniform count and parameter costs for the fixed multiplier list. |
| [Finding](#finding) | [Enlarged tests](../../claims/Yin_C_F0419_v1.md#exterior) | Witness combination, sizes, arbitrary widths and both output ranges in (7). |
| [Finding](#finding) | [Schedule](../../claims/Yin_C_F0545_v1.md#sites) | Summability, stage choices and admissible exposure of the first interval. |
| [Finding](#finding) | [Second preparation](../../claims/Yin_C_F0586_v1.md#sites) | Earlier omissions and the handling of sparse sources in the two ranges. |
| [Finding](#finding) | [Finite systems](../../claims/Yin_C_F0679_v1.md#statement) | Weighted inequality, maps (3) and (4), fixed observation columns and uniform bounds. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_F0679_v1.md#iteration) | Fixed complements, rationality and projected input injectivity under the allowed variations. |
| [Finding](#finding) | [Regular sheets](../../claims/Yin_C_F0423_v1.md#curve) | Local graphs, field multiplication and regular evaluation. |
| [Finding](#finding) | [Finite duals](../../claims/Yin_C_F0622_v1.md#noise) | Weighted inequality and finite kernel hypotheses for the minimal system. |
| [Finding](#finding) | [Minimal system](../../claims/Yin_C_F0622_v1.md#reconstruct) | Evaluation on the noise rows for zero joint noise kernel over the field. |
| [Finding](#finding) | [Two types](../../claims/Yin_C_F0494_v1.md#statement) | Admitted inputs, observation fraction, vector test and inverse. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_F0495_v1.md#omissions) | Free column variables and budget for fictitious type zero sites. |
| [Finding](#finding) | [Rank argument](../../claims/Yin_C_F0494_v1.md#ranks) | Thresholded ranks, projection, drift identity and noise trace. |
| [Finding](#finding) | [Maximum input](../../claims/Yin_C_F0494_v1.md#cap) | Normalization and leakage after freezing the translation columns. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0428_v1.md#rows) | Translation uniformity, contraction and counting over the joint parameters. |
| [Finding](#finding) | [Remaining rectangle](../../claims/Yin_C_F0494_v1.md#cross) | Conditional independence, cap, comparison and union bounds. |
| [Finding](#finding) | [First inverse](../../claims/Yin_C_F0494_v1.md#inverse) | Gaussian argument counting only retained input blocks. |
| [Finding](#finding) | [Finite evaluation](../../claims/Yin_C_F0495_v1.md#lift) | Projection off the joint kernel and channel matrix unit spans. |
| [Finding](#finding) | [Exterior inverse](../../claims/Yin_C_F0495_v1.md#iteration) | Simultaneous test of inverse and kernel blocks for exact restriction. |

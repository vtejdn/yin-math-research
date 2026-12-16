---
author: Yin
---

# Separate the lower tail at one spectral level from the integrated loss

## Task associations

| Task | Scope |
| --- | --- |
| [F0012](../tasks/Yin_T_F0012_v4.md#contract) | Distinguish the integrated estimates needed for matrix polynomials and rational evaluations from those for a single determinant. |
| [F0013](../tasks/Yin_T_F0013_v2.md#contract) | Identify summable lower tails in each admissible affine block and test which entry conditions can support them. |
| [F0014](../tasks/Yin_T_F0014_v2.md#contract) | Transfer fixed-level estimates through the actual word chains and test failures on scalar shifts. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test the triangular-array planar limit and its converse. Transfer the fixed-law estimates to rational domains and identify the remaining tail losses. |

## Why split the estimates?

The [isolated-star examples](../claims/Yin_C_F0392_v1.md#statement) have correct planar limits for the original scalar matrix and wrong determinants at a point beyond the free spectrum.
They also separate exact inverses, weak convergence and convergence of logarithmic moments.
The [first comparison](../ledger/Yin_L_F0080_v1.md#split) rules out a recovery based only on faster decay at each fixed Lindeberg cutoff.
A new general fixed-level hypothesis must address concentration near singular configurations, including those surviving continuous smoothing.

## Current comparison and next checks

As of 2026-12-16 the [rational probability limit](../claims/Yin_C_F0418_v6.md#statement) uses only (L-off) and (D-trunc) for each fixed affine realization with injective free denominator, on the indicated exact events.
For almost-sure weak convergence the [general comparison](../claims/Yin_C_F0510_v1.md#statement) leaves a sum of at most \(2r-1\) projected inverse logarithms per noisy strict block, with \(r\) the least active rank there.
Only variation with the level matters.
The [independent additive theorem](../claims/Yin_C_F0475_v1.md#transfer) includes scalar linear forms with general diagonals.
The [signed product theorem](../claims/Yin_C_F0513_v1.md#statement) uses pairing on the exact skew branch.
For a rank-one coefficient the [full recovery estimate](../claims/Yin_C_F0524_v1.md#statement) reduces the missing bound to \((\ell_1-2\ell_2)^+\).
The [phase alternative](../claims/Yin_C_F0525_v1.md#statement) then puts both first directions in small spaces to half the required exponent unless their first channels align and the input approaches a skew transpose relation.
Hence [positive minimum energy](../claims/Yin_C_F0526_v1.md#statement) suffices even for arbitrarily sparse real input satisfying (L-off).
The [coefficient test](../claims/Yin_C_F0527_v1.md#test) addresses blocks missing the chosen letters, including a scalar polynomial \(A(y)+B(y)xC(y)\).
For low energy test [the aligned equations](../ledger/Yin_L_F0080_v17.md#compression) after eliminating the common color.
For higher ranks, first check whether [eliminating the local inverse terms](../ledger/Yin_L_F0080_v16.md#elimination) recovers a homogeneous direction at the full exponent.
The [projection example](../ledger/Yin_L_F0080_v15.md) shows the importance of the independence hypotheses.

The [single-edge derivative](../claims/Yin_C_F0514_v1.md#statement) and [sparse direction test](../claims/Yin_C_F0515_v1.md#statement) give the [almost-sure rational limit](../claims/Yin_C_F0517_v1.md#statement) at sublinear logarithmic scale.
They permit some discrete laws but do not cover arbitrary atoms.
With a two-coordinate polynomial value test, [random pairs](../claims/Yin_C_F0528_v1.md#statement) and [comparison of component counts](../claims/Yin_C_F0529_v1.md#comparison) allow a component of weight \(K\log n/n^2\) on a positive fraction of positions at cost \(a_n=o(n/\log n)\).
The [Brown limit](../claims/Yin_C_F0530_v1.md#statement) applies to the original mixed law.
For arbitrary input arrays the [sparse changes](../claims/Yin_C_F0530_v1.md#changes) give a limit after modifying \(O(\log n)\) pairs, leaving the unmodified case open.
At one fixed level, the [exposed comparison](../claims/Yin_C_F0516_v1.md#statement) under the stronger scale condition gives a summable criterion with an unsigned determinant of size \(o(n)\).
The [column condition](../claims/Yin_C_F0518_v1.md#statement) identifies its offset, giving [all positive root moment tests](../claims/Yin_C_F0519_v1.md#column).
The [one-site invariant directions](../claims/Yin_C_F0520_v1.md#invisible) also enter the [polynomial potential tests](../claims/Yin_C_F0521_v1.md#polynomial).
For laws outside these hypotheses the lower estimate in the general signed comparison still needs a summability test.
Keep the converse for (L-off), the effect of near skew symmetry and the denominator moment question separate.

## Earlier reductions and their scope

For fixed laws the [trace ranks](../claims/Yin_C_F0394_v2.md#rank) separate the moving classes when the denominator is invertible at zero.
This gives [almost-sure weak convergence](../claims/Yin_C_F0394_v2.md#statement) along every exact size and the ordinary local potential limits for matrix polynomials and R1.
The remaining level-independent constant is a finite combination of fixed determinant errors.
The [all-size fixed-level theorem](../claims/Yin_C_F0385_v17.md#statement) removes that constant.
The [affiliated Schur identity](../claims/Yin_C_F0394_v3.md#proof) now gives the R2 and R3 limits on the exact dimensions.
A [slow deterministic regularization](../claims/Yin_C_F0394_v3.md#regularized) works also at odd singular sizes.
The [linear middle bound](../claims/Yin_C_F0187_v32.md#statement) suffices for arbitrary finite logarithmic powers.
The [two-site cofactor bound](../claims/Yin_C_F0187_v33.md#cofactor) compares every inverse entry with the top-degree determinant coefficients.
It gives [positive powers](../claims/Yin_C_F0187_v33.md#powers) depending only on the denominator size.
Sharpness at a fixed denominator size remains open.

For triangular arrays, isolate where the proof needs a common supported entry law after conditioning on a principal part.
A typical-level estimate without summability could still supply a probability conclusion.
Use the [tail and kernel estimates](../claims/Yin_C_F0393_v1.md#statement) at their precise weak-limit hypotheses.
In the converse direction the [comparison with independent directed entries](../claims/Yin_C_F0397_v1.md#proof) gives necessity for products of complex linear forms.
The comparison uses the parity of the tree at zero shift.
A [strict row inequality integrated over the weights](../claims/Yin_C_F0397_v2.md#path) extends the converse to products with positive quadratic factors, and the [offset formula](../claims/Yin_C_F0397_v2.md#offset) gives an exact prescribed-level test when every factor is bounded below.
At nonzero shifts a traversal can switch sides at the same physical site.
Thus the comparison does not supply general planar sufficiency.
For scalar affine combinations the [principal deletion estimate](../claims/Yin_C_F0398_v1.md#deletion) leaves only a logarithmic number of singular values.
The [derivative bound](../claims/Yin_C_F0398_v1.md#derivatives) treats these at a sufficiently large conditional smoothing scale.
For atoms, test whether varying a whole incident row can separate the two orientations without a density bound.
For large diagonals the [offset formula](../claims/Yin_C_F0398_v2.md#statement) settles two regimes under the edge conditions.
Without these conditions one must control the last logarithmically many values, including when a single direction accounts for the large diagonal terms.
For several channels the [common compression](../claims/Yin_C_F0399_v1.md#statement) works for every strict block.
The [mixed derivative bound](../claims/Yin_C_F0400_v1.md#statement) controls its smallest singular value at a prescribed level when planar variation is available at sufficiently many neighbors of each site.
The [integrated criterion for matrix polynomials and R1](../claims/Yin_C_F0394_v4.md#statement) uses one characteristic polynomial for all compressed blocks.
This also gives [slow deterministic regularization](../claims/Yin_C_F0394_v4.md#regularized) under the stated moment and edge assumptions.
The remaining planar test for arbitrary atoms concerns the bottom logarithmically many singular values of the output.
With [separation of the two copies](../claims/Yin_C_F0399_v2.md#few) this reduces to a [constant number of singular values](../claims/Yin_C_F0385_v18.md#integrated).
At a single level the [column variance bound](../claims/Yin_C_F0399_v2.md#statement) turns the number of weak columns and the variance cutoff into an explicit exceptional index.
Combining that count with planar edge perturbations gives [all-size prescribed limits](../claims/Yin_C_F0385_v18.md#statement) and [exact affiliated evaluations](../claims/Yin_C_F0385_v18.md#exact) at the indicated rates.
The [three width examples](../claims/Yin_C_F0392_v2.md#statement) separate the costs of exceptional columns, the odd skew kernel and sparse components.
The column cutoff of order \(\log\log n\) for polynomial widths is sharp up to constants in the stated setting.
The [unsmoothed affine probability theorem](../claims/Yin_C_F0403_v1.md#statement) uses [short lists and paired approximate kernels](../claims/Yin_C_F0401_v1.md#statement) together with [conditional changes of a quadratic row polynomial](../claims/Yin_C_F0402_v1.md#statement).
Two real-linearly independent coefficients allow a comparison of the two orientations through a third site.
The row estimate loses the rate when useful changes are rare.
For almost-sure convergence, test whether a positive area of failed levels forces many independent constraints on the same incident edges.
For matrix polynomials and R1, [joint spread of forced solutions](../claims/Yin_C_F0404_v1.md#statement) permits choosing coefficients on disjoint site sets in the [restoration determinant](../claims/Yin_C_F0405_v1.md#statement).
The [probability criterion](../claims/Yin_C_F0406_v1.md#statement) now needs at most \(q\) singular values per irreducible block of size \(q\).
[Two real directions at a single site](../claims/Yin_C_F0406_v1.md#star) suffice for the probability and mean limits, including purely atomic inputs.
[Restoring paired sites](../claims/Yin_C_F0407_v1.md#statement) puts the two ordered products in separate blocks and leaves at most one singular value for [each irreducible block](../claims/Yin_C_F0406_v2.md#statement).
This proves [probability and mean limits](../claims/Yin_C_F0406_v2.md#classes) for exact real or imaginary axes, or with two real directions for just one active color at a good site.
Average approximation to signed axes works for a block inequivalent to its signed transpose.
For other arrays a [site relation between the two kernels](../claims/Yin_C_F0408_v1.md#statement) forces a coefficient identity in mean square.
[A single diagonal unitary](../claims/Yin_C_F0406_v3.md#statement) must approximate the signed axes of every active color on a failing block, with compatible signs on its coefficients.
The [probability theorem for arbitrary directions](../claims/Yin_C_F0406_v4.md#statement) resolves the remaining phase defects under logarithmic diagonal negligibility in probability.
It covers all fixed matrix polynomials and R1, with the expectation upgrades and the slow regularization conclusions at the indicated diagonal moment bound.
The proof tests [constraints from incident edges](../claims/Yin_C_F0409_v1.md#statement) before using [disjoint groups of columns](../claims/Yin_C_F0414_v1.md#statement) and [one common channel map](../claims/Yin_C_F0415_v1.md#statement).
Switching a matching gives [a common real shift](../claims/Yin_C_F0412_v1.md#statement).
The [partial doubling](../claims/Yin_C_F0413_v1.md#statement) implements the [earlier proposal](../ledger/Yin_L_F0080_v2.md#doubling) with [translated exterior tests](../claims/Yin_C_F0411_v1.md#exterior) and [restoration at a common threshold](../claims/Yin_C_F0410_v1.md#threshold).

For weaker diagonal assumptions [reserving rows before elimination](../claims/Yin_C_F0416_v1.md#choice) preserves independent edges and allows a correction of unrestricted norm.
This gives the [affine probability and mean conclusions](../claims/Yin_C_F0403_v2.md#statement) with just truncated diagonal negligibility.
For several channels a [rank-one spike on a skew pencil](../ledger/Yin_L_F0080_v3.md#skew) can cancel the entire large singular contribution of the correction.
Adjoining the large singular directions gives [one remaining singular log](../claims/Yin_C_F0417_v1.md#statement).
The [two-level criterion](../claims/Yin_C_F0418_v1.md#statement) proves weak and mean convergence in the indicated coefficient classes and for exact signed axes, including arbitrary real diagonals satisfying truncation on the symmetric colors.
The [graph proposal](../ledger/Yin_L_F0080_v4.md#extension) now gives the [probability and mean limits without a compatible skew form](../claims/Yin_C_F0418_v2.md#statement), in particular when all nonconstant irreducible blocks have odd size.
The [two orientations of eliminated columns](../claims/Yin_C_F0419_v1.md#statement) enter the spread test through the actual directions of independent differences.
The [extension of a common approximate kernel](../claims/Yin_C_F0420_v1.md#statement) and the [common gauges](../claims/Yin_C_F0421_v1.md#statement) give a [necessary odd vertical dimension](../claims/Yin_C_F0418_v2.md#obstruction) for exponential loss on the whole ordinary square.
The [four-channel example](../ledger/Yin_L_F0080_v4.md#gauge) requires accounting for changes of channel coordinates before normalizing any residual odd skew loss.
The [signed minor bounds](../claims/Yin_C_F0422_v1.md#statement) reduce the remaining comparison to an approximation of the graph at the actual singular scale.
The [relative pair test](../claims/Yin_C_F0407_v2.md#statement) preserves that scale, as do the [polynomial constraints](../claims/Yin_C_F0409_v2.md#statement), [validation on separate columns](../claims/Yin_C_F0414_v2.md#statement) and [connectivity argument](../claims/Yin_C_F0415_v2.md#statement) on the indicated coefficient patches.
The [two choices of eliminated sets](../ledger/Yin_L_F0080_v5.md#relative) compare through the [common restriction of the inverse](../claims/Yin_C_F0418_v3.md#intersection).
The [channel formula](../claims/Yin_C_F0421_v2.md#canonical) uses only rational operations, so the [signed minor ratio at the actual loss](../claims/Yin_C_F0418_v3.md#statement) can be evaluated with the same choices at a second level.
The [area comparison on algebraic branches](../claims/Yin_C_F0423_v1.md#minor) then gives [weak convergence in probability and of the means](../claims/Yin_C_F0418_v4.md#statement) for every matrix polynomial and R1 under (L-off) and (D-trunc).
Only the level with larger singular loss needs a graph estimate.
With [a generically invertible numerator at zero input](../claims/Yin_C_F0418_v5.md#statement) this comparison permits a singular denominator at zero and gives a projective perturbation prescription.
For arbitrary drift, [strict expansion](../claims/Yin_C_F0424_v1.md#statement) and [two channel maps](../claims/Yin_C_F0408_v2.md#statement) allow [ordinary elimination](../claims/Yin_C_F0417_v2.md#statement) without inverting the drift.
The [relative alignment](../claims/Yin_C_F0421_v3.md#statement) retains the loss through the [signed ratio for both parities](../claims/Yin_C_F0422_v2.md#statement).
This yields [Brown convergence in probability for every affine realization with injective free denominator](../claims/Yin_C_F0418_v6.md#statement), on intersections with exact success and under either full-sequence regularization.
The conditional assertion for exact evaluations requires success probabilities bounded away from zero.
For ordinary potentials with a common inverse, [the input and inverse probes](../claims/Yin_C_F0427_v1.md#statement) reduce the whole family to diagonal logarithms and the denominator determinant on success.
The [growth criteria](../claims/Yin_C_F0427_v1.md#growth) distinguish log powers at least one from power tests with a prescribed word length.
For the converse, determine how independence constrains the [possible loss of large diagonal logarithms](../ledger/Yin_L_F0080_v3.md#shift) even when (L-off) is absent.
One can test [early characteristic coefficients](../ledger/Yin_L_F0080_v6.md#early) against the effective cost of the exceptional sites.

For almost-sure convergence, the [adjugate and derivative obstruction](../ledger/Yin_L_F0080_v3.md#disk) shows why simultaneous tests on one disk need information about the principal matrix.
The [Krylov proposal](../ledger/Yin_L_F0080_v5.md#krylov) uses actual differences of two batches of marked positions and requires [eligible sites in a principal core](../ledger/Yin_L_F0080_v5.md#limitations).
The probability proof alone gives no summability when the number of useful changes per row tends to infinity arbitrarily slowly.

For a scalar affine form the [two-column proposal](../ledger/Yin_L_F0080_v7.md#goal) now gives [almost-sure disappearance of the second singular logarithm](../claims/Yin_C_F0433_v1.md#statement) under the truncated diagonal log condition there.
The [spread estimate](../claims/Yin_C_F0428_v1.md#statement) and [normalization](../claims/Yin_C_F0432_v1.md#statement) keep both columns visible outside the reserved sites.
Use [recovery on a sparse graph](../claims/Yin_C_F0429_v1.md#statement) to count [simultaneous moves](../claims/Yin_C_F0430_v1.md#statement).
The [principal square](../claims/Yin_C_F0433_v1.md#row) transfers these moves to two columns and [holomorphic compression](../claims/Yin_C_F0431_v1.md#statement) puts them in one small subspace to exponential precision.
For the growing list, [an estimate on small disks](../claims/Yin_C_F0435_v1.md#statement) retains the entire loss scale under a small gap.
The [reduction of variable coordinate exceptions](../claims/Yin_C_F0434_v1.md#statement) lets all those disks share a single small compression.
Thus the [whole singular logarithm tail starting at index two](../claims/Yin_C_F0436_v1.md#statement) now has almost-sure planar control under the same truncated diagonal log hypothesis.
At the first index, [preserving actual marked edges](../claims/Yin_C_F0442_v1.md#statement) and [the exterior test](../claims/Yin_C_F0445_v1.md#statement) let us apply [two-site cancellation](../claims/Yin_C_F0440_v1.md#statement) on the changed positions.
The [annulus exclusion](../claims/Yin_C_F0443_v1.md#statement) then gives [almost-sure Brown convergence and the diagonal offset](../claims/Yin_C_F0446_v1.md#statement) for arbitrary coefficient directions under that truncation.
For general diagonals a [single random edge](../claims/Yin_C_F0447_v1.md#statement) rules out the universal almost-sure diagonal formula for every noncollinear tuple.
For weak convergence, test [the variation of the two projected losses](../ledger/Yin_L_F0080_v9.md#two).
For matrix coefficients, investigate [observation of one rank-one color](../ledger/Yin_L_F0080_v9.md#channel).

For a fixed level, [sparse resampling](../claims/Yin_C_F0395_v1.md#proof) and [the inverse block estimate](../claims/Yin_C_F0396_v1.md#statement) give summable failures on the eligible dimensions under fixed laws.
The proof uses a common bounded part of positive variance in every entry law.
Triangular arrays can lose that property while meeting every fixed Lindeberg cutoff.
The [proposal using small signed minors](../ledger/Yin_L_F0080_v6.md#local) yields [exact zero tests](../claims/Yin_C_F0425_v1.md#statement) after eliminating a possibly singular submatrix.
Under (L-off) and (D-trunc) the [multiplicative comparison](../claims/Yin_C_F0426_v1.md#statement) has summable upper failures and vanishing lower failures.
The [affine and scalar transfer](../claims/Yin_C_F0385_v19.md#statement) characterizes probability convergence and tests exact rational success.
It also gives [universal upper-limit and positive moment criteria](../claims/Yin_C_F0385_v19.md#modes).
For individual entry laws, evaluate these minima or bound them by direct information on the edges and diagonals.
For almost-sure limits the lower estimate would still need a summability argument, even in cases when the minima are well controlled in probability.

---
author: Yin
---

# Spectra on singular sizes by an enlarged inverse system

## Task associations

| Task | Scope |
| --- | --- |
| [F0012](../tasks/Yin_T_F0012_v4.md#contract) | Determine full-sequence regularized and Moore–Penrose convergence for nonnormal rational evaluations in Axis B, including sizes where the denominator is singular. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Determine almost sure convergence on singular samples at arbitrarily slowly growing degrees and on rare events in the qualitative array model. |
| parent | [Planar convergence and the prescribed-level obstruction](Yin_S_F0039.md#structural-separation-of-planar-and-prescribed-level-problems) |

## Why the singular sizes require a separate comparison

The [input perturbations and Taylor limits](../claims/Yin_C_F0592_v1.md#regularization) give full-sequence weak limits under the qualitative array assumptions.
One can also test [slow positive denominator regularization](../claims/Yin_C_F0394_v3.md#tikhonov) by using the free limit there and the new weak theorem at each fixed parameter.
The [general probability limit](#arbitrary-laws) applies to every fixed affine realization with injective free denominator, at the actual Moore–Penrose evaluation on singular samples.
The almost sure results include [selfadjoint outputs](../claims/Yin_C_F0477_v1.md#arrays) and [the independent additive case](../claims/Yin_C_F0478_v1.md#statement).
A negligible rank fraction at all inverse nodes by itself gives no general nonnormal eigenvalue comparison.

On 2026-12-26 the [moving kernel example](../drafts/Yin_D_F0062.md#exterior) exposed the problem with restricting the original trial to constant nullity.
The kernel line can move at each switch and the [extracted coefficients](../drafts/Yin_D_F0062.md#minors) can fail the complementary minor identity.
The [enlarged inverse calculation](../claims/Yin_C_F0621_v1.md#border) uses fixed border axes transverse to the kernel and cokernel.
It permits a moving kernel and restores the determinant identities.
The [remaining comparison](../claims/Yin_C_F0621_v1.md#statement) asks for control on the middle inverse only.
The [independent review](../audits/reviews/Yin_R_F0625_v1.md#finding) checks the comparison for arbitrary sublinear nullity and level-independent projections of sublinear codimension.

## Next discriminating steps

In the [odd alternating test](../drafts/Yin_D_F0064.md#derivative) differentiating in a combination of two colors fixes the denominator and detects the alternating part of the shifted inverse.
That particular direction need not exist in general.
The [disconnected evaluation](../claims/Yin_C_F0599_v1.md#statement), independently checked in [Yin_R_F0603_v1](../audits/reviews/Yin_R_F0603_v1.md#finding), works for the stated fixed line and plane laws with zero diagonals.
It uses one fixed odd tuple of minimum nullity and an [even principal matrix with the actual normalization](../claims/Yin_C_F0599_v1.md#prefix).
A [conditional sublevel bound](../claims/Yin_C_F0599_v1.md#substitution) transfers the disconnected lower bound to the actual stars for both determinants.
The odd-dimensional projected volumes then have sublinear logarithmic loss.
For atoms the determinant can vanish on the product of the available outcomes even if the disconnected value is nonzero.
The [fixed-index estimate](../claims/Yin_C_F0604_v1.md#statement), independently checked in [Yin_R_F0608_v1](../audits/reviews/Yin_R_F0608_v1.md#finding), bounds the inverse on the even prefix at the original normalization.

## Fixed entry laws including atoms

The proof for multiple singular factors uses the last Schur complement.
The [inverse block decomposition](../claims/Yin_C_F0607_v1.md#statement) separates polynomial entries and the first variation from imaginary letters with random diagonals.
The [interval tests](../claims/Yin_C_F0608_v1.md#statement) and [frequency bound](../claims/Yin_C_F0609_v1.md#statement) then apply mixed differences to remove the polynomial terms.
The independent checks are [R611](../audits/reviews/Yin_R_F0611_v1.md#finding), [R612](../audits/reviews/Yin_R_F0612_v1.md#finding) and [R615](../audits/reviews/Yin_R_F0615_v1.md#finding).
The [finite odd minimum](../claims/Yin_C_F0612_v1.md#statement) is taken over real spans, so attaining it on actual samples requires the separate [probability argument](../claims/Yin_C_F0610_v1.md#statement).
These steps passed independent review in [R614](../audits/reviews/Yin_R_F0614_v1.md#finding) and [R618](../audits/reviews/Yin_R_F0618_v1.md#finding).

For each fixed realization with injective free denominator, the [all-size theorem](../claims/Yin_C_F0614_v1.md#statement) now gives the ordinary potential and Brown limit under the full fixed laws, including singular odd samples.
The [independent review](../audits/reviews/Yin_R_F0619_v1.md#finding) verifies both nullities and the identity using products of positive singular values.
The [rectangular reduction](../claims/Yin_C_F0617_v1.md#statement), checked in [R621](../audits/reviews/Yin_R_F0621_v1.md#finding), preserves rank even if a positive fraction of the singular values vanish.
The [finite equations for nested expressions](../claims/Yin_C_F0619_v1.md#argument) reduce rank and positive logarithms to two rectangular systems without taking ordinary inverses at any node.
The [full fixed-law conclusion](../claims/Yin_C_F0619_v1.md#statement), checked in [R623](../audits/reviews/Yin_R_F0623_v1.md#finding), includes nonnormal square outputs and singular inputs to each inverse even on the free side.
Odd finitary rank corrections may have either sign because the two square rank losses are subtracted.

## Remaining array question

A growing nullity and singular vectors that move with each star can occur in the same calculation.
The [coordinate comparison](../drafts/Yin_D_F0063.md#coordinates) gives a sublinear loss on any single sample.
The [middle prescription](../drafts/Yin_D_F0063.md#direct) would also need control of minors across the selected alternatives.
The [reconstruction from one observation](../claims/Yin_C_F0622_v1.md#statement) retains the required middle coordinates even when other components are arbitrarily large.
The [logarithmic cutoff](../claims/Yin_C_F0623_v1.md#statement) uses independent Gaussian sources with the two projection constraints included as additional equations.
The [fixed cutoff](../claims/Yin_C_F0625_v1.md#statement) then uses several columns on an ordered grid and one common projection across the level disks.
The checks are [R626](../audits/reviews/Yin_R_F0626_v1.md#finding), [R627](../audits/reviews/Yin_R_F0627_v1.md#finding) and [R629](../audits/reviews/Yin_R_F0629_v1.md#finding).
For a nonconstant strictly expanding numerator of order \(p=m+q\) this approach asks for control of the centered sum of the first \(2(p+2q+2p q^2)\) positive singular logarithms after projection.
This number does not depend on the nullity.

The [square projection system and its derivative](../claims/Yin_C_F0624_v1.md#statement), checked in [R628](../audits/reviews/Yin_R_F0628_v1.md#finding), let one test a single column if two simultaneous responses at a second center are available.
The [single orientation result](../claims/Yin_C_F0626_v1.md#statement), checked in [R630](../audits/reviews/Yin_R_F0630_v1.md#finding), permits unbounded auxiliary coordinates.
Its [extra rows](../claims/Yin_C_F0626_v1.md#changes) must come from prescribed families with at most exponential total size or satisfy the stated averaged interpretation.
Actual ordered comparisons use changes chosen after observing the array.
The [simultaneous response estimate](../claims/Yin_C_F0631_v1.md#statement), checked in [R635](../audits/reviews/Yin_R_F0635_v1.md#finding), treats both orientations on common axes when the active numerator is separated from signed transpose equivalences.
It retains the restriction on the extra rows.
The case of an almost exact transpose relation needs a separate analysis.
A [same-column cancellation](../ledger/Yin_L_F0080_v24.md#alternating) limits the use of just one bilinear test even at growing nullity.

## Testing the leading inverse term

There is now a [two-direction sufficient condition](../claims/Yin_C_F0629_v1.md#statement), independently checked in [R633](../audits/reviews/Yin_R_F0633_v1.md#finding).
On one active color each direction needs a mixture weight of only a sufficiently large constant divided by \(n\) on a positive fraction of the positions.
A largest inverse entry forces many large first derivatives, and conditioning along the two directions tests a linear number of them.
The threshold in (1) there gives almost sure convergence when the concentration errors are summable, and convergence in probability when they tend to zero.
[The singular product example](../claims/Yin_C_F0629_v1.md#example) permits a prescribed growing nullity and discrete testing components.

For entries with arbitrary atoms, [the return estimate](../claims/Yin_C_F0630_v1.md#returns), checked in [R634](../audits/reviews/Yin_R_F0634_v1.md#finding), permits using the extra rows on actual changes under a positive average return hypothesis.
In particular an event of probability bounded below can retain that property after [choosing the primary cube](../claims/Yin_C_F0630_v1.md#grids).
A fixed number of independent probes avoids choosing among \(n\) columns before this step.
This now gives [convergence in probability on the full sequence](../claims/Yin_C_F0633_v1.md#statement) for nonconstant strict numerators under the signed separation hypothesis, including unrestricted atoms and singular sizes.
The [independent review](../audits/reviews/Yin_R_F0637_v1.md#finding) also verifies the passage from one probe to the final operator estimate.
[An additive counting obstruction](../claims/Yin_C_F0630_v1.md#obstruction) shows that the return argument for rare events needs further information from the inverse equations.
It does not give a failure of spectral convergence.

For a rank-one letter absent from the denominator, the [mixed derivative](../claims/Yin_C_F0634_v1.md#statement) removes both unspecified responses involving changed leaves.
This uses the two matching equations at the original member, as verified in [R638](../audits/reviews/Yin_R_F0638_v1.md#finding).
The [higher rank formula](../claims/Yin_C_F0636_v1.md#statement), checked in [R640](../audits/reviews/Yin_R_F0640_v1.md#finding), preserves this cancellation at any fixed rank.
Both factors depending on the edge weights must be complex linear separately.
The [prescribed-coordinate estimate](../claims/Yin_C_F0635_v1.md#statement), checked in [R639](../audits/reviews/Yin_R_F0639_v1.md#finding), allows the matching directions at one center to fill a subspace.
The directions can have zero first coordinate provided every row normalized on that coordinate has a sufficiently large restriction at most centers.
Together with the [relative bounds on both observed vectors](../claims/Yin_C_F0637_v1.md#relative) this gives [almost sure convergence on the full sequence](../claims/Yin_C_F0637_v1.md#statement) for the separated strict numerator when at least one active letter is absent from the denominator.
The [independent review](../audits/reviews/Yin_R_F0641_v1.md#finding) also verifies the dimension and area estimates for the final passage from the scalar probes to convergence.

With a [signed channel equivalence compatible with the two kernels](../claims/Yin_C_F0638_v1.md#statement), use one source for the symmetric form and two independent sources for the alternating form.
The [two-site minor estimate](../claims/Yin_C_F0638_v1.md#sites) retains every linear combination, and [the paired cancellation](../claims/Yin_C_F0638_v1.md#recovery) leaves one scalar observation.
The [independent review](../audits/reviews/Yin_R_F0642_v1.md#finding) checks both signs, with the size indicator and no conditioning on success.
For exact input signs, the [two projected tests](../claims/Yin_C_F0641_v1.md#statement) now allow the two physical solutions to differ even under the same forcing.
The [independent review](../audits/reviews/Yin_R_F0645_v1.md#finding) checks the cancellation of the later probes from the second forcing.
The [Gaussian tests for an inverse with no prescribed symmetry](../claims/Yin_C_F0640_v1.md#statement) give the operator norm bound for the positive sign and the skew determinant and second singular value bounds for the negative sign, conditional on their bilinear estimates.
The [independent review](../audits/reviews/Yin_R_F0644_v1.md#finding) also explains why the final projections must be orthogonal.
The [signed convergence theorem](../claims/Yin_C_F0642_v1.md#statement) combines the two results for either sign of the channel form.
It assumes exact signed off-diagonal parts after the site gauge, with nonzero diagonals in negative-sign letters on at most \(o(n)\) sites, and still uses a marked letter absent from the denominator.
The [independent review](../audits/reviews/Yin_R_F0646_v1.md#finding) includes the [alternating example](../claims/Yin_C_F0642_v1.md#example), where the earlier kernel condition fails at each singular size and the number of isolated sites divided by \(\sqrt n\) tends to one in probability.
The proof estimates a two-plane determinant with an error proportional to the skew part of the projected inverse.
The resulting signed ratio uses only minors of sublinear order in the completed matrix.
When every active letter occurs in the denominator the [matching argument on several sites](../claims/Yin_C_F0643_v1.md#statement) now gives the almost sure conclusion for a separated numerator under either of two further phase hypotheses and a condition on the action of the noisy factors.
The [independent review](../audits/reviews/Yin_R_F0647_v1.md#finding) also verifies the [change of the two kernel representations](../claims/Yin_C_F0643_v1.md#reduction).
The first group of changes can reproduce arbitrarily large physical solution values from a fixed number of sites with controlled coefficients.
Only the prescription for that group works under exact phases without separation of the numerator.

A [different sufficient condition](../claims/Yin_C_F0644_v1.md#statement) works in both the separated and signed regimes when a marked coefficient annihilates the corresponding two kernel components at a positive fraction of sites.
The [index labels](../claims/Yin_C_F0644_v1.md#labels) determine all admissible sites from the fixed exterior.
The [independent review](../audits/reviews/Yin_R_F0648_v1.md#finding) checks that the condition is applied at each configuration and that the projection columns are retained on their full original ranges.
The [growing-kernel example](../claims/Yin_C_F0644_v1.md#example) has neither phase property on the denominator.
For exact input signs and a matching channel form, [the linked actions](../claims/Yin_C_F0645_v1.md#lifts) give [the full limit](../claims/Yin_C_F0645_v1.md#statement) if all strict denominator factors carry noise, or more generally under (4) there.
The [independent review](../audits/reviews/Yin_R_F0649_v1.md#finding) covers the order of the four factors and the mixed subtraction, including [a denominator with full kernel support at every odd size](../claims/Yin_C_F0645_v1.md#example).
The remaining moving-kernel questions include nearly signed constant factors and the contribution from constant triangular layers on which the prescribed actions vanish.
Retain the original arrays and the Moore–Penrose convention at every size.

## Repeated factors in a reducible numerator

The [successive Gaussian comparison](../claims/Yin_C_F0627_v1.md#statement) permits an arbitrary strict flag and singular constant blocks.
The [two-copy example](../claims/Yin_C_F0627_v1.md#repetition) prevents a direct use of the uncentered tail estimate on its individual inverse tests.
For each fixed flag and test order the first inverse test can have at least \(\lfloor\sqrt n/3\rfloor\) singular logarithms above \(n\) on a disk up to vanishing area along a subsequence.
The [independent review](../audits/reviews/Yin_R_F0631_v1.md#finding) checks the order of the flag, projection and level quantifiers.

Use [a common perturbation on all copies of each type](../claims/Yin_C_F0628_v1.md#statement).
It combines the signed minors before taking the norm, and [removes the entire spike](../claims/Yin_C_F0628_v1.md#example) in that example.
The [independent review](../audits/reviews/Yin_R_F0632_v1.md#finding) covers both the maximum over perturbations and the successive Gaussian form.
The [simultaneous channel actions](../claims/Yin_C_F0628_v1.md#actions) realize the common elementary directions even in a nonsplit extension.
The [multiplicity space argument](../claims/Yin_C_F0632_v1.md#statement) minimizes over similarities separately for each singular index and reduces the common rank to \(O(\log n)\).
The [independent review](../audits/reviews/Yin_R_F0636_v1.md#finding) checks the deletion test uniformly over unbounded similarities.
Its [successive tests](../claims/Yin_C_F0632_v1.md#bounded) use the updated inverse at each step, while [the bounded-order calculation on the initial inverse](../claims/Yin_C_F0632_v1.md#initial) only detects large absolute values.
A [further common projection](../claims/Yin_C_F0639_v1.md#statement) now reduces the rank to \(M(d_0-1)\) per type for fixed channel counts.
It uses the same left estimate for all multiplicity matrices and bounds the remaining projection on the range of a low-rank approximation.
The [independent review](../audits/reviews/Yin_R_F0643_v1.md#finding) also verifies the order of selection for the projection and the repeated probes.
Control the oscillation of this joint determinant while retaining the signed sums of minors.

The [prescribed column estimate](../claims/Yin_C_F0647_v1.md#statement) proves almost sure convergence for distinct nonconstant types under pairwise separation and the indicated action on the marked letters outside the denominator.
It estimates each column relative to its own unprojected size and measures all components of the response in their respective column norms.
The [independent review](../audits/reviews/Yin_R_F0651_v1.md#finding) also covers the [extension to prescribed frames](../claims/Yin_C_F0647_v1.md#frames) and the [example with growing nullity](../claims/Yin_C_F0647_v1.md#example).
With repetitions the best input directions can move with the sample and level.
The [exterior derivative test](../claims/Yin_C_F0648_v1.md#exterior) avoids selecting the best directions when each column combination retains enough singular values at its own scale.
The [relative polynomial bound](../claims/Yin_C_F0648_v1.md#polynomials) holds at the initial inverse with no such condition and allows [either endpoint](../claims/Yin_C_F0648_v1.md#dual) in the final complement.
The [independent review](../audits/reviews/Yin_R_F0652_v1.md#finding) checks the two coefficient recoveries and the zero norm cases.
The [versions with the marked letters in the denominator](../claims/Yin_C_F0649_v1.md#statement) have the same polynomial conclusion.
The [independent review](../audits/reviews/Yin_R_F0653_v1.md#finding) verifies both the enlarged list of strict factors and the restriction to sizes meeting the two kernel conditions for each chosen mark.
The [higher derivative proof](../claims/Yin_C_F0650_v1.md#statement) gives convergence for arbitrary multiplicities under the separated hypotheses with marks outside the denominator.
For each fixed derivative order, take minors in the two physical arguments of one insertion.
By [the cofactor expansion](../claims/Yin_C_F0650_v1.md#restriction) one can absorb the possibly large pivot using a lower derivative with one unrestricted endpoint.
The [trace powers](../claims/Yin_C_F0650_v1.md#trace) reconstruct the determinant of the same perturbation on all copies.
The [independent review](../audits/reviews/Yin_R_F0654_v1.md#finding) checks the finite list, the vanishing higher minors in the derivative calculation and the rank used on the arrays.
Under either set of [hypotheses with the marks in the denominator](../claims/Yin_C_F0652_v1.md#statement), use the same finite list at all multiplicities.
The [independent review](../audits/reviews/Yin_R_F0656_v1.md#finding) also covers the [one-site example](../claims/Yin_C_F0652_v1.md#example) missing both earlier column criteria.

For a single type occurring twice the [trace criterion](../claims/Yin_C_F0646_v1.md#statement) bounds the fixed common determinant once the first trace and four derivatives of the bordered trace are controlled.
The [independent review](../audits/reviews/Yin_R_F0650_v1.md#finding) verifies the width selection, the formula for recovering the unmodified derivative and the two-dimensional trace identities.
The [bordered trace derivative](../claims/Yin_C_F0658_v1.md#statement) now gives the four tests with one normalization at a single prescribed width in the separated case with the mark absent from the denominator.
The [independent review](../audits/reviews/Yin_R_F0662_v1.md#finding) checks the initial equations and both coefficient recoveries.
The higher derivative argument also covers this case directly.
For three copies [four power traces on a rank-two insertion](../claims/Yin_C_F0656_v1.md#statement) suffice, even when individual words of length four have unbounded traces.
The [independent review](../audits/reviews/Yin_R_F0660_v1.md#finding) checks the deterministic criterion and its example.
For signed transposes the [constrained comparison](../claims/Yin_C_F0651_v1.md#statement) preserves the paired perturbations through the determinant expansion and rank reduction, even for unequal multiplicities.
The [independent review](../audits/reviews/Yin_R_F0655_v1.md#finding) verifies both bounds with this restricted coefficient norm and the fixed rank on both sides.
The [linked channel maps](../claims/Yin_C_F0653_v1.md#statement) recover the two terms in a paired trace even across nonsplit extensions, and the [independent review](../audits/reviews/Yin_R_F0657_v1.md#finding) also verifies both cutoff estimates in those bases.
The [two-sided determinant](../claims/Yin_C_F0654_v1.md#determinants) uses the same physical argument on both sides.
Its [independent review](../audits/reviews/Yin_R_F0658_v1.md#finding) covers nonvanishing after a rank correction and the conditional convergence criterion.
The [relative derivative on signed arrays](../claims/Yin_C_F0655_v1.md#statement) supplies the hypothesis and gives convergence for every fixed multiplicity, even when the transpose partners occur different numbers of times.
The [independent review](../audits/reviews/Yin_R_F0659_v1.md#finding) covers the common projection and [the smaller system](../claims/Yin_C_F0655_v1.md#unprojected).

<a id="noiseless"></a>
## Matching at noiseless extensions

For a fixed tuple of actual solution columns, [spread on the transformed columns](../claims/Yin_C_F0657_v1.md#statement) suffices to realize the marked responses at all ordinary sites using a fixed number of primary sites.
The test uses the [stable power of the noise ideal](../claims/Yin_C_F0657_v1.md#forcing) and permits [aggregating the concentration bounds over colors and edges](../claims/Yin_C_F0657_v1.md#partial).
The [independent review](../audits/reviews/Yin_R_F0661_v1.md#finding) covers the single-site and larger sparse supports and the submean estimate on the chosen columns.
The [resulting convergence theorem](../claims/Yin_C_F0659_v1.md#statement) works through noiseless factors without a channel identity, for all fixed multiplicities under the indicated separation or signing.
The [independent review](../audits/reviews/Yin_R_F0663_v1.md#finding) verifies both orientations on the common pool and the probability and area bounds.
For a strict numerator [stable input and output maps](../claims/Yin_C_F0661_v1.md#statement) give a direct proof with an [initial singular index bound](../claims/Yin_C_F0661_v1.md#cutoff).
The [independent review](../audits/reviews/Yin_R_F0665_v1.md#finding) checks the order of the kernel exclusions and the explicit signed quotient.
With [two triangular changes on the small border](../claims/Yin_C_F0660_v1.md#statement) the determinant is unchanged, and the difference of the middle inverses vanishes on the final compression.
The [independent review](../audits/reviews/Yin_R_F0664_v1.md#finding) covers the common flag and indicator version.
Test the rank or action on the changed tuple, counting all active auxiliary letters for the sign condition.
For [the nineteen-letter realization](../claims/Yin_C_F0663_v1.md#shearexample), one such change gives convergence even when the [original matching fails on actual samples](../claims/Yin_C_F0663_v1.md#dynamic) for every fixed pair of literal representations.
The [independent review](../audits/reviews/Yin_R_F0667_v1.md#finding) also covers the isolated-site endpoint at twice the logarithmic scale, the cost of a large diagonal and a small radius, and the positive example with two sparsely supported letters.
The endpoint concerns the first equations in that implementation.

The [quadratic invariant on a secondary star](../claims/Yin_C_F0662_v1.md#statement) obstructs a deduction of two vanishing responses from rank and prescribed assignments alone.
The [independent review](../audits/reviews/Yin_R_F0666_v1.md#finding) checks the embedding at a constant triangular block, outside the target on a nonconstant type.
The [Gram matrix test for simultaneous changes](../drafts/Yin_D_F0124.md#returns) is an unreviewed extension to events of nonsummable mass.
It uses several stars and retains the [restriction to the constant triangular block](../drafts/Yin_D_F0124.md#scope-limit).
Any use against the spectral question must address the nonconstant targets or the event of spectral failure itself.
The [positive return comparison](../claims/Yin_C_F0664_v1.md#statement) now gives convergence in probability through all fixed extensions without first matching, under either pairwise separation on the nonconstant types or the indicated signs on all active letters.
The extra two leaf equations use a reverse exchange at the alternative.
The [independent review](../audits/reviews/Yin_R_F0668_v1.md#finding) checks both the uniform average over these exchanges and the transfer using an arbitrary successful half of the probe tuples.
For almost sure convergence examine the actual prescriptions on nonconstant types for events of small probability.

<a id="weights"></a>
## Different scales of departure from exact transposition

The [weighted determinant comparison](../claims/Yin_C_F0666_v1.md#statement) allows the free diagonal squares in each paired or self-paired class to obey their transpose identities up to a separate scale.
First reduce rank while retaining both projections of every perturbation.
For the [lower estimate](../claims/Yin_C_F0666_v1.md#lower) translate in the inverse variables and control the defect after inverting again.
The [independent review](../audits/reviews/Yin_R_F0670_v1.md#finding) checks the two tail truncations and the effect of zero or very small positive weights.
The [mixed derivative criterion](../claims/Yin_C_F0667_v1.md#statement) only requires the separate directions multiplied by the corresponding weights in addition to the paired directions on the same initial inverse.
The [independent review](../audits/reviews/Yin_R_F0671_v1.md#finding) checks the freely completed determinant and the joint power traces.
Keep the same probe identifications and norm even for the separate directions.
The [sparse direction theorem](../claims/Yin_C_F0668_v1.md#statement) estimates entry derivatives before applying either trace quotient.
The [independent review](../audits/reviews/Yin_R_F0672_v1.md#finding) checks the conditional test and the common probe variables.
Use [the spread estimate for sparse forces](../claims/Yin_C_F0669_v2.md#statement) to compare the two orientations when their difference acts on all sites, including the omitted columns.
The [first review](../audits/reviews/Yin_R_F0673_v1.md#finding) found an ambiguity in the size of the idempotent.
The [independent recheck](../audits/reviews/Yin_R_F0673_v2.md#finding) verifies the norm cost for a varying choice and the application with a fixed one.
For [the two angles at the scale of the defect](../claims/Yin_C_F0672_v1.md#statement) bound the error only after reducing the equations to the minimal observed rows.
The [independent review](../audits/reviews/Yin_R_F0676_v1.md#finding) checks the absence of an extra inverse angle in this step and the use of both orientations of the physical tuple in the concentration test.

Under separation [the actual column estimate](../claims/Yin_C_F0670_v1.md#statement) gives a joint observation at the size of all actions in the ideal generated by the selected type.
The [independent review](../audits/reviews/Yin_R_F0674_v1.md#finding) checks the correction on that ideal and explains why its choice matters.
With [one conditional direction](../claims/Yin_C_F0673_v1.md#statement) at almost all positions the joint observation transfers the full scale from the marked entries to the two endpoint variables successively.
The [independent review](../audits/reviews/Yin_R_F0677_v1.md#finding) checks the hypotheses on the marks and the common units despite any multiplicities.
With a strict numerator [the site and channel comparison](../claims/Yin_C_F0671_v1.md#statement) preserves linear dependence on an arbitrarily small observation error.
The [independent review](../audits/reviews/Yin_R_F0675_v1.md#finding) verifies the two transfers, the removal of the auxiliary constant layers and the [distributional tests](../claims/Yin_C_F0671_v1.md#laws).
The [comparison of two arbitrary strict types](../claims/Yin_C_F0674_v1.md#statement) selects the second row against the entire first system before selecting a first column.
The [independent review](../audits/reviews/Yin_R_F0678_v1.md#finding) checks that the two signings agree and that the input and output phases synchronize through the bipartite graph.
The [quantitative test for actual solutions and for the identity drive](../claims/Yin_C_F0675_v1.md#statement) uses a fixed power of the minimum of the eligible sample defects.
The [independent review](../audits/reviews/Yin_R_F0679_v1.md#finding) verifies both scalar estimates, the noisy constant option and the average at the prescribed exchange distribution.
The [law criterion](../claims/Yin_C_F0676_v1.md#statement) separates the cost of covering entry discrepancies from the singular count of the deterministic median matrix.
The [independent review](../audits/reviews/Yin_R_F0680_v1.md#finding) also verifies the deterministic rank fraction on the simultaneous estimates.
The [almost sure comparison at a sublinear logarithmic cost](../claims/Yin_C_F0678_v1.md#statement) uses this criterion with the specified ideal action or all-site concentration tests.
The [independent review](../audits/reviews/Yin_R_F0682_v1.md#finding) verifies the change of coordinates keeping the observed component fixed, the original scale in the higher-rank cutoffs and the discrete example.
With [the criterion on just the nonconstant types](../claims/Yin_C_F0677_v1.md#statement), use the reverse exchange argument for convergence in probability and the summable single direction hypothesis for almost sure convergence.
The [independent review](../audits/reviews/Yin_R_F0681_v1.md#finding) checks the order of the area integral and the choice of a section.
For [the several-level count](../claims/Yin_C_F0681_v1.md#statement) the indices of the changed leaves are paid for only once.
The [independent review](../audits/reviews/Yin_R_F0685_v1.md#finding) checks the correction rank, the three sparse mixture conditions and the application when concentration gains grow arbitrarily slowly on a subsequence.
The [remaining restriction](../claims/Yin_C_F0681_v1.md#remaining) is serious for discrete laws with bounded supports.
A new test must justify summability on those laws or produce an obstruction for the actual spectrum.
The [common prescription](../claims/Yin_C_F0683_v1.md#statement) applies at arbitrarily small or zero transpose defect when the numerator is strict and every denominator factor carries noise.
Its [independent review](../audits/reviews/Yin_R_F0687_v1.md#finding) verifies both transfers, the restriction to the two ideals and the use of one replacement on the return to a positive event.
The [finite equations for variable couplings](../claims/Yin_C_F0679_v1.md#statement) retain the physical system as the kernel of the map between consecutive orders after each added layer.
The [independent review](../audits/reviews/Yin_R_F0683_v1.md#finding) checks the weighted dimension gain and exactness of the construction at zero or positive coupling.
The [estimate on all ordinary sites](../claims/Yin_C_F0680_v1.md#statement) uses the prepared exterior rows to avoid a separate exceptional coordinate space.
Its [independent review](../audits/reviews/Yin_R_F0684_v1.md#finding) verifies both ranges, the treatment of the sparse sources and the logarithmic dimension cost for each extra direction.
The [reduction to measured rows](../claims/Yin_C_F0682_v1.md#statement) keeps the common drift error on the two reduced lists.
Its [independent review](../audits/reviews/Yin_R_F0686_v1.md#finding) verifies the bounded words and the signed extraction.
The [simultaneous recovery on the base member](../claims/Yin_C_F0684_v1.md#statement) uses these estimates twice.
The [independent review](../audits/reviews/Yin_R_F0688_v1.md#finding) checks the absolute error at weight zero, sparse forcing and two logarithmic factors in dimension.
The [strict numerator comparison](../claims/Yin_C_F0685_v1.md#statement) gives the full probability limit for noisy denominator factors.
The [independent review](../audits/reviews/Yin_R_F0689_v1.md#finding) checks the three derivative tests on a single inverse, the cost of the same observations on selected probes and the compression with a varying change of basis.
With [noiseless auxiliary factors](../claims/Yin_C_F0686_v1.md#statement) the first finite test must observe the original scalar before quotienting by the successive common kernels.
The [independent review](../audits/reviews/Yin_R_F0690_v1.md#finding) also verifies the [two-layer example](../claims/Yin_C_F0686_v1.md#example) excluding recovery of the whole input.
The [extension of the three base estimates](../claims/Yin_C_F0687_v1.md#statement) uses words that vanish on the discarded inputs.
The [independent review](../audits/reviews/Yin_R_F0691_v1.md#finding) checks how the full sparse force is recovered after applying the quotient.
On the alternative member use the [first two powers of the noise ideal](../claims/Yin_C_F0688_v1.md#statement) and a variation on a fixed column.
The [independent review](../audits/reviews/Yin_R_F0692_v1.md#finding) checks exact correction, the finite products and uniformity for possible choices of the replaced leaf.
Together these give [convergence in probability on every size for a strictly expanding numerator](../claims/Yin_C_F0685_v2.md#statement).
The [independent review](../audits/reviews/Yin_R_F0689_v2.md#finding) verifies both substitutions on a common schedule, including the different sets of sites for the two equations.

## Coupled perturbations and two-point laws

For repeated factors the [cost of prescribing an isolated repeated unit](../claims/Yin_C_F0689_v1.md#statement) need not be linear in the reciprocal of the defect.
The [independent review](../audits/reviews/Yin_R_F0693_v1.md#finding) checks the multiple zero on the opposite block and the realization with the two prescribed gauges.
Allow upper triangular entries to accompany the diagonal ones.
The [rank reduction with coupled perturbations](../claims/Yin_C_F0690_v1.md#statement) allows arbitrary coefficients on both orientations of a site matrix.
The [independent review](../audits/reviews/Yin_R_F0694_v1.md#finding) checks the compression for each eigenvalue and both asymptotic implications of the derivative test.
The [singular estimate for the stack](../claims/Yin_C_F0691_v1.md#statement) uses a common pair of scalar Gaussian lists and a noise pairing extracted from the measured quotient.
The [independent review](../audits/reviews/Yin_R_F0695_v1.md#finding) checks the conditional test uniformly over all admitted coefficients.
The [determinant comparison in varying algebras](../claims/Yin_C_F0692_v1.md#statement) uses the simple matrix quotient of the limiting representation to repair small singular values.
The [independent review](../audits/reviews/Yin_R_F0696_v1.md#finding) checks both orientations without adding an unwanted second determinant.
For [scalar shifts of signed arrays](../claims/Yin_C_F0694_v1.md#statement) group the sites in pairs internally and return to individual sites before applying the rank test.
The [independent review](../audits/reviews/Yin_R_F0698_v1.md#finding) verifies the degree bounds for the whole active square and the singular estimate on the moving compression.
The [first proof for arbitrary cyclic tuples](../claims/Yin_C_F0693_v1.md#second) failed in the [second optimization](../audits/reviews/Yin_R_F0697_v1.md#finding).
The [joint minimum](../claims/Yin_C_F0693_v2.md#boundary) gives the weighted inequality directly and a single finite test for every cyclic tuple of the prescribed order.
The [new independent review](../audits/reviews/Yin_R_F0697_v2.md#finding) checks the projected drift and verifies the repair, including the uniform all-site bound with jointly injective noises.
The stronger [two separate dimension estimates](../drafts/Yin_D_F0105.md#objective) are an exploratory alternative, unnecessary for this deduction.
For arbitrary common noise kernels, [recovery on products through the active idempotent](../claims/Yin_C_F0695_v1.md#statement) uses coefficient bounds even if the dimension of their span drops.
The [independent review](../audits/reviews/Yin_R_F0699_v1.md#finding) checks the two distinct sparse tests and the restriction to products of prescribed complexity.
The [identity prescriptions for varying coefficients](../claims/Yin_C_F0696_v1.md#statement) correct each matrix of the prescribed list with no lower bound for its norm.
The [independent review](../audits/reviews/Yin_R_F0700_v1.md#finding) checks the rank and degree costs and the reverse assignment probabilities.
For a [transpose defect of sublinear rank after subtracting a scalar](../claims/Yin_C_F0697_v1.md#statement) one can choose deterministic shifts and retain exact signs on the changes used in both cuts.
The [independent review](../audits/reviews/Yin_R_F0701_v1.md#finding) checks the order of the exposures and the zero-threshold criterion.
Together these yield [the probability and centered limits for an arbitrary flag](../claims/Yin_C_F0698_v1.md#statement) under that rank hypothesis.
The [independent review](../audits/reviews/Yin_R_F0702_v1.md#finding) verifies both orientations on the original samples and the rank reduction after the common compression.
For [several classes of sites](../claims/Yin_C_F0699_v1.md#statement) the [independent review](../audits/reviews/Yin_R_F0703_v1.md#finding) verifies the common input on the noise rows and the first factor on an observed class.
The [rectangular estimate](../claims/Yin_C_F0700_v1.md#statement) gives a common inverse outside a small set for each prescribed test.
Its [independent review](../audits/reviews/Yin_R_F0704_v1.md#finding) checks the conditional law on the two rectangles and differing dimensions of the class outputs.
A [sample choice of finitely many diagonal shifts](../claims/Yin_C_F0701_v1.md#statement) can be transferred to classes chosen on the diagonal data alone.
The [independent review](../audits/reviews/Yin_R_F0705_v1.md#finding) checks the disjoint square and the conditional subsequences.
For [several drifts with two identity expansions](../claims/Yin_C_F0702_v1.md#statement) the [independent review](../audits/reviews/Yin_R_F0706_v1.md#finding) checks the word coefficients and the two uses of sparsity.
The resulting [finite-label probability limit](../claims/Yin_C_F0703_v1.md#statement) assumes noise on every strict factor.
Its [independent review](../audits/reviews/Yin_R_F0707_v1.md#finding) checks the enlarged determinant algebra and the example with two values.
The [extra scalar on the observed class](../claims/Yin_C_F0704_v1.md#statement) separates the empty word from the positive products.
Its [independent review](../audits/reviews/Yin_R_F0708_v1.md#finding) checks exactly which maps must stay injective.
For [a different change of channels on each class](../claims/Yin_C_F0705_v1.md#statement) the [independent review](../audits/reviews/Yin_R_F0709_v1.md#finding) checks the simultaneous stack estimate for the actual pencil.
[Observations starting on one class](../claims/Yin_C_F0706_v1.md#statement) recover the positive products through its active selector.
The [independent review](../audits/reviews/Yin_R_F0710_v1.md#finding) distinguishes sparse forces on every class from corrections allowed on just the designated one.
[Maps between the active coordinates](../claims/Yin_C_F0707_v1.md#directions) on different classes have bounded expressions even in the presence of noiseless summands.
The [independent review](../audits/reviews/Yin_R_F0711_v1.md#finding) checks the determinant comparison and original transpose equation.
Together these remove the noise restriction in the [finite diagonal theorem](../claims/Yin_C_F0703_v2.md#statement).
The [independent review](../audits/reviews/Yin_R_F0707_v2.md#finding) verifies both cuts within one class and the common final compression.
[A block correction on the whole pencil](../claims/Yin_C_F0708_v1.md#statement) only tests the sum of errors with their actual coefficients.
Its [independent review](../audits/reviews/Yin_R_F0712_v1.md#finding) checks the conditional median argument for the original independent letters and the separation in every allowed diagonal basis.
For [independent signed summands](../claims/Yin_C_F0709_v1.md#statement) keep all the generators while taking both marks from a single large coefficient.
The [independent review](../audits/reviews/Yin_R_F0713_v1.md#finding) verifies uniformity when a component vanishes, and the example at an exponentially small relative scale.
The [vector entry estimates](../claims/Yin_C_F0710_v1.md#statement) allow dependent coefficients at one unordered pair with a lower covariance bound in the normalized coordinates.
The [independent review](../audits/reviews/Yin_R_F0714_v1.md#finding) checks the fresh rectangle and the additional signs required for the exterior estimates.
With [one oblique direction of conditional variation](../claims/Yin_C_F0711_v1.md#statement) the two resolvent terms use reciprocal phases.
The [independent review](../audits/reviews/Yin_R_F0715_v1.md#finding) checks both orders, the expansion after flipping the direction and the three-point separation.
[A common direction on a positive fraction of the entries](../claims/Yin_C_F0712_v1.md#statement) suffices on one marked letter per nonconstant type.
The [independent review](../audits/reviews/Yin_R_F0716_v1.md#finding) checks the source on the leaf class, the correction on the center class and the four-edge separation under all diagonal changes of basis.
[Two transverse primary changes](../claims/Yin_C_F0713_v1.md#statement) remove the directional and conditional variance assumptions, keeping the normalized covariance and diagonal conditions.
The [independent review](../audits/reviews/Yin_R_F0717_v1.md#finding) checks the correction with two matrices on each axis and the scalar system with determinant equal to the squared modulus of the actual increment.
The [three-point test on all quadruples](../drafts/Yin_D_F0109.md#scope) examines how few parallel differences can remain in any common diagonal basis.
The [triangular combination](../claims/Yin_C_F0714_v1.md#statement) rules out both auxiliary observation estimates without a covariance restriction, even at positive definite covariance tending to a singular limit.
The [independent review](../audits/reviews/Yin_R_F0718_v1.md#finding) checks each failure rate and the distinction from a spectral counterexample.
For the [single oblique line](../drafts/Yin_D_F0109.md#line) retain the two physical orientations and their actual channel coefficients.
The [triangular reduction in the working example](../drafts/Yin_D_F0109.md#triangular) suggests retaining a nonnormal diagonal block on the singular samples when testing the spectral conclusion itself.
For [bounded signed entries](../claims/Yin_C_F0715_v1.md#statement) one can use polynomially many copies of each conditional row and count the chosen leaves once over several levels.
The [independent review](../audits/reviews/Yin_R_F0719_v1.md#finding) checks the complex lift and the rank estimate for approximate interpolation.
This gives almost sure weak convergence even for two-point laws with both masses bounded below.
The [sparse example](../claims/Yin_C_F0715_v1.md#conclusion) rules out the same bound on arbitrary small sets.
The [sparse signed result](../claims/Yin_C_F0719_v1.md#statement) uses a common quantile and an augmented Gram determinant to remove a sublinear number of sites before sampling each row.
Its [independent review](../audits/reviews/Yin_R_F0723_v1.md#finding) checks the conditional fair signs, the Bernoulli range above the power \(1/2\) in the sense \(p_n\ge c n^{-1/2+\delta}\), and the [failure on arbitrary corrected solutions](../claims/Yin_C_F0719_v1.md#limit) when \(np_n^2\le n^{o(1)}\) and \(np_n\to\infty\).
That example has an invertible denominator and selfadjoint output.
The [full equations on the omitted sites](../claims/Yin_C_F0724_v1.md#statement) restore the Gaussian terms before the second exterior test.
The [independent review](../audits/reviews/Yin_R_F0728_v1.md#finding) checks the conditional fluctuation calculation and both restorations.
The [order statistic calculation](../drafts/Yin_D_F0115.md#normalization) retains another possible normalization for the smaller degrees.
A [count over site and level pairs](../claims/Yin_C_F0725_v1.md#statement) now permits arbitrary supports and every flag under the stated signed fluctuation and diagonal conditions.
The [independent review](../audits/reviews/Yin_R_F0729_v1.md#finding) verifies the physical bound on restoration length and the cost of the missing coordinates in every row.
For a pure standardized Bernoulli upper entry this permits a different success parameter in \([n^{-1+\delta},1/2]\) at every position with zero diagonals.
The [isolated vertex example](../claims/Yin_C_F0724_v1.md#pairs) tests the limit of one paired-row argument at slower degree growth.
For near-collinear entries in probability, [a single replacement and few exposed centers](../claims/Yin_C_F0716_v1.md#statement) reduce the prediction to a prescribed space.
The [independent review](../audits/reviews/Yin_R_F0720_v1.md#finding) checks the conditional test and the need for the noises alone to be jointly injective.
The [ordered rectangular bound](../claims/Yin_C_F0717_v1.md#statement) uses both directions of the same edge with one independent scalar.
The [independent review](../audits/reviews/Yin_R_F0721_v1.md#finding) checks the rank gain and the old projection across the ordered intervals.
The [ordered observation and response](../claims/Yin_C_F0718_v1.md#statement) restore the exposed centers and use one direction throughout the fresh rectangle.
The [independent review](../audits/reviews/Yin_R_F0722_v1.md#finding) checks the rank paid for the omitted output rows and the reverse average.
The [common direction estimate](../claims/Yin_C_F0720_v1.md#statement) allows the weights to vary among centers and uses just one tuple of probes after full recovery at a prescribed level.
Its [independent review](../audits/reviews/Yin_R_F0724_v1.md#finding) requires the contraction identity on every selected leaf even if its edge to the chosen common center was never marked.
The [separate projected scalar calculation](../drafts/Yin_D_F0112.md#scalar) is a working alternative after the old output projection has been fixed.
The [second scale for the ordered equations](../claims/Yin_C_F0721_v1.md#statement) gives recovery on all ordinary sites using regular rows in the last step.
The [independent review](../audits/reviews/Yin_R_F0725_v1.md#finding) checks both directions separately at equality and the dependence of the admissible irregular fraction on the desired tolerances.
This proves the [probability limit for one common upper phase per letter](../claims/Yin_C_F0722_v1.md#statement) when every strict factor carries noise.
The [independent review](../audits/reviews/Yin_R_F0726_v1.md#finding) includes the [nonnormal sample with singular odd denominators](../claims/Yin_C_F0722_v1.md#example).
For the [signed rank condition with arbitrary real diagonal shifts](../claims/Yin_C_F0723_v1.md#statement) every strict flag is allowed.
Its [independent review](../audits/reviews/Yin_R_F0727_v1.md#finding) checks the contracted terminal indices, simultaneous choice at the center and the recovery of each prescribed direction.
The [two-order theorem with noiseless factors](../claims/Yin_C_F0726_v1.md#statement) gives convergence in probability for a common upper phase on each letter and one prevalent diagonal value per letter.
Its [independent review](../audits/reviews/Yin_R_F0730_v1.md#finding) checks the repeated-color identity and recovery in both directions from the two ends.
The [simultaneous disk prescription](../claims/Yin_C_F0727_v1.md#prescription) treats the responses for two dependent real components on each axis as one column.
The [independent review](../audits/reviews/Yin_R_F0731_v1.md#finding) checks its full force conditions and the level count.
This proves [almost sure convergence for dependent components](../claims/Yin_C_F0728_v1.md#statement) at arbitrary relative weights under the normalized fluctuation and covariance assumptions with zero diagonals.
Its [independent review](../audits/reviews/Yin_R_F0732_v1.md#finding) checks the two replacements and the relative area after choosing leaves.
For rotating directions the [finite systems on ordered sites](../claims/Yin_C_F0729_v1.md#statement) give a common recovery space even for unbounded input coordinates.
The [independent review](../audits/reviews/Yin_R_F0733_v1.md#finding) checks the rank test with added Gaussian sources.
Use [the two estimates for ordered real vectors](../claims/Yin_C_F0730_v1.md#statement) separately.
The [independent review](../audits/reviews/Yin_R_F0734_v1.md#finding) checks the common space on the interior and the unprojected estimate on the full square with zero additional observation space.
The [prescription for the two orders](../claims/Yin_C_F0731_v1.md#statement) uses the latter to recover the Gaussian coefficients and then tests successive intervals at both ends.
Its [independent review](../audits/reviews/Yin_R_F0735_v1.md#finding) checks the use of full forces, the middle half for the primary and secondary sites, and the rank count on disks of radius at least \(n^{-1/4}\).
The [almost sure comparison with rotating phases](../claims/Yin_C_F0732_v1.md#statement) applies on both one and two directions per letter under the zero diagonal and fluctuation hypotheses.
Its [independent review](../audits/reviews/Yin_R_F0736_v1.md#finding) includes the [divergence of the uncentered disk averages](../claims/Yin_C_F0732_v1.md#example) with a singular triangular denominator, bounded raw entries and bounded free output.
The [rectangular estimate with growing channel dimension](../claims/Yin_C_F0733_v1.md#statement) uses both orders of each independent vector before taking the Fourier bound.
The [independent review](../audits/reviews/Yin_R_F0737_v1.md#finding) checks the codimension cost of their cross terms and the entropy of the projected singular values.
The [weighted spaces of products](../claims/Yin_C_F0734_v1.md#statement) give a lower bound proportional to \((1+p)^{-3}\) for the gain on the kernel of one observed scalar, with \(p\) the complex dimension.
The [independent review](../audits/reviews/Yin_R_F0738_v1.md#finding) checks the decay in \(5p^2\) steps and the use of real subspaces.
For [recovery on the full square](../claims/Yin_C_F0735_v1.md#statement) normalize after selecting consecutive comparable row norms and then restore the long words on all sites.
The [independent review](../audits/reviews/Yin_R_F0739_v1.md#finding) verifies the independent translations at each fixed restriction and the length bound for arbitrary noiseless flags.
The [row count for a growing tuple](../claims/Yin_C_F0736_v1.md#statement) keeps the loss in logarithmic interpolation rank at \(O(hn\log\log n)\).
Its [independent review](../audits/reviews/Yin_R_F0740_v1.md#finding) checks the event on all rows before choosing the subset where the samples pass.
For [signed components at subpower degrees](../claims/Yin_C_F0737_v1.md#statement) this proves almost sure weak and centered convergence under the displayed bound with zero diagonals, without a lower bound on the smaller weight.
Its [independent review](../audits/reviews/Yin_R_F0741_v1.md#finding) checks the separation of \(h\) levels by products of two-level actions.
This use of the same leaf assignment at many levels avoids changing the primary lists across alternatives.
For unbounded input tails [the conditional difference estimate](../claims/Yin_C_F0738_v1.md#statement) uses a common record for both copies at one pair and independent new records for the additional row tests.
The [independent review](../audits/reviews/Yin_R_F0742_v1.md#finding) checks clipping for the rank estimate and use of the original columns and forces in the recovery.
The [spectral comparison with unbounded offsets](../claims/Yin_C_F0739_v1.md#statement) permits a decreasing variance share in the bounded part.
The [independent review](../audits/reviews/Yin_R_F0743_v1.md#finding) checks the conditional occupancy costs and the additional old variables, under the fixed lower bound on full component covariance.
At [logarithmic expected degree](../claims/Yin_C_F0740_v1.md#statement), even the responses of the physical inverse can have a growing number of independent coordinates supported on only a subpower number of values in one fresh row.
The [independent review](../audits/reviews/Yin_R_F0744_v1.md#finding) verifies the loss for the previous estimate and the [spectral limit in the example](../claims/Yin_C_F0740_v1.md#spectrum).
The [checked Fock model](../audits/literature/Miy22/Yin_U001.md#mathematical-setting) supplies the requested attribution for the local proof of the free lower bound.
The [ordered rectangular estimate](../claims/Yin_C_F0741_v1.md#statement) allows the measured row spaces to change between intervals.
Its [independent review](../audits/reviews/Yin_R_F0745_v1.md#finding) checks the projected tests on the different rectangles with one common choice of the unknown columns.
In the [recovery from a positive fraction](../claims/Yin_C_F0742_v1.md#statement) the additional short products on the drive sites have dimension bounded independently of the number of levels.
The [independent review](../audits/reviews/Yin_R_F0746_v1.md#finding) checks both propagation in squared norm and the quotient by these extra products.
For [rotating phases with zero diagonal](../claims/Yin_C_F0743_v1.md#statement) this gives almost sure weak convergence with both components under (1) and the eventual entry bound (2).
The [independent review](../audits/reviews/Yin_R_F0747_v1.md#finding) checks this coupling condition, the loss in the two ordered observations and the centered comparisons.
The [working calculation](../drafts/Yin_D_F0120.md#scope) also includes [an alternative sufficient condition](../drafts/Yin_D_F0120.md#recovery) for support anywhere in the order.
That alternative has no separate review here.

For a single upper direction with an arbitrary diagonal and noiseless factors, the [three systems](../claims/Yin_C_F0744_v1.md#statement) separate ordinary products, phase differences and diagonal variations.
The [independent review](../audits/reviews/Yin_R_F0748_v1.md#finding) verifies the gain at a separated source and recovery with a repeated color on all but a small fraction.
The [working argument for restoring the exceptional sites](../drafts/Yin_D_F0118.md#ends) uses additional hypotheses on the distribution of the diagonal data in the site order.
With [three choices of the normalization](../claims/Yin_C_F0745_v1.md#statement) both signs are recovered off any prescribed small fraction.
The [independent review](../audits/reviews/Yin_R_F0749_v1.md#finding) also verifies the [physical example](../claims/Yin_C_F0745_v1.md#bad-profile) at a jump of the diagonal profile.
There the norm of the incoming coefficients of one column can tend to zero in mean square while a required terminal coordinate stays equal to one.
The [new choice of selector](../claims/Yin_C_F0746_v1.md#statement) leaves a repeated color at the end of each word and permits a diagonal correction at the first inverse of the middle map.
The [independent review](../audits/reviews/Yin_R_F0750_v1.md#finding) checks the auxiliary contractions and the condition on the prefix at the observed shift.
A [single set of columns](../claims/Yin_C_F0747_v1.md#statement) suffices for the response at sites in arbitrary order, provided (1) holds on the actual identity solution.
The [independent review](../audits/reviews/Yin_R_F0751_v1.md#finding) checks the different row spans, the deleted rows and the averaging of exchanges.

The [weighted products of triangles](../claims/Yin_C_F0748_v1.md#statement) allow a change of order on the first step and a common omission for a finite collection of intervals.
The [independent review](../audits/reviews/Yin_R_F0752_v1.md#finding) verifies the path and interpolation counts, including the separate bounds on the coefficients at each word.
In the [selection at two scales](../claims/Yin_C_F0749_v1.md#statement) a projection trace argument protects the positive fractions for all the drive pools.
The [independent review](../audits/reviews/Yin_R_F0753_v1.md#finding) verifies the weighted estimates and the order of the tolerances.
The [full equations at the remaining sites](../claims/Yin_C_F0750_v1.md#statement) keep the difference of the two directions in the prefix during elimination.
This gives the needed active products and the actual sparse drives without estimating each unweighted terminal value at every column.
The [independent review](../audits/reviews/Yin_R_F0754_v1.md#finding) checks why the common omission can be sublinear while the initial observation tolerance is fixed.
The extra central leaf in each group controls the unscaled forces and the other pools recover the affine coefficients.
For [one common upper phase per letter](../claims/Yin_C_F0751_v1.md#statement) these estimates give the full weak and centered conclusions in probability with arbitrary (D-trunc) and arbitrary flags.
Use the actual Moore–Penrose convention including every singular size.
The [independent review](../audits/reviews/Yin_R_F0755_v1.md#finding) checks the uses of the same probe tuple, the directions on the original unit balls and the passage from one level to the limit.
The [example with a sparse third letter](../claims/Yin_C_F0751_v1.md#example) has two silent layers, distinct diagonal data and a singular denominator on every odd size.
Its ordinary unit disk averages diverge along those sizes.
The result leaves arbitrary variation of the phases among pairs and full-sequence almost sure convergence open in general.
For [two correlated components with a common rotation](../claims/Yin_C_F0752_v1.md#statement) the first observation, the estimate on both signs and the weighted exterior test use the entire pair records.
The [independent review](../audits/reviews/Yin_R_F0756_v1.md#finding) checks that the normalization may use the joint maximum even when a component weight vanishes.
The [primary difference in both equations](../claims/Yin_C_F0753_v1.md#statement) now gives the active observations and the response on either of two drives per axis.
The [independent review](../audits/reviews/Yin_R_F0757_v1.md#finding) checks the recurrence and the least stretch required on both sets of positions.
The [physical limit](../claims/Yin_C_F0754_v1.md#statement) verifies those stretches by separating the real candidate vectors in each mask pool.
The [independent review](../audits/reviews/Yin_R_F0758_v1.md#finding) checks the two tests at one exchange, including the case of arbitrarily small second weight.
In particular a fixed positive gap between the absolute pseudovariance and one outside \(o(n^2)\) pairs suffices, allowing any orientation there.
The conclusion under the stated component hypotheses is in probability.
It allows other letters on individual lines with one common phase per letter.

For phases varying among pairs, the [return estimate for almost all leaves](../claims/Yin_C_F0755_v1.md#statement) supplies observations on a common member with a bounded number of possible replacements.
The [independent review](../audits/reviews/Yin_R_F0759_v1.md#finding) checks the simultaneous representation of the center vectors and the exposure on the two cuts.
To use this estimate one needs the prescribed dependence on the center even at pairs that were never marked.
The [joint linear fit](../claims/Yin_C_F0756_v1.md#statement) follows an entire combination of signed transpose differences with a free fitted diagonal.
The [independent review](../audits/reviews/Yin_R_F0760_v1.md#finding) checks the linear dependence on the threshold without a lower bound for the limiting coefficient matrix.
With [deterministic site multipliers](../claims/Yin_C_F0757_v1.md#statement) the simultaneous stack estimate does not need finitely many distinct site values.
The [independent review](../audits/reviews/Yin_R_F0761_v1.md#finding) verifies both Gaussian widths and the source and adjoint on the enlarged kernel spaces.
For arbitrary pair phases, zero diagonal and noise on every strict layer, [the two measured equations](../claims/Yin_C_F0758_v1.md#statement) give linear precision on both paths and sparse forces.
The [independent review](../audits/reviews/Yin_R_F0762_v1.md#finding) verifies that each remaining root controls all ordinary sites, with sublinear root exceptions allowed for each solution.
The [common coordinates](../claims/Yin_C_F0759_v1.md#statement) then keep the spectral degree bounded after choosing the reference.
The [independent review](../audits/reviews/Yin_R_F0763_v1.md#finding) distinguishes the explicit site changes and fixed reference lists from the local inverse expressions used only for the path identities.
The [two prescribed responses](../claims/Yin_C_F0760_v1.md#statement) test the original letter and the scaled second orientation together.
The [independent review](../audits/reviews/Yin_R_F0764_v1.md#finding) checks that the grouped primary changes share one representation and that an interpolated change uses the actual increments.
On [arbitrary pair-dependent lines with zero diagonal](../claims/Yin_C_F0761_v1.md#statement), use the scaled estimate from the **same exchange** to replace the ratio of the two increments by the site ratio in the direct reading.
This gives a common dependence on the center even at the pairs not selected for exchange.
The [independent review](../audits/reviews/Yin_R_F0765_v1.md#finding) checks both endpoint transfers and the determinant comparison through all sizes.
The result is in probability for every realization with noise on every strict layer.
For [arbitrary entry laws under (L-off) and (D-trunc)](../claims/Yin_C_F0762_v1.md#statement), use deterministic medians only to validate the rank comparison.
Each actual exchange uses its own pair of increments.
The drift absorbs both the small diagonal on ordinary sites and the fitted diagonal in the signed difference.
The [independent review](../audits/reviews/Yin_R_F0766_v1.md#finding) verifies these three uses and the retention of all original diagonal outliers in the actual kernel and determinant.
This gives weak convergence in probability, convergence of the mean probabilities and convergence of all finite centered disk norms in every positive finite moment when every strict layer in the three groups carries noise.

The absence of noise on a strict layer obstructs two separate steps of this proof.
On a layer with drift one and no noise every sum in [the identity (23)](../claims/Yin_C_F0759_v1.md#frames) is zero.
The noise maps on the full dual in [the two measured equations](../claims/Yin_C_F0758_v1.md#transport) can also lose joint injectivity.
The [first noise power](../claims/Yin_C_F0688_v1.md#pair) avoids the full dual in part of the transfer, but can exclude the identity required in [the evaluation of the bilinear form at the identity](../claims/Yin_C_F0758_v1.md#full).
In particular a larger observation set or a smaller error in the fit does not suffice by itself.
Keep the last physical letter when crossing a layer without noise and test the extra force at that letter.

<a id="terminal"></a>
### The physical last letter and layers without noise

The [first-power comparison](../claims/Yin_C_F0766_v1.md#statement) now applies directly to the original entry laws, including all constant extensions, and to an observation missing a sufficiently small fixed fraction.
The [independent review](../audits/reviews/Yin_R_F0770_v1.md#finding) checks the linear precision and the localized inverse on the minimal system with its scalar observation.
It gives the required identity at the last physical letter on almost all pairs.
For [the reverse map at an arbitrary site](../claims/Yin_C_F0767_v1.md#reverse) border the physical drift by the input read on the noisy layers and its flip.
On a layer without noise this square reduces to the invertible drift.
The [independent review](../audits/reviews/Yin_R_F0771_v1.md#finding) verifies the right inverse on the noisy part and the common degree bound under the stated assumptions on the terminal blocks.
Under [separate phase norm bounds](../claims/Yin_C_F0768_v1.md#statement) the physical equation retains its original last noise and gives every ordinary site and the indicated sparse sources.
The [independent review](../audits/reviews/Yin_R_F0772_v1.md#finding) checks the two ranges of the exterior test and the example with unboundedly many different phase columns.
For [arbitrary flags under those phase bounds](../claims/Yin_C_F0769_v1.md#statement) this proves weak convergence in probability of the original singular samples, convergence of their mean probabilities and convergence of the centered local norms in all positive finite moments.
The [independent review](../audits/reviews/Yin_R_F0773_v1.md#finding) confirms that the two corrections use the same exchange and checks the volume at all strict layers.
Here the diagonal is zero.

A phase discrepancy supported even on a matching can violate the separate norm bounds.
For a sparse set of exceptional pairs with no degree bound, substitute the physical equation until its last term has reached the stable noise ideal.
Use the [matrix restriction](../claims/Yin_C_F0763_v1.md#statement) to compare a whole matrix acting on each random column, with the right projection used only to read a diagonal.
The [independent review](../audits/reviews/Yin_R_F0767_v1.md#finding) verifies that a zero diagonal alone does not permit the two contributions to be separated.
The [column estimate](../claims/Yin_C_F0764_v1.md#statement) permits an omission common to different changes in the first range.
The [independent review](../audits/reviews/Yin_R_F0768_v1.md#finding) checks the second range and the additional Gaussian probes for one sampled member.
When the corrections overlap, the [site spaces and polynomial count](../claims/Yin_C_F0765_v1.md#statement) permit testing disjoint triples without requiring disjoint correction supports.
The [independent review](../audits/reviews/Yin_R_F0769_v1.md#finding) requires nonzero triple sums and joint differential independence at the evaluation points.
The [response with the corrected terminals](#arbitrary-laws) now provides this prescription in the comparison at a fixed level.

For a coefficient space depending on the unexposed entries one must account for the restoration of the exterior inputs in the original equation.
The [conditional test using the restoration cost](../claims/Yin_C_F0770_v1.md#statement) permits an operator selected using the rectangle in the lower bound.
The [independent review](../audits/reviews/Yin_R_F0774_v1.md#finding) checks the finite parameter count and points out that terms using intermediate sites of the tested support still need separate control.
The [matrix restriction modulo arbitrary diagonals](../claims/Yin_C_F0771_v1.md#statement) gives a sufficient singular count after removing scalar components from the columns.
The [independent review](../audits/reviews/Yin_R_F0775_v1.md#finding) checks the same conclusion under continuous dependence on the right contraction.
Keep the distinction between the singular count, the error in the original equations and the choice of a common omission before the remaining changes.
The [weighted last direction](../claims/Yin_C_F0772_v1.md#statement) now gives a reading on most sites with small exceptional mass for the squared-difference law, for arbitrary upper entries and all strict layers.
The [independent review](../audits/reviews/Yin_R_F0776_v1.md#finding) checks the conditional candidate distribution and the application on the first noise power.
With sign and site ratios outside \(o(n^2)\) pairs the following argument now recovers both readings and gives the limit.
The [first sampling proof](../claims/Yin_C_F0773_v1.md#statement) used a sign estimate with an insufficient dependence on dimension, as the [first review](../audits/reviews/Yin_R_F0777_v1.md#finding) explains.
The [repaired count](../claims/Yin_C_F0773_v2.md#signs) gives the needed divisor in the estimate for sign patterns.
The [new review](../audits/reviews/Yin_R_F0777_v2.md#finding) checks the sparse graph, the count, the packet representations and the reverse weights.
Predictions from [a sublinear number of numerical coordinates](../claims/Yin_C_F0774_v1.md#statement) can now include the values of the chosen centers.
The [independent review](../audits/reviews/Yin_R_F0778_v1.md#finding) verifies the exact equations and their use before taking positive sections.

The [physical and sparse readings](../claims/Yin_C_F0775_v1.md#statement) recover the terminal through the exceptional pairs by keeping the original defect and testing its small part in a second equation.
The [independent review](../audits/reviews/Yin_R_F0779_v1.md#finding) checks the right evaluation and the separate spanning on every active diagonal copy.
The [overlapping response prescription](../claims/Yin_C_F0776_v1.md#statement) charges the rank remainder before choosing how small the reverse error probability must be.
The [independent review](../audits/reviews/Yin_R_F0780_v1.md#finding) verifies the net saving at disjoint triples and the reverse average on the original law.
Together these yield [the probability limit through all sizes](../claims/Yin_C_F0777_v1.md#statement) for arbitrary extensions and (D-trunc), with mean weak convergence and all finite positive moments for the centered local norm errors.
The [independent review](../audits/reviews/Yin_R_F0781_v1.md#finding) checks the original completion, the compression at all levels and the [odd singular example](../claims/Yin_C_F0777_v1.md#example).
There the exceptional real off-diagonal part has rank \(n-o(n)\) and the ordinary disk averages diverge.

For arbitrary upper laws the [successive expected matrix estimates](../claims/Yin_C_F0778_v1.md#statement) fix the diagonal corrections from the laws, with a left contraction that may depend on the actual records.
The [independent review](../audits/reviews/Yin_R_F0782_v1.md#finding) specifies why the full coefficient estimate uses the limit at zero regularization.
A [change on the silent input complement](../claims/Yin_C_F0779_v1.md#statement) permits an additional strictly triangular term while preserving the original diagonal blocks and a common degree bound.
Its [independent review](../audits/reviews/Yin_R_F0783_v1.md#finding) separates the bounded expansions in the determinant comparison from the polynomial cost of testing the old paths.

<a id="ordered"></a>
### Testing different letters on their own sets of sites

The [angular projections and the conditional test](../claims/Yin_C_F0780_v1.md#statement) keep each physical entry and its signed reflection together.
The [independent review](../audits/reviews/Yin_R_F0784_v1.md#finding) checks the conditional lower bound, including the cost of using two independent copies.
Use [separate domains in a fixed order](../claims/Yin_C_F0781_v1.md#statement) when the choice for one mark needs the sampled values of earlier letters.
The [independent review](../audits/reviews/Yin_R_F0785_v1.md#finding) verifies the mixed derivative induction and choice of earliest insertion in the trace.
This permits a common smaller compression after all the tests, provided each derivative uses the same matrix and retains the earlier variable domains.
The [direct diagonal step](../claims/Yin_C_F0782_v1.md#statement) retains a signal that could vanish if the diagonal itself were projected away.
Its [independent review](../audits/reviews/Yin_R_F0786_v1.md#finding) checks that the numerical sizes pass to general laws with a witness for each specified collection.

In [the first version of the angular representations](../claims/Yin_C_F0783_v1.md#incidence) the exceptional set in (2) preceded the choice of a common family.
The [counterexample](../audits/reviews/Yin_R_F0787_v1.md#finding) chooses the family to vanish just at one selected leaf's neighbors.
The [repaired test](../claims/Yin_C_F0783_v2.md#incidence) has one probability event on which each common family has its own exceptional leaves.
The [new review](../audits/reviews/Yin_R_F0787_v2.md#finding) verifies both representations with this order, including the weighted draw of the two endpoints.
When the masks use the probe draws, the [simultaneous Gaussian estimate](../claims/Yin_C_F0784_v1.md#statement) allows a subsequent independent choice of one tuple.
The [independent review](../audits/reviews/Yin_R_F0788_v1.md#finding) checks the earlier masks and the requirement to use one complementary square at the end of the selection.

A [logarithmic number of additional parameters](../claims/Yin_C_F0785_v1.md#statement) in the phase list is allowed by both the polynomial count and the finer mesh in the input comparison.
Its [independent review](../audits/reviews/Yin_R_F0789_v1.md#finding) checks the prescribed root domain, which can be smaller than the set of observed sites.
For exceptional input columns use [the full distribution of directions](../claims/Yin_C_F0786_v1.md#statement).
The [independent review](../audits/reviews/Yin_R_F0790_v1.md#finding) verifies that a common matrix witness can be used before integrating the directional tests.
The [unit completion on a common set](../claims/Yin_C_F0787_v1.md#statement) gives targets from a logarithmic list of rows.
Its [independent review](../audits/reviews/Yin_R_F0791_v1.md#finding) checks the rational unit formula and the costs of all the discrete choices.

The [physical equation on the silent complement](../claims/Yin_C_F0788_v1.md#equation) now uses only finitely many successive corrections.
The [independent review](../audits/reviews/Yin_R_F0792_v1.md#finding) verifies the drift identity, the previous noise and the two limits for the numerical choices.
In [the selection of common angular targets](../claims/Yin_C_F0789_v1.md#statement) the permitted small-pool loss can be chosen before the arbitrarily small large-pool loss.
The [independent review](../audits/reviews/Yin_R_F0793_v1.md#finding) charges low-degree centers by the number of their marks and requires the positive box for the chosen target.
The [criterion for one omission](../claims/Yin_C_F0790_v1.md#statement) combines disjoint violations on the original equations.
Its [independent review](../audits/reviews/Yin_R_F0794_v1.md#finding) checks the common restoration and distinguishes the short test for all choices from the long test on the sampled member.

<a id="arbitrary-laws"></a>
### From typical columns to the full probability limit

The [preliminary readings](../claims/Yin_C_F0791_v1.md#statement) separate the direct and child costs at a typical column.
Their [independent review](../audits/reviews/Yin_R_F0795_v1.md#finding) checks the first pure crossing and the additional exceptional roots of an incident observation.
Use [the two common omissions](../claims/Yin_C_F0792_v1.md#statement) to restore these costs on the sampled member.
The [independent review](../audits/reviews/Yin_R_F0796_v1.md#finding) verifies both singular counts after reapplying the original equations to the final supports.
The individual readings extended to every retained input use the stable ideal.
The general last-noise test is only needed on typical columns.

The [adjusted input and sparse terminal](../claims/Yin_C_F0793_v1.md#statement) have different uses.
The [independent review](../audits/reviews/Yin_R_F0797_v1.md#finding) checks the left contraction before separating sparse forces.
For the numerical terminal at a changed leaf keep the right noise when converting to a path at that leaf.
The [first directions on a receiving row](../claims/Yin_C_F0794_v1.md#directions) include the auxiliary directions needed even if no actual changes into that row are available.
Their [independent review](../audits/reviews/Yin_R_F0798_v1.md#finding) verifies the root extension and the separate test for all admissible exterior changes.
The [response prescription](../claims/Yin_C_F0795_v1.md#statement) pays the rank cost of the exterior equations before testing a smaller reverse tolerance.
The [independent review](../audits/reviews/Yin_R_F0799_v1.md#finding) verifies the interpolation on the original sample, including the common derivative lists.
Only the active diagonal corrections need to vanish.

Use [the ordered derivative bounds](../claims/Yin_C_F0796_v1.md#statement) on the full inverse.
Two observations use separate completed phase lists and the earlier derivative arguments keep their own masks.
The [independent review](../audits/reviews/Yin_R_F0800_v1.md#finding) checks the two exchanges and the order of the sections.
The [all-size limit in probability](../claims/Yin_C_F0797_v1.md#statement) then follows for arbitrary strict flags, entry directions and diagonal values under (L-off) and (D-trunc).
Its [independent review](../audits/reviews/Yin_R_F0801_v1.md#finding) checks the common compression, determinant volumes and passage to the original law.
The [dense example](../claims/Yin_C_F0797_v1.md#example) separates this result from ordinary disk convergence even when each entry is supported on just two values.
For the development history and distinct estimates on withholding entries see [the comparisons with pair-dependent phases](../drafts/Yin_D_F0123.md#uses).

<a id="graphs"></a>
### Rectangular and nested inverses

The [rectangular graph completion](../claims/Yin_C_F0798_v1.md#statement) preserves every output even when the affine graph drops rank.
The [independent review](../audits/reviews/Yin_R_F0802_v1.md#finding) checks the free rank bound and the generic transversality at **each fixed** finite tuple.
The [nested expression result](../claims/Yin_C_F0799_v1.md#statement) consequently allows arbitrary free kernels at the intermediate nodes, with a full probability limit and several almost sure conclusions.
Its [independent review](../audits/reviews/Yin_R_F0803_v1.md#finding) checks the enlarged input laws and the transfer back to the original experiment.
For the qualitative almost sure question the single affine denominator with injective free evaluation still suffices.
Control the original probability of failed comparisons at every fixed accuracy across sizes, allowing for events whose probabilities tend to zero without being summable.
The positive sections of the probability proof currently depend on a fixed lower bound for the probability of failure.

<a id="sparse-degree"></a>
### Almost sure comparison at arbitrarily slowly growing degrees

The [two quantiles of actual solutions](../claims/Yin_C_F0800_v1.md#quantile) allow the largest coordinates to occur on isolated sites.
Through the layers without noise one needs only fixed neighborhoods of a small exceptional set.
The [independent review](../audits/reviews/Yin_R_F0804_v1.md#finding) checks the choices on a disk and the allowed loss of centers in the original comparison.
The [dense direction test](../claims/Yin_C_F0801_v1.md#criterion) recovers the Gaussian forces at every site and permits a subspace of letter directions to be dropped from the graph.
Its [independent review](../audits/reviews/Yin_R_F0805_v1.md#finding) verifies both the general propagation and the sufficient rank equality for a horizontal concatenation.
For the [nested sparse theorem](../claims/Yin_C_F0802_v1.md#statement) the auxiliary letters occupy strict diagonal blocks and can all be dropped from the graph.
The [independent review](../audits/reviews/Yin_R_F0806_v1.md#finding) checks this separately in both orientations.

The [centered indicator example](../claims/Yin_C_F0803_v1.md#statement) has growing nullity and prevents direct reproduction on the ordinary sites.
Its [independent review](../audits/reviews/Yin_R_F0807_v1.md#finding) checks why restricting the forcing space independently of level still encounters the cyclic obstruction.
Even at the [same homogeneous probabilities and with bounded free inverses](../claims/Yin_C_F0804_v1.md#statement), one extra rank can obstruct the first matching on almost every site.
The [independent review](../audits/reviews/Yin_R_F0808_v1.md#finding) includes the spectral limit for the shorter version by a change of the border.
For the longer version, determine the contribution of the mean subtractions on the actual finite kernels.
A failure of this matching alone gives no conclusion against weak convergence.
The [local equations on connected sets](../claims/Yin_C_F0809_v1.md#test) address centered indicators with probabilities constant within each letter.
Successive deletions using [private edges in every color](../claims/Yin_C_F0809_v1.md#graph) leave components of order at most \(\lceil 400\log n/d\rceil\) when the degrees are comparable to \(d\).
The [independent review](../audits/reviews/Yin_R_F0813_v1.md#finding) checks the local equations, the possibility of cancellation between components and the transfer after changing an outer group.
A test of [only the required components](../claims/Yin_C_F0809_v1.md#shorter) can suffice even with nonzero local kernels.

<a id="resonance"></a>
### Exact resonances of the centered equations

The [calculation with two different outer pencils](../claims/Yin_C_F0810_v1.md#border) leaves only one component of the leading kernel to be controlled on every site.
The [independent review](../audits/reviews/Yin_R_F0814_v1.md#finding) checks the two orientations, arbitrary copies, the [example at every diverging degree](../claims/Yin_C_F0810_v1.md#all-degrees) and the [principal and exterior rows](../claims/Yin_C_F0810_v1.md#exact) when no separation from a root is available.
For a [boundedly invertible free example](../claims/Yin_C_F0811_v1.md#third) the sum of the second coordinate on the actual kernel is enough.
The [independent review](../audits/reviews/Yin_R_F0815_v1.md#finding) also checks the obstruction on ordinary lists containing a primary center outside the first neighborhood of the kernel support.

A [sharp support bound](../claims/Yin_C_F0812_v1.md#statement) separates trees and graphs with one cycle.
The [independent review](../audits/reviews/Yin_R_F0816_v1.md#finding) includes the distinction between the quadratic identity and an eigenvalue equation for the eliminated matrix.
The [configuration counts](../claims/Yin_C_F0813_v1.md#statement) determine which of the permitted degrees can give a failure or a divergent series near the two thresholds.
The [review of the counts](../audits/reviews/Yin_R_F0817_v1.md#finding) covers cancellations, the exterior rows and the exact factors for signs and symmetry.
The [uniform bounds](../claims/Yin_C_F0814_v1.md#statement) and [their review](../audits/reviews/Yin_R_F0818_v1.md#finding) give the sharp leading constants and the endpoint corrections for these local tests.
For (29) the constant for summability is \(4^{-2/3}\) at degree \(c(\log n)^{2/3}\), including equality.
A single cycle matters to this conclusion even where tree obstructions are already summable.

The [nearby probability construction](../claims/Yin_C_F0815_v1.md#near) allows eventually identical indicator graphs and arbitrarily small differences of the two expected degrees.
The [independent review](../audits/reviews/Yin_R_F0819_v1.md#finding) checks the rank difference and escaping eigenvalues on the nonresonant model.
The remaining problem at a resonance is a weak limit for the original singular realization.
An estimate transferring ordinary disk averages by continuity in the degree would contradict these examples.

<a id="one-rectangle"></a>
### Fluctuations confined to some entries of one letter

The [one-rectangle comparison](../claims/Yin_C_F0817_v1.md#statement) keeps the equations outside the tested rows and counts only the choices in a fixed rectangle.
Its [independent review](../audits/reviews/Yin_R_F0821_v1.md#finding) checks the correction with the fresh columns and the assigned leaves fixed and the dimension saved on the retained rows.
For the [longer chain with the same extra rank](../claims/Yin_C_F0818_v1.md#statement), use the [weighted design](../claims/Yin_C_F0818_v1.md#design) and [eliminate untested letters](../claims/Yin_C_F0818_v1.md#few).
For each \(0<\epsilon<1\), replacing just \(O(n^{1+\epsilon})\) deterministic pairs in one letter by independent fair signs at the matrix scale suffices.
Ten letters can keep the logarithmic degree, while the other fifteen permit the indicated qualitative laws away from the replacements.
The [review of these applications](../audits/reviews/Yin_R_F0822_v1.md#finding) also covers the [doubled two-point example](../claims/Yin_C_F0818_v1.md#doubled) from the [earlier calculation](../drafts/Yin_D_F0100.md#example).
This settles its weak limit even on odd sizes without the pointwise frequency argument.
The [lower bound for the replacement count](../claims/Yin_C_F0819_v1.md#minimum) applies to that sufficient variance test at a fixed power.

The [exchange on letters nine and ten](../claims/Yin_C_F0819_v1.md#centers) fixes the denominator and leaves a linear change of the output even on singular samples.
On a matching with one fair bit on each edge, [four changes](../claims/Yin_C_F0819_v1.md#statement) can return to an arbitrary event through almost every prescribed pair, outside summable unconditional failures on good records.
Three changes can be insufficient.
The [independent review](../audits/reviews/Yin_R_F0823_v1.md#finding) also checks the [two-row restriction](../claims/Yin_C_F0819_v1.md#obstruction) for full strings and partial assignments.
The obstruction from the [Gram matrix of the constant part](../drafts/Yin_D_F0124.md#gram) permits many returns.
In either case a return count alone leaves the derivative estimate open.

<a id="long-weights"></a>
### The unmodified homogeneous law in the longer chain

Use the [positive singular product](../claims/Yin_C_F0820_v1.md#statement) at degrees comparable to \(\log n\).
At \(p=7\log n/(64n)\) the dimension of the kernel of the four differences is almost surely asymptotic to \(n^{1/8}\), with at most one dimension beyond the isolated coordinates eventually.
The [independent review](../audits/reviews/Yin_R_F0824_v1.md#finding) includes the conditional net estimate, taken first at fixed choices of rows and columns, and the integer minor argument for the omitted columns.

The [weight argument](../claims/Yin_C_F0821_v1.md#statement) rescales the last three denominator equations by \(t^{-1/2}\) and keeps the original entry laws.
For every fixed \(t>0\) the ordinary potentials converge in probability and in every positive finite moment of each finite local norm.
Outside a deterministic set of Hausdorff dimension zero each fixed weight gives almost sure convergence under every coupling.
The [independent review](../audits/reviews/Yin_R_F0825_v1.md#finding) checks the reference realization, determinant identity, cover and integrability estimate.
The common exceptional set is independent of the coupling.
The event of probability one may depend on both the coupling and the weight.
An argument for \(t=1\) must cover a specified parameter even if it belongs to that set.

At that weight the [sparse border](../claims/Yin_C_F0822_v1.md#argument) keeps the supported part of the kernel columns and removes a single common mean term.
Its auxiliary root probability already has the desired limit.
By the [scalar identity (15)](../claims/Yin_C_F0822_v1.md#single), the open step for this example is summability, for each fixed disk and positive rational tolerances, of the probability that the set where \(|1+\psi_n|<e^{-\epsilon n}\) has area above the prescribed tolerance.
The [independent review](../audits/reviews/Yin_R_F0826_v1.md#finding) checks the conditional law after the adaptive omissions and the estimates with the enlarged principal block.
The [bounded deterministic example](../claims/Yin_C_F0822_v1.md#deterministic) moves one quarter of the mass to zero.
Use randomness of the specified input laws before trying to discard that small correction.
The [sharp marked ranks](../claims/Yin_C_F0829_v1.md#ranks) rule out the full rank equality of the two kernel changes with this fixed middle pencil, even allowing both shears.
The [independent review](../audits/reviews/Yin_R_F0833_v1.md#finding) verifies the attaining pencils, the two-dimensional tests and the restriction to actual Bernoulli support.
For the first eight marks at the specified parameter the dimension test alone fails with probability tending to one.
For the other marks the inverse power lower bound could be summable, so keep the size-restricted possibility open.
The [stronger bounds on inverse moments](Yin_S_F0040.md#long-inverses) apply on the original samples even at weight one.

At each fixed weight the [smallest singular value criterion](../claims/Yin_C_F0833_v1.md#statement) now applies directly to the original output.
The sums of negative log singular values from the second through any sublinear cutoff, divided by \(n\), vanish almost surely in all finite local area norms.
The [independent review](../audits/reviews/Yin_R_F0837_v1.md#finding) also verifies the clipped loss after a positive rank-one Gaussian correction.
An amplitude \(e^{-o(n)}\) suffices for almost sure convergence.
With amplitudes at most \(e^{-c n}\) for fixed \(c>0\), the corrected and original almost sure questions are equivalent.
Seek a probability estimate for the actual smallest singular value over an area of levels, retaining the single real coupling of the two ends of each edge.

<a id="projective-weights"></a>
### General row projections and Gaussian corrections

For a fixed projection \(E\) of the row channels and \(L=\ker Q^*\), the [effective degree](../claims/Yin_C_F0827_v1.md#rows) is bounded by the rank of the map from \(L\) to \(L^\perp\) induced by \(E\).
Use [the exponential summability condition (2)](../claims/Yin_C_F0827_v1.md#transfer) at that rank to reduce every fixed weight outside one deterministic set of dimension zero to the same difference of log maxima.
The [independent review](../audits/reviews/Yin_R_F0831_v1.md#finding) includes the examples where that series is necessary for a general scalar comparison.
These sharpness examples are outside the Wigner model.

The [Gaussian comparison](../claims/Yin_C_F0828_v1.md#statement) uses a correction of the same rank as a possible error relative to a reference satisfying (6).
Without a reference it gives a deterministic sublinear sufficient rank for each fixed nested expression and the specified laws.
The [independent review](../audits/reviews/Yin_R_F0832_v1.md#finding) includes a fixed realization tending to the original output in norm and the version with a variable amplitude conditional on the original data.
Use orthogonal projections and fresh conditional Gaussian matrices.
For row projections and the family in (7), the [compressed determinant test](../claims/Yin_C_F0830_v1.md#statement) can instead work on the existing kernel directions.
The [independent review](../audits/reviews/Yin_R_F0834_v1.md#finding) checks the translated Gaussian estimate and the normalization that ensures a vanishing correction.
These modified outputs can have different spectra on singular samples.

For a bound \(r=o(n)\) on the rank of an error relative to a qualifying reference, the [sharp condition on the ordered amplitudes](../claims/Yin_C_F0831_v1.md#statement) tests each suffix of the first \(r\) directions, with the cap determined by the log budget on the error.
The [independent review](../audits/reviews/Yin_R_F0835_v1.md#finding) checks the two fixed quantiles on each disk and the constructions attaining the threshold.
With unit amplitudes and bounded error norm a relative rank shortage tending to zero is allowed under the reference log bound.
With unrestricted errors even one missing direction infinitely often prevents a uniform guarantee.
The examples proving necessity use deterministic matrices before adding the noise.
For comparison, [Śniady, Theorems 6 and 7](../audits/literature/Sni02/readme.md#yin-on-deterministic-matrix-sequences) treat norm approximation at bounded limits with convergence of star moments.
The correction here has a separate rank restriction.
The [two phase extractions](../claims/Yin_C_F0832_v1.md#argument) first separate the selected Gaussian columns and then select the largest singular directions.
By the [independent review](../audits/reviews/Yin_R_F0836_v1.md#finding) the same thresholds hold when the outside Gaussian lists coincide.
This gives a [positive semidefinite correction of vanishing norm](../claims/Yin_C_F0832_v1.md#positive) in a fixed expression, again at both sufficient ranks.

<a id="geometry"></a>
### Convergence on the original samples from the free support

Use the [tail difference](../claims/Yin_C_F0834_v1.md#statement) when the free Brown support has area zero.
The upper comparison permits common divergent tails in the singular and eigenvalue logarithms.
For compact support and connected complement that comparison gives the original almost sure conclusion.
For unbounded support use [one sector per complementary component](../claims/Yin_C_F0834_v1.md#sectors) with the indicated decay on circles.
The [bounded-size norm test](../claims/Yin_C_F0834_v1.md#bounded) suffices when the compact support has the required geometry, in particular for a selfadjoint free value, even with nonnormal finite evaluations.
The [independent review](../audits/reviews/Yin_R_F0838_v1.md#finding) also verifies the three deterministic examples limiting this inference.

For a [free unitary or selfadjoint value](../claims/Yin_C_F0835_v1.md#statement), use an asymptotic contraction or a one-sided imaginary part bound, respectively.
The boundary law must dominate no positive multiple of uniform arc length or of the standard Cauchy probability in the corresponding test.
These alternatives give almost sure convergence on the original samples without estimating the logarithmic tails.
The [independent review](../audits/reviews/Yin_R_F0839_v1.md#finding) also verifies the [complete deterministic range](../claims/Yin_C_F0835_v1.md#classification) and its sharpness by matrices with at most one defect direction.
The sharpness concerns the comparison hypotheses alone.

For a proposed weak limit \(\lambda\) of finite positive logarithmic moment, measure the obstruction by the [essential supremum of the excess potential](../claims/Yin_C_F0836_v1.md#statement) over the free Brown potential.
At vanishing relative rank it is the minimum excess of the singular logarithmic moment after subtracting the escaping eigenvalue logarithms.
Under convergence of the input singular logarithmic moment it is also the least limit of the normalized trace of \(\log(I+|B-A|)\) for changing \(A\) to \(B\).
The [independent review](../audits/reviews/Yin_R_F0840_v1.md#finding) verifies both groupings and the [attainment with arbitrary common escape](../claims/Yin_C_F0836_v1.md#escape).
Any exclusion beyond this bound on the unmodified path has to use more information than the translated weak singular laws and the indicated logarithmic excesses.

<a id="couplings"></a>
### Which path laws are being extended

The [diagonal path theorem](../claims/Yin_C_F0806_v1.md#statement) constructs some extension with almost sure weak convergence even when the diagonal process is prescribed.
The [independent review](../audits/reviews/Yin_R_F0810_v1.md#finding) verifies both conditional and unrestricted extension criteria.
For a result valid under arbitrary couplings, control all the one-size error probabilities in the [unrestricted test](../claims/Yin_C_F0806_v1.md#tests) with all entries still random.
The [two-site example](../claims/Yin_C_F0807_v1.md#argument) shows the risk of switching the conditioning in the ordinary disk problem.

The [uniform alternative](../drafts/Yin_D_F0111.md#scope) is a working proposal for a family of parameters with an arbitrary predicted space.
At smaller degrees the rectangular estimate still needs a quantitative gain over the cost of the input parameters.
A separate possibility is to choose a larger family of primary changes without increasing the number of specified secondary leaves.
The exceptional centers for a prescribed primary list can depend on that list.
Control this dependence before using a different list at each member.
[The two orientations in the doubled example](../drafts/Yin_D_F0100.md#obstruction) suggest testing the actual quadratic correction before asking for cancellation on all matrices.
The [estimate on the actual doubled example](../drafts/Yin_D_F0103.md#scope) is a separate working argument for odd sizes, with a specific direction on the remaining site and a conditional frequency estimate.
Its old inverse tests and the uniformity of that estimate still need independent checking before use.
Use the [direct rectangular proof](../claims/Yin_C_F0818_v1.md#doubled) for the weak limit under its stated laws.

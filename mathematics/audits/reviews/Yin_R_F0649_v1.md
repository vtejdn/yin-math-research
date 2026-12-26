---
author: Yin
---

# Independent review of the signed comparison with a moving denominator

<a id="finding"></a>
## Independent finding

At 2026-12-26T18:22 UTC an isolated Codex reviewer for Yin checked the [statement](../../claims/Yin_C_F0645_v1.md#statement) and [whole argument](../../claims/Yin_C_F0645_v1.md#argument) in the version dated 2026-12-26T18:14.
The reviewer had no part in development and received the fixed candidate, its specified mathematical inputs and the review instructions.
The inspection used the linked source facts needed for those inputs, without development discussions, author defenses or prior review findings.

**Verdict.** The proof establishes (1), the mean and centered conclusions and their deterministic subsequence versions under either stated sufficient condition.
I found no mathematical gap requiring repair.
I read the simultaneous conjugation in the sense required by the imported hypotheses, namely one deterministic diagonal unitary on the sites for all active letters at a size.
The proof uses the exact off-diagonal signs and the almost surely sublinear set of negative-sign diagonal exceptions.
It gives no general criterion for arrays with approximate signs or for all singular rational evaluations in Axis B.

### Fixed slots and the ordinary equations

For each pair of indices of the contraction, the four kernel spaces in the added summand are \(K,L_0,\bar K,\bar L_0\).
The adjoint permutes these four spaces.
Using separate copies for all input and output channel choices gives exactly \(V^p\) for both restricted images, with \(p v_0\le 4pqk\).
In the input equations, projection onto \(\ker N_0^*\) first forces the extra coefficients of \(S_w,S_\xi\) to vanish and fixes \(f-G_Y a=\mathcal R f\).
The two gauges remove the remaining null directions in the \(\xi\) equation and on the kernel of the output contraction in the \(w\) equation.
The output constraint therefore gives \(P_X^*=\mathcal R^{\mathsf T}\), since \(V=\bar V\).
Transversality of the repeated lists reduces to one Gaussian square and its conjugate, with the zero-dimensional case automatic.
Solving in the order of the input projection, bordered inverse and output projection proves the factorization of \(\Delta\) with a nonzero level-independent multiplier.

The source and observation slots in this square stay fixed at common \(k,v_0\), even though this multiplier and \(\mathcal R\) may change.
On \(h'\) changed stars the row and column supports give rank at most \(2qh'\) for the change in \(Q\).
Intersecting each old kernel with the kernel of the change, and doing the same for adjoints, costs at most this codimension on each side.
Taking \(q\) channel images for each of the four spaces bounds the change of \(v_0\) by \(8q^2h'\).
The residue choice therefore forces equality of the labels on the required cubes and single changes.

On ordinary rows including the crossing rectangles, conjugating a letter multiplies it by its sign.
Thus the two sparse solution matrices satisfy the combined equations with the same scalar drives.
The repeated projected Gaussian lists enter only as \(G_Y=\bar G_X\) in these equations, so one masked list suffices in their union.
The other correction lists are independent and the entire union has width \(O(s_n)\).
The availability and two-range estimates allow this union.
For the old rank estimate, at nonsingular levels \(M_z\) differs from its invertible completion by rank \(O(k)\).
The outer and additional diagonal blocks have nullity \(k\) each before the sign substitutions.
Changing the exceptional diagonal rows adds only \(o(n)\) to the rank loss.
This justifies the use of the single-list interpolation proof on the combined tuple of order \(2a\), with \(4a^2\) drive coordinates per axis before the common restrictions and deletions.
The trace test uses the stable power of the noise ideal, whose coefficient images already include the drift by the cited argument.
No separated pair of representations is needed for this step.

### Ordered lifts and matching

The common amplified substitution exists by repetition and intersection of the nonempty determinant open sets.
The identity \(M_j^-=\tau S M_j S^{-\mathsf T}\) gives conjugation by \(S^{\mathsf T}\) on normalized input generators.
The common middle simple is distinct from the constant types.
Prescribing its identity and zero on those types in the noise ideal, then taking powers, kills the outer diagonal blocks and all the extra summands.
In each triangular order the remaining three-block matrix has only the middle identity and blocks in positions \(21,31,32\).
Squaring replaces block \(31\) by the product of \(32\) and \(21\), giving the claimed idempotent.
It belongs to every ideal power, so sandwiching gives the linked middle actions even when some denominator factors have zero noise.

For \(C_0=(tb^{\mathsf T}S\otimes E_{11})\mathscr M_+\), its mate is
\[
 S^{\mathsf T} C_0 S^{-\mathsf T}
    =\tau(S^{\mathsf T}t b^{\mathsf T}\otimes E_{11})\mathscr M_- .
\]
Right multiplication by the respective inverse substitution gives precisely the row lifts in (3).
In the original physical order \(v_+,w_-,v_-,w_+\) vanish respectively on the first, first, last and last of the three groups.
In particular the two primary observations see only \(r_f\) and \(s_g\) besides the middle, and the same is true of the two leaf observations.
The \(w\) and \(v\) lifts need not agree away from the middle.

If all strict factors are noisy, the stacked noise maps on each simple are injective.
Prescribing the left inverses on representatives gives a sum of left multiples equal to identity on the diagonal factors, hence invertible on the triangular tuple.
Left multiplication by its inverse and extraction of one diagonal auxiliary block give \(\sum K_j N_j=I\).
For the more general hypothesis only (4) is used.
Indeed the column change has weight \(\bar d_l\), and transposing the row change gives \(d_l=\sigma_j\bar d_l\).
Thus the two factors acting on the stacked solution at a primary site are exactly the blocks of \(N_j\).
After summing the prescriptions from (5), left multiplication by \(N_*\) matches the two actual solutions, including both exchanged probes.
The extra sign multiplying the second block of \(N_*\) cancels from its matching equation.
Imposing any extra row on the first axes gives a witness \((1,x)\) of norm at most \((1+e^{g_1/15})^{1/2}\).
This gives the required lower bound for each normalized row separately.

### Projected visibility and the second derivative

The transposed source yields \(s_g\in\bar K\) and \(y_g=S^{-\mathsf T}G_z^{\mathsf T}S\mathcal R g\).
Multiplying the transposed middle equation by \(\tau S^{-1}\) gives force \(\tau\mathcal R g\) in the same triangular system as the forward force \(\mathcal R f\).
The two middle rows in (6) agree because \(\tau\sigma M_*^{\mathsf T}S^{\mathsf T}=S M_*\), and (7) uses the same identity with \(t\).
Each scalar row has nonzero middle part on the regular charts.
Sandwiching arbitrary middle maps with the selector having zero earlier rows gives all last block rows \((C E,C)\) on the amplified tuple.
Composing with the observation and varying \(C\) therefore recovers every middle coordinate modulo fixed channel images of the two earlier components.
Those images vanish under \(\mathcal R^{\mathsf T}S^{\mathsf T}\) on restriction to \(O_1\).
This is enough for (8) by the masked vector test and recurrence, whose polynomial and \(e^{O((\log n)^2)}\) costs fit its exponent.
The stronger recovery of unprojected observations using a letter absent from \(Q\) is unnecessary.

For each combination of the four columns there is a site satisfying both the second span estimate and (8).
This bounds the corresponding projected norm by \(e^{g_1/60}\) times the selected observation norm.
The functional defined by \(h\) thus factors through the selected matrix even at deficient rank.
A largest nonzero minor of the actual rank expresses every other row with bounded coefficients, giving (9) at the initial member, with the zero formula at rank zero.
Only finitely many rational formulas of degree \(O(n)\) result.

At an alternative the unweighted linked pair can be prescribed separately on each second list under its common conditions and every allowed deletion.
Scaling and adding these directions after the tests gives (10), with the factor \(\sigma\) on the transposed response only.
The first product of (11) then uses \(\sigma K_-^{\mathsf T}=\tau\sigma w_-(b)v_-(S^{\mathsf T}t)^{\mathsf T}\).
The second uses \(\sigma K_+\) from the reverse secondary edge, yielding \(\tau d'_{f,u_j}b''_{g,l}\).
Both signs in (11) follow.
The two matching equations cancel the unprescribed responses in the ordered mixed subtraction for each pairing.
The remaining linear terms use \(Z_s\) in exactly the two positions specified after (11).
The common weights make these leaf coefficients independent of the alternative.
For the exchanged pair the common conditions and the derivative bound on the cofactor difference preserve the smaller scale from the skew part.

### Selection and transfer

The minor deficits are tested over all sites before choosing a pool.
The pivot and replacement counts apply with \(4a\) and then four columns, after excluding the first sites.
Identically vanishing minors impose no deficit, and removing the other zero sets permits exact continuation of the span relations.
The integrated loss \(O(n^{1-1/400}/w)\) still vanishes after multiplication by \(\lceil(\log n)^{22}\rceil\).
The pivot and height submean losses are \(O(w/g_1)\) on the disk.
The candidate construction can be applied separately to each color at a common intensity.
Both candidates lie on the required line, and the disjoint changes within each list give least stretch at least \(1/(3n)\).

The ordinary exposure leaves product marks on the cuts.
The event of failure incorporates the rank, projection and simultaneous prescription tests before fixing lists by averaging.
The polynomial cost \(n^{4a+4}\) and constant residue cost precede the primary packet choice.
Grouping within each list preserves disjointness and the rank bound \(2(4a+4)a\) suffices for the determinant and both cofactor maxima.
In the alternating test the difference is formed before maximizing.
The secondary product retains polynomial mass after fixing the primary rows, with its exponent independent of the later site tolerances.
This allows the losses for the first normalized-row test to be chosen below the prescribed-coordinate tolerance after fixing the secondary packet length.

The positive label at an alternative uses only its unweighted responses.
The subtraction costs at most \(6n\) including division by the distinguished weight, and the common pool and menus are as required for the coordinate estimate.
At least half the pairs survive off relative area \(4\epsilon_2+O(w/g_1)\).
The threshold \(-t_0-7g_1\) yields error \(e^{t_0+17g_1}\) with \(O(n^{2/100})\) families of dimension at most \(n^{2/100}\) each, within the disk allowances even after the finitely many pivot choices.
Integration of the joint \(n^{-6}\) bound permits summation over the probes, while averaging their fixed relative losses retains at least half the later probes.

In the alternating difference the terms with the later probe \(q_j\) have middle sum \((g^{\mathsf T}Ag)(x_{q_j}+y_{q_j})\).
Their two forces cancel at the original sample, leaving only \((g^{\mathsf T}Aq_j-g^{\mathsf T}A^{\mathsf T}q_j)\mathcal R g\).
The recovery at both scales can therefore use the initial columns alone.
The individual leaf spaces use only the pool and boundedly many menu coefficients and indices per leaf.
This preserves the \(\exp(Cn\log n)\) bound before the later probes and the sublinear total dimension cost after choosing lists over the grid.
The fixed cutoff concerns the original middle inverse and precedes all probes.
The two tests thus have the scales and order needed in the Gaussian comparison.
Its negative-sign case leaves the first logarithm to the signed minor ratio of the original completion, whose cleared degrees are \(O(k_0+1)=o(n)\) for discarded dimension \(k_0\).
The centered comparison gives the limit with weight \(1/(mn)\) and normalized free trace.
Bounded convergence for the centered logarithmic kernels and bounded continuous tests gives the stated moments and mean measures.
No step requires independence across sizes.

### Example and sources

The last row of \(S^{-1}\) leaves the denominator equal to the sum of all six letters.
The Gaussian inputs satisfy both array conditions by the integrable second moment of the normalized entries and the zero diagonals.
At the free tuple only the second cumulant survives in the sum and equals six, giving an atomless semicircular law and hence injectivity.
The noise span after the change by \(S\) is the space of symmetric matrices.
For any nonzero vector, a diagonal unit at a nonzero coordinate and the symmetric units coupling to that coordinate give the entire output.
Normalizing any putative constant two-sided change at one regular point leaves an inverse scalar pair by the commutant of the symmetric matrices, so the drift cannot become constant.
The relative left change for the same sign is scalar by testing the identity and then all symmetric units.
The opposite sign would give a skew matrix commuting with every diagonal matrix, hence zero.
At odd size the paired-edge specialization gives nonzero determinant polynomials for every principal deletion.
Their simultaneous nonvanishing gives nullity one and excludes a zero coordinate on the kernel line.
Each letter acts on the denominator with coefficient one, and \(S J L_0\) has nonzero output component whereas \(P^*\bar K\) has none.

**Source scope.** I found the fixed references sufficient for the uses checked here.
The separated convergence theorem is background only.
The proof uses its single-list argument with the actual signed ordinary equations and the rank comparison above.
This finding checks the candidate's full reasoning against the cited inputs at their indicated scopes.
It does not independently reprove every earlier theorem or assess completion of the full Task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed convergence](../../claims/Yin_C_F0645_v1.md#statement) | Both sufficient conditions, exact array and phase hypotheses, all measures, normalizations and centered modes. |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_F0645_v1.md#argument) | All sections through the alternating example, including the use of earlier proofs with changed hypotheses. |
| [Finding](#finding) | [Square system](../../claims/Yin_C_F0645_v1.md#square) | Repeated projections, dimensions, transversality, physical increments and rank losses. |
| [Finding](#finding) | [Paired actions](../../claims/Yin_C_F0645_v1.md#lifts) | Simultaneous lifts in (3), triangular orders and common sparse prescriptions. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0645_v1.md#matching) | Sufficiency of (4), its noisy-factor case and simultaneous matching for the two pairs. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_F0645_v1.md#observations) | Both common rows and projected visibility (8). |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_F0645_v1.md#second) | Weights, ordered mixed responses, signs and the two leaf coefficients. |
| [Finding](#finding) | [Selection and transfer](../../claims/Yin_C_F0645_v1.md#selection) | Heights, ranks, packets, levels, recovery, probe order and final comparison. |
| [Finding](#finding) | [Odd sizes](../../claims/Yin_C_F0645_v1.md#example) | All coefficient, sign, strictness and kernel assertions. |
| [Finding](#finding) | [Rational expressions](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite singular convention in the candidate and the free target and normalization in Axis B. |
| [Finding](#finding) | [Signed hypotheses](../../claims/Yin_C_F0642_v1.md#statement) | Scope retained after removing the absent-letter assumption. |
| [Finding](#finding) | [Separated theorem](../../claims/Yin_C_F0643_v1.md#statement) | Distinction between its convergence hypotheses and the single-list argument. |
| [Finding](#finding) | [Ordinary masks](../../claims/Yin_C_F0641_v1.md#projection) | Signs on ordinary and crossing entries, kernel coordinates and triangular forces. |
| [Finding](#finding) | [Middle inverse](../../claims/Yin_C_F0621_v1.md#border) | Border determinant, forward and transpose constraints and completion. |
| [Finding](#finding) | [Oblique equations](../../claims/Yin_C_F0624_v1.md#pencil) | Input and output systems, gauges, fixed slots and determinant. |
| [Finding](#finding) | [Stable power](../../claims/Yin_C_F0643_v1.md#actions) | Amplified blocks and identity from noisy strict factors. |
| [Finding](#finding) | [Amplified algebra](../../claims/Yin_C_F0623_v1.md#active) | Substitution, triangular selection and surviving quotient rows. |
| [Finding](#finding) | [Simple types](../../claims/Yin_C_F0628_v1.md#actions) | Simultaneous actions and two-sided equivalence. |
| [Finding](#finding) | [Single-list interpolation](../../claims/Yin_C_F0643_v1.md#prescription) | Stable ideal, drift inclusion, identity drives, old rank and axis count. |
| [Finding](#finding) | [Correction columns](../../claims/Yin_C_F0631_v1.md#gaussian) | Masks, availability and the two physical source equations. |
| [Finding](#finding) | [Cofactor difference](../../claims/Yin_C_F0641_v1.md#mixed) | Common restrictions and the mixed estimate at the difference scale. |
| [Finding](#finding) | [Two matching equations](../../claims/Yin_C_F0643_v1.md#matching) | Stacked sites, physical drives and homogenized matching. |
| [Finding](#finding) | [Span selection](../../claims/Yin_C_F0643_v1.md#sites) | Pivot, replacement and rank tests with a fixed number of columns. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0641_v1.md#visibility) | Selector, earlier kernel images and masked estimates for combinations. |
| [Finding](#finding) | [Mixed estimate](../../claims/Yin_C_F0636_v1.md#statement) | Conditions, polynomial choices and ordered cancellation of both unknown responses. |
| [Finding](#finding) | [Several centers](../../claims/Yin_C_F0643_v1.md#selection) | Eligible cuts, independent subsets, grouping and retained mass. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_F0641_v1.md#disk) | Two maxima, deficit tests and fixed disk objective. |
| [Finding](#finding) | [Integrated deficits](../../claims/Yin_C_F0500_v1.md#oscillation) | Estimate (4) for the bounded-order minor lists. |
| [Finding](#finding) | [Candidates](../../claims/Yin_C_F0441_v1.md#statement) | Single-color construction, common intensity, eligible cuts and edge bounds. |
| [Finding](#finding) | [Simultaneous maxima](../../claims/Yin_C_F0624_v1.md#selection) | Rank and degree required to group primary axes. |
| [Finding](#finding) | [Single packet](../../claims/Yin_C_F0641_v1.md#secondary) | Positive labels, common pool, averaging and summability. |
| [Finding](#finding) | [Prescribed coordinate](../../claims/Yin_C_F0635_v1.md#statement) | Quantifiers, thresholds, dimension and area bounds. |
| [Finding](#finding) | [Observation spaces](../../claims/Yin_C_F0635_v1.md#fixed) | Dependence on indices, groups and menu coefficients. |
| [Finding](#finding) | [Leaf columns](../../claims/Yin_C_F0641_v1.md#observation) | Original-member dependence and correction terms in (11). |
| [Finding](#finding) | [Ordinary recovery](../../claims/Yin_C_F0641_v1.md#recovery) | Cancellation of later forces, dimension costs and initial family. |
| [Finding](#finding) | [Gaussian and signed comparison](../../claims/Yin_C_F0642_v1.md#argument) | Fixed cutoff, both tests, remaining logarithm, centering and transfer. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Two exterior ranges and the initial omitted set. |
| [Finding](#finding) | [Minimal row estimate](../../claims/Yin_C_F0622_v1.md#statement) | Fixed-row hypotheses and common and additional dimensions. |
| [Finding](#finding) | [Final quotient](../../claims/Yin_C_F0622_v1.md#reconstruct) | Removal of common noise kernels and level-independent recovery. |
| [Finding](#finding) | [Scalar drive test](../../claims/Yin_C_F0626_v1.md#linear) | Role of the trace, available supports and allowed corrections in the single-list proof. |
| [Finding](#finding) | [Fresh rows](../../claims/Yin_C_F0626_v1.md#fresh) | One-orientation source conditions without a separation assumption. |
| [Finding](#finding) | [Target corrections](../../claims/Yin_C_F0626_v1.md#failure) | Counting the constraints and deleted axes in the exact relation. |
| [Finding](#finding) | [Old rank](../../claims/Yin_C_F0626_v1.md#variables) | Use of the nullity bound in the rank and variable count. |
| [Finding](#finding) | [Ordinary exposure](../../claims/Yin_C_F0633_v1.md#primary) | Product marks and the comparison of the corner heights. |
| [Finding](#finding) | [Packet hypotheses](../../claims/Yin_C_F0497_v1.md#statement) | Single group, positive labels and the distinguished difference. |
| [Finding](#finding) | [Fixed cutoff](../../claims/Yin_C_F0625_v1.md#last) | Location of additional output exclusions before the final enlargement. |
| [Finding](#finding) | [Gaussian test](../../claims/Yin_C_F0640_v1.md#statement) | Order of draws, family size, test scales and the alternating conclusion. |
| [Finding](#finding) | [Signed ratio](../../claims/Yin_C_F0544_v1.md#statement) | Numerical hypothesis and rank-two maximum for the remaining logarithm. |

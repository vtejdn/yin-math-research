---
author: Yin
---

# Independent review of simultaneous prescription with rotated upper entries

## Finding

At 2026-12-27T10:28 UTC, an isolated agent with no role in the development of the proof checked the complete statement and argument of [Yin_C_F0731_v1](../../claims/Yin_C_F0731_v1.md#statement), dated 2026-12-27T10:22, for Yin.
The initial inputs were the fixed candidate, its specified dependencies and Task convention, and the applicable rules.
I consulted the linked definitions and supporting arguments needed to check those interfaces, without development discussions, defenses or prior review conclusions.

**Verdict.** The argument establishes the stated prescription, including the uniform conclusion on disks of radius at least \(n^{-1/4}\).
I found no mathematical gap requiring repair.
I used the full equations with the primary drives and the independent unmasked Gaussian lists as in [the component model](../../claims/Yin_C_F0727_v1.md#statement).
Restricting these equations to the ordinary sites can introduce additional translations.
The full forces off \(P\) must still come from the Gaussian lists for the coefficient estimate below.
The central half restriction applies to the tested centers, primary support and assigned leaves.
The rotations are deterministic for each size and common over each letter's upper entries.
This review concerns the prescription alone and leaves the spectral comparison and Task completion outside its scope.

### Reference and observation

On the first component the required sum or difference has divisor of modulus at least \(2|a_j|\max(|\Re\chi_j|,|\Im\chi_j|)\ge1\).
Thus the combined substitution reproduces the signed reference with bounded coefficients.
For a single order, each orientation and level gives a nonempty determinant open set in the same auxiliary matrix variables by rescaling the first components.
Their finite intersection is nonempty, and continuity on the compact parameter family gives finitely many uniformly bounded choices.
The additional noises preserve the flags and vanish on the noiseless diagonal blocks.
Consequently every normalized generator followed by \(I-e\) is strictly triangular on each orientation and level, so \(d\) such factors suffice independently of \(h\).
For the individual level actions the signed reference minor is unchanged.
The finite-order derivative estimate for this minor on a finite cover gives polynomial coefficient bounds off product area \(o(n^{-h})\), also for the reference ideal enlargement.
Only the prescribed nonconstant ideals need separation across levels.

In the padded cyclic dual the observation is the empty word.
All the force coordinates lie in fixed channel copies of the Gaussian space and the coordinate space on \(P\), of total dimension \(o(n)\).
Thus the full-square estimate applies with observation norm at most \(\sqrt n\) and zero distance in the equation coordinates.
The left observation group controls the plus images to its right, and the right group controls the minus images to its left.
At a good middle row this covers both signs for the drift expansion and the actual sign at every nonexceptional transmitting site.
The empty word at this row is itself observed.
The absence of projection onto the complement of the drift of the common noise kernel is essential here, since the drift expansion uses the full terminal list.

On \(J_c\setminus F\) the unknown contributions from \(F\) lie in at most \(2g|F|\) triangle columns.
Removing their span leaves rank at least \(|J_c|-(1+2g)|F|\ge\eta n/8\) for the observation projection.
For fixed sets, conditional on the letters, the projected squared Gaussian norm in any fixed unit coefficient direction has the law of \(n^{-1}\) times a sum of that many or more independent unit exponentials.
For rank \(r\) its lower tail at \(u\) is bounded by \(\exp(tnu)(1+t)^{-r}\) for \(t>0\).
Choosing \(t\) large and then \(u\) small absorbs all set choices and the fixed-mesh net of size \(\exp(o(n))\).
The Gaussian norm bound permits passage from the net to all directions, with the mesh chosen after \(u\).
This gives the claimed coefficient bound simultaneously even for data-dependent middle rows.
It bounds the Gaussian part also on \(P\), where the total force may include a primary source.

### Successive bands and both ends

For an observation set of size \(\eta n\), deleting the first left band leaves a fixed positive fraction above it.
A through product ending in plus can be expanded after its retained \(e\) until a minus occurs with at least two subsequent noises.
If necessary, two repeated plus occurrences of one component give the switch by (6) of [the ordered word argument](../../claims/Yin_C_F0726_v1.md#most).
Its block scalars commute with all intervening factors, and the coefficients stay bounded even at coinciding phases.
The first observation controls the prefix ending in minus on at least \(a n/2\) sites in the left band.
Multiplication of the row by this prefix preserves the force spaces, so those sites are legitimate observations for the final plus to the right.
The reversed construction starts with observations below the right band and reads minus to its left.
A finite union gives any required small initial exceptional fraction.

For a fixed \(F\) and band, different output rows use disjoint unordered pairs.
A large exterior site has the same coefficient vector throughout those rows.
In any unit complex direction, the difference of two conditionally independent fluctuations has unconditional mean squared modulus at least \(2c\) and squared bound \(O(n^{1-\delta})\).
The probability of modulus at least \(\sqrt c\) is therefore at least \(c' n^{-1+\delta}\).
Swapping the first qualifying whole pair gives separation at least \(\sqrt c\,\eta_n L_n/\sqrt n\), which diverges.
The copied-row bound for \(m\) large sites has exponent at least a constant times \(n\min(1,m n^{-1+\delta})\).
Strictly large coefficients persist under rational approximation with relaxed output bounds, so an independent row copy can be tested against a measurable witness.
The signs cost \(O(gs)\) real parameters even for columns inside the band, allowing the pass patterns of the two row copies to be counted before the row swaps.
For \(m=\lceil n^{1-\delta}\rceil\) the exponent dominates the set and hyperplane counts on taking \(\Delta\) small.
For \(m=\lceil s/n^{\delta/2}\rceil\) and \(s\le C_0 n^{1-\delta}\) it dominates \(s\log n\) by the lower bound of order \(s n^{\delta/2}\), including when a single large site would violate the estimate.

At each row outside \(F\) in the next two bands the drift uses both retained signs.
Every transmitting site to the right has its plus sign retained, and every site to the left has its minus sign retained.
The bands miss \(P\), so subtraction in (2) bounds the sum from \(F\) by \(n^5 H_*\) using the polynomial triangle norms.
Every sign required after the next step is exterior to the band testing that sign.
The first contraction leaves \(O_h(n^{1-\delta})\) exceptions and each further contraction gives a factor at most \(n^{-\delta/3}\).
After \(\lceil3/\delta\rceil\) further contractions the integer count is zero, within the chosen total band width.

On the left union a diagonal block of the minus inverse gives coefficient one on the desired input.
The same-site and lower-triangle terms end in minus, and every plus term from outside the union is retained.
Only internal plus terms need substitution.
At a repeat among appended components the phase identity switches the last occurrence in both terms, giving a retained minus with the original through prefix intact.
The inverse-block conversions preserve bounded expressions, so the depth is at most \(g+1\) and the site cost polynomial.
On the right the plus inverse leaves only internal minus terms and the same switch ends in plus.
Both recursions use the full square, so rows that could be omitted in an ordinary restriction remain available.
The last-noise identities cover the interior, and (2) now also bounds through forces on \(P\).
Expanding the empty word for \(d\) steps leaves through inputs and bounded Gaussian terms, with unrestricted source terms in the stated \(|P|\sum_{j=0}^d(2g)^j\) site coordinates.

### Detection and projection

The first-noise inclusion for the enlarged reference list and the bounded conversion on component one select a single actual order and component detecting a fixed multiple of \(M_0\).
If \(M_0>0\) and at least \(\beta n\) sites violate (3), the normalized composed row satisfies the observation hypothesis off \(P\) on at least \(\beta n/2\) sites.
Subtracting the Gaussian part on \(P\), the joint least stretch recovers each scalar drive coefficient at polynomial cost.
The level-supported terminal expressions then bound the selected image in that normalization, contradicting the choice of \(B_n\) with sufficiently large constant.
For \(M_0=0\) the inequality already holds.

The chosen sign detects the image on the corresponding end of the combined pool.
The at most \(D\) span reductions and the subsequent quantile loss consume fewer than \(\lambda_0 n/8\) sites up to rounding.
Thus the surviving span contains the image list by annihilators and the quantile rows bound its members.
Replacing one row in the maximizing determinant shows that each unit combination of the rows has quantile at least \(1/\sqrt{\dim B}\).
This gives the lower Gram bound after any further \(o(n)\) deletions.
Each quantile row supplies enough observations separately on the left for minus and on the right for plus.
The two coefficient ranges per component therefore cost at most \(K_0\) dimensions in total.
A nonzero reference target gives independent images in the separate axis and level slots by the drift inclusion and invertible substitution.
The zero target is attained at zero.
After projection the initial logarithm of the Gram determinant with identity added is \(O_h(B_n)\), so leverage deletion removes \(O_h(B_n n^{1-\kappa'})=o(n)\) sites.
Using the entire surviving pool for \(J_1\) preserves the normalization and cap.

### Rank and product area

Every row outside \(U\) sees the same order at a fixed \(l\in J_1\).
At fixed sets all records for the assigned leaves are old, and the unexposed cross variables enter as whole real vectors with the phases already in the coefficients.
The covariance and cap estimates of the conditional tables thus apply before imposing any successful choice of the sets.
The physical squared modulus is the sum of the two weighted squared components, so the variance is \(1/n\) and the marginal Lindeberg bound follows by bounding the sum on a tail by twice its larger term.
Independence of the physical letters and the regular compact hypothesis give the uniform \(o(n)\) nullity for the actual unbordered square, its transpose and their fixed repetitions.

Restricting to \(I_0\) loses at most \(D(n-|I_0|)\) ranks, and deleting the inputs in \(J_1\) loses at most \(D|J_1|\) more.
The remaining submatrix is exposed, since the reflected fresh entries have rows in \(J_1\).
Counting all \(Dn\) inputs includes those in the offsets.
The corrected images lie in \(B\), and their projected error divided by \(\eta_n\) is bounded by
\[
 n^{O_h(1)}\exp\!\left(C B_n+n^\nu-n/(\log n)^7\right),
\]
which is smaller than every inverse polynomial.
The retained coordinates and the kernel parameters together span \(B\) for the differential calculation.
Varying each failed pair along its normalized target leaves all selected leaf values fixed and gives \(b_0\) independent equations at cost \(d_*-1+s_0+m_0+s_1\), also for two drives with one parameter per axis.

After cancellation of the retained real table width, the coefficient of the logarithm of the interpolation degree is bounded above by
\[
 -c_*|\mathcal F|+K_0 n+D\delta_1 n+2D|U|+Rg|J_1|+o(n).
\]
Here \(c_*|\mathcal F|\ge c_*\theta h\tau n/4\) eventually.
Taking \(h\) as in the failed-pair count and then shrinking \(\delta_1,\lambda_0\) absorbs the overheads and the \(n^{k_0|S|}\exp(O_h(n))\) discrete choices.
The leaf assignment is counted only once across the levels.
For the interpolation degree of order \(n^a\), the coordinate displacement \(O(n^{-2a}\log n)\) is \(o(n^{-a})\).
The table occupancy bound therefore gives the same evaluation rank loss \(\exp(O_h(n\log\log n))\) as in the projected count.
The equations are common across words once the old data and discrete choices are fixed, and their degrees are at most two.
Multiplication by their powers uses the differential rank at the witnesses, so it requires no lower bound for small pivots.

The uniform exponential probability for the relaxed witnesses on good tuples integrates on the fixed compact product.
Markov's inequality and summability give eventual area at most \(n^{-h}\) there, in addition to the deterministic \(o(n^{-h})\).
Division by the minimum disk product area \(\pi^h n^{-h/2}\) gives \(o(1)\) uniformly over all permitted disks.
The common primary support and fixed leaf assignments make the failed-pair sampling implication valid on each disk, yielding the asserted simultaneous quantifiers under arbitrary coupling across sizes.

**Source scope.** I found no missing substantive source for the new steps.
I checked the cited project results at their uses and treated their established underlying results as inputs.
This finding gives no separate audit of the full supporting literature or of the proofs of all earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0731_v1.md#statement) | Complete rotated component hypotheses, central supports, constraints, cost and simultaneous disk quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0731_v1.md#argument) | Complete proof from the signed reference through the final area comparison. |
| [Finding](#finding) | [Gaussian recovery](../../claims/Yin_C_F0731_v1.md#gaussian) | Three observation groups, unprojected directions and uniform projected Gaussian estimate. |
| [Finding](#finding) | [Band estimates](../../claims/Yin_C_F0731_v1.md#shrink) | Both exterior tests, iteration, end recursions and empty word. |
| [Finding](#finding) | [Exterior pools](../../claims/Yin_C_F0731_v1.md#columns) | Detection, quantile basis, projection cost and leverage. |
| [Finding](#finding) | [Count](../../claims/Yin_C_F0731_v1.md#count) | Old variables, corrections, differential and evaluation ranks, uniform area bound. |
| [Finding](#finding) | [Task convention](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed affine setting and singular evaluations only. |
| [Finding](#finding) | [Component inputs](../../claims/Yin_C_F0727_v1.md#statement) | Pair records, conditional bounds, drive and full Gaussian conventions. |
| [Finding](#finding) | [Ordered matrices](../../claims/Yin_C_F0722_v1.md#coefficients) | Doubled orders and signed conversion at zero shift. |
| [Finding](#finding) | [Prescription](../../claims/Yin_C_F0727_v1.md#prescription) | Target list, width, assignment, cost and quantifiers. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0730_v1.md#statement) | Ordered vector hypotheses, ordinary restrictions and translations. |
| [Finding](#finding) | [Joint actions](../../claims/Yin_C_F0727_v1.md#actions) | Common selector and uniform word length on the repeated tuple. |
| [Finding](#finding) | [Directional substitutions](../../claims/Yin_C_F0726_v1.md#application) | Nonempty determinant sets for each orientation and uniform choices. |
| [Finding](#finding) | [Level actions](../../claims/Yin_C_F0727_v1.md#levels) | Nonconstant ideal separation, polynomial cost and sublevel area. |
| [Finding](#finding) | [Full equations](../../claims/Yin_C_F0727_v1.md#full) | Vector differences, terminal forces and inverse expansion of the empty word. |
| [Finding](#finding) | [Full-square estimate](../../claims/Yin_C_F0730_v1.md#full) | Unprojected recovery on one side of arbitrary positive observation sets. |
| [Finding](#finding) | [Gaussian norm](../../claims/Yin_C_F0715_v1.md#cap) | Sphere net bound for the independent Gaussian lists. |
| [Finding](#finding) | [Exterior tests](../../claims/Yin_C_F0724_v1.md#exterior) | Copied rows and the two size thresholds adapted to bands. |
| [Finding](#finding) | [Cyclic dual](../../claims/Yin_C_F0730_v1.md#interior) | Padded lists and successive observation with changed rows. |
| [Finding](#finding) | [Phase identity](../../claims/Yin_C_F0726_v1.md#most) | Two observation steps and repeat switches. |
| [Finding](#finding) | [Terminal identities](../../claims/Yin_C_F0695_v1.md#lists) | Bounded lists and removal of the final or initial drift. |
| [Finding](#finding) | [End equations](../../claims/Yin_C_F0726_v1.md#ends) | Inverse conversions and both reflected recursions from (11). |
| [Finding](#finding) | [Image test](../../claims/Yin_C_F0727_v1.md#images) | Enlarged reference list, drive separation and image dimensions. |
| [Finding](#finding) | [Level count](../../claims/Yin_C_F0727_v1.md#columns) | Order of choices and fixed loss allowance for the two pools. |
| [Finding](#finding) | [Quantile construction](../../claims/Yin_C_F0725_v1.md#columns) | Lower Gram estimate, kernel projection and leverage deletion. |
| [Finding](#finding) | [Failed-pair corrections](../../claims/Yin_C_F0725_v1.md#count) | Site and level variations, kernel cost and assignment union. |
| [Finding](#finding) | [Vector tables](../../claims/Yin_C_F0727_v1.md#table) | Conditional vector law, real coordinates and perturbation scale. |
| [Finding](#finding) | [Nullity](../../claims/Yin_C_F0626_v1.md#variables) | Uniform rank of the actual unbordered pencil and transpose on the compact. |
| [Finding](#finding) | [Projected count](../../claims/Yin_C_F0727_v1.md#count) | Differential ranks, polynomial evaluation, measurable witnesses and area passage. |

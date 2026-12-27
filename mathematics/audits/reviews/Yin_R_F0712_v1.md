---
author: Yin
---

# Independent review of the signed transpose test on an affine pencil

## Finding

At 2026-12-27T07:07 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_F0708_v1.md#statement) and [argument](../../claims/Yin_C_F0708_v1.md#argument) of the candidate dated 2026-12-27T07:03.
The reviewer had no part in developing the proof.
The inputs were the fixed candidate, its specified mathematical inputs, the necessary linked definitions and source facts, and the applicable rules.
The review used no development discussions, author defenses or prior review findings.

**Verdict.** The proof establishes the probability and centered potential assertions, the equivalence with the same joint label bound, and both separations under every allowed sequence of deterministic common diagonal conjugations.
No mathematical gap remains in this scope.
In the introductory sentence, “centered upper entries” means **strict** upper entries as in the linked array convention and the proof.
Spelling out “strict” there would prevent a reading that imposes centering and variance \(1/n\) on the diagonal and would exclude the displayed example.
The diagonal hypothesis used throughout is (D-trunc).

### Signs, ranks and the number of labels

At a given threshold the witnesses consist of one of finitely many assignments and complex blocks whose real and imaginary parts satisfy the minor equations.
Existential elimination gives a measurable event even with no norm bound on the blocks.
For fixed signs the change of one upper row group affects at most \(p\) site rows and \(p\) site columns in channel coordinates, whatever correction is kept fixed.
Comparing infima in both directions gives bounded differences \(2p/n\) for the normalized minimum.
The groups are independent, and the finitely many centered minima are \(o(1)\) in probability simultaneously.
Taking their minimum therefore gives (1) with deterministic signs chosen by minimum expectation, followed by restriction to fixed signs on subsequences.

For a residual of rank \(r\), extracting one channel pair costs no rank and taking either part under **site** transpose costs at most a factor two.
The skew part loses the entire correction.
After multiplying this part by \(-{\rm i}\), both parts have real scalar coefficients on the respective real bases before the diagonal correction.
A real coordinate functional on the channel matrices is a sum of at most \(2p^2\) multiples of entries and their conjugates.
Thus each extracted residual has rank at most \(4p^2r\), since conjugation preserves rank and \(d_a>0\).
The symmetric coordinates at site \(i\) are a fixed real vector function of \(H_i\), and the skew coordinates of the correction are zero.
This preserves the bound \(h\) even if the two signs use identical channel matrices.
Conversely the proposed block correction gives rank at most \(p\) times the sum of the coordinate ranks.
These bounds allow empty sign classes and are uniform over the finite sign lists.
Combining the individual tests in the given common basis uses at most \(k^g\) joint labels, with each individual correction multiplied by its sign to match the convention in (1).

### Independent entries and the two products of changes

The normalized rows \((r_{aj}/d_a)_j\) have squared norm one.
Centering and independence of the strict upper entries give variance \(1/n\) for each combination, and distinct positions use disjoint original entries.
The largest summand bound in the proof reduces the off-diagonal tails to those of the original letters at \(\eta/g\), and the truncated squares on the diagonal obey the stated finite sum bound.
Thus the one-letter criterion applies separately.
Its defect for sign \(\varepsilon\) is \(\varepsilon Z_a\).
At negative sign its corrected defect multiplied by \(\varepsilon\) is \(Z_a-2\operatorname{diag}_i v_{r(i),a}\), as required for \(F_a\).
The individual reductions may refine the labels to \(h^{|I_-|}\) for the comparison, after the equivalence with the original \(h\) has already been proved.

For each used letter, some \(r_{aj}\ne0\).
Conditioning on all other letters at one edge bounds the mass at the combination median by the supremum of the atom masses of that letter's difference.
If the former mass is greater than \(1/2\), the latter supremum is attained at the unique atom of mass greater than \(1/2\), which is the only possible median.
Otherwise twice the combination mismatch probability bounds any mismatch probability.
Summing gives (3) after the union of deterministic omissions.
Each individual list of failures has independent indicators over edges, so exponential bounds and a finite union suffice for the endpoint schedules even with dependent combinations.

For the conditional argument one first takes independent sizes with the given one-size laws, as in the cited reduction.
Conditioning on the whole sequence of original diagonals then preserves the product laws of strict upper entries.
For almost every diagonal path, subsequent choices of converging proportions and reassignment of vanishing classes cost \(o(n)\) in rank and yield uniformly vanishing shifts on retained classes.
The basis columns form the identity, so shifting just the negative basis letters by \(d_a v_{sa}\) realizes every required combination shift.
The shifted original arrays are still independent under these conditional laws and still satisfy (D-trunc).

For mark probability \(b_n/n\), the expected loss of eligible pairs off the omissions is bounded by \(n/b_n\) times the sum in (3) for large \(n\), hence is \(o(n^2)\).
On a surviving edge both choices have the same individual signed difference, so the increment satisfies \(\bar d=\sigma_jd\).
All combination differences there are identical in the two states, even if an individual combination median test fails in both.
Consequently the endpoint set is determined before the surviving marks, and its restriction to the initial interval needs only incident edges and the fixed data.
The additional tests at an edge use only that edge's records across the original letters.
They leave the selected product law intact and introduce no extra observations of the fresh rectangle in the unconditional reverse bound.
The union of exceptional endpoints still has only \(\exp(o(n))\) possible sets under the sublinear schedules.

### Physical equations, compression and limits

The unbordered noise coefficient before the fixed equivalences is \(\operatorname{diag}(Q_j^*,M_j,Q_j^*)\), with \(Q_j\) the denominator corner.
The off-diagonal couplings are constant.
Real linear relations survive taking this corner and its adjoint, then applying any common left and right channel changes and transposing.
In (10) of the physical equations the error uses \(\sigma_j\mathcal E_j=D_j^0\).
Identity (4) therefore controls the full error on the second orientation by the sum of the combination errors with channel coefficients \(d_aA_a^{\mathsf T}\).
The total rank is \(o(n)\) and on the ordinary square each site image lies in the prescribed restricted median ranges and endpoint axes.
Both omitted ranges of each original letter remain available.
This checks nullity transfer and the translations on arbitrary solution columns without a norm estimate for those columns.

The original edge coefficients and the two orders of the changed inverse are untouched, and changing a retained edge fixes all \(F_a\).
Thus the prescribed responses still have the same scalar drives, class selectors and two additional leaf constraints.
The expansion into the two physical orientations still uses \(\sigma_j^2=1\).
The new translation ranges are fixed under the conditional exposure before the marks and probes.
They change neither the bounded list of forces nor the degree, incidence and menu estimates for the two observations and coefficient recovery.
The contraction in (11) thus gives the same derivative estimate before compression.
The simultaneous stack estimate uses the original arrays, fixed conditional classes and individual channel inclusions, and assumes no sample transpose identities.

The final exclusion contains the required ranges and exceptional axes and is invariant under conjugation and all class projections.
For the resulting real \(U\), \(U^{\mathsf T}F_a U=0\).
For each sign separately, (4) and its channel transpose imply
\[
  \sum_{j:\sigma_j=\varepsilon} N_j\otimes U^{\mathsf T}D_j^0 U=0 .
\]
Consequently the replacement in the center adds zero, since its increment for each such \(j\) is \(\varepsilon U^{\mathsf T}D_j^0U/2\).
The same cancellation holds between each pair of class projections and after the common channel changes at those endpoints.
This gives the flip in (8) with exactly signed representatives while retaining the original expression for the tails and diagonal copies.
The actual completion, exceptional axes, inverse compression, perturbation balls and degree bounds are unchanged.
The case with no active channels already uses the empty comparison.

The two rank reductions therefore apply on the same common complement and give the earlier area comparison up to a common scalar.
Centering supplies the local integrability bound, and the Laplacian uses \(2\pi m\) for the determinant normalized by \(n\).
The limit has total mass one.
The pointwise conditional subsequence argument and bounded convergence return weak convergence in probability to every coupling, including singular sizes.
Bounded continuous tests give the mean limit, and the uniformly bounded continuous centered kernel in each disk norm gives all stated finite positive moments.

### Separation and scope of source verification

The three-letter example has bounded strict upper moduli \(1/\sqrt n\) and vanishing deterministic diagonals.
The free normalized sum is standard semicircular by the free semicircular moment formula, so it has no atom at zero.
The diagonals cancel in the finite skew denominator, forcing singularity at odd sizes.
The common third letter yields covariance \(1/n\) with conjugation in the second variable.
The relation \(M_3=M_1+M_2\) leaves exactly the two diagonal blocks \(2u_iM_2\) in the all-negative defect.

For any deterministic common diagonal conjugation, each nonzero signed edge difference is a fair opposite pair and costs at least \(1/2\) in (3).
The omitted sites affect only \(o(n^2)\) pairs.
A positive sign would require opposite squared phases on all but \(o(n^2)\) pairs, whereas every triple forces a failure and each pair belongs to \(n-2\) triples.
For the remaining negative signs, averaging the failures gives a single squared phase on \(n-o(n)\) sites.
On this square the distinct \(2b_i\) allow at most \(k\) cancellations for the first letter.
Any successful individual test would have supplied such a square with its own deterministic signs via the joint bound \(k^3\).
For a common block correction at \(h=1\), one of the two parity blocks remains nonzero on at least \(\lfloor n/2\rfloor-o(n)\) sites, regardless of its exponentially small size.
Both rank obstructions hold on every putative successful subsequence.

**Source scope.** The cited [ordered real field result](../literature/Cos00/readme.md#ordered-real-field), Theorem 2.6 on printed page 28, covers the real parameter and projection operations used here.
I checked the fixed mathematical inputs at their uses and found no unresolved source dependency in this extension.
The earlier comparison estimates are used at their verified interfaces, without a new audit of all their antecedents or the original external proof.
The finding concerns this sufficient criterion only and gives neither necessity for convergence nor an almost sure conclusion or completion of the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0708_v1.md#statement) | All hypotheses and conclusions, including every coupling, all sizes, centered norms and moments, equivalence and separation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0708_v1.md#argument) | Whole proof for the fixed affine realization and original independent arrays. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0708_v1.md#coordinates) | Deterministic signs, real coordinate maps and both rank inequalities with the same label bound. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_F0708_v1.md#conditioning) | Marginal reductions, atom inequality, shifts, endpoints and independent changes. |
| [Finding](#finding) | [Aggregate errors](../../claims/Yin_C_F0708_v1.md#aggregate) | Both orientations, transfer of the comparison and compression of the center. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0708_v1.md#example) | Exact defect, dependence, singular sizes and both exclusions in every allowed gauge. |
| [Finding](#finding) | [Singular evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention and normalized Brown probability within the stated sufficient case. |
| [Finding](#finding) | [Input laws](../../tasks/Yin_T_F0013_v2.md#input-model) | Linked definitions of strict upper normalization, independence, (L-off) and (D-trunc). |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0698_v1.md#statement) | Finite and affiliated inverses, array and trace conventions. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0703_v2.md#statement) | Earlier hypotheses and probability conclusions being extended. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0583_v1.md#convention) | Quantification over the real and imaginary parts of the correction blocks. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_F0697_v1.md#shift) | Upper row bounded differences for fixed signs. |
| [Finding](#finding) | [Diagonal test](../../claims/Yin_C_F0701_v1.md#statement) | Application to each normalized coordinate with prescribed sign. |
| [Finding](#finding) | [Conditional reduction](../../claims/Yin_C_F0701_v1.md#reduction) | Fixing diagonal paths, vanishing classes and return to one-size laws. |
| [Finding](#finding) | [Endpoint estimates](../../claims/Yin_C_F0697_v1.md#median) | Sublinear bounds by individual edge lists and a finite union. |
| [Finding](#finding) | [Products](../../claims/Yin_C_F0703_v2.md#sites) | Exposure, discarded records and surviving product laws. |
| [Finding](#finding) | [Three groups](../../claims/Yin_C_F0628_v1.md#actions) | Linked definition of constant couplings and the two adjoint denominator blocks. |
| [Finding](#finding) | [Physical equations](../../claims/Yin_C_F0707_v1.md#observations) | Equations (10) and (11), original inverse, second orientation and force contraction. |
| [Finding](#finding) | [Observation setup](../../claims/Yin_C_F0703_v2.md#directions) | Changed translation ranges and original class-dependent forces. |
| [Finding](#finding) | [Responses](../../claims/Yin_C_F0703_v2.md#primary) | Scalar drives, old data, reverse count and fresh entries. |
| [Finding](#finding) | [Disk argument](../../claims/Yin_C_F0703_v2.md#disk) | Applicability of the two observation estimates and their degree and menu bounds. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0703_v2.md#derivative) | Coefficient recovery, orientation contraction and estimate (5). |
| [Finding](#finding) | [Stack](../../claims/Yin_C_F0705_v1.md#statement) | Original letters and hypotheses for all further common compressions. |
| [Finding](#finding) | [Final comparison](../../claims/Yin_C_F0703_v2.md#limit) | Exclusions, rank reductions, normalization and probability limits. |
| [Finding](#finding) | [Center](../../claims/Yin_C_F0707_v1.md#determinant) | Formula (8), flip, coefficient balls and preservation of the minor, tail and level estimates. |
| [Finding](#finding) | [Individual signs](../../claims/Yin_C_F0701_v1.md#off) | Deterministic selection in the obstruction to every fixed individual label count. |

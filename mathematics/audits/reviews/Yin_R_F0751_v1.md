---
author: Yin
---

# Independent review of the conditional prescription at dispersed sites

## Finding

At 2026-12-27T12:26 UTC a separate Codex reviewer for Yin checked the whole statement and proof of [F0747 v1](../../claims/Yin_C_F0747_v1.md#statement), including the reverse average.
The reviewer had no part in development and received the fixed candidate for an initial isolated review, followed its mathematical inputs at the scopes below and consulted no development discussion, author defenses or prior review conclusions.

**Verdict.** The implication from (1) to (2) and the stated averaged implication in probability hold at the prescribed regular level on the indicated conditional subsequences.
I found no gap requiring repair in this reduction.
I checked the interfaces of the fixed results used below without independently auditing their full proofs.
An application still has to establish (1) for the actual drives and check the admissibility and full nullity hypotheses.
The finding gives no unconditional identity drive estimate or completion of Axis B.

### Drives, signs and scales

The row in (1) acts on all \(b d^2\) entries, with the same axis parameter for all \(d\) columns of an identity drive.
The sparse and translated forces are those of the ordered first transfer.
For fixed omissions, a prescribed diagonal multiple of an omitted triangular column is determined by independent data and records incident to the omissions.
The finitely many copies still cost \(o(n)\) dimensions.
The first transfer accepts arbitrary testing rows on these solution columns with \(Z=0\).
It does not require that a transformed force be another identity drive.

The sign column in (3) differs from the one in F0745 by multiplication by \(-1\).
Removing a short interval costs \(O(|I_a|/n)\) in normalized Gram norm, and fixes the signs of each remaining site for all output rows of that interval.
After this removal, replacing the masks within bins and dropping small bins have costs bounded respectively by a constant times the diameter and a constant times the number of bins times \(\zeta\).
The weighted Gram lower bound survives and gives the unweighted one since the weights are at most one.
This argument permits a different representative in each cell for each test.

Write \(H=\max_{u\in\mathcal U_0}|fu|\).
For \(H=0\) the count is immediate from the size of any retained cell.
Otherwise failure of (4) leaves at least \(\lambda\zeta n/8\) small observations in every relevant cell.
The first transfer on \(f\mathbb N_j^\sigma\) gives a reference \(s\) among those observations and a nearly full observation for each required prefix \(A\).
The forward comparisons \(M_1M_0^{-1}\) and \(M_2M_1^{-1}\) control the original center in both later normalizations.
Thus \(M_2(s-c)\) is bounded at this choice of \(s\).
The change of triangular coordinates is common to the sites and conjugates the input words, preserving the row tests and the permitted force spaces.
The expansion through (10) of F0746 ends each such prefix with the unchanged tail \(eF_{uv}\) at \(c\).
Its internal marker, when present, has positive letters on both sides before the final repeated color.
Consequently (1) applies with \(\mu=f\mathbb N_j^\sigma\mathbb A\) on the original list, with a missed fraction smaller than the prescribed fixed \(\xi\).
The two norm conversions cost at most \(n\), and
\[
 n\exp\!\left(O((\log n)^{3/2})+C(\log n)^{5/2}-2h\right)
     =o(e^{-h}).
\]
This verifies (5) with the fixed expansion lengths absorbed.

The possibly large \(M_1(s-c)\) occurs in (6) only after multiplication by \(\alpha_l\), giving precisely \(\beta_l\).
The unmarked \(N_j\) is the half sum of \(N_j^\sigma/a_j^\sigma\) over the two signs.
Thus the unmarked maximum in F0746 (8) for each axis is bounded by \(\sqrt 2 H\).
The extra term in (6) is \(o(H)\) by that cancellation and the bounded masks.
The rows of (3) test the same vector \((x,-z,y)\) across the cells.
Their lower bound forces all its entries to be \(o(H)\), and applying the cancellation again bounds every entry defining \(H\) by \(o(H)\).
For \(r=0\) only the two sign coefficients remain.
The identity \(M_0^{-1}=M_1^{-1}(M_1M_0^{-1})\) expresses each preliminary direction as a bounded combination of the \(M_1\) directions.
The expansion of corrected target images therefore needs bounded preliminary coordinates only at the corrected sites.

### Selection and correction

The finitely many large cells lose only \(o(n)\) sites to omissions and sparse sources.
Bernoulli sampling with parameter \(\lambda/2\) therefore gives the required size bounds with probability tending to one.
The expected loss among the failures is at most \((1+\max_i|L_i|)\lambda n/2\), even if a single leaf is used many times.
Markov's inequality and the small choice of \(\lambda\) leave a possible sample losing fewer than \(\eta n/4\) failures.
After the other exclusions at least \(\eta n/2\) remain.
The induced incidence graph admits an independent set of the stated size by successive removal of a vertex of degree at most \(2\max_i|L_i|\) and its neighbors.

The sum of the interval span dimensions decreases at every pruning step.
Taking the total pruning loss below \(\lambda\zeta n/16\) leaves a positive fraction in (4) for each interval.
Any row annihilating the remaining span must annihilate the image list.
A failing target is nonzero, and annihilation of all its drift and noise images would contradict invertibility of the substitution with drift \(D_i\).
Thus the projected dimensions are positive.
The stopping condition gives the nonvanishing count for every nonzero projected functional, and (4) supplies the magnitude count.
All retained fresh pairs are distinct across rows because their other endpoints are in \(U\), whose output rows are omitted.

The separating row normalized on \(K(i)\) has residual of norm less than \(e^{-128h}\) modulo the constraint rows by finite-dimensional duality on their common kernel.
Subtracting the residual times \(K(i)\) axis by axis makes the row relation exact.
Every extra site is unchanged.
Both orders of the noise and the drift send these changes into the common image span by F0746 (2).
The sum of the scalar errors times polynomially bounded array coefficients is below \(e^{-64h}\) in list coefficients.
No division by the norm of the target or by the least singular value of the projection enters this estimate.

### Elimination and interpolation

Write \(m=|O\setminus U|\) and \(p=\sum_a r_a n_a\).
The complementary output map is onto a space of dimension \(D'\sum_a n_a-p\).
Composition with the repeated full matrix costs only \(o(n)\) in rank and deletion of the input columns costs at most \(D'(|T|+|U|)\).
The complementary equations omit every designated target coordinate.
Their pivots can therefore be solved before the separating equations, leaving the extra sites independent of the designated coordinates at that step.
Each corrected site then removes \(b\) coordinates and introduces at most \(q_0-1+s_0+m_0+s_1\).
Including the translations, the count is at most
\[
 p+D'\big(m-\textstyle\sum_a n_a+|T|+|U|\big)-|S_1|+o(n).
\]
Here \(m-\sum_a n_a\le\delta n\) accounts for all untested intervals, and the small choices of \(\delta,\lambda\) give (8).

The exposed same-interval terms from \(U\cap I_a\) occur on the right of the pivot system.
Its determinant depends only on common parameters and old records.
The known shifts make the affine targets and drift depend on a fixed number of common coefficients.
Solving this linear system and then the separating equations adds only bounded degree in the remaining old and cross variables, with a common denominator of degree \(O(n)\) in the fixed parameters.
The weighted polynomials use a complex square, so the old evaluation variables need no conjugate copies.
The projected lists and their conjugates for the fixed number of intervals, together with all cross inputs, still require only \(O(\lambda n)+O(1)\) variables.

The uniform table estimate can be applied on each prescribed row set with a share of the bad-row tolerance, since its proof selects a fixed positive fraction of \(n\) bad indices or the event is empty.
With \(8h\) as precision, Hamming separation on \(\epsilon n\) good rows bounds each normalized off-diagonal entry by \(e^{-32\epsilon n h}\).
This gives full rank against at most \((\max_a M_a)^n\) words for fixed \(L\).
The lower log count is at least \((p-3\epsilon D'n)\log L-O(n)\).
The old variables cost at most \((p-3\tau n/4)\log L+O(n)\) by the binomial bound at degree \(O(Ln)\).
Fixed parameters cost \(O_L(\log n)\), and the cross cost can be kept below \(n\) after fixing \(L\).
Hence the order of choices in the proof leaves a strict contradiction.
The count fractions and the final first-transfer normalization can be chosen after the cross size, without increasing the earlier discrete costs.
Linearity for a fixed deletion and the finite target list give the asserted cost for bounded sums.

### Averaging

At average failure above a fixed tolerance \(t\), the conditional expected number of sampled failures exceeds \(tn\) for the fixed witness.
Since the count is at most \(n\), at least \(tn/2\) failures are detected with probability at least \(t/2\).
The deterministic selection above can follow this sampling.
For a fixed selection only its prescribed exchanges need be retained, and their centers and leaves all avoid \(U\).
The required marks are on distinct old pairs in the secondary cut.
The degree and eligibility bounds give a weight at most \(C/(n b_n)\) times the present-mark indicator per selected center.
Dropping the other restrictions before conditioning on old records leaves the relaxed estimate applicable.
Integration of the retained indicators and summation over the two leaves cost at most \(n^2 C(b_n/n)/(n b_n)=C\) per center.
The resulting fixed exponential cost is absorbed before choosing \(L\).
The preliminary events are paid for once on the original member, so convergence in probability suffices.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0747_v1.md#statement) | All hypotheses, quantifiers, prescription costs and conditional averaged conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0747_v1.md#argument) | Selection of intervals and robust sign and mask rows. |
| [Finding](#finding) | [Directed observations](../../claims/Yin_C_F0747_v1.md#fresh) | Full proof of (4) through (6), including shifts, prefixes and row tests. |
| [Finding](#finding) | [Common columns](../../claims/Yin_C_F0747_v1.md#rectangle) | Support selection, pruning, projected counts, exposure and correction. |
| [Finding](#finding) | [Variable count](../../claims/Yin_C_F0747_v1.md#count) | Complementary rank bound, elimination, interpolation and probability argument through (2). |
| [Finding](#finding) | [Reverse average](../../claims/Yin_C_F0747_v1.md#reverse) | Sampling, assignment weights and return to the original law. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of singular evaluations only. |
| [Finding](#finding) | [Ordered equations](../../claims/Yin_C_F0744_v1.md#statement) | Conditional model, masks, columns, translations and simultaneous hypotheses. |
| [Finding](#finding) | [First transfer](../../claims/Yin_C_F0744_v1.md#first) | Nearly full observation and repeated last color with possible internal marker. |
| [Finding](#finding) | [Scales and signs](../../claims/Yin_C_F0745_v1.md#three-scales) | Bounded comparisons, rebasing and Gram estimate (9). |
| [Finding](#finding) | [Selectors](../../claims/Yin_C_F0746_v1.md#statement) | Shifted selectors and bounded image lists. |
| [Finding](#finding) | [Middle maps](../../claims/Yin_C_F0746_v1.md#middle) | Expressions (5), affine correction (6), drift and cancellation (7)–(8). |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_F0746_v1.md#prefix) | Expansion with the terminal selector at the original center. |
| [Finding](#finding) | [Ordered prescription](../../claims/Yin_C_F0718_v1.md#responses) | Axis convention, full nullity, supports and conditions. |
| [Finding](#finding) | [Exchange average](../../claims/Yin_C_F0718_v1.md#reverse) | Cut and eligibility conventions and weight of the sampled assignments. |
| [Finding](#finding) | [Support menus](../../claims/Yin_C_F0696_v1.md#statement) | Old records, common rational parameters and admissible supports. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0696_v1.md#correction) | Dual separation and exact identities (4)–(5). |
| [Finding](#finding) | [Nullity](../../claims/Yin_C_F0696_v1.md#count) | Rank loss, pivot choices and subsequent elimination. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0696_v1.md#interpolation) | Weighted estimates, degree groups and rank comparison. |
| [Finding](#finding) | [Fresh rows](../../claims/Yin_C_F0626_v1.md#fresh) | Two count conditions for (9) and the row tables. |
| [Finding](#finding) | [Adaptive tables](../../claims/Yin_C_F0626_v1.md#adaptive) | Uniformity for variable lists and the order of choosing fractions. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0626_v1.md#weights) | Directional perturbations and the complex square in (12). |
| [Finding](#finding) | [Logarithmic precision](../../claims/Yin_C_F0626_v1.md#precision) | Exponents for the table and evaluation bounds. |
| [Finding](#finding) | [Scale definitions](../../claims/Yin_C_F0723_v1.md#normalization) | Regular points and rebased mask identity. |
| [Finding](#finding) | [Ordered supports](../../claims/Yin_C_F0726_v1.md#scope) | Ordinary sites, reserve and omitted triangular columns. |
| [Finding](#finding) | [Exchange distribution](../../claims/Yin_C_F0664_v1.md#exchange) | Uniform removal and insertion and the degree scale. |

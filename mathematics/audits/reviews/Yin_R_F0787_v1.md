---
author: Yin
---

# Which leaves can be exceptional in the angular representation estimate?

<a id="finding"></a>
## Scope and verdict

At 2026-12-27T16:34 UTC an isolated agent for Yin independently checked the full [candidate of 2026-12-27T16:30](../../claims/Yin_C_F0783_v1.md#decision-angular-returns-candidate).
The reviewer took no part in development and received the fixed candidate, its specified inputs and the review instructions, without development dialogue, defenses or prior review findings.
The review covers both probability experiments and the stated interfaces with the fixed inputs below.
It makes no assessment of completion of Axis B.

**The assertion immediately preceding (2) fails with the order of quantifiers printed in v1.**
The counting argument establishes the estimate with an exceptional set depending on the common family of vectors.
That estimate suffices for both numbered representation conclusions.
I cannot endorse the whole candidate with the stronger preliminary assertion.

### Counterexample and extent of the count

Take any retained graph on the two pools, \(0<\omega<c_0/2\) and dimension one.
For any chosen leaf \(l\), set \(b_i=0\) for every \(i\) and set \(a_i=0\) on its eligible neighbors and \(a_i=1\) elsewhere in \(I\).
These choices are allowed before the fair bits.
With the empty list, at least \(c_0 n-4b>\omega n\) targets are missed, while no eligible actual vector is missed.
This defeats the implication at any leaf chosen outside a proposed common exceptional set.
The family used at one leaf need not be the family used at another.

The proof gives a single high probability event on which, for every cut, orientation and common assignment \((a_i,b_i)_{i\in I}\), there are fewer than \(\omega n\) exceptional leaves for that assignment.
At each remaining leaf (2) holds for every independent list there.
In fact the restriction to \(\omega n\) violating leaves requires the **same** \(a_i,b_i\) for all these leaves.
Only the lists \(B_l\) can be selected separately.
The exceptional set may also depend on the cut and retained graph.

Here are the checks of that inference.
Separation by a functional annihilating the span, or by the offending coordinate functional in the span, gives an absolute value on the target strictly greater than six times the supremum on \(H(B)\), including the zero bound for the empty list.
Applying the disk comparison to the two scalar evaluations gives probability at least \(1/4\) before the eligibility restrictions.
For a fixed choice missing \(\lambda n^2\) targets, exclusion of \(o(n^2)\) bad positions leaves expected selected misses at least \(\lambda nb/5\).
A witness to a low count in sample one can be chosen from that sample alone.
The real tests are finite polynomial sign conditions after fixing minors and the discrete choices.
For example one may stratify by signs, impose an integer bound on the coordinates and reciprocal integer margins on strict inequalities, then take the first feasible bound and a lexicographic minimum on the compact fiber.
Real quantifier elimination gives measurable feasibility and minima.
The independent second sample then supplies the asserted lower tail at this witness.

Conditionally on unordered pairs of records, each position contributes an independent fair swap, even when both records are selected and have different ratios.
For a fixed pattern the difference is a sum of zeros and signed units.
Only \(O(nb)\) positions contribute outside the stated exponential tail.
For \(t\) selected records the ratios are constants and Cramer's rule gives \(O(t)\) bounded degree tests on \(O(n)\) real parameters, with a fixed dimension bound and \(\exp(O(n))\) discrete choices.
Both orientations can be included at constant cost per record in the number of tests.
The sign estimate (S) uses the quotient of test count by parameter dimension, with one common positive perturbation variable for zero signs.
Its critical point count uses independent differentials at the perturbed minimizers and the interpolation bound (48) in dimension \(a+j\), giving \(D^{a+j}\) per active subset.
Thus the logarithmic cost \(O(n\log(2+b))\) is \(o(nb)\), below the fixed linear exponential cost of a swap gap \(\lambda nb/20\).
The target pattern need never be counted on the full array.
Taking \(\lambda=\omega^2/2\) contradicts too many failing leaves for one assignment.
A smaller starting tolerance absorbs \(o(nb)\) deletions since reducing the count by a fixed multiple of \(b\) on a linear number of leaves costs order \(nb\) edges.

### Sampling, exposure and reverse weights

The variance \(1/n\) gives untruncated squared difference mass \(2/n\).
The lower cutoff loses at most \(n^{-2}\) and the upper cutoff loses \(o(1/n)\) on good positions by the uniform second moment tail and independence.
The symmetric weighted law gives identical endpoint marginals bounded by \(C n\gamma_n^2\mu\).
Consequently \((1-b/n)\mu_0+(b/n)\nu=\mu\), with lower density \(1-O(b\gamma_n^2)\) for \(\mu_0\) and upper density at most \((1-b/n)^{-1}\).
Two independent unselected copies pay the square of the lower density in the rectangle estimate, subject to its own scale and independence hypotheses.
A member using an auxiliary bit has the original marginal after averaging over selected and unselected cases, with no independence asserted between members sharing that pair.
Negating the increment preserves the ratio and reversing the sites conjugates it.

The weighted mass removed by the endpoint cutoff is \(o(1/n)\) before normalization.
The excess degree test, conditional on one selection, has an exponentially small upper tail in \(b\) at either endpoint.
Together the two removals cost \(o(nb)\) edges in probability.
The simultaneous norm bound follows from row and column sums at most \(8b\gamma_n\).
The original slow choice of \(b\) permits the intermediate scale \(m\) and \(bm=o(n)\).
Arbitrary column-dependent multipliers remain outside this conclusion.

On the disjoint cuts, prescriptions at \(k\) distinct secondary centers use \(2k\) different unordered positions, even if leaves repeat between rows.
Good row weights are at most \(C/b^2\) per exchange.
Before conditioning on records or sections, the two selection indicators per exchange contribute \((b/n)^{2k}\) in total or zero at excluded positions.
Thus \(n^{2k}\) leaf choices cost at most \(C^k\) after weighting.
A bound conditional on the specified records can be integrated this way when uniform in those records.
The conditional selection probability after exposing the graph cannot be used in place of that original average.

### Secondary coverage and predictions

Given degree and the other marks after deleting one uniform mark, its symbol is uniform among \(m_i=|N_i|-d_i+1\) choices.
Ordering by score loses at most \(M(\gamma m_i+1)\) choices over the labels.
The reverse exchange preserves degree and the good row condition.
With reverse mean at most \(\delta\), the conditional expected loss from marks with over \(\gamma m_i/2\) reverse failures is at most \(8\delta nb/\gamma\) by \(d_i\le4b\).
Using only unmarked alternatives instead of including the identity changes these weights by at most a fixed factor.
This yields the claimed replacement coverage by sampling \(O(n/b)\) leaves, since each surviving mark has order \(b\) successes and the mean number of draws meeting a given row is bounded.
The cap on neighbors in the replacement pool follows by averaging the excess rows weighted by at most \(4b\) marks each.

For the already chosen vector family the exceptional leaves can now be discarded.
The remaining neighbor lists have polynomial count in \(b\), so the exponential fair mark bound survives this union and the subsequent event of fixed positive probability.
The coverage loss \(\omega'nb\) exhausts \(c_\zeta b/8\) marks on fewer than \(\zeta n\) leaves.
For a candidate basis of size \(t\), specifying its draw positions costs \(\binom{k}{t}\) and hitting neighbors costs at most \((4b/(c_0n))^t\).
The other independent draws avoid at least \(c_\zeta b/8\) covered misses if the basis fails.
The resulting polynomial in \(K_1\) times a decaying exponential can be made smaller than \(\zeta\).
Replacing a basis vector shows that maximum volume bounds all drawn coefficients by one, also allowing the empty basis at rank zero.
At most \(5\zeta n^2<\epsilon^2 n^2\) missed pairs give the asserted two successive exceptional counts.

For each fixed choice of usable centers, retention, basis membership and one of at most \(M_0\) replacements per retained incidence cost \(\exp(O(n))\) across \(O(n)\) incidences.
The subset and minor choices have the same order of cost.
Only the incident ratios and deterministic target ratios enter the fixed coefficients.
The numerical coordinates of the chosen centers, the one target center and the common replacement values use \(O(n/b)\) parameters with the fixed index bounds in (3).
The local minor gives a nonzero denominator and bounded degree, also for boundedly many additional factors under the same bounded degree and exposure hypotheses.
Unbounded parameter values or dependence on nonincident records do not increase that count.
The triangle inequality gives \(6d_*\sqrt n L\) for each label.
The numerical parameter allowance does not permit choosing the family for the mark argument after seeing the surviving bits.

### Primary packets and the index

The same assignment-dependent exceptional set suffices before sampling the row tuple.
Conditional on the good degree, the ordered exposure leaves a uniform alphabet containing a fixed fraction of the neighbors.
Its hypergeometric lower tail beats the polynomial list count.
The maximum-volume basis test for independent draws then costs the stated sum over at most \(d_*\) basis positions.
With lengths fixed the loss from collisions or bounded conflict sets is \(O(1/b)\).

A uniform tuple sampled before its test retains mass at least \(pp'\) before preliminary losses, also for the joint event on the member and target index.
Keep that index fixed in each box and take each **whole packet** as one coordinate.
The one-corner marginal follows by averaging the ordered injection.
Repeated squaring and Jensen therefore use an exponent \(2^s\) for \(s\) packet positions independent of packet length.
Before imposing box success, the index is uniform independently of the vectors, tuple and packet choices at fixed preceding data.
A passing packet misses it with probability at most \(\epsilon_1/c_0\).
The unconditional union loss over the fixed packet count can thus be made smaller than half the box bound by choosing \(\epsilon_1\) first and the fixed length next.
No independence after restricting to successful boxes is required.

### Source scope and closure

I found no missing substantive source input for these deductions.
I checked the cited local arguments at the interfaces below, including the source record for real quantifier elimination, without auditing the original external proof.
The review does not certify applications of the rectangle or prediction estimates with unspecified data.

For closure, state explicitly which assignment is common across the cut and place the exceptional leaves inside the quantifier over that assignment.
Preserve simultaneous validity over the local lists at each remaining leaf.
Check both subsequent uses with that order in a corrected physical version and obtain independent reinspection of the change and its affected interfaces.
This finding gives no positive verdict on the stronger order.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0783_v1.md#statement) | Both representations, preliminary estimates and choice conventions. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0783_v1.md#argument) | Weighted endpoints, deletion, original law and reverse weights. |
| [Finding](#finding) | [Incidence](../../claims/Yin_C_F0783_v1.md#incidence) | Equations (1) and (2), counterexample to the common exceptional set and actual uniform count. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_F0783_v1.md#returns) | Quantile, replacements, marked lists and basis coverage. |
| [Finding](#finding) | [Predictions](../../claims/Yin_C_F0783_v1.md#menu) | Error in (3), incident records and numerical parameters. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_F0783_v1.md#packets) | Ordered sampling, packet bound, target-dependent row test and positive section. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the singular sample problem only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and (L-off). |
| [Finding](#finding) | [Weighted differences](../../claims/Yin_C_F0772_v1.md#statement) | Cutoffs, tails and normalization. |
| [Finding](#finding) | [Disk comparison](../../claims/Yin_C_F0780_v1.md#direction) | Unit center and scalar inequality (4). |
| [Finding](#finding) | [Conditional rectangle](../../claims/Yin_C_F0780_v1.md#rectangle) | Domination for two copies only. |
| [Finding](#finding) | [Sparse experiment](../../claims/Yin_C_F0773_v2.md#statement) | Pool, bit and conditioning conventions. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_F0773_v2.md#sampling) | Degree loss, exposure order and slow choice of parameters. |
| [Finding](#finding) | [Sparse returns](../../claims/Yin_C_F0773_v2.md#returns) | Good rows, reverse failure and coverage by replacements. |
| [Finding](#finding) | [Primary and reverse choices](../../claims/Yin_C_F0773_v2.md#primary) | Ordered injections, disjoint cuts and original selection weights. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0583_v1.md#convention) | Witness chosen using the first sample alone. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | Theorem 2.6 on real quantifiers with parameters. |
| [Finding](#finding) | [Sparse incidence](../../claims/Yin_C_F0773_v2.md#incidences) | Parameter and list order in the cut argument. |
| [Finding](#finding) | [Sign estimate](../../claims/Yin_C_F0773_v2.md#signs) | Dimension divisor and zero signs. |
| [Finding](#finding) | [Equation count](../../claims/Yin_C_F0765_v1.md#jacobian) | Bound (48) for nonsingular selected solutions. |
| [Finding](#finding) | [Quantile](../../claims/Yin_C_F0755_v1.md#quantile) | Deleted symbol, ties and reversal. |
| [Finding](#finding) | [Reverse average](../../claims/Yin_C_F0630_v1.md#exchange) | Normalization and identity alternative. |
| [Finding](#finding) | [Incident exposure](../../claims/Yin_C_F0755_v1.md#menu) | Fixed records and concealed successes. |
| [Finding](#finding) | [Sparse menu](../../claims/Yin_C_F0773_v2.md#menu) | Retention and replacement choices. |
| [Finding](#finding) | [Rational prediction](../../claims/Yin_C_F0774_v1.md#application) | Local minors and individual denominators. |
| [Finding](#finding) | [Prediction conditions](../../claims/Yin_C_F0774_v1.md#statement) | Degree, coefficient exposure and parameter count only. |
| [Finding](#finding) | [Packet symbols](../../claims/Yin_C_F0769_v1.md#packets) | Packet length versus the number of axes. |
| [Finding](#finding) | [Box count](../../claims/Yin_C_F0630_v1.md#grids) | One-corner marginal and averaging at fixed index. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Repeated squaring for product draws. |

---
author: Yin
---

# Independent review of finite triangular selections from affine actions and actions on trees

## Finding

On 2026-12-29T22:08 UTC an isolated agent for Yin reviewed the entire [C2467 proposal](../../claims/Yin_C_A2467_v1.md#decision-initial) through its initial decision, Git blob `a5623e25370323d96c34443eacf9c2b425dbd41b`.
The reviewer had no part in developing the proof and examined the statement and argument with their mathematical inputs without proposer discussion or earlier findings on this proposal.
The proof establishes all the stated conclusions.
It leaves open the finite restriction hypotheses needed for the sign assertion and the general lower bounds in the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).

### Ties and stationary choices

The compact minimization uses only presence, graph and comparison bits and bounded matching coordinates.
All saturation constraints involve finitely many edges per site.
The short augmenting paths of C512 give vanishing expected deficit on the tied graph, and equal row and column counts and stationarity turn zero expected deficit in the limit into perfect coverage almost surely.
For the weighted problem the box of edge fields vanishing off this random graph is weakly closed, and clipping prices to the incident positive maximum still gives square integrable bounds.
Comparing with full coverage gives deficit at most \(2\langle |X|\rangle_E/j\).
Complementarity puts the maximizing mass on zero slack.
Integrating slack is path independent within each component, and using only differences and conditionally independent continuous component marks preserves stationarity.
The refinement keeps precisely the zero slack edges tied.
Any subsequence losing a positive amount of tie density would thus admit a compact limit with full coverage and strictly smaller objective, proving (3).

For two probability vectors write \(d=\|p-q\|_1/2\).
At a label \(y\) of positive mass for both, integration over its clock gives joint winning probability at least \(\min(p_y,q_y)/(1+d)\), since \(\sum_z\max(p_z,q_z)=1+d\).
The one-vector probabilities sum to one even for countable support, and conditioning before sampling makes this simultaneous over the countable sites.
If (4) is at most \(\delta\) and degrees are bounded by \(\Delta\), copying row labels changes at most \(\delta\) columns in expected count.
At most \(2(1+\Delta)\delta\) pairs in expected count need removal for disagreements, by counting at the two ends.
The additional tail cost tends to zero by summing over the finitely many root types on both sides.

For a fixed label \(y\) with stabilizer \(J\), the finitely many retained marks \(yx_i^{-1}\) give distinct position sets \(x_iJ\).
An edge of displacement \(s\) from type \(i\) to type \(h\) in these coordinates uses \(x_h^{-1}s x_i\in J\).
The surviving matching supplies the required stationary matching there.
Conditional selection laws are equivariant almost surely by uniqueness on countably many cylinders and shifts, so transport and independent conditional choices preserve the joint law under translations.
Translating \(x_i\) to the identity counts each possible root label of the orbit once.
The subgroup losses can therefore be summed over the finitely many orbits.
Splitting by old ties keeps the new internal matchings intact, and within a tie there is no surviving edge across labels.
Ordering as proposed gives triangularity for every original edge between selected sites.
Putting unselected columns first and unselected rows last leaves crossing edges in at most one block at any cut, giving the asserted support count.

### Gaussian estimates and the group hypotheses

The edge displacement \(s\) gives \(h_e=U_{x^{-1}}b_{s^{-1}}\), uniformly bounded with the required covariance.
The scalar differences telescope, and the same measurable choice in (3) for two conditionally independent processes gives exchange symmetry and exceptional count tending to zero.
The conditional product decomposition has no constant term after symmetric clipping.
Orthogonal changes within summands preserve the squared norm for each exact support, so distributing that norm gives equivariant \(m_a\).
Cauchy–Schwarz on the difference of squared norms gives the factor \(2/R\) times the conditional norm of \(dT\).

The variance of \(\eta(w)\) is \(2\|w\|^2\), giving the factor \(1/2\) in the squared projection estimates.
On good edges clipping contracts the difference, proving (5) with the exceptional contribution \(4R^2\delta_j\).
When \(s_a,s_{a'}\le u\), clipping occurs with conditional probability at most \(2u\).
The fourth moment bound then costs \(O(\sqrt u)\) in squared error on good edges.
On exceptional edges the squared error is bounded by \(8R^2+2|\eta(h_e)|^2\), giving \(O(R^2\delta_j+\sqrt{\delta_j})\) after integration even with dependent exceptions.
This proves (6).
The smaller mixture weights cancel the smaller denominators in normalization, giving costs \(4\|dm\|_1/u\) and \(6\|dv\|/B\), including weight changes.
Both orbit terms can contribute to the remaining comparison only in the range of (6).
Taking \(j\) to infinity first leaves the stated bound with \(u^{1/4}\), allowing \(B,u,R\) to be chosen in that order with no uniform Lipschitz assumption.

Subgroup restriction and directed unions use right cosets with all relevant edges internal, so restriction preserves the square matched pieces and conditional choices across cosets preserve stationarity.
Taking preimages gives the directed union and extension assertions for \(\mathcal U\).
Right Følner translates give exactly the required edge differences, including for finite quotients.
In the proper case the orbit weights have sum at least one and support bounded by the size of the cocycle ball of radius \(2B+1\), even for a nonsurjective pullback since labels range over \(H\).
Regular copies have trivial label stabilizers, and the extension assertion covers the stated products.

For the tree, path cancellation gives the signed cocycle also under edge inversions.
The pointwise stabilizer of a nonempty finite vertex set lies in a vertex stabilizer and has finite index in the setwise stabilizer.
This covers edge labels and integral chains, since \(\delta_o+\partial p\) transforms equivariantly and has signed sum one.
Distance to the integers is coordinatewise contractive, giving \(\|w-w'\|_1\le 2B\|v-v'\|\) on the orbit neighborhood.
Positive rounding weight requires distance less than \(1/4\) to a unique lattice point of finite support.
Distinct such points force arguments at least \(1/2\) apart, which controls the remaining change in the distribution even at the weight cutoff.

### Logarithms and source scope

The residual formula of C2462 uses a uniformly positive past compression and a stationary isometry, unitary by finiteness of the faithful root trace.
It works for complex entries and arbitrary stationary row orders.
In C2465 the earlier rows outside the block vanish on its input sites, so projection gives a lower bound by the block minimum even for singular blocks.
Transport of the internal residual sums gives the entire normalized block test.
For fixed \(t\) and coefficients the normalized tests are uniformly bounded over the blocks, and the same selected blocks work for all specializations.
Taking the selection size to \(k\) therefore gives the infimum of each positive combination with a common restriction.
Subtracting each width times \(\log t\) gives the integrand \(\log(t^{-1}+s^2)\) at singular value \(s\).
It decreases to \(2\log s\), including at zero, so one can bound the right side below by the infimum of the limiting values before passing to the limit on the left.
Under the integral injectivity hypotheses each finite full logarithm equals its nonnegative omitted-zero logarithm, forcing full rank and the sign for \(A\).

The reviewer checked the coupling attribution against Angel and Spinka, arXiv:1903.00632v2, Section 2.2, pp. 6–7, including the clock calculation and the bound following (6).
It agrees with the local derivation in C2450.
The dependency checks concern the uses below, with no claim of a new audit of unrelated results or a literature priority search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2467_v1.md#statement) | All graph hypotheses and conclusions, group constructions, normalized comparisons and conditional sign. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2467_v1.md#argument) | Whole proof from the minimizing order through the stationary labels, affine and tree estimates, closures and logarithmic limits. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Duality (6), short augmenting paths for random subgraphs and the finite stationary trace. |
| [Finding](#finding) | [C2447](../../claims/Yin_C_A2447_v1.md#decision-reviewed-finite-cycles) | Matching limits, adaptation of (4)–(5) to tied edges and conditional product expansion. |
| [Finding](#finding) | [C2450](../../claims/Yin_C_A2450_v1.md#decision-reviewed-finite-matched-parts) | Normalization in (7), exponential sampling, finite restrictions and common tests. |
| [Finding](#finding) | [C2465](../../claims/Yin_C_A2465_v1.md#decision-reviewed-simultaneous-matchings) | Triangular selections to finite cuts and the regularized comparison in (1) before using rank. |
| [Finding](#finding) | [C2462](../../claims/Yin_C_A2462_v1.md#decision-reviewed-ordered-cuts) | Kernel coordinates, covariance and row minimum identity (4) used through C2465. |
| [Finding](#finding) | [AS19](../../literature/pdf/AS19--arxiv-v2.pdf#page=6) | Section 2.2, Proposition 6, equations (5)–(6) and their disagreement bound on pp. 6–7 for countable labels. |

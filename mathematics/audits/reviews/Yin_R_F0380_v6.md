---
author: Yin
---

# Review of positive marginal recurrence for the critical integer model

<a id="critical-recurrence-original-scope"></a>
## Independent finding on the sixth version

At 2026-12-01T19:02 UTC a separately assigned agent acting for Yin checked the [fixed sixth version](../../claims/Yin_C_F0373_v6.md#statement) and its direct mathematical dependencies.
The reviewer previously checked the fourth and fifth versions, worked on another polynomial problem, and did not develop this version or receive its development reasoning, working draft, author explanations or prior verdict before this inspection.
The positive one-size marginal lower bound, the positive-probability conclusion under arbitrary coupling, and the probability-one conclusion for independent dimensions or a trivial size-tail field are established.
The additional sufficient coupling condition requires the joint within-size law described below.

The raw variance of the symmetric integer variable is \(\zeta(2)/\zeta(4)=15/\pi^2\), as required by the normalization.
The pure \(k^{-4}\) magnitude law has tail comparable to \(T^{-3}\) and satisfies the relative-interval estimate used in the fourth version.
The sharp norm bound two in the earlier core proof uses only symmetry, normalized variance and the size bound after cutting at \(\sqrt N/\log^3(N+3)\).
It therefore applies to this critical law without the logarithmic improvement assumed in the fifth version's final theorem.
The failure of maximum degree two between that cutoff and \(K\sqrt N\) is \(O(N^{-1/2}\log^{27}(N+3))\); it vanishes in probability and sums along dyadics.
For \(0<K\le1\) the resulting norm contribution is at most \(2K/\sigma\).
In particular there are common norm bounds on \(A_T,B_T\) independent of the subsequently selected small \(K_z\).

At \(T=K_z\sqrt N\), the flagged edge count is binomial of mean \(O_{K_z}(\sqrt N)\), so \(J_T/N\to0\) in probability and almost surely along dyadics.
Rank interlacing transfers the fixed-polynomial Hermitian laws and gives \(\operatorname{rank}Q_T/N\to0\) in these same modes because the semicircle has no atom at \(-2\).
The compact polynomial approximation in the Hermitian reference proof is valid at this fixed \(K_z\).
Taking \(K_z>0\) sufficiently small bounds the negative-subspace determinant factor within \(1/2\) of minus the identity, with high probability and eventually almost surely along dyadics.
Its normalized log is bounded in absolute value by \((\log 2)\operatorname{rank}Q_T/N\); the bound on the unnormalized norm difference from \(-I\) need not tend to zero.
This proves the starting ordinary log limit and the claimed nonzero starting guards.

Within a single size, conditioning on that size's masks, nonexceeding values and other colors leaves its flagged coordinates independent with their original signed tail laws.
Before the first failed ratio, the starting value in the single-edge scalar polynomial is nonzero.
The rank-six degree-twelve estimate bounds each conditional failure by \(C(N^{-4}+T^{-1})\) independently of the already revealed values.
Induction multiplies the conditional lower bounds for consecutive successes without an independence claim about the step outcomes.
On \(J_T\le C'_{K_z}\sqrt N\), whose complement has exponentially small probability on the \(\sqrt N\) scale, this product is bounded below by \(c_z>0\) independent of the prescribed log tolerance.
Also \(48J_T\log N/N\to0\) there.
The marginal lower-neighborhood statement follows, even with possible original zeros counted as failed steps.

Every coupling preserves these one-size success probabilities.
The probability of infinitely many dyadic successes is at least their upper limiting probability and hence is at least \(c_z\).
On a common probability-one event the dyadic starts converge and the original all-size regularized upper bound is \(u(z)\).
Infinitely many successes on that event imply equality of both limsups to \(u(z)\).
The equality of the limsups is measurable in the size-tail field, which proves the assertion under triviality of that field and in particular under independent dimensions.
For unrestricted couplings the argument supplies positive probability, not probability one or full convergence in probability.

The last paragraph of the sixth version conditions on the entire environment over all sizes.
Independence of different flagged **arrays** conditional on this environment, with merely correct one-coordinate marginals within an array, does not justify the repeated conditional success bound for successive sites in that array.
For instance a common parity bit can leave both coordinates in a pair of signs conditionally fair while one sign determines its partner in each environment.
Arrays can be independent across dimensions given that parity, yet the probability that a pair has positive product can be zero in an environment of positive probability.
This example tests the conditional-law inference only and does not disprove a determinant statement for the critical Wigner model.
If the intended conditional law of each whole flagged array is the product of its original signed tail laws, the single-size argument does transfer to this conditional space.
The shorter per-site wording in the sixth version does not by itself specify that within-array hypothesis.
This limitation affects only the last additional coupling clause.

The sharp-edge core comparison, bounded Hermitian reference, finite factorization, original relative-root estimate and pathwise upper bound were checked at their fixed interfaces.
The conditional probability products, count guard and tail-event implications were checked directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Critical recurrence at original scope](#critical-recurrence-original-scope) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Critical recurrence at original scope](#critical-recurrence-original-scope) | [Sixth-version statement](../../claims/Yin_C_F0373_v6.md#statement) | Critical integer law, fixed nonreal point, uniform positive marginal success and distinction among the coupling conclusions. |
| [Critical recurrence at original scope](#critical-recurrence-original-scope) | [Whole sixth-version argument](../../claims/Yin_C_F0373_v6.md#argument) | Core, cutoff reference, stopped restoration, tail-event recurrence, and the qualification of the conditional-array criterion. |
| [Critical recurrence at original scope](#critical-recurrence-original-scope) | [Critical restoration](../../claims/Yin_C_F0373_v6.md#critical-recurrence) | Positive product lower bound, one-size and whole-environment conditioning, and Borel--Cantelli regimes. |
| [Critical recurrence at original scope](#critical-recurrence-original-scope) | [Truncated core](../../claims/Yin_C_F0373_v5.md#core-norm) | Sharp constant two and the maximum-degree bound at the pure \(T^{-3}\) law. |
| [Critical recurrence at original scope](#critical-recurrence-original-scope) | [Hermitian reference](../../claims/Yin_C_F0373_v5.md#reference) | Fixed-polynomial rank comparison and compact functional calculus with bounded norms at a fixed cutoff multiplier. |
| [Critical recurrence at original scope](#critical-recurrence-original-scope) | [Original-law relative-root estimate](../../claims/Yin_C_F0373_v4.md#raw-tail-restore) | Power-law conditional atom probabilities and bounded-degree determinant ratio. |
| [Critical recurrence at original scope](#critical-recurrence-original-scope) | [Exact factorization](../../claims/Yin_C_F0358_v3.md#argument) | Negative-space determinant and the norm control without finite first-factor positivity. |
| [Critical recurrence at original scope](#critical-recurrence-original-scope) | [Finite-variance controls](../../claims/Yin_C_F0186_v4.md#statement) | Semicircle and original all-dimension regularized logarithmic upper bound. |

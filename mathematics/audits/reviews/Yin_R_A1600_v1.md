---
author: Yin
---
# Invariant Bernoulli comparisons along a weighted resolvent

## Finding

At 2026-12-24T11:23 UTC I independently checked the full [C1640 proposal](../../claims/Yin_C_A1640_v1.md#decision-initial) of 11:20 UTC in an isolated agent context for Yin.
I took no part in proof development and received the fixed proposal, its prerequisites at the scope used, and the applicable rules, without development dialogue, author defenses or earlier findings on this submission.
The argument passes with the deletion comparison of [C1639](../../claims/Yin_C_A1639_v1.md#decision-initial) as input.
That decision of 11:18 UTC is open.
I checked the invocation of its stated estimate, leaving acceptance of its proof to separate review.

### Operators and endpoints

Inverse order and scalar Jensen give \(S_s\le(1+sW)^{-1}\) and \(1\le H_s^2\le1+sW\), sufficient for the contraction bound by diagonal congruence.
For \(s\ge1\), \(J_s^2\le1+1/a\), and decreasing convergence of the coordinate logarithms follows by subtracting them from the common upper bound \(\log(b+1)\).
Hence \(J_s\) converges strongly to \(J=\operatorname{diag}(\sqrt{p_i})\).
Every coordinate with \(p_i>0\) lies in the support of \(B\), so \(PJ=J\) and \(JPJ=J^2\).
This also covers a vanishing probability caused by a divergent logarithmic integral without an atom at zero.

For (3) I checked [HS07, Definition 2.1](../../literature/pdf/HS07--author.pdf#page=3) and [Proposition 2.5](../../literature/pdf/HS07--author.pdf#page=7) against the cited source unit and accept bounded multiplicativity with the normalized trace \(\mathrm t/n\), scaling the logarithm back by \(n\).
All factors have bounded positive logarithmic parts, and only the kernel factors can contribute negative infinity.
Diagonal extraction preserves the root sum, giving \(2\ell(H_s)=\ell(1+sB)\).
At infinity, integration of the coordinate logarithms gives \(\ell(B)-\ell(W)\) directly since \(\log W\) is bounded.

### Deletion estimate

The derivative of \(\log(1+sB)\) is \(B(1+sB)^{-1}\), whose diagonal equals \(W\operatorname{diag}S_s\).
Differentiating the outer factors therefore gives the symmetrized product in C1639 (1), and \(H_s S'_s H_s=-K_s A_s K_s\).
The diagonal square at \(y\) cancels, leaving the nonnegative loss rate of (4), bounded by \(b\) since \(0\le A_s\le b\,1\) and \(K_s^2\le1\).
Integration to a finite endpoint followed by the strong limit proves (4).
Operator order can indeed fail even with \(W=1\).
For two sites with diagonal \(1/2\) and both off-diagonal entries \(1/4\), \(K'_0=K/2-K^2\) has eigenvalues \(1/16,-3/16\).

On \([0,l]\) both spectral margins are at least \(\delta/(1+lb)\) by the stated bounds.
The geometric series and its differentiated series converge uniformly since \(q=lb/(1+lb)<1\) and \(\sum_{k\ge1}kq^{k-1}<\infty\).
The exact diagonal factors and their derivatives are uniformly bounded and preserve the finite propagation of each polynomial.
The approximants retain half the margins eventually, and the quadratic expression in C1639 (1) is uniformly Lipschitz on this bounded set.
Thus the covariant paths meet C1639 with residuals \(\rho_j\to0\), giving a conditional forbidden transition probability at most \(l\rho_j\) at each site.

### Stationary law and comparison scope

With \(W\) fixed, bounded multiplication, polynomial approximation and diagonal contraction in trace square norm give convergence at each finite time under the second approximation.
Stationarity gives mean square convergence of entries and hence mean convergence of bounded pattern determinants.
The weak conditional cylinder limits in C1638 preserve covariance, consistency and zero probabilities of forbidden transitions, including pairs ending at infinity by the strong limit.
For successive joinings the finite conditional ratios converge in \(L^2\) by the increasing projection argument of C1631.
The limit depends only on the entire intermediate field and background, so covariance follows by uniqueness and countability.
Countably many rational times and infinity suffice for the joint limit.
Right limits preserve order and give the required finite time laws by norm continuity.
Equality of the ordered one-site means at previously sampled times and at infinity gives agreement almost surely.
Inclusion-exclusion gives the complement kernel, so the same joining over the initial sample supplies both comparisons.

I confirmed the attribution of successive joinings on [Lyons and Thom, p. 23](../../literature/pdf/LT16--arxiv-v2.pdf#page=23).
Inversion carries the right action to Chen's left action and fixes the root.
For a fixed invariant kernel with one site type and \(W=1\), [Chen, pp. 2–3](../../literature/pdf/Che26b--hexagon-v1.pdf#page=2) gives exactly the two determinant parameters, including zero determinants.
Theorem 1.4 assumes soficity for invariant couplings, whereas Theorem 1.3 concerns ordinary domination.
[Corollary 3.2](../../literature/pdf/Che26b--hexagon-v1.pdf#page=6) gives the finite positive definite lower comparison.
The proposal removes the soficity hypothesis in the invariant comparison and makes no optimality assertion.
These comparisons and attribution are accurate at the cited editions.
I did not audit the original source proofs or assess Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1640 statement](../../claims/Yin_C_A1640_v1.md#statement) | All weights, kernels and times, (1)–(4), both comparisons and the homogeneous specialization. |
| [Finding](#finding) | [C1640 argument](../../claims/Yin_C_A1640_v1.md#argument) | Entire proof from the indicated inputs, including both approximations, singular endpoints and simultaneous sampling. |
| [Finding](#finding) | [C1639 initial](../../claims/Yin_C_A1639_v1.md#decision-initial) | Applicability of (1)–(3) on finite intervals only. |
| [Finding](#finding) | [C1638](../../claims/Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Stationary setup, finite propagation approximation and weak conditional limits. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional finite probabilities, countable sampling and increasing information spaces. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Full determinant for bounded factors in the finite tracial algebra. |
| [Finding](#finding) | [Lyons and Thom](../literature/LT16/readme.md#yin) | Attribution of successive relative independence on p. 23. |
| [Finding](#finding) | [Chen](../literature/Che26b/readme.md#yin) | Version 1, Theorems 1.3 and 1.4 and Corollary 3.2, comparison only. |

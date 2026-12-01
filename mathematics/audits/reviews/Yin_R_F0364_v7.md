---
author: Yin
---

# Independent proof review of the finite-variance diagonal extension

<a id="two-moment-diagonal-whole-proof"></a>
## Finding for the original diagonal laws

Review performed on 2026-12-01T18:37 UTC for Yin.
A separately assigned reviewer outside v7 development inspected its fixed [statement](../../claims/Yin_C_F0356_v7.md#statement), complete [argument](../../claims/Yin_C_F0356_v7.md#argument) and necessary fixed mathematical inputs.
The reviewer had independently inspected the preceding v5 and v6 proofs, and the separate censored physical-block theorem.
No v7 working draft, author explanation, development dialogue or earlier v7 review was consulted.
The original-law least-value failure tends to zero through all dimensions and is summable on the dyadics, under the stated support, coefficient and moment hypotheses.
The all-dimension convergence in probability, dyadic almost-sure convergence and every-coupling almost-sure limsup of the normalized ordinary logarithm follow.
The v7 proof uses upper-entry moments of every finite order; its relaxed moment assumption is on the physical diagonal.

### Cutoff and the two auxiliary matrices

For fixed \(k\), Tonelli sums the geometric weights of all \(2^j<k^2|\zeta|^2\) under the original second moment.
The choice of \(J_k\) pays only \(2^{-k}\) for the corresponding tail while ensuring \(2^{J_k/2}/k\ge k\).
For \(2^j\le N<2^{j+1}\) on this same plateau, \(N\Pr\{|\zeta|>\sqrt N/k\}\le2c_j(k)\), with \(c_j(k)\) summed over colors as in the proof.
Thus the cutoff diverges in raw units, vanishes after normalization and gives both claimed estimates on the aggregate probability \(b_N\).
Replacing outlying original diagonal coordinates by zero leaves every bounded active endpoint unchanged for large \(N\) and gives the exact coordinatewise image of the original augmented sampling.
This argument does not require the censored diagonal to stay centered or its raw moments to be uniformly bounded.

In both the censored and zero-diagonal matrices the original strict upper entries retain their joint complex coordinate and conjugate-reflection laws.
The original independent minor-row estimates of v6 therefore retain their arbitrary polynomial accuracy, conditional on the minor before any full block guard is imposed.
The on-site term in the inverse-block equation is deterministically \(O(\varepsilon_N)\), small compared with the fixed annular gap and the fixed-height initialization requirement.
Root isolation and the semicircle limit use the existing positive support difference through the coefficient algebra; they apply to the zero-diagonal auxiliary matrix without requiring that matrix to have its own variable endpoint.
This supplies its independent near projection \(P\), of site compression norm \(O(b)\), without dividing the full diagonal norm by \(b\).

### Conditions along the path

Independence of \(P\) from all candidate endpoints and marks allows the original Bernoulli lower-site mass bound.
The positive probabilities of the two unchanged endpoint components give the same conditional binomial counts.
The bounds on the censored matrix's resolvent, near-space rank, local projection and endpoint counts can be transferred to each central state since their original augmented-sample failures are arbitrarily polynomially small.
Only afterward are those states combined by a union bound.

The candidates at a site have bounded second moments after averaging over its activity: the active values are bounded and the inactive mixture mass times its conditional law is dominated by the original joint measure.
Thus \(\mathbb E D_{\rm tot}=O(1)\), and a single unconditional Markov bound pays \(O(N^{-1/4})\) for the path-wide failure.
For unit \(v\in V_q\), the current projection estimate gives \(\max_i\|D_i v\|^2\le Ca\).
Orthogonality of the different site blocks then bounds \(\|(H_q-H_*)v\|^2\) by \(C a D_{\rm tot}\).
On the energy guard, division by \(b\) in the spectral leakage bound gives the powers \(N^{-5/192}\) and \(N^{-61/96}\), both vanishing.
The norm on the remaining lower sites therefore carries a fixed fraction of every unit vector in the current small space.
The argument controls the perturbation on those vectors despite a potentially larger norm on the rest of the channel space.

The single-step filtration can include every candidate site value and the order only through \(q\).
The energy event is already measurable and the next \(l\) positions remain a uniform subset of the remaining lower sites.
The sampling exponent still dominates the entropy of the small projected sphere.
Monotonicity then bounds central visits by \(l\) per eligible index.
The expected eligible count conditional on central \(r\) still follows from the endpoint estimates and the conditional increment bound at the initial endpoint, without a path energy assumption.
Consequently the good-path indicator can be dropped from that *nonnegative* count estimate while retaining the \(l\)-visit bound on good paths and the independence of the binomial evaluation index.
The \(O(N^{-1/4})\) unconditional energy failure is added once, before averaging over the states and without division by a central pair probability.

### Return to the ordinary determinant

The censored one-summand floor has \(O_E(N^{-1/4})\) failure.
The finite union over the original reducing blocks and the one comparison of the shared original diagonal sample to its censored version cost \(C_E N^{-1/4}+b_N\).
This gives the two asserted marginal conclusions and, through first Borel--Cantelli, the dyadic almost-sure consequence without cross-size independence.
The free target is finite by the shifted semicircle on each summand with its channel weight.
The \(N^{-3}\)-clipped ordinary logarithm converges almost surely for the actual centered finite-variance inputs before any translation regularity.
It agrees with the uncensored ordinary statistic outside the original floor event and bounds it above elsewhere.
This gives the stated three logarithmic conclusions, without a polynomial rate for the original floor from the second diagonal moments alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [v7 statement](../../claims/Yin_C_F0356_v7.md#statement) | Original two-moment diagonals, high-moment upper entries, support difference, marginal and coupling conclusions. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Whole v7 argument](../../claims/Yin_C_F0356_v7.md#argument) | Censoring, two auxiliary matrices, path energy and ordinary logarithms. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Slow cutoff](../../claims/Yin_C_F0356_v7.md#censoring) | Same cutoff for full-size modification bounds, dyadic summability and unchanged bounded endpoint components. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Censored local estimates](../../claims/Yin_C_F0356_v7.md#censored-local) | Deterministic on-site errors, unchanged fresh rows, and the independent zero-diagonal reference. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Path energy](../../claims/Yin_C_F0356_v7.md#energy-leakage) | Unconditional energy cost, present-state projected mass, per-vector bound and leakage exponents. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Marginal return](../../claims/Yin_C_F0356_v7.md#return) | Predictable sampling, expected inertia bound, independent binomial stopping and removal of censoring. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Complex Schur rows](../../claims/Yin_C_F0356_v6.md#upper-rows) | Unmodified all-moment upper entries and reflected row concentrations. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Endpoint mixture](../../claims/Yin_C_F0356_v6.md#endpoints) | Original joint diagonal law, candidate values, active labels and central conditioning. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Selector and sampling](../../claims/Yin_C_F0356_v6.md#available) | Bernoulli mass on an independent projection and next sampled sites. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Inertia and visit count](../../claims/Yin_C_F0356_v6.md#crossing) | Bounded random increments and expected eligible indices. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Dyson continuation](../../claims/Yin_C_F0356_v5.md#weak-law) | Positive-height initialization and descent under an additive deterministic diagonal error. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Semicircle target](../../claims/Yin_C_F0356_v5.md#argument) | Free logarithm and weights on irreducible summands. |
| [Finite-variance diagonals](#two-moment-diagonal-whole-proof) | [Clipped logarithm](../../claims/Yin_C_F0186_v40.md#determinant) | Finite-target clipped limit applied to the original centered law. |

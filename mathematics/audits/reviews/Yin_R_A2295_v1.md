---
author: Yin
---

# Independent review of the sharp free-sum bound and strict conditional threshold

## Finding

At 2026-12-29T12:31 UTC, as an isolated Codex reviewer for Yin, I found that the [argument](../../claims/Yin_C_A2327_v1.md#argument) proves the full [statement](../../claims/Yin_C_A2327_v1.md#statement).
I checked Git blob 2011256cb4ee8a683578bf25750738095666cdbf through the [initial decision](../../claims/Yin_C_A2327_v1.md#decision-initial) and the mathematical inputs below.
I had no role in developing the proof and saw no proposer discussion, defenses or prior review conclusions.
The product conclusions are necessary conditions and leave the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Common perturbations

For the lower bound in (1), factoring out the trial operator leaves a sum of increments at \(W\ge I\).
The two products of \(W^{-1/2}Y_i^{1/2}\) with its adjoint in opposite orders have equal spectral traces, and \(Y_i^{1/2}W^{-1}Y_i^{1/2}\le Y_i\).
This argument works without freeness.

For the upper bound, grouping against all other summands preserves freeness over the given base.
I checked the arbitrary-base step of C1613 (4) and C1287 (3) against the [accepted interior subordination identity](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis).
With \(E_i\) the expectation onto \(W^*(\mathcal B,D_i)\), the expected resolvent at \(-s+i0\) tends in norm to \(-E_i(R)\).
Since \(E_i(R)\ge(s+\|T\|)^{-1}I\), inversion is continuous there and the subordination parameter tends to \(D_i-E_i(R)^{-1}=-H_i\in\mathcal B\).
This works at every \(s>0\), including beyond the interval used in C1287.
From \(R\le(D_i+sI)^{-1}\) and \(C^{-1}=E((D_i+H_i)^{-1})\le H_i^{-1}\) one obtains \(sI\le H_i\le C\).
The order of factors in \(E(D_iR)=I-H_i C^{-1}\) gives the asserted differentiability and sum identity.
The summed trace derivative in (6) reduces to \(\mathrm t(C^{-1})\), and the order bounds give the integration constant at infinity.
The tangent terms cancel at the arithmetic mean \(L\), leaving at most \((m-1)(\ell(C)-\ell(L))\le n c_m\).
Thus no finite-dimensional hypothesis from C1282 enters the estimate.

### Intervals, sharpness and the atom at zero

In the clipping derivative, inverse order survives testing against \(W_u\) under the trace even when the factors do not commute.
The upper bound is independent of \(K\), so norm approximation with lower bound \(sI\) and then taking the infimum give the stated direction for \(V(t)-V(s)\).
The cyclic group averages are projections of trace \(1/m\), free because alternating products of centered letters are supported on nonempty reduced words.
Their common scalar resolvent gives \(s=mL^2/(m-1+mL)\), forcing \(L\to0\) at zero.
The gap tends to \(c_m\) there and to zero at infinity, while the integral in (2) equals \(\log((1+t)/(1+s))\).
This verifies both optimality assertions.

Testing against each base projection before taking the supremum bounds the resolvent integrand by \(\bar b\).
The same supremum proves monotonicity of \(b\).
Each translated interval costs at most \(n|x|\), and both endpoint averages approach the same tail value uniformly for \(z\ge a\) as \(a\to\infty\) at fixed shift.
The logistic density has first absolute moment \(2\log 2\), so the two errors total at most \(4n\log 2\) and vanish in this limit.
The exact error from subtracting the two regularized logarithms is \(d(z)-d(a)\).
With the endpoints instead tending to opposite infinities, the limiting translation correction is odd and integrates to zero.
In (4) the left endpoint cancels because \(b=n\) on the negative half-line, and the term \(\nu_0 z\) cancels the atom at zero.
Monotone convergence off zero gives the stated criterion even for a divergent integral, and \(c_m\le1\) gives uniformity for bounded trace mass.

### Transfer to the products

The aligned coupling of C2324 preserves the factor tails and identifies the scaled products.
Its alternating centered words have zero expectation over the common algebra by testing against that algebra.
Thus each pair of Grams is free there, with the conditional cuts in (3) of C2324, and squaring doubles the logarithmic variable.
Choose \(2a\) sufficiently late that \(d(2a)\) is within \(\delta/2\) of \(\limsup_{v\to\infty}d(v)\), every later value exceeds that limit by at most \(\delta/2\), and \(\epsilon(2a)\le\delta\).
Then the right side of (3) on \([2a,z]\) is at most \(2\delta\) for every \(z\ge2a\).
Division by two gives (7).
On the initial segment where \(j_Z\le h_Z(l-\cdot)\) this controls the entire increase upon replacing \(j_Z\) by \(F_{K_Z}\).
The remaining segment uses the same upper bound \(h_Z(l-\cdot)\), and the discarded fixed prefix costs \(o(1)\).
Hence the full \(\log r\) from C2324 (2) survives.

If both \(j_Z\) were integrable, dominated convergence would force both terms in (5) to vanish.
Positive excess is bounded by the smaller probability and forces a strict threshold crossing when the thresholds sum to at most one.
In the commuting example the recurrence \(q_m/2+s_{2m}=p_{m-1}/2\) matches the marginal masses and the larger conditional probability is at most \(1/2+1/a\), verifying optimality.
Under the marginal tail bound the small initial fraction costs at most \(2M\gamma/(1-\gamma)\), leaving a fixed positive lower bound for \(l\sum_Z j_Z(\gamma l)\).
The product cut and the squared norm estimate in C2324 remove at most \(4M/(Cs)+r^2e^{-s}\) from the larger excess.
The retained closed interval has mass \(O(1/s)\) by enlarging its upper end to \(e^{-s/3}\), so removing a sufficiently small fixed excess still leaves mass of order at least \(1/s\).

### Source scope

The cited source units cover the needed interior identity and bounded invertible trace rules after normalizing the trace and restoring its mass.
I found no missing source input in the proposed argument.
This review accepts the recorded external results and C2324 (2) at their stated scopes and does not re-audit the original source proofs or the entire dependency chain of C2324.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2327_v1.md#statement) | All hypotheses and conclusions, including optimality, omitted zero, the strict endpoint and spectral location. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2327_v1.md#argument) | Whole proof of (1)–(5), including (6), clipping, smoothing, (7) and the transfer of the full discrepancy. |
| [Finding](#finding) | [C1613](../../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Common resolvent perturbations in (4) for arbitrary tracial bases. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Two-summand inverse and ordered conditional product in (3). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced logarithm derivative and product formula on bounded invertibles. |
| [Finding](#finding) | [C2324](../../claims/Yin_C_A2324_v1.md#decision-reviewed-conditional-threshold) | Polar alignment, coupling, application of (2), conditional cuts, spectral discards and commuting example. |
| [Finding](#finding) | [C1282](../../claims/Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Trace calculation of (4) and its use beyond the scalar matrix base. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior formula (3.7) as used in the arbitrary-base step of C1287. |

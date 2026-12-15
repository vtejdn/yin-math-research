---
author: Yin
---

# Singular counts from truncated column variance and restoration from separated copies

## Finding

At 2026-12-15T14:00 UTC an isolated Codex reviewer outside proof development checked the [column estimate](../../claims/Yin_C_F0399_v2.md#statement), both [improvements](../../claims/Yin_C_F0399_v2.md#few) and the complete argument at the inputs below.
The initial review used the candidate, relevant Task contracts, mathematical inputs and applicable rules without development dialogue, author defenses or prior review conclusions.
The reviewer then checked the explicit asymptotic tail formula and interval attribution added during the review.
The argument establishes all three bounds for each deterministic tuple, with constants uniform on the indicated compact family.
The review covers the new mathematics and its use of the specified earlier results.
It supplies no Task completion finding or control of the discarded singular values.

### Column and row estimates

Under the [array hypotheses](../../tasks/Yin_T_F0013_v2.md#input-model) the symmetrized off-diagonal second moment is \(2/n\).
Its tail at cutoff \(a\) is bounded by four times the sum of the two entry tails at \(a/2\), by using the larger modulus.
Thus the average column loss is \(o(1)\) at each fixed cutoff, also along a sufficiently slow decreasing cutoff at least \(n^{-1/2}\).
Discarding columns with loss above a fixed small constant in any of the finitely many colors gives (1).

Conditioning on the diagonal leaves the cross edges independent.
The lost truncated variance per witnessing column is at most twice the fraction of excluded rows.
Each available exterior row contributes at most \(4l/n\), so the surviving total of order \(l\) yields a positive fraction of rows with expectation at least \(cl/n\).
The bound on \(\mathbb E V^2\) gives a success probability at least \(c\min(1,ld_n/n)\).
Conditional on the differences up to sign, the independent sign sum has second moment at least \(V/4\) and fourth moment at most three times the squared second moment, including the unselected terms.
This gives the required modulus with fixed conditional probability, and one of the original or copied rows then has at least half that modulus.

For the first rational witness, independence of the copied rows and variance at most their expected count justify the second sample test uniformly since \(np_l\ge\min(n,d_n)\).
With \(s\) successes in total, the required discrepancy is at least \(s/3\) and only discordant pairs supply random signs.
The region count in \(2g|F|\) variables includes ties by a small contraction because all thresholds are positive.
The resulting exponent \(Cl\log(en/l)\) is absorbed with room for \(12\log n\) by taking \(\theta\) small when \(p_l=1\), and otherwise by \(\log(en/l)\le1+c_*d_n\) with small \(c_*\).
After union over scales, slack in both thresholds permits passage to all inputs.

### Propagation and deletion

For \(p_l\ge n^{-1/4}\) the clipped triangle estimates cost \(\exp(-c n p_l^2)\) per scale, summable even after the union.
Below this range \(p_l^{-32}/\sqrt n>n^{15/2}\) dominates the Frobenius bound \(n^6\), whose failure is \(O(n^{-11})\) by the squared norm expectation.
Only available sites need a diagonal bound.
In the Gaussian selection at least half of the first \(l\) sites are nonexceptional.
The second moment bound for each squared site norm and the bounded count give a positive probability of a positive fraction succeeding, compatible with the residual and leakage bound by Markov.
Compactness and the two kernel conditions give uniform lower bounds on the stacked noise maps on both sides.
After choosing a common output coordinate, (5) and (6) force one of the factors \(p_l^{64}\) and \(p_l\) in (7), each at least \(p_l^{65}\).
From \(j=\min(m,\lfloor d/(2q)\rfloor)\) the starting mass is at least \(d/2\).
If \(j<m\), both the number of doublings and each logarithmic loss are \(O(\log(eq n/d))\) since \(p_l\ge l/n\).
The endpoint \(l=h=m\) gives the required maximum row estimate.

Above the stated quadratic logarithmic threshold, subtracting \(de^{-2t}\) leaves at least half of \(f(m)\).
The visibility argument may therefore omit the first \(m\) sites, then the detected sites and large Gaussian coordinates within the rectangular erasure budget.
Normalization by the retained norm applies to the entire vector, so the full residual stays at most \(Ce^{-t+\gamma t/2}\).
The missing direction contributes at most \(C(n/d)e^{-\gamma t}\) to the normalized covariance, contradicting the rectangular estimate for \(q>1\).
For \(q=1\) the bound contradicts the retained mass directly.
Failure of (2) forces \(d\ge4q l_0\) and \(\log(eq n/d)\le c\sqrt t\) throughout \(d\ge k/2\), including rounding after enlargement of \(C\).
The restrictions cost at most \(qd_0+q^2\) dimensions for \(d_0=\lfloor10\log n\rfloor\).
The principal projection loses at most \(Ce^{-t/2}\) in each detection, leaving \(b_t/2\).
In reverse order the projection is known before either orientation of the restored edges is exposed.
The list bound \(e^{-10d_0}\) and the input exceptions over the dyadic levels fit \(O(n^{-4})\).

### Polynomial separation and logarithmic tails

After the deterministic row exclusion, \(o(n)\) exceptional pairs per row cannot exhaust a fixed positive fraction of projected coefficients.
An independent Gaussian projection loses half the coefficients at threshold \(b/n\) with probability \(O(n^{-2})\) and sends a ball hit into the doubled radius with probability at least \(3/4\).
Given a good projection, except with probability \(\exp(-c n^\kappa)\), one of the two axes retains \(c n^\kappa\) differences of magnitude at least \(b n^{-A-1}/\sqrt2\).
The interval length \(4b n^{-A-3}\) is strictly smaller for large \(n\).
The permutation-chain count gives (10) even after freezing independent additional terms.

At exterior step \(r\) the sum of prior ranges has dimension at most \(q(r-1)\), and the contracted channel has norm at least \(H_{r-1}\).
The next random group retains a positive fraction of the detecting sites except with probability \(O(1/n)\), so the conditional loss per step is \(O(n^{-\kappa/2})\).
The box comparison takes a \(2^q\)-th root of the sum of these losses.
The separate norm exception is \(O(n^{-2})\).
The mixed-power threshold holds once
\[
 C_0\bigl(1/2-(q+1)\gamma\bigr)>q(A+3)+q-1
\]
and \(n\) is sufficiently large.
Thus \(d_0\kappa/2^{q+1}>35\) gives \(O(n^{-35})\) per level with \(k\ge2(qd_0+q^2)\).
This integer is independent of the compression fraction and the compact family.
Using the original visibility alternative without (1) preserves its common physical space and exponential input bounds, hence the \(O(n^{-30})\) failure estimate.

Under (1) the last dyadic count beyond the index vanishes eventually by integrality, including exact zeros.
Summing \(C_p t^p e^{-c\sqrt t}\) over dyadic tails gives the displayed iterated limit on the same eventual event for every \(p>0\) under any coupling.
For the smaller index under (3), the extra \(O(\log n)\) indices at levels below \(C_0\log n\) cost \(O((\log n)^{p+1}/n)\).
The order of limits matters because isolated finite sizes can have extra zero singular values.

### Source scope

The [recorded statement of Erdős, Theorem 1, p. 898](../literature/Erd45/readme.md#interval-theorem) matches the real interval after scaling by the smallest half-difference.
The candidate proves the count internally.
The earlier triangle and rectangular arguments use the recorded [row estimates](../literature/BCH24/Yin_U001.md#section-by-section-verification) and [scalar Lindeberg input](../literature/Chi21/Yin_U001.md#lindeberg-array) at their stated scopes.
The review checked these interfaces using the existing source records and found no outstanding source issue for the new argument.
It did not re-audit the original articles.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Column estimate](../../claims/Yin_C_F0399_v2.md#statement) | Model, choice of sequences, dyadic singular counts and almost-sure asymptotic tail limit. |
| [Finding](#finding) | [Separated copies](../../claims/Yin_C_F0399_v2.md#few) | Both improved thresholds, retained errors and dependence of constants. |
| [Finding](#finding) | [Sparse inputs](../../claims/Yin_C_F0399_v2.md#proof) | Complete argument starting with the variance, sign and uniform two-sample estimates. |
| [Finding](#finding) | [Mass propagation](../../claims/Yin_C_F0399_v2.md#propagate) | Variable tolerance, Gaussian selection, leakage and iteration on both sides. |
| [Finding](#finding) | [Row tests](../../claims/Yin_C_F0399_v2.md#delete) | Rectangular contradiction, principal restrictions, list count and tail summation. |
| [Finding](#finding) | [Faster restoration](../../claims/Yin_C_F0399_v2.md#fast) | Projected interval estimate, exterior powers, fixed length and both applications. |
| [Finding](#finding) | [Strict pencils](../../claims/Yin_C_F0399_v1.md#statement) | Compact hypotheses, array model and original common compression conclusion. |
| [Finding](#finding) | [Triangle and sample tests](../../claims/Yin_C_F0398_v1.md#spread) | Clipped averages, row swaps and hyperplane count with the new tolerances. |
| [Finding](#finding) | [Rectangular estimate](../../claims/Yin_C_F0399_v1.md#flat) | Erasure budget, unrestricted omitted values and residual on both sides. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0399_v1.md#visibility) | Gaussian normalization, scalar case and original compression branch. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_F0399_v1.md#exterior) | Adaptive contraction, sampling and box exponent in both probability regimes. |
| [Finding](#finding) | [Principal deletion](../../claims/Yin_C_F0399_v1.md#deletion) | Dimension costs, conditional independence and counting with both list lengths. |
| [Finding](#finding) | [Erdős interval bound](../literature/Erd45/readme.md#interval-theorem) | Theorem 1 on printed page 898 as attribution for the locally proved signed count. |

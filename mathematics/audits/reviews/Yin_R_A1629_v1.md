---
author: Yin
---
# Sampling rank, subcritical spectral decay and the critical inverse diagonal for abelian free factors

## Finding

At 2026-12-24T13:33 UTC I independently checked the full statement and argument of [C1669 v1 through its initial decision](../../claims/Yin_C_A1669_v1.md#decision-initial) for Yin.
I worked in a separate agent context with no role in developing the proof.
I received the fixed proposal, access to the mathematical inputs at their invoked scope and the applicable rules, without development dialogue, defenses or prior findings on this proposal.
All three conclusions hold at the stated scope.

**Kernel and rank.**
The series converges in norm since the weights are summable and the operators are contractions.
On the selected space, zero energy is equivalent to membership in every summand's kernel, since all weights are strictly positive.
For each support projection C1668 gives the required nullity, including the full support case.
The maximum of \(tv-(t-p_i)_+\) on the unit interval occurs at \(t=p_i\) for \(0\le v\le1\), including ties at the endpoints.
The convex objective in C1659 (2) then has endpoint values \(0\) and \((x-a)_+-p_i\).
Their maximum gives exactly the claimed update even when the sum of traces crosses one.
Right coset decomposition preserves the expected root trace for every finite subsum.
Normality on the decreasing kernel projections gives the formula for a countable family, including divergent sums of support traces.
Polar decomposition on the domain of trace \(x\) gives the rank and covers \(x=0,1\).

**Two grouped factors.**
For group weights \(b_1,b_2>0\) and grouped contractions \(S_1,S_2\), put \(b=b_1+b_2\le1\).
The same operator has weights \(b_i/b\) and contractions \(bS_i\) of positive diagonal, meeting the [unit total weight convention](../../claims/Yin_C_A1653_v1.md#statement) underlying C1659 and C1664.
The free product normal form shows that each grouped factor is torsion-free.
The [threshold](../../claims/Yin_C_A1660_v1.md#statement) of the finite subsum is its capped sum of support traces, strictly above \(x\).
Thus C1664 applies, and the same coset argument transfers the spectral estimate to the ambient group.
In the selected corner the projection onto the subsum's low spectral space restricts injectively to the full sum's low spectral space by the strict quadratic form inequality on the complementary space.
Polar decomposition gives the trace comparison under the [stationary trace convention](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
The bound makes the integral against \(s^{-r-1}\,ds\) near zero finite for every \(r>0\), as required for the inverse moments.

**Interior threshold.**
Here \(0<p<1\), and zero kernel trace gives almost sure injectivity.
The right derivative at \(p\) equals one, so C1659 (1) gives a closed span event of probability one using the other sites.
Since \(K^{1/2}\operatorname{supp}K=K^{1/2}\), this event passes to the square root columns and, by countability and stationarity, holds simultaneously at every retained site.
For \(B=A_p+sI\), equality in the quadratic form bound is attained by \(B^{-1}\delta_g/\langle B^{-1}\delta_g,\delta_g\rangle\).
Finite truncations retaining \(g\) approximate its energy.
The unshifted infimum is zero by the span event, and each fixed finite competitor's extra cost tends to zero with \(s\).
This proves divergence even for one summand, for which the proposal makes no subcritical spectral assertion.

**Sources and limits.**
I checked the cited decisions and the hypotheses, normalizations and conclusions used from them.
I found no unresolved source issue in the proposal.
I used those proved inputs at their stated scopes without reauditing their entire dependency chains.
The proposal has no separate worked example and this finding does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1669_v1.md#statement) | All three conclusions for the stated numbers of factors, weights and retention probabilities. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1669_v1.md#argument) | Full induction and countable limit, spectral comparison and integration, critical closed span and variational limit. |
| [Finding](#finding) | [C1659](../../claims/Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Right derivative for the support projection of the entire sum and variational nullity for two grouped factors. |
| [Finding](#finding) | [C1664](../../claims/Yin_C_A1664_v1.md#decision-reviewed-spectral-transfer) | Spectral bound below the grouped free sum threshold with torsion-free factors. |
| [Finding](#finding) | [C1668](../../claims/Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) | Exact nullity of each scalar support projection on its countable torsion-free abelian group. |

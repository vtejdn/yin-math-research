---
author: Yin
---

# Independent review of the displacement estimates and sharpness examples in C2230

## Finding

At 2026-12-29T02:58 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2230 v1 as proposed](../../claims/Yin_C_A2230_v1.md#decision-initial).
The reviewer had no part in developing the proof and read the fixed proposal, the relevant mathematical inputs and the referenced contracts without development discussions, author defenses or prior review findings.
The argument passes at the stated scope.

### Upper bounds and implications

Orthogonality of distinct translations gives \(\|F\|_2^2=1/m_N\) for the scalar group trace, and \(\|\operatorname{Re}F\|_2\le\|F\|_2\) gives the exceptional trace bound after multiplying by \(k\).
Cyclicity puts each positive difference factor next to \(R_n\) in the trace.
For positive \(X,Y\), \(\mathrm t(XY)=\mathrm t(Y^{1/2}XY^{1/2})\ge0\), so both successive order comparisons work without commutation.
The complete cycles have length at least \(2^{j-1}\) in total, even for a single cycle.
Multiplication by the least weight \(j2^j\) and comparison with \(2^{j+1}2^{j+2}(j+2)\) on the next block give the factor \(48\).
The opposite bound uses \(\|1-h_n\|^2\le4\).

On the entire dyadic range the shifted blocks are disjoint, so \(\sum_{N\le j<2N}A_{j+1}\le(2N+1)I/4\) before compression by the common exceptional projection.
This estimate also controls a partial last range.
The terms \(N/M_N\) charge disjoint preceding half intervals for \(N\ge2\), and the cap contributes a summable \(N2^{-N}\).
The initial block costs at most \(k/2\).
Thus (1) is uniform over the allowed lists wherever the requisite lists exist.

The positive height block in C2210 is \((I-T^2)(-T)^{n-1}/2\), giving exactly \(R_n\) after taking the Gram product.
The scalar geometric tail in (5) vanishes at \(s=1\), as required for zero omission.
Nonnegative summation gives the weight \(n\sum_{l<n}1/l-(n-1)\) for \(n\ge2\), comparable to \(n\log_2 n\).
In C2210 (3) the rank and trace logarithm terms are bounded in terms of size and coefficient sum.
Consequently (1) with summable reciprocal lengths transfers individual and uniform bounds in both directions, including after an infimum over admissible lists.
Powers supply lists on every nontrivial torsion-free base.

In the estimate of the tail from \(2^L\), each shifted block has weight \(1/(j+1)\le1/L\) and each contributing dyadic range has \(N\ge L/4\) for \(L\ge2\).
Division by at least \(N\) in (4) leaves an error \(O(k/m_N)\), summable there with bound \(O_\beta(kL^{-\beta})\).
The full trace bounds the case \(L=1\).
For a rank failure, C1396 with trivial central subgroup supplies a single injective Gram matrix on a nontrivial torsion-free group, preserving finite presentation when required.
Taking this matrix itself as \(A\), a spectral value \(0<x\le2^{-L}\) gives \(0<1-s=4x^2/(1+x^2)^2\le4\cdot 2^{-2L}\).
Hence \(s^{2^L}\ge1-4\cdot2^{-L}\), and C1396 at \(t=L\log 2\) contradicts (2) for \(1-\beta<\gamma<10^{-9}\) even with an input-dependent finite tested sum.
Rank and nullity sum to the input width, and restriction to the support subgroup preserves the trace in the general question.
C2090 gives universal deletion for the general rank implication.

### Sharpness

On the stated layer \(4nr_n(s)\) sums to one with mean \((1+s)/(1-s)\), giving the logarithmic upper bound by concavity.
There are \(2^l\) terms on \(H_l\) with \(r_n(s)\gtrsim4^{-l}\).
In the high tail put \(q=j-l\ge l\), so \(j+1\le2q+1\) and the exponential in \(2^q\) dominates the remaining factors uniformly.
These estimates apply before integration, with at most a factor four for the maximal difference.
For the finite model every term below \(2^{2l}\) on the indicated arc loses at most half its weight in (3).
The included block \(H_l\) therefore contributes a lower bound proportional to \(l\) up to the bounded tail loss.
Summing the half widths with weight \(l\) gives \(\sum_{l\le L}l(\rho_l-\rho_{l+1})=\sum_{l\le L}\rho_l\), also for coinciding radii.
Pairing consecutive reciprocal lengths after the first gives the asserted order.
The maximum dominates cycling through the first \(m_N\) powers since \(m_N\le M_j\), giving the matching upper bound for \(B\ge48\).

In the infinite model the increments \(1/B_l\le1\) have divergent sum, so the two integral comparisons for \(\rho_l\) and \(u_l^2\rho_l\) hold.
The identity \(u_l-u_{l+1}=u_lu_{l+1}/B_{l+1}\) and \(B_l\le l^2\) give the claimed spacing.
Each derivative of order \(p\ge1\) of the interpolated multiplier is bounded there by \(O_p(2^{-l/2}(l+1)^{6p})\).
Flat endpoints and these limits give a smooth periodic multiplier for convolution on \(\mathbb Z\), with the asserted Fourier decay.
Strict increase on the half circle gives null level sets and injectivity.

Summing nonnegative tails gives \(\sum_l l(\rho_l-\rho_{l+1})=\infty\).
For the low tested terms, the successive increments of \((l+1)u_l^2\) are at most \(u_l^2\) after the first, proving the stated summation by parts estimate.
The exceptional intervals in one dyadic range are disjoint inside the first exceptional radius, so their total cost is \(O(1/N)\).
Flattening the central arc preserves a uniform bound since \(l u_l^2\rho_l\le u_l^2\) on ordinary layers and \(l\rho_l\le1/l\) on exceptional layers.
Fatou applies to the nonnegative untested sums.

For each fixed truncated model a compact interval inside \((0,1)\) gives a geometric majorant independent of the maximal multipliers, which are bounded by four.
This justifies smoothing jumps on sets of small measure and passing to uniform rational polynomial approximations with arbitrarily small integral errors.
The Bernstein approximation applies to a continuous function of \(\cos\theta\) on a compact interval, and rational coefficient perturbations preserve positivity at sufficient accuracy.
Multiplying both graph entries by \(d^2\) gives the displayed integral row without changing its kernel.
There is no uniform coefficient restriction on these rows.

### Inputs and limits

The three fixed project inputs cover the substantive invocations at the indicated interfaces.
The remaining analytic steps use elementary estimates, spectral calculus and standard convergence and approximation facts under the hypotheses checked above.
This finding covers their use in C2230 only.
It supplies no separate external source audit, reinspection of the full upstream proof chains or Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2230_v1.md#statement) | All list choices and bounds, logarithmic and rank implications, finite error order and infinite examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2230_v1.md#argument) | Whole proof including the trace comparisons, dyadic tails, circle concentration, smoothness and integral graph realizations. |
| [Finding](#finding) | [C2210](../../claims/Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Graph coefficients, punctured geometric tail and logarithmic identity (3). |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Trivial central subgroup, group classes, Gram input and tail exponent in (1). |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal implication from complex rank integrality to deletion. |

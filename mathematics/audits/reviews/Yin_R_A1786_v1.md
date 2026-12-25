---
author: Yin
---

# Scalar comparison for a stationary product of free weights

## Finding

On 2026-12-25T01:28 UTC I independently checked the full [C1823 proposal](../../claims/Yin_C_A1823_v1.md#decision-initial) of 2026-12-25T01:26 UTC for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal, access to the necessary mathematical inputs, and the applicable rules.
I formed the finding without proposer discussions, defenses, other versions or previous reviews of this submission.

**Mathematical conclusion.** The proof establishes (1)–(4) and the uniform equivalences, including the free Haar and circular letter model of C1822.
In the introduction I read preservation of positive logarithmic moments in the precise sense of the statement, namely equivalence of their uniform finiteness.
The estimates do not assert equality of moment values.

**Duality and elimination.** At the interior minimizer in (5), \(e^{-2s}=x_{\sqrt B}(p)\), so the derivative of the infimum is \(-s=\log q_{\sqrt B}(p)+\lambda(p)\).
The one-sided limit at the support trace \(r>0\) equals the endpoint value by upper semicontinuity and concavity, even when both are \(-\infty\).
Above \(r\) the limiting slope forces \(-\infty\), and \(B=0\) leaves only \(p=0\) finite.
For (6), the product \(P(I+e^{2s}R)\) is \(e^{2a(s)}I+e^{2b(s)}B\).
The maximizing \(q\) from its second transform makes the derivative in \(s\) of the kernel objective vanish at the optimizer for \(R\).
This gives both inequalities in (6) by convexity and evaluation there.
The two slope estimates bound the improvement outside the compact interval by \(e^{-2N}\) for \(t\ge0\), uniformly in \(p,q\).
Thus the maximum on the right varies continuously up to the endpoints, since all its finite competitors have a common modulus of continuity in \(p\).
In (7) the lower piecewise linear minimum occurs at \(0\) or \(t\).
At either test point \(s=h,t-h\) we have \(e^{-2t}(1+e^{2s})\le2e^{-2h}\) and \(e^{-2s}\le e^{-2h}\), giving the stated error.

**Finite chains.** The Schur complement subtracts \(A_jP_{j+1}^{-1}A_j^*\) from \((1+\epsilon)I+A_jA_j^*\).
The pivots exceed or equal \((1+\epsilon)I\), so ordinary invertible determinant multiplicativity applies.
Scaling the normalized matrix log trace by \(N\) restores the sum of pivot traces.
The squared modulus of \(\sqrt{R_{j+1}}A_j^*\) is \(B_j\), and its two factors are free since the first belongs to the algebra of later edges.
The quantile product in (5) therefore adds exactly the integral of \(f_j\), with one copy of \(\lambda\) already in \(H_{R_{j+1}}\).
The recursion starts at \(p_0=0\) and ends at \(p_N=0\) by \(H_0\).
This also gives the single pivot for \(N=1\), and each zero edge forces its own coordinate to zero.

For scalar paths, the forced zero coordinates leave a face on which rational paths are dense and the objective is continuous.
Near maximizers have integrable rewards because their total is bounded below using the zero path and bounded transitions, while each reward is bounded above.
For \(0<\bar p_{j+1}<1\), moving mass to the initial interval cannot decrease the integral against a bounded lower truncation of \(f_j\), by subtracting its value at \(\bar p_{j+1}\).
At either endpoint the coordinate is already constant almost everywhere.
Passing down to the limit is valid under a common upper bound.
Together with concavity of \(K\) this gives \(J_Y\le J_X\) after passage to the limit.
The layer sets count runs by their right ends, giving exactly \(\sum_j(p_j-p_{j+1})_+\) after integration.
The linear terms in (7) sum to zero and the total error is at most \(Ne^{-2h}\).

**Stationarity and tails.** The indicated translation gives the edge \(v^j A(T^jx)v^{-j}\) after conjugation.
Distinct conjugate algebras are free even on periodic base orbits.
In model (3) the common extra right Haar factor preserves joint law by [the adjoint form of the free letter argument](../../claims/Yin_C_A1819_v1.md#adding-a-constant-term-to-the-comparison).
Only degree zero contributes to the trace, so the scalar shift also permits the extra tensor factor.
The scalar weight has constant quantile in the new parameter, and applying C1822 at \(z=1\) gives the common finite \(L\) and injectivity.
For each operator \(Z\), cyclicity gives identical tracial laws for \(Z^*Z\) and \(ZZ^*\).
For each fixed regularization, uniform polynomial approximation and the bounded number of boundary sites per power justify the section limit.
The \(N-1\) rewards divided by \(N\) have the same limiting optimal mean as division by \(N-1\), by the bound \(0\le K_m\le mC\) and stationary concatenation.

Conditional Jensen for lower truncations passes to the limit since positive parts are bounded by \(C\).
Taking a whole block or nothing loses at most \(t/m\) per site.
Each run leaves at most two partial blocks, with gain at most \(2mC\le t/2\) in the upper bound of (4), including the terminal remainder.
This proves the two uniform implications by fixing the cutoff first for the lower bound and the block length first for the upper.
The scalar logarithm estimate at \(t+h,t,t-2h\) gives the shifts \(t+h,t-3h\) and errors \(\tfrac12e^{-2h},\tfrac32e^{-2h}\) in (2).
With \(h=t/6\) the rescalings are \(7t/6\) and \(t/2\), and the error is integrable against \(t^{\alpha-2}\,dt\) for \(\alpha>1\).
The common first moment bound covers smaller positive orders, and the excess beyond \(t\) controls the tail beyond \(2t\).

**Sources and scope.** I checked the cited mathematical interfaces at the scopes below and found no unresolved source dependency or attribution issue.
C1789 supplies the interval comparison for context.
Here the proof derives the requisite bounds afresh for rewards that may equal \(-\infty\), so its use requires no integrability assumption from C1789.
I used the accepted radial law in C1822 and the retained FK52 source inspection without a new audit of the original papers.
This finding concerns the claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1823_v1.md#statement) | Both operator models, logarithm and injectivity, (1)–(4), uniform integrability and positive moment finiteness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1823_v1.md#argument) | All of (5)–(8), kernel cases, path averaging, finite section limits, block bounds and removal of regularization. |
| [Finding](#finding) | [C1821](../../claims/Yin_C_A1821_v1.md#decision-reviewed-log-quantiles) | Resolvent parametrization, monotonicity, support and multiplication for the free pivot factors. |
| [Finding](#finding) | [C1822](../../claims/Yin_C_A1822_v1.md#decision-reviewed-free-orbit) | Measurability, translation convention, conjugate freeness, model (3), conditional logarithm at one and injectivity. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Invertible block elimination and unit shears with the normalized trace rescaled by the matrix size. |
| [Finding](#finding) | [C1789](../../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Comparison of run penalties and the partial block estimate only. |

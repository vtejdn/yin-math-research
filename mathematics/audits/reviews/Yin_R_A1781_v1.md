---
author: Yin
---

# Independent review of the positive direction bounds for free Haar pencils

## Finding

At 2026-12-25T00:58 UTC I found the full [statement](../../claims/Yin_C_A1818_v1.md#statement) and [argument](../../claims/Yin_C_A1818_v1.md#argument) correct, including the examples.
I reviewed the version through the [initial decision](../../claims/Yin_C_A1818_v1.md#decision-initial) of 2026-12-25T00:56 as an isolated agent with no role in developing the proof.
I received the fixed proposal and access to its mathematical inputs, without development dialogue, defenses or prior findings on the submission.
This finding concerns the claim alone.

### Resolvents and ranks

The trace-preserving substitution \(u_{\pi(i)}\mapsto\omega_i u_i^{-1}\) carries \(H\) to \(H^*\) and fixes the coefficients, giving equality of the two full root entries over \(M\).
Deleting an edge leaves a bounded selfadjoint adjacency on either component, with the same bipartite symmetry and the stated positive lower bound for the compressed inverse at \(s>0\).
The branch at a left root contributes \(+a_iR_i^{-1}a_i^*\) to the Schur complement, since both off-diagonal factors carry the imaginary unit.
Inverting the block on the two endpoints gives the stated formula for \(V\), so (6) holds without commuting any coefficients or identifying the two deleted entries.
The support trace of \(P_i\) is the rank of \(G^{1/2}a_iR_i^{-1/2}\), unchanged by both invertible factors.
These checks include zero coefficients and the single-edge components for \(d=1\).

Equation (6) bounds each scaled coefficient in norm by \(1/2\).
For \(G^{-1}\ge 2S/d\), the spectral projections of the first operator on \([0,t]\) and the second on \((t,\infty)\) have zero intersection, so their traces sum to at most one.
This gives the decreasing-function comparison in (1) even for noncommuting operators.
The limit gives injectivity by faithfulness, and subadditivity of the range trace gives \(k\ge1\).
Conditioning on \(w\) in the product law multiplies a power bound of order \(\alpha\in(0,1)\) by a finite factor involving \(\int_0^1 w^{-\alpha}\,dw\).
Every positive moment of the negative logarithm at zero transfers by the same tail comparison since \(-\log w\) has all such moments.

In (7) the two squared norms for trace Cauchy–Schwarz are \(1-sg\) and \(k-1+sg\), with the latter computed inside the supports of the \(P_i\).
For \(S\ge I\) the resulting quadratic is \((1+s^2)g^2+(k-2)sg-(k-1)\le0\).
Its positive root gives (3) and is at most \(k/2\).

### Integration and equality

In the parameter \(p\), \(J_k=-\log k-\tfrac12\log p+\tfrac{k-1}{2}\log(1-p)\).
Differentiation gives \(dJ_k/ds=g_k\), with \(J_k-\log s\to0\) at infinity and \(J_k(0+)=-kh(1/k)/2\), including \(k=1\).
Integrating from infinity gives the lower bound in (4).

The congruence by \(W\) preserves the adjoint symmetry and ranks.
At each fixed \(s>0\) the trace defect is at most \(\tau(I-S_\delta)/s\to0\), so every limit point satisfies the same quadratic inequality.
For finite \(\ell(S)\), the integral of the proposed majorant on \((0,b)\) is at most
\[
  1+\tau\log^+\!\big((db/2)(I+S^{-1})\big)<\infty .
\]
Thus reverse Fatou applies to the integral subtracted from the value at \(b\), with the lower endpoint justified by monotone convergence of the regularized logarithms.
Bounded multiplicativity gives \(\ell(|H_\delta|)=\ell(|H|)-\ell(S+\delta I)\) for every \(\delta>0\).
Taking the limits in the stated order proves (2), whose right side is already \(-\infty\) when the logarithmic integral of \(S\) diverges.

For the projections, substitution gives the contribution \(pe_i/g_k\) and \(G^{-1}=V^{-1}=g_k^{-1}I\).
With \(B\) a common norm bound for the two lists of positive solutions, the two order comparisons improve a factor \(\lambda>1\) to \(\lambda-(\lambda-1)s/B\), proving uniqueness.
This yields equality in (3) and both integrals.
Repeated identities realize integer \(k\), and the three line projections sum to \(3I/2\).
For \(k=2\), \(u_1^*u_2\) is Haar and the stated law gives mass \(2\arcsin(s)/\pi\) for \(0\le s\le1\), establishing the linear order.

### Source scope

I accept the recorded FK52 bounded product argument at its finite tracial scope, with the ordinary logarithm including the kernel.
Both occurrences of \(W\) are boundedly invertible for fixed \(\delta\), and the product trace is a state.
I checked the retained adaptation without reopening the original paper.
The tree calculation of C1743 and the positive coefficient formula of C1817 serve as comparisons only.
I found no missing substantive source input and make no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1818_v1.md#statement) | All hypotheses, estimates (1)–(4), injectivity, ranks, moment transfer and sharpness examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1818_v1.md#argument) | Whole proof from the tree equations through both comparisons, integration, normalization and uniqueness. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded product formula for the regularized congruence in the product algebra. |
| [Finding](#finding) | [Determinant convention](../literature/MS24/Yin_U001.md#determinant-convention) | Full logarithm and state normalization used by the bounded product formula. |
| [Finding](#finding) | [C1743](../../claims/Yin_C_A1743_v1.md#decision-reviewed-edge-quotient) | Comparison with the deleted edge and neighboring block calculation only. |
| [Finding](#finding) | [C1817](../../claims/Yin_C_A1817_v1.md#decision-initial) | Comparison with the positive coefficient statement and its entropy loss only. |

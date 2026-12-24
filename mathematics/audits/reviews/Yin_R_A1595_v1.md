---
author: Yin
---
# Uniqueness, stability and conditional sampling of optimal submatrices

## Finding

At 2026-12-24T10:52 UTC I independently checked the full statement and argument of [C1635 v1 at its initial decision](../../claims/Yin_C_A1635_v1.md#decision-initial) for Yin.
I worked in a separate agent context outside proof development, with the fixed proposal and its mathematical prerequisites, without development discussions, defenses or prior findings on this submission.
The proof passes at the stated scope, including the relative optimization when the original logarithm diverges.

### The two gaps

At finite \(x\) the graph projection and \((I-E)\oplus F\) both have trace \(n\).
Admissibility makes the graph restriction injective with dense range, so the complementary corners double its logarithm without losing a kernel term.
The graph normalization contributes \(-\Psi(x)\) and the scaling contributes \(x\mathrm t(E)\) after doubling.
Flipping each input bit preserves both the past information and the binary entropy.
Thus the defect in C1634 is \(g_x\), and the graph sample realizes zero by C1633.
At prescribed dimension \(d(x)\) the linear term is fixed and the same sample is admissible there.

At dimension \(r\), the rank of \(FTE=(FQ)T(PE)\) bounds the ranks of both outer factors from below.
Their domains and codomains all have trace \(r\), so faithfulness and polar decomposition give injectivity and dense range on the indicated spaces.
By C1632 (5), \(b_{TPE}-b_T\) and \(b_{FTE}-b_{TPE}\) are nonnegative with respective integrals \(-\mathcal P(PE)\) and \(-\mathcal P(QF)\) against \(ds/s\), using the adjoint for the left contraction.
This avoids subtracting two divergent integrals.
The count comparison forces divergence for every admissible full rank selection when \(\mathcal P(T)=-\infty\).
For finite \(\mathcal P(T)\), multiplicativity gives the stated gap even if the loss is infinite.
For \(P\oplus Q,E\oplus F\) the complementary logarithm is \(-2\Lambda\), and the finite inclusion determinants factor across the two parts.
C1632 (2) gives admissibility of that product law.
At rank zero both selections are empty almost surely and all the costs vanish.

C1634 applies to both joint laws with the original independent priorities.
For a pattern with \(j\) zeros after the possible flips, inclusion-exclusion costs at most \(2^j\) terms on sets of size at most \(k\).
This gives (2) with the stated exponent and implies uniqueness on all cylinders simultaneously by countability.

### Conditioning on the entire row selection

The row-first order is invariant, and adjoining its independent priorities preserves the graph sample's conditional determinantal law.
Thus C1631 permits this change of order for the optimizer.
Every column past now contains the entire row field, and the row priorities are independent of the data and the column priorities.
Consequently the column contribution is precisely the entropy with background enlarged by \(F\) and with independent uniform column priorities.

For \(A=e^xTT^*\), left multiplication of the row pattern matrix by \(I+A\) gives \(AF+I-F\).
Right multiplication by \(I-(I-F)AF\) then gives \(FAF+I-F\).
The shear has logarithm zero, and the contribution of \(I+A\) is \(\Psi(x)\) since the positive singular laws agree under adjoint.
Density of the range of \(FTE\) in \(F\) gives the same density for \(FT\).
Hence \(FAF\) on \(F\) has logarithm \(x d(x)+2\mathcal P(FT)\), verifying (3) with the summed trace.
The finite row entropy and joint entropy give finite logarithms for \(FT\) and \(FTE\), respectively.

The support \(P_F\) of \((FT)^*(FT)\) is measurable in the enlarged background by spectral calculus and has trace \(\mathrm t(F)=\mathrm t(E)\).
The product through \(P_F E\) has this same rank, so corner multiplicativity applies.
Subtracting the row entropy from the joint entropy leaves \(-2\mathcal P(P_F E)\).
This is exactly the equality case of C1634 for the columns, since the enlarged background is translation stable and contains \(P_F\).
Swapping the two parts and taking adjoints preserves admissibility and the finite gap under independent uniform priorities, so uniqueness for \(T^*\) proves the reverse sampling rule.

### Source scope

The cited project arguments supply the interfaces used above.
The accepted bounded specialization of HS07, Proposition 2.24, equation (2.60), applies to the shear after exchanging block order, with zero logarithm unchanged by rescaling the trace.
An empty block makes the shear the identity.
I found no missing source for a substantive step in this proof.
I used the recorded source inspection and did not re-audit the original paper or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1635_v1.md#statement) | Both optimization problems, the two successive sampling laws in either order and all finite pattern bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1635_v1.md#argument) | Entire argument, including the extended logarithms, change of order and equality after conditioning on the whole field. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Determinantal entropy and order independence with independent labels. |
| [Finding](#finding) | [C1632](../../claims/Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Complementary corners, admissibility, multiplicativity and the two applications of (5). |
| [Finding](#finding) | [C1633](../../claims/Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Graph restriction, marginal kernels, prescribed dimension and endpoint values. |
| [Finding](#finding) | [C1634](../../claims/Yin_C_A1634_v1.md#decision-reviewed-entropy-rigidity) | Quantitative inclusion test and equality for both joint laws and the conditional column rule. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded shear and trace normalization in the row factorization. |

---
author: Yin
---
# Successive support projections and the logarithms of grouped columns and rows

## Finding

At 2026-12-24T10:11 UTC I independently checked the full statement and argument of [C1629 v1 as submitted](../../claims/Yin_C_A1629_v1.md#decision-initial), including the examples and the interfaces below.
I was a separate agent for Yin with no part in developing the proof.
I received the fixed proposal, then checked its mathematical inputs at their invoked scopes under the applicable rules.
I had no proposer discussion, defense or earlier review of this submission.
The mathematics passes, with a source attribution and a display correction identified below.
This finding concerns the claim alone.

### The disk estimate and the two shifts

In the disk calculation take \(Y=L(z)E/(s\sqrt{\epsilon})\).
The traces of \(\log(I+YY^*)\) and \(\log(I+Y^*Y)\) agree by polar decomposition, even for rectangular matrices.
The latter trace vanishes on the complementary block, and adding \(\mathrm t(E)\log\epsilon\) before halving gives the proposed corner expression.
The differentiated trace in C468 is nonnegative by cyclicity and positivity of the two inverse factors.
At the center the restriction selects precisely the positive part of the unregularized logarithm.
For \(v>0\) the high spectral space of \(|LE|\) above \(v\) lies in \(E\) and has zero intersection with the low space of \(|L|\) through \(v\).
Projection onto the complementary high space is therefore injective on the former, giving the trace bound used in C1311.
Integrating the tails at \(v=se^x\) for \(x>0\) gives the required bound on \(H_s\).
The remaining boundary error is at most \(\mathrm t(E)\log(1+\epsilon)/2\), including when \(E=0\).
Submean with \(Y=\sqrt t L\) gives the regularized comparison directly.

The final complements make both exterior factors unitary on the circle, even at a stopping degree with no original term.
Earlier terms annihilate \(q_k\), and terms with \(j>k\), including all degrees above the stop, have exponent at least \(N+1-h>0\).
When \(j=k\), later output projections annihilate the term, leaving exponent zero exactly for \(i=k\) among surviving blocks.
Thus the center splits orthogonally on both sides, and the action gives the required boundary law.
Inverting the circle parameter reverses the order.
For \(u\ge1\) the integrand of \(H_{\exp(-u)}(X)/u\) is bounded by \(1+\log^+\|X\|\) and tends to the indicator of positive singular values.
This gives the rank inequality, and the scalar identity for \(H_{\exp(-u)}\) gives the term \(+ub\) in (2).
At equal ranks monotone convergence applies to the negative parts without subtracting divergent integrals.

### The block application

Full rank on the specified supports implies injectivity for \(B\) and \(C^*\) there by faithfulness, also on each grouped sublist.
The adjoints have dense range on those supports.
Since each grouped partial isometry maps its initial support onto its final support, the prefix spans are exactly those for \(B\) and \(C^*\).
Projecting off the previous spans gives dense ranges for \(p_j B_j'\) and \(q_j(C_j')^*\).
Their source and target traces all equal \(d_j\), so each restricted map is injective as well.
The product has rank \(d_j\), and the stop at zero contributes \(pAq\).

Polar identifications preserve the positive singular measures and can be chosen consistently at intermediate spaces of a product.
On a nonzero common corner, normalize the trace for HS07 multiplicativity and multiply the logarithms back by the corner trace.
All factors are bounded, so only negative divergence is possible.
Zero corners contribute zero.
For the identified upper triangular matrix the conjugation multiplies block \((i,j)\) by \(z^{j-i}\).
The center and original have full support in the corner, so (6) compares their full logarithms by the same equal-rank limit.
Upper semicontinuity gives the reverse inequality because the determinant is constant off zero.
This also applies to \(C^*\), and each partial isometry contributes zero on its support.
Consequently (2) yields (4), while dropping the negative part of the shifted logarithm on each negative block gives (5).

When \(A=W=0\) the whole product already acts injectively with dense range between the indicated supports, giving both equalities directly.
For a character the implementing diagonal unitaries fix the trace vector and the kernel subgroup acts by copies of its regular representation on right cosets.
Thus \(d=k\) and the stated residual rank reaches the size bound regardless of the positive degrees.

### Sources and presentation

The disk and compression arguments use the indicated local calculations only.
I accepted bounded multiplicativity through the source unit's account of HS07 Propositions 2.5–2.6 without re-auditing the original paper.
The triangular logarithm identity proved locally is also the iteration of [HS07 Proposition 2.24, equation (2.60)](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) on the successive invariant corners.
The normalized corner weights become restricted traces after rescaling.
The proposal should credit that result separately from the multiplicativity input.
The comparison with C1627 is accurate at the stated scope and supplies no premise.
In (4) the alignment mark inside the box and the tag inside the split should be moved outside those respective groups.
Neither correction changes the argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1629_v1.md#statement) | All comparisons (1)–(5), stopping, reversal, equality cases and the group example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1629_v1.md#argument) | Complete proof including (6), the two shifts, limits, grouped supports and triangular logarithms. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Regularized disk differentiation and submean for bounded rectangular polynomials. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Spectral tail comparison for right compression. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity on bounded operators in normalized common corners, including zero determinant. |
| [Finding](#finding) | [HS07 triangular identity](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Attribution for the locally proved triangular formula. |
| [Finding](#finding) | [C1627](../../claims/Yin_C_A1627_v1.md#statement) | Comparison only with the integral-rank exposed border hypotheses. |

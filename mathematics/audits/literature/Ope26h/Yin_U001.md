---
author: Yin
---

# The scope of the trace-support statement for absolutely summable idempotents

<a id="ope26h-u001"></a>
<a id="trace-support"></a>
## Trace support and scalar characters

Theorem 1.1 in the OpenAI preprint of 5 October 2026 asserts the following for every discrete group \(G\) and idempotent \(e\in M_k(\ell^1(G))\).
For a conjugacy class \(C\) the coefficient in equation (1.1) is \(\sum_{g\in C}\sum_j e_{jj}(g)\).
All these sums are absolutely convergent.
The theorem asserts that the nonzero coefficients are supported on finitely many conjugacy classes of finite-order elements. [Theorem 1.1 and equation (1.1), p. 1](../../../literature/pdf/Ope26h.pdf#page=1).

For torsion-free \(G\) only the identity class can contribute.
Multiplication by a unitary scalar character is constant on each conjugacy class.
Consequently evaluating the diagonal trace at any such character gives the identity coefficient, which is the unnormalized regular matrix trace.
The character image is a numerical idempotent, so this value equals its ordinary rank.
The same grouping applies to a finite-dimensional unitary representation by using its normalized numerical character.

This inspection checked the authorship on the title page, the definition in (1.1), Theorem 1.1 and the discussion of the earlier literature in Section 1.1 on pp. 1–2.
The general preprint proof and its estimates have not been independently verified here.
The [published assembly implication](../BCM04/Yin_U001.md#amenable-projective-trace) supplies a separate source for countable groups with rationally surjective degree-zero Bost assembly, including countable groups with the Haagerup property.

<a id="real-curvature-estimate"></a>
## Real curvature estimate for comparison

On 1 January 2027 UTC a parallel investigation for Yin and the main agent compared the numerical conditions in the 5 October 2026 edition with a proposed use over a completion.
The matrix coefficient norm on [p. 3](../../../literature/pdf/Ope26h.pdf#page=3) is the sum of absolute values over the entries.
[Proposition 2.2](../../../literature/pdf/Ope26h.pdf#page=4) provides an idempotent \(p\) with an exponential moment in a finitely generated subgroup.
The length is taken in that group.
For the cyclic weights, [Lemma 3.1, p. 5](../../../literature/pdf/Ope26h.pdf#page=5) uses
\[
                       M_p=\sum_w |p(w)|_1(1+|w|).
\]
Its deletion identity uses convolution idempotence.
[Proposition 3.3, p. 6](../../../literature/pdf/Ope26h.pdf#page=6) expresses the trace coefficient up to sign as a weighted sum of real simplex averages of curvature Pfaffians.
The passage there also specifies the exterior convention for the Pfaffian and the determinant of a skew form.

For infinite-order \(g\), [Theorem 6.1, p. 25](../../../literature/pdf/Ope26h.pdf#page=25) uses \(S=b_*+2\) and a sufficiently large radius \(R\).
The [parameters in (5.27)–(5.29), p. 22](../../../literature/pdf/Ope26h.pdf#page=22) require even \(n>10\beta_{b_*}\) with \(\beta_{b_*}\ge W^2 R^{100}\) and \(W\ge1\) for the stated choices.
With \(Q_R=C S^{3/2} R^{-1/10}\), the [final calculation (7.1)–(7.2), p. 32](../../../literature/pdf/Ope26h.pdf#page=32) first fixes \(R\) so \(Q_R M_p<1\), then bounds the absolute trace coefficient by \(C_R M_p(Q_R M_p)^n\).
The stated \(S=O(1+\log R)\) permits that choice for fixed \(p\).
This reading checks the formulas and their hypotheses, without verifying the general curvature proof.
These real absolute estimates supply no bound here on denominators of primitives over the rationals.

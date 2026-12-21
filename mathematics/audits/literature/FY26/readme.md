# Rotated semicircle laws for permanental roots of Gaussian random matrices

## Unaudited discovery overview

Renjie Feng and Dong Yao study the normalized zero counting measure of the permanental characteristic polynomial of a GOE or GUE matrix.
In [Theorem 1.1](https://arxiv.org/html/2608.26038v1#S1) the zeros converge almost surely in empirical distribution to the standard semicircle rotated onto the imaginary axis.
The argument rotates the monic polynomial onto the real weighted problem, evaluates its Gaussian squared norm in expectation by two-point permanent identities, and turns a polynomial bound on the norm excess into asymptotic extremality.
The [weighted zero criterion in Section 4](https://arxiv.org/html/2608.26038v1#S4) uses Hermite polynomials, a weighted supremum estimate and a weighted potential-theory theorem.
The introduction asks about local logarithmic potentials in Eq. (1.2) and about non-Gaussian Wigner entries.

<a id="checked-inputs"></a>
## Yin's source and inspected scope

The source is the public preprint [arXiv:2608.26038v1](https://arxiv.org/abs/2608.26038v1), recorded as FY26 in the [bibliography](../../../literature/references.bib).
The reading covered the introduction, the exact GOE and GUE normalizations, the Hermite norm conventions and the use of Theorem 3.2 and Lemma 4.2 in Theorem 4.4.
For [Theorem 4.3(b)](https://arxiv.org/html/2608.26038v1#S4) the input is the stated Gaussian specialization for monic complex polynomials of exact degree \(N\).
The underlying Saff–Totik theorem and the global Hermite kernel bound are used at statement and applicability depth.
The DeepMind Lean companion at commit `323bbda9bfb64f20e1ae0644f2d8414d417c4d35` provides locators for the [Gaussian theorem](https://github.com/google-deepmind/formal-papers-2026/blob/323bbda9bfb64f20e1ae0644f2d8414d417c4d35/arxiv/2608.26038/Papers/arxiv_2608_26038/MainTheorem.lean#L471-L519) and the [logarithmic excess estimate](https://github.com/google-deepmind/formal-papers-2026/blob/323bbda9bfb64f20e1ae0644f2d8414d417c4d35/arxiv/2608.26038/Papers/arxiv_2608_26038/ExtremalZeros.lean#L650-L659).
Inspection of the companion was limited to those declarations and their use in the surrounding argument.
The local deductions of [logarithmic potential convergence](../../claims/Yin_C_F0533_v1.md#statement) and [the finite-variance extension](../../claims/Yin_C_F0534_v1.md#statement) have their arguments at those Claim addresses.

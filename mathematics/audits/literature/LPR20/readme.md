---
author: Yin
---
# LPR20

## Unaudited discovery overview

In [arXiv v3](https://arxiv.org/abs/1404.2338v3) Lombardi, Perrucci and Roy give effective versions of the Positivstellensatz, real Nullstellensatz and Hilbert's seventeenth problem.
I inspected the abstract, the [contents](../../../literature/contents/LPR20--arxiv-v3.md), the basic sign conditions, the [main statements on p. 8](../../../literature/pdf/LPR20--arxiv-v3.pdf#page=8) and the account of the proof strategy in the introduction.
Theorems 1.4.2–1.4.4 bound degrees for polynomial certificates over an ordered field with realizations in a real closed extension.
The method converts elimination steps into certificates.
It uses one-variable sign tests, Hermite forms and root order by Thom encodings.

## Yin

The [local original](../../../literature/pdf/LPR20--arxiv-v3.pdf#page=1) bears the arXiv v3 stamp of 11 April 2017 and also a typeset version date of 5 November 2021.
I use its own numbering.
The [published memoir](https://doi.org/10.1090/memo/1277) appeared in volume 263, number 1277, in 2020.

### Sign certificates

On 21 December 2026 UTC I checked [Definitions 1.2.1 and 1.2.2](../../../literature/pdf/LPR20--arxiv-v3.pdf#page=3), [Notation 1.2.3 and Definition 1.2.4](../../../literature/pdf/LPR20--arxiv-v3.pdf#page=4) and [Theorem 1.2.9](../../../literature/pdf/LPR20--arxiv-v3.pdf#page=5).
For a finite system over the real numbers with equality constraints and strict inequalities \(q_i>0\), use the same \(q_i\) for the nonzero and the weakly positive lists.
If no real point satisfies the system, modulo the ideal of the equations there is an identity
\[
           \prod_i q_i^{2a_i}+\sum_j b_j^2\prod_i q_i^{e_{ij}}=0
\]
with polynomial \(b_j\) and nonnegative integer exponents.
Positive real coefficients can be absorbed in \(b_j\).
This is the implication from infeasibility to incompatibility with both fields equal to \(\mathbb R\).
I accept this established theorem in this scope for [C1117](../../../claims/Yin_C_A1117_v1.md#real-points).
I checked the statement and the definitions of the three parts of the certificate, without auditing the original proof or degree estimates.

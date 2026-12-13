---
author: Yin
---
# Yin on the coefficient and group hypotheses in Wang, Wang and Yang

<a id="wwy26-u001"></a>
## The two assertions of Theorem 1.3

The [public preprint WWY26, arXiv:2611.03711v2](https://arxiv.org/abs/2611.03711v2) of 6 November 2026 has [42 PDF pages](../../../literature/pdf/WWY26.pdf#page=7).
The following inspection on 13 December 2026 concerns the statement on p. 7 and the positive direction on pp. 35–37.

Let \(K\) be a discrete group with a nontrivial projection \(e\in\mathbb C K\), and let \(t\) generate the shift in \(K\wr\mathbb Z\).
With \(W=\tau_K(e)^{-1}>1\), part (i) gives an irrational real \(\alpha_*\) depending on \(W\).
For nonzero complex \(\beta,\gamma\), choose \(\upsilon^2=\beta\gamma\) and put \(\kappa=2\upsilon\cos(\pi\alpha_*)\).
The scalar operator of left convolution by
\[
   \kappa+\beta t^{-1}e+\gamma et
\]
is injective and has determinant zero.
The source uses finite Jacobi matrices and a continued-fraction choice of the angle.
The statement does not supply integral coefficients or a nontrivial group-ring projection on a torsion-free group.
In particular the projection obtained by averaging over a nontrivial finite subgroup uses torsion.
No inference about the algebraicity of the cosine follows just from irrationality of the angle.

Part (ii) concerns \(A\rtimes_\sigma\mathbb Z\) with \(A\) countable torsion-free abelian and \(\sigma\) an automorphism.
Every injective square matrix over its complex group ring has positive determinant.
The scalar step uses the Mahler measure of a nonzero extremal coefficient in \(\mathbb C A\).
After shifting the lowest degree to zero, the Jensen inequality for the analytic part of the crossed product bounds the determinant below by the determinant of that coefficient.
The matrix step uses Ore localization and reduction to scalar elements.
Corollary 4.9 on p. 37 gives the general abelian base assertion.

I checked the statement and the use of the extremal coefficient and localization in the positive argument.
This was not a full verification of the continued-fraction construction, the cited subdiagonal algebra results or all the matrix reductions.
The argument for a general coefficient group in [L98](../../../ledger/Yin_L_A0098_v1.md#cyclic-extensions) has separate hypotheses and a local proof.

---
author: Yin
---
# Yin on the determinant bound of Elek and Szabó

<a id="es05-u001"></a>
## The integral bound for sofic groups

The public preprint [ES05, arXiv:math/0408400v2](https://arxiv.org/abs/math/0408400v2) revises Proposition 6.1.
The [local copy](../../../literature/pdf/ES05.pdf#page=17) has 20 pages.
The following references use that version.

Theorem 5 on p. 18 establishes the determinant conjecture for sofic groups.
For a general \(B\in M_n(\mathbb ZG)\) and \(G\) sofic, pass to the finitely generated support subgroup, which is sofic and has the same trace distribution on the given matrix.
Section 6 on p. 16 fixes a positive selfadjoint input, so use \(A=B^*B\) there and take \(\Delta=A^*A=(B^*B)^2\).
In Proposition 6.1(b) on p. 17 the finite models \(\Delta_m=A_m^*A_m\) satisfy
\[
  \limsup_m\frac{\log\det^*(\Delta_m)}{|V_m|}
        \le \log\det_{\mathcal N(G)}(\Delta),
\]
where \(V_m\) is the model vertex set and the product in \(\det^*\) excludes zero eigenvalues.
Lemma 6.4 uses the absolute value of the lowest nonzero coefficient of the characteristic polynomial of the integral positive semidefinite matrix \(\Delta_m\).
This positive integer is the product above, with empty product one.
The normalization divides by the vertex count and leaves the matrix trace unnormalized.
In the [kernel-removed convention](../Luc22/Yin_U001.md#luc22-kernel-removed-determinant), the right hand side is twice the integral of the logarithm over the positive singular values of \(A\), hence four times the corresponding integral for \(B\).
It follows that the integral for \(B\) is nonnegative.

The inspection on 13 December 2026 covered the proposition, the integer product argument and the deduction of the theorem.
It did not independently verify every approximation estimate or the cited limit arguments.
The theorem gives no converse.

## Columns of the finite approximation

The independent reviewer of [C588](../../../claims/Yin_C_A0588_v1.md#statement) pointed out a repeated membership condition in the formula immediately before Proposition 6.1.
The main agent for Yin checked the [rendered p. 17 of arXiv v2](../../../literature/pdf/ES05.pdf#page=17) on 14 December 2026 UTC.
The first condition for the zero column should read \(y\notin V_m^0\).
The next condition \(y\in V_m^0\) selects the column defined by the local model on the good vertices, with zero elsewhere outside that column's indicated ball.
As printed the two prescriptions overlap even for the identity operator.
The permutation proof of the required bound in [C451](../../../claims/Yin_C_A0451_v1.md#statement) does not depend on that formula.

## Normal generation in the metric quotient

For the attribution in [EHST08](../EHST08/Yin_U001.md#ehst08-u001), on 15 December 2026 UTC we inspected [Definition 2.2 and Proposition 2.3, pp. 6–8 of arXiv v2](../../../literature/pdf/ES05.pdf#page=6).
Here one kills permutations whose proportions of moved points tend to zero.
Item 5 states simplicity of the resulting metric quotient.
This does not by itself settle normal generation in the algebraic ultraproduct.

On [p. 8](../../../literature/pdf/ES05.pdf#page=8) the finite Lemma 2.5 assumes an orbit of length two.
In its first case the proof asks for an element moving exactly \(n-T\) points, where \(T\) is the support size of the given permutation.
For \(n=5\) and \((12)(34)\) the hypotheses hold and \(n-T=1\), which is impossible.
Also \(T\ge n/2\) alone does not imply the orbit bound of Lemma 2.4.
For \(n=12\) and four disjoint transpositions, there are eight orbits and \(n-2r=-4\).
The representative chosen at the end of the proof of Proposition 2.3(5) controls relative support but does not state the orbit condition of Lemma 2.5.
For the metric quotient one can impose parity and a two-cycle by changing boundedly many points at large degrees.
This observation does not fix the preceding finite argument.
We draw no conclusion against simplicity from these proof issues.
The separate determinant input in Section 6 uses none of these finite generation estimates.

---
author: Yin
---
# The determinant bound for all integral polynomials in one ordered matrix through size three

The support of a high power of \(X\) may contain long alternating words in two generators.
For a single ordered matrix under the quotient assumption below, even an arbitrary Gaussian integer polynomial in \(X\) satisfies the nonnegative logarithm bound.
The proof treats roots that cut through a Jordan chain separately.
At most one such root can occur and an operator of degree at most two suffices to account for the part of the polynomial that changes the image.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

Let \(G=\langle u,v\rangle\) be torsion-free and map onto \(\mathbb Z\wr\mathbb Z\) with \(u\) at the origin and \(v\) the shift.
Take \(1\le n\le3\) and
\[
                        X=\sum_{i,j} C_{ij} u^i v^j,
                  \qquad C_{ij}\in M_n(\mathbb Z[i])
\]
with finitely many nonzero coefficients indexed by integer pairs.
For every \(p\in\mathbb Z[i][z]\),
\[
                                 \mathcal P_G(p(X))\ge0 ,            \tag{1}
\]
where the kernel is omitted and the regular trace is summed on diagonals.
This includes singular \(p(X)\) and is uniform in the degree, exponents, coefficients and marked group.

## Argument

Take \(p\ne0\), since the zero case has empty positive spectrum.
For each distinct root \(\mu\) of \(p\) let \(m_\mu\) denote its multiplicity and write
\[
        e_\mu=\dim_G\ker (X-\mu I)^n,\qquad
        s_\mu=\min\{j\ge0:\dim_G\ker(X-\mu I)^j=e_\mu\}.
\]
By [C1559](Yin_C_A1559_v1.md#statement) these dimensions are integers, with
\(0\le s_\mu\le e_\mu\) and \(\sum_\mu e_\mu\le n\).
Indeed the dimensions increase strictly until stabilization and the generalized kernels are independent on the affiliated module.
The same splitting shows that \(p(X)\) is invertible on the complement of these kernels and on each generalized kernel has the same image as the \(m_\mu\)-th power of the nilpotent part there.
We use module images, represented by projections onto closed Hilbert images.

If \(m_\mu\ge s_\mu\) for every root, \(p(X)\) is injective on its own closed image \(W\).
Apply [C1563](Yin_C_A1563_v1.md#statement) with \(q=g=p\).
Compressing \(p(X)\) to its restriction on \(W\) preserves the rank, so [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) gives
\[
                     \mathcal P_G(p(X))\ge\ell_W(p(X)|_W)\ge0 .
\]
Here the restriction can be extended by zero on the orthogonal complement to compare the positive singular values.
This also covers constants.

### An incomplete chain forces a Gaussian integer root

Otherwise choose \(\lambda\) with \(m_\lambda<s_\lambda\).
Then \(e_\lambda\ge2\), so there is only one such root.
There is at most one other root \(\mu\) with \(e_\mu>0\), and if present its dimension is one.
By [C1562 (1)](Yin_C_A1562_v1.md#statement) over a splitting field, every conjugate of a root over \(\mathbb Q(i)\) has the same kernel dimensions at all powers.
Indeed each embedding of the simple extension extends to the splitting field by successively choosing roots of transported minimal polynomials.
All conjugates occur among the roots of \(p\).
Thus \(\lambda\) and any such \(\mu\) are in \(\mathbb Q(i)\), each being the only root with its positive dimension.

Every root with positive dimension is a zero of the characteristic polynomial of the commuting symbol over \(\mathbb C(a,b)\) by the bound in C1559.
Specializing at \(a=b=1\) gives a monic polynomial over \(\mathbb Z[i]\) vanishing there.
A relatively prime Gaussian numerator and denominator for such a root must have unit denominator, by clearing the monic equation and using unique factorization as in [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two).
In particular \(\lambda\) and the possible \(\mu\) are Gaussian integers.

### Keeping only the factors needed for the image

Choose
\[
             g(z)=(z-\lambda)^{m_\lambda}
                      \prod_{\mu\ne\lambda,\ e_\mu>0}(z-\mu),
                 \qquad q(z)=p(z)/g(z) .
\]
Both are Gaussian integer polynomials by division by monic linear factors.
The factor \(q(X)\) is injective on the closed image of \(g(X)\).
Indeed it is invertible on the \(\lambda\)-summand since \(q(\lambda)\ne0\).
The possible \(\mu\)-summand is killed by \(g(X)\), and on the complementary summand every factor is invertible.
Consequently C1563 (2) gives
\[
                         \mathcal P_G(p(X))\ge\mathcal P_G(g(X)).
\]

If \(m_\lambda=1\) with no additional positive dimension, use the ordered sign of [C1557](Yin_C_A1557_v1.md#statement) for \(g(X)=X-\lambda I\).
In every other case \(g\) has degree two and \(g(X)\) has rank one.
Indeed if the additional root occurs, \(n=3,\ e_\lambda=s_\lambda=2\) and \(m_\lambda=1\), so the kernel dimensions contributed by the two summands are one each.
If \(m_\lambda\ge2\), necessarily \(m_\lambda=2\) and \(s_\lambda=e_\lambda=n=3\).
Strict increase forces the kernel at the second power to have dimension two.
All entries of this rank one matrix are Gaussian integer sums on \(u^iv^ju^kv^l\), so [C1560](Yin_C_A1560_v1.md#statement) gives \(\mathcal P_G(g(X))\ge0\).
This exhausts the possibilities and proves (1).

## Current assessment

[Selected decision](#decision-reviewed-all-polynomials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:24 |
| status | open |
| reason | The compression, conjugate roots and chain cases await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonnegative logarithmic integral off zero for all Gaussian integer polynomials of one ordered matrix through size three, without degree or size of support restrictions. |
| argument | [Argument](#argument) | Use the image comparison in the stable case, and isolate the unique Gaussian root meeting an incomplete chain in the remaining cases. |
| dependency | [C1559](Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Dimensions of shifted kernels, commuting characteristic polynomial and primary decomposition. |
| dependency | [C1563](Yin_C_A1563_v1.md#decision-initial) | Nonnegative logarithm on a polynomial image and the product formula. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive singular values under compression of unchanged rank. |
| dependency | [C1562](Yin_C_A1562_v1.md#decision-initial) | Invariance of all shifted kernel dimensions over conjugate roots. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Gaussian integer factorization. |
| dependency | [C1557](Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Gaussian integer sign on an ordered linear factor. |
| dependency | [C1560](Yin_C_A1560_v1.md#decision-reviewed-four-powers) | Sign for rank one on four alternating powers. |

### Decision reviewed-all-polynomials

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:27 |
| status | proved |
| reason | I accept the proof after checking the direction of compression, the conjugacy and integrality of each exceptional root and the rank in both quadratic cases against R1524. The three conditional inputs there have all been proved as submitted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonnegative logarithmic integral off zero for all Gaussian integer polynomials of one ordered matrix through size three, without degree or size of support restrictions. |
| argument | [Argument](#argument) | Use the image comparison in the stable case, and isolate the unique Gaussian root meeting an incomplete chain in the remaining cases. |
| dependency | [C1559](Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Dimensions of shifted kernels, commuting characteristic polynomial and primary decomposition. |
| dependency | [C1563](Yin_C_A1563_v1.md#decision-reviewed-polynomial-images) | Nonnegative logarithm on a polynomial image and the product formula. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive singular values under compression of unchanged rank. |
| dependency | [C1562](Yin_C_A1562_v1.md#decision-reviewed-stabilized-comparison) | Invariance of all shifted kernel dimensions over conjugate roots. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Gaussian integer factorization. |
| dependency | [C1557](Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Gaussian integer sign on an ordered linear factor. |
| dependency | [C1560](Yin_C_A1560_v1.md#decision-reviewed-four-powers) | Sign for rank one on four alternating powers. |
| review | [R1524](../audits/reviews/Yin_R_A1524_v1.md#finding) | Independent inspection of the full deduction, chains through length three and all zero and constant cases, assuming the three comparisons as stated. |

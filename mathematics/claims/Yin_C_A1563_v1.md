---
author: Yin
---
# Nonnegative determinant on the image of another polynomial

Let \(X\) be an ordered matrix as below.
If an integral polynomial in \(X\) acts injectively on the closed image of another integral polynomial, its logarithmic determinant there is nonnegative.
The image may include part of a generalized eigenspace and need not be reducing.
The proof subtracts only dimensions and logarithms of differences of roots from the comparisons on stabilized images.
In the formal division ring, clearing a fixed pair of denominators works at once for every iterate of the restriction.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

Let \(G=\langle u,v\rangle\) be torsion-free with the marked quotient \(\Lambda=\mathbb Z\wr\mathbb Z\) of [C1561](Yin_C_A1561_v2.md#statement).
Let \(X\) be a square of size \(1\le n\le3\) with entries finite Gaussian integer sums on \(u^iv^j\) for \(i,j\in\mathbb Z\).
Put \(K_0=\mathbb Q(i)\) and let \(\Xi\) be the image of \(X\) over \(D_{K_0}\) as there.
Use the summed regular trace even on corners.
Let \(q,g\in\mathbb Z[i][z]\) be nonzero and put
\[
           W=\overline{\operatorname{im}g(X)},\qquad
           W_0=\operatorname{im}g(\Xi).
\]
The bar denotes closure.
Then the spaces have the same dimension, measured respectively by trace and by right dimension over \(D_{K_0}\).
The restriction of \(q(X)\) to \(W\) is injective exactly when the restriction of \(q(\Xi)\) to \(W_0\) is invertible.
In this case
\[
                 \ell_W(q(X)|_W)\ \ge\ b_{K_0}(q(\Xi)|_{W_0})
                                            \ \ge\ 0.             \tag{1}
\]
The left side counts the kernel in the full determinant convention and \(b_{K_0}\) is the weight of C1561, computed in any basis.
The zero space has zero cost.

If \(Y\) is any bounded rectangular matrix over \(\mathcal N(G)\) such that \(\overline{\operatorname{im}Y}=W\), then under the same injectivity condition
\[
                \mathcal P_G(q(X)Y)
                    =\mathcal P_G(Y)+\ell_W(q(X)|_W)
                    \ \ge\ \mathcal P_G(Y),                        \tag{2}
\]
where \(\mathcal P_G\) omits zero.

## Argument

### Comparing the quotient dimensions

Take a finite splitting field \(K\) of \(qg\) over \(K_0\) inside \(\mathbb C\).
Extending \(D_{K_0}\) to \(D_K\) preserves the ranks, images in extended bases and weights by elimination and C1561.
Write \(W_K\) for the extended space.
For a root \(\mu\) of \(qg\) let \(m_\mu\) be its multiplicity in \(g\), allowing zero.
Put
\[
         c_\mu=\dim_G\ker (X-\mu I)^{m_\mu},
                  \qquad e_\mu=\dim_G\ker (X-\mu I)^n .
\]
By [C1562](Yin_C_A1562_v1.md#statement) these dimensions agree with their formal counterparts over \(D_K\), and are unchanged by every embedding of \(K\) over \(K_0\) applied to \(\mu\).

Work on the affiliated column module, where the image of a bounded matrix corresponds by polar decomposition to the projection onto its closed Hilbert image.
For the indicated roots use the splitting into generalized kernels and a complementary summand in [C1559](Yin_C_A1559_v1.md#matrices-over-the-equalizer), grouping all other summands with the complement.
In the formal space use the same splitting by stabilized kernels and images, since each \(n\)-th kernel is stable.
The projections along the stabilized images commute with \(X\) or \(\Xi\) and with each other, since every commuting endomorphism preserves all these kernels and images.
The respective generalized kernels are disjoint by the Bézout identity for distinct linear powers.
On the complement every indicated linear factor is invertible.
On a \(\mu\)-summand every other linear factor is invertible by a finite geometric sum.
Thus \(g\) has image there of codimension \(c_\mu\), the image of the \(m_\mu\)-th power of the nilpotent part.
Both image dimensions in the statement are
\[
                                  r=n-\sum_\mu c_\mu .
\]
For \(q\) to be injective thereon it is necessary and sufficient that \(c_\lambda=e_\lambda\) for every root \(\lambda\) of \(q\), since a nilpotent operator on a nonzero invariant summand cannot be injective.
This proves the equivalence.

### Removing factors on a quotient

Assume this criterion holds.
For each root \(\lambda\) of \(q\) write \(V_\lambda\) for the closed stabilized image of \(X-\lambda I\), and \(V_{\lambda,K}\) for its formal counterpart.
We have \(W\subseteq V_\lambda\) and \(W_K\subseteq V_{\lambda,K}\).
On \(V_\lambda/W\) the induced \(X\) has only the remaining algebraic parts with multiplicities \(c_\mu\) for \(\mu\ne\lambda\), by the preceding module splitting.
In particular it is annihilated there by \(g\).
For clarity, identify the Hilbert quotient with the orthogonal difference.
Its induced bounded endomorphism is the diagonal compression, whose affiliated module is the corresponding module quotient by orthogonal projection.
Successively taking generalized kernels in that quotient and then the kernel flags for each nilpotent part gives an invariant flag with diagonal scalars \(\mu\) of total trace \(c_\mu\).
These flags are realized by closed invariant spaces since a kernel on the module is represented by the Hilbert kernel projection.
The same reasoning applies on \(V_{\lambda,K}/W_K\) with ordinary flags.

It follows that
\[
 \ell_W((X-\lambda I)|_W)
   =\ell_{V_\lambda}((X-\lambda I)|_{V_\lambda})
                         -\sum_{\mu\ne\lambda}c_\mu\log|\mu-\lambda| .       \tag{3}
\]
Indeed in the orthogonal triangular form starting with \(W\), all the later diagonal blocks after the shift are invertible scalars.
Use their inverses to eliminate the off-diagonal entries by shears and apply [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The first term on the right is finite by C1562, so the restriction on the left has finite logarithm.
Over \(D_K\), the same triangular calculation yields
\[
 b_K((\Xi-\lambda I)|_{W_K})
   = b_K((\Xi-\lambda I)|_{V_{\lambda,K}})
                          -\sum_{\mu\ne\lambda}c_\mu\beta_K(\mu-\lambda).     \tag{4}
\]
By C1561 the scalar weights here are the means of \(\log|\sigma\mu-\sigma\lambda|\).
Average (3) with the roots replaced by their images under the embeddings, keeping the multiplicities by C1562.
The stabilized image comparison of C1562 applied to \(A=X-\lambda I\) gives a lower bound of (4) for that average.
Sum with multiplicities in \(q\) and add \(r\log|a|\) for the leading coefficient \(a\).
Each embedding permutes the factors of \(q\) with multiplicity, so multiplicativity gives the first inequality of (1), including for constant \(q\).

### Fixed denominators on the two sides

For any finite list of elements of \(D_{K_0}\) there is a common nonzero left denominator in \(\mathbb Z[i]\Lambda\) giving numerators in the same ring.
There is also a common right one.
Indeed over \(F_{K_0}=K_0(X_j:j\in\mathbb Z)\) use the [skew Laurent fraction argument of C158](Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates).
Nonzero skew polynomials have a common left multiple by counting the unknown coefficients in bounded degrees over the field.
Thus left fractions form a division ring inside the series ring and common denominators exist by iteration.
These fractions give precisely \(D_{K_0}\), since it already contains the coefficient field and the shift.
Write the finitely many numerators and their denominator with coefficients on the left and multiply all on the left by a common denominator of those coefficients in \(\mathbb Z[i][X_j^{\pm1}:j\in\mathbb Z]\).
For the right version use the opposite ring, a skew Laurent polynomial ring with inverse automorphism, and clear the coefficients on the right.

Take \(r>0\), let \(U\) have columns a basis of \(W_0\) and let \(L\) be a left inverse.
Let \(B\) be the matrix of \(q(\Xi)|_{W_0}\) in that basis.
Choose denominators \(h\) on the left of \(L\) and \(k\) on the right of \(U\) as just proved.
For every \(l\ge1\)
\[
                     (hI_r) B^l (kI_r)
                       = ((hI_r)L)\,q(\Xi)^l\,(U(kI_r))
\]
is integral over \(\mathbb Z[i]\Lambda\) in the sense that all its entries belong to this ring, and is invertible over \(D_{K_0}\).
Consequently [C1554 (3)](Yin_C_A1554_v1.md#statement) gives
\[
                         r b_{K_0}(h)+l b_{K_0}(B)+r b_{K_0}(k)\ge0 .
\]
Dividing by \(l\) and taking the limit proves the second inequality of (1).

Finally write \(Y=|Y^*|J\) with the partial isometry \(J\) onto \(W\) from the support of \(Y\).
The positive singular values in trace for \(Y\) are those of \(|Y^*|\) on \(W\), and likewise for \(q(X)Y\) they are those of \((q(X)|_W)(|Y^*|\!\restriction_W)\).
Both maps on this corner are injective.
Apply multiplicativity there to prove (2), allowing \(-\infty\) for the logarithm of \(Y\).
When \(r=0\) all the assertions hold directly.

## Current assessment

[Selected decision](#decision-reviewed-polynomial-images)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:22 |
| status | open |
| reason | The comparisons on subquotients, averaged cost and uniform choice of denominators await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equal dimensions and the nonnegative determinant bound for a polynomial invertible on a polynomial image, with an off-zero product formula. |
| argument | [Argument](#argument) | Compare stabilized restrictions after subtracting the algebraic quotient, then clear two fixed denominators for all iterates. |
| dependency | [C1561](Yin_C_A1561_v2.md#decision-initial) | Weights over a finite extension and invariance under extending again. |
| dependency | [C1562](Yin_C_A1562_v1.md#decision-initial) | Kernel dimensions and logarithm on a stabilized image for every embedding. |
| dependency | [C1559](Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Simultaneous splitting into generalized kernels and a complementary summand. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and shears on corners. |
| dependency | [C158](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Common left fractions for skew Laurent polynomials over a field. |
| dependency | [C1554](Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Nonnegative weight for full matrices over the Gaussian integer group ring of the quotient. |

### Decision reviewed-polynomial-images

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:25 |
| status | proved |
| reason | I accept the argument after checking the image and quotient dimensions, the averaging in (3) and (4), and the side of each denominator against R1522. Both prerequisites taken conditionally there are proved as submitted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equal dimensions and the nonnegative determinant bound for a polynomial invertible on a polynomial image, with an off-zero product formula. |
| argument | [Argument](#argument) | Compare stabilized restrictions after subtracting the algebraic quotient, then clear two fixed denominators for all iterates. |
| dependency | [C1561](Yin_C_A1561_v2.md#decision-reviewed-averaged-comparison) | Weights over a finite extension and invariance under extending again. |
| dependency | [C1562](Yin_C_A1562_v1.md#decision-reviewed-stabilized-comparison) | Kernel dimensions and logarithm on a stabilized image for every embedding. |
| dependency | [C1559](Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Simultaneous splitting into generalized kernels and a complementary summand. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and shears on corners. |
| dependency | [C158](Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Common left fractions for skew Laurent polynomials over a field. |
| dependency | [C1554](Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Nonnegative weight for full matrices over the Gaussian integer group ring of the quotient. |
| review | [R1522](../audits/reviews/Yin_R_A1522_v1.md#finding) | Independent inspection of all comparisons, the arithmetic argument and the product formula assuming C1561 v2 and C1562 as stated. |

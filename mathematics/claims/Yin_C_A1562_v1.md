---
author: Yin
---
# The logarithm on the stabilized image of a shifted ordered matrix

A full determinant bound can also control a restriction to an invariant image of smaller dimension.
The scaling of [C1558](Yin_C_A1558_v1.md#statement) removes the zero factor in \(A-tI\) with the same multiplicity in the group and in the quotient.
By choosing the column changes unimodular in the shift we keep the cost of each step identical after averaging the embeddings.

I obtained the comparison on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

Use \(G=\langle u,v\rangle\), its quotient \(\Lambda=\mathbb Z\wr\mathbb Z\), the number field \(K\) of degree \(d\) over \(\mathbb Q(i)\), the embeddings \(\sigma\), the division ring \(D_K\) and its weight \(b_K\) from [C1561](Yin_C_A1561_v2.md#statement).
In particular \(G\) is torsion-free and \(u,v\) map to the origin and the shift.
Let \(A\) have size \(1\le n\le3\) and entries finite sums of \(c_{ij}u^iv^j\) for \(c_{ij}\in K,\ i,j\in\mathbb Z\).
Write \(\overline A\) for its evaluation in \(D_K\).
Use the regular trace summed on matrix diagonals, without renormalizing on a subspace.
Then for every \(m\ge1\)
\[
      \dim_G\ker(\sigma A)^m=\dim_{D_K}\ker\overline A^m                \tag{1}
\]
for every \(\sigma\).
Both sides stabilize by \(m=n\).
Write
\[
        V_\sigma=\overline{\operatorname{im}(\sigma A)^n},
                  \qquad V=\operatorname{im}\overline A^n .
\]
The bar on a Hilbert space image denotes closure.
On the formal side we use right vector spaces.
The restrictions to these images are invertible in their respective logarithmic ring corners and division ring matrix algebras.
With zero cost on a space of dimension zero,
\[
           \frac1d\sum_\sigma
              \ell_{V_\sigma}\big((\sigma A)|_{V_\sigma}\big)
                                \ \ge\ b_K(\overline A|_V).         \tag{2}
\]
The right side uses any basis of \(V\), by additivity under multiplication.

## Argument

### Making the same choices at every embedding

Start with \(P(t)=A-tI\) for central \(t\).
Maintain coefficients ordered with rational functions in \(u\) on the left and Laurent powers of \(v\) on the right, all over \(K\).
At each stage use (2) of C1561 for \(P(0)\).
If the common rank deficiency \(a\) is positive, [C1557](Yin_C_A1557_v1.md#the-size-of-a-zero-rectangle) supplies a \(p\times q\) zero rectangle with \(p+q=n+a\) after row and column changes in the separate variables.
We can take these over \(K(u),K(v)\).
Indeed a whole set of zero rows or columns comes from ordinary elimination on the separate coefficient lists over these fields.
In the remaining case the size is three, both coefficient ranks are three, and [the choices in C1561](Yin_C_A1561_v2.md#the-comparison-in-size-three) give the two by two zero rectangle over these same fields.
The identities persist at every embedding and formally, since after clearing separate denominators they are equalities of ordered polynomials.

Use that left change \(L\) and choose a right change \(R\) unimodular over \(K[v]\).
To see this, clear denominators of the first \(q\) column vectors of the original change.
Use the Euclidean algorithm by polynomial row additions, constant scalings and swaps on this \(n\times q\) array to clear the first column below its gcd.
Repeat on the remaining rows and columns.
The resulting array has its last \(n-q\) rows zero and its top square invertible over \(K(v)\).
Thus the inverse of the unimodular row transformation has first \(q\) columns spanning exactly the required space over \(K(v)\).
Using it as \(R\) keeps the rectangle zero and all coefficients of \(L P(t) R\) Laurent in \(v\).

Divide the top \(p\) rows by \(t\) and multiply the last \(n-q\) columns by \(t\), as in [C1558 (2)](Yin_C_A1558_v1.md#scaling-at-an-exact-rank-deficiency).
The result is polynomial in \(t\) and the order of its commuting determinant drops by \(a\).
That determinant is initially nonzero of degree \(n\), so we reach \(P_f(t)\) with full constant term after a sum \(e\le n\) of positive deficiencies.
C1558 (3) and [C1559](Yin_C_A1559_v1.md#shifted-powers) give the left side of (1) as the sum of the first \(m\) deficiencies, continuing by zeros.
The same proof works on the right.
Indeed in the block notation of C1558 the rank \(n-a\) forces \(B_0\) to have full column rank and \(C_0\) full row rank, by bounding with the remaining rows and columns respectively.
The first equation and last input give the same pivots over the division ring.
After the final scaling all truncations are invertible, and the original truncation is equivalent to \(\overline A^m\) plus identities by the same negative identity pivots.
This proves (1), with eventual value \(e\).

### The formal first coefficient in the scalar variable

For a nonzero Laurent series in \(t\) over \(D_K\), give it the weight \(b_K\) of its first coefficient as a scalar.
Centrality of \(t\) gives additivity, so the [Dieudonné determinant calculation of C1554](Yin_C_A1554_v1.md#argument) extends this to invertible matrices over \(D_K((t))\).
Powers of \(t\) cost zero.
For an invertible constant term and no negative powers the weight equals that of the constant matrix.
Indeed choose pivots nonzero at zero, reducing the constant term at each stage by the corresponding Schur complement over \(D_K\).

The kernel and image of \(\overline A^n\) split the space, since the kernels stabilize.
On the image \(\overline A\) is invertible.
On the kernel it has a strictly triangular form by a basis adapted to its successive kernels.
The latter summand contributes only factors \(-t\) of weight zero.
Writing \(\overline{P_f}(0)\) for the terminal constant matrix in the quotient therefore gives
\[
             b_K(\overline{P_f}(0))
                = b_K(\overline A|_V) +
                             \sum_{L,R}(b_K(\overline L)+b_K(\overline R)),    \tag{3}
\]
summing over the actual steps, including repetitions.

### The circle limit on the stabilized image

Fix \(\sigma\), write \(B=(\sigma A)|_{V_\sigma}\) and put
\[
                   C_\sigma=\sum_{L,R}\big(\ell_G(\sigma L)+\ell_G(\sigma R)\big).
\]
The changes are units of the logarithmic ring by one-variable inversion.
The restriction \(B\) has inverse in that ring on the corner, given by compressing the Drazin inverse in C1559.
Here the projection onto \(V_\sigma\) corresponds to the image of the same power on the affiliated module, by polar decomposition.
In the orthogonal splitting off \(V_\sigma\) the matrix \(\sigma A\) is upper triangular and its second diagonal block is nilpotent since the \(n\)-th power has image in \(V_\sigma\).
For \(t\ne0\) the second block shifted by \(-t\) is invertible, with logarithm \(e\log|t|\) by splitting along its kernel flag.
The triangular off-diagonal blocks can be removed by shears using the shifted nilpotent inverse.
By [multiplicativity in C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), including the possible value \(-\infty\), we have
\[
          \ell_G((\sigma P_f)(t))
            =\ell_G(\sigma A-tI)-e\log|t|+C_\sigma
            =\ell_{V_\sigma}(B-tI)+C_\sigma .                       \tag{4}
\]

The left side has circle means at least \(\ell_G((\sigma P_f)(0))\).
Indeed write \(\sigma P_f=\sum M_j t^j\) and multiply on the left by
\(C=(I+\sum_j M_j M_j^*)^{-1/2}\).
As in C513 this is a unit of the logarithmic ring by functional calculus and makes every coefficient bounded since \(CM_jM_j^*C\le I\).
Apply the submean inequality of [C509](Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost) to the bounded polynomial using the trace of half the logarithm of its Gram matrix plus \(\epsilon I\) inside the logarithm.
Decrease \(\epsilon\) to zero by monotone convergence from a common upper bound on the disk, then subtract \(\ell_G(C)\).
On the right side of (4), the bounded \(B\) gives upper semicontinuity at zero by the infimum of these continuous regularized logarithms.
Consequently
\[
                  \ell_{V_\sigma}(B)+C_\sigma
                                   \ge \ell_G((\sigma P_f)(0)).
\]
Average and apply C1561 (3) with \(H=I\) to the terminal constant, still Laurent in \(v\).
The average cost of each \(L\) is \(b_K(\overline L)\) by the one-coordinate formula, and that of \(R\) is \(b_K(\overline R)\) since its determinant is a nonzero constant.
Cancel these costs using (3) to obtain (2).

## Current assessment

[Selected decision](#decision-reviewed-stabilized-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:20 |
| status | open |
| reason | The unimodular choices, formal comparison and circle argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality of all kernel dimensions of powers and an averaged lower bound on the logarithm on the stabilized image. |
| argument | [Argument](#argument) | Choose unimodular column changes in the scaling, compare the formal first coefficient with the angular limit and subtract equal costs. |
| dependency | [C1561](Yin_C_A1561_v2.md#decision-initial) | Rank and averaged full logarithm on ordered coefficients, and field choices for the zero rectangle. |
| dependency | [C1557](Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Maximal zero rectangle in the indicated sizes. |
| dependency | [C1558](Yin_C_A1558_v1.md#decision-reviewed-truncated-equations) | Scaling and the equivalence on truncated systems. |
| dependency | [C1559](Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Reduction to shifted powers and logarithmic Drazin inverse. |
| dependency | [C1554](Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Extension to matrices by the Dieudonné determinant. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, multiplication and clearing of unbounded coefficients. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Submean inequality for the regularized trace logarithm. |

### Decision reviewed-stabilized-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:25 |
| status | proved |
| reason | I accept the proof after checking the unimodular column choice, power ranks, nilpotent contribution and the circle limit against R1521. C1561 v2 has been proved without further change. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality of all kernel dimensions of powers and an averaged lower bound on the logarithm on the stabilized image. |
| argument | [Argument](#argument) | Choose unimodular column changes in the scaling, compare the formal first coefficient with the angular limit and subtract equal costs. |
| dependency | [C1561](Yin_C_A1561_v2.md#decision-reviewed-averaged-comparison) | Rank and averaged full logarithm on ordered coefficients, and field choices for the zero rectangle. |
| dependency | [C1557](Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) | Maximal zero rectangle in the indicated sizes. |
| dependency | [C1558](Yin_C_A1558_v1.md#decision-reviewed-truncated-equations) | Scaling and the equivalence on truncated systems. |
| dependency | [C1559](Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) | Reduction to shifted powers and logarithmic Drazin inverse. |
| dependency | [C1554](Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Extension to matrices by the Dieudonné determinant. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, multiplication and clearing of unbounded coefficients. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Submean inequality for the regularized trace logarithm. |
| review | [R1521](../audits/reviews/Yin_R_A1521_v1.md#finding) | Independent inspection of both comparisons and the two restrictions, conditional on C1561 v2 as stated. |

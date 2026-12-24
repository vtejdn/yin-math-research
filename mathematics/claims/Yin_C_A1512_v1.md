---
author: Yin
---
# Generic rank at nonnormal tensor variables

A commuting tuple with logarithmically integrable entries and joint Brown law giving zero mass to proper algebraic hypersurfaces realizes the greatest possible matrix ranks when tensored independently with a coefficient algebra.
The coefficients can be arbitrary affiliated operators and need not commute among themselves.
The assertion also tests where rational expressions with affiliated inverses are defined.

I obtained the comparison on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It addresses the possibility of extra rank when transferring a logarithmic bound to a nonnormal variable.
Compare the [scalar torus calculation of C12](Yin_C_A0012_v2.md#statement) and [C1015 on ranks over the center](Yin_C_A1015_v1.md#statement).
Here the interpolation matrices use independent operator copies.

## Statement

Let \((M,\tau)\) and \((N,\sigma)\) be von Neumann algebras with faithful normal tracial states.
Use the affiliated algebras \(U_M,U_N\) and ranks given by the summed trace of the final support.
Take a commuting tuple \(T=(T_1,\ldots,T_b)\) in the logarithmic ring of \(N\), so \(\sigma\log^+|T_i|<\infty\), with joint Brown probability \(\nu\) as in [C1510](Yin_C_A1510_v1.md#statement).
Assume
\[
               \nu\{z:p(z)=0\}=0
      \qquad(0\ne p\in\mathbb C[z_1,\ldots,z_b]).                    \tag{1}
\]
For \(b=1\) this just requires absence of atoms.

For any \(m\)-by-\(k\) polynomial matrix \(P\) over \(U_M\) in \(b\) central variables of total degree at most \(d\), use \(P(T)\) in the tensor product \(M\bar\otimes N\) with product trace and the factors in their respective tensor positions.
Then
\[
 \operatorname{rk}P(T)
    =\rho:=\max_{w\in\mathbb C^b}\operatorname{rk}P(w)
    =\operatorname{rk}P(w)\quad\text{for }\nu\text{-almost every }w.    \tag{2}
\]
The same almost everywhere assertion holds for any Borel probability satisfying (1), with no logarithmic moment needed for that assertion.
The common rank dominates the rank at every substitution by commuting affiliated operators that commute with the coefficients in a finite tracial enlargement of \(M\) preserving the trace.

Let \(D_n\) be the number of monomials in \(b\) variables of total degree less than \(n\), \(n\ge1\).
Let \(F_n(P)\) be the matrix over \(U_M\) taking the coefficients of a column of \(k\) such polynomials to the coefficients of its product on the left by \(P\), using output degree less than \(n+d\).
Then
\[
              D_n\rho\le\operatorname{rk}F_n(P)
                       \le D_n\rho+m(D_{n+d}-D_n).                  \tag{3}
\]

The rank and maximality assertions of (2) also hold for finite matrix rational expressions in these inputs, with actual affiliated inverses at each inverse operation and no adjoint operation on the variables.
If an expression is defined at even one of the indicated commuting substitutions, it is defined at \(T\) and almost everywhere under every law satisfying (1).
The scalar maximum is then over defined substitutions.
There is no requirement that the inverses in this rational assertion belong to the logarithmic ring.

## Argument

### Translation and scalar interpolation

Use the usual affiliated algebra operations, with all matrix embeddings preserving the relevant traces.
For instance tensor inclusions extend by polar and spectral calculus, equivalently by approximation in measure by bounded truncations and continuity of sums and products as in [C1504](Yin_C_A1504_v1.md#truncating-the-positive-logarithm).
Ranks are preserved by preservation of support traces.

For any commuting substitution \(W\) as in the statement, translate the indeterminates by \(W\) on both the input and output coefficient lists, acting from the left on column coefficients.
These operations are unit triangular in total degree, with inverses given by translation by \(-W\).
Since \(W\) commutes with the entries of all coefficient matrices, the translated multiplication matrix is \(F_n(P(\,\cdot+W))\).
Its first \(D_n\) block rows are lower triangular with \(P(W)\) on every diagonal block.
Their rank is at least \(D_n\operatorname{rk}P(W)\).
For a rectangular block triangle project its range module to the first block row and count the image there and the submodule from the later columns in the kernel, then iterate.
This proves the lower estimate for every substitution.

For any \(D_n\) points \(w_j\) such that the square evaluation matrix \(V_n=(w_j^\alpha)_{j,|\alpha|<n}\) is invertible, evaluate the output of \(F_n(P)\) at the same points.
The output evaluation is onto, since its first \(D_n\) monomials give \(V_n\), and its kernel has dimension \(m(D_{n+d}-D_n)\).
On the input side the composition is the invertible input evaluation followed by the direct sum of \(P(w_j)\).
Thus
\[
   \sum_j\operatorname{rk}P(w_j)
      \le\operatorname{rk}F_n(P)
      \le\sum_j\operatorname{rk}P(w_j)+m(D_{n+d}-D_n).                \tag{4}
\]
Such scalar points exist, since the evaluation rows span by linear independence of the monomials as functions.
Using the scalar supremum initially for \(\rho\) proves (3).
Since \(D_{n+d}/D_n\to1\), by \(D_n=\binom{n+b-1}{b}\), the lower estimate for \(W\) proves the universal upper bound \(\operatorname{rk}P(W)\le\rho\).

For independent points from a law satisfying (1), the determinant of \(V_n\) is nonzero almost surely.
Indeed a nonzero polynomial in finitely many independent tuples has this property by induction, first keeping a nonzero coefficient in the last tuple and then using (1) on that tuple.
The rank function in (4) is Borel.
The polynomial depends continuously in measure on the point, and rank is lower semicontinuous by the singular tail estimates of C1504 at positive thresholds decreasing to zero.
Average (4) and take the limit after division by \(D_n\).
The average rank is \(\rho\), so almost every scalar point attains the supremum.

### Operator interpolation

In \(M\bar\otimes N^{\bar\otimes D_n}\) take the independent copies of \(T\) in the \(D_n\) different tensor positions of \(N\).
They form a commuting tuple in the logarithmic ring with product joint Brown law.
Indeed each coordinate projection in [C1510 (1)](Yin_C_A1510_v1.md#statement) is the corresponding projection in its own tensor position by uniqueness of the splitting under trace-preserving inclusion.
Meets between separate positions are products with product trace.

The determinant polynomial of \(V_n\) evaluated on these commuting copies has Brown law with no mass at zero by [C1511 (3)](Yin_C_A1511_v1.md#statement) and scalar interpolation.
Its kernel is zero since an invariant kernel would contribute its trace as Brown mass at zero.
It is therefore an affiliated unit.
The adjugate formula now makes \(V_n\) invertible over the affiliated algebra, since all its entries commute and commute with the inverse of the determinant.
The proof of (4) applies in that algebra, with each point rank equal to \(\operatorname{rk}P(T)\).
Divide by \(D_n\) and use (3) to obtain equality in (2).

### Affiliated inverse operations

For clarity, a matrix expression has a polynomial realization \(u L^{-1}v\) with constant rectangular matrices \(u,v\) and square polynomial \(L\) invertible whenever all operations up to this expression are defined.
Start with the upper right block of the inverse of the unit triangular matrix with upper right block \(-P\).
Direct sums realize addition by concatenating the outside matrices.
For multiplication use the upper right block of the inverse of
\[
            \begin{pmatrix}L_1&-v_1u_2\\0&L_2\end{pmatrix}
\]
and the outside factors \(u_1,v_2\).
A square inverse is the bottom right block of the inverse of
\[
                         \begin{pmatrix}L&v\\-u&0\end{pmatrix}.
\]
Given invertibility of \(L\), the latter matrix is invertible exactly when \(uL^{-1}v\) is.
For a rectangular output the same block formula, allowing the last block row and column to have different sizes, gives the rank of the expression by subtracting the size of \(L\) from the block matrix rank.

Thus any defined substitution supplies full ranks for the finitely many polynomial matrices needed at the inverse operations.
They have full ranks at \(T\) and simultaneously almost everywhere at scalar points by (2).
Induction through the operations proves definedness there, and applying (2) to the last rectangular block gives maximality and the asserted rank formula.

## Current assessment

[Selected decision](#decision-reviewed-tensor-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:21 |
| status | open |
| reason | The interpolation with nonnormal inputs and the rational evaluation assertions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Greatest ranks at algebraically diffuse tensor variables for polynomial matrices and rational expressions over arbitrary affiliated coefficients. |
| argument | [Argument](#argument) | Translate coefficient lists for the upper bound, interpolate at independent copies for equality and use polynomial block realizations for inverses. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Products in measure and lower semicontinuity of rank. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint Brown probability on tensor copies. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Polynomial pushforward of the joint law for the interpolation determinant. |
| support | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Scalar torus and rational realization comparison. |
| support | [C1015](Yin_C_A1015_v1.md#statement) | Comparison with central extension of ranks. |

### Decision reviewed-tensor-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:25 |
| status | proved |
| reason | I accept the proof. Translation bounds every substitution by scalar generic rank, and the scalar and affiliated interpolation matrices give the matching lower bound at diffuse tensor variables. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Greatest ranks at algebraically diffuse tensor variables for polynomial matrices and rational expressions over arbitrary affiliated coefficients. |
| argument | [Argument](#argument) | Translate coefficient lists for the upper bound, interpolate at independent copies for equality and use polynomial block realizations for inverses. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Products in measure and lower semicontinuity of rank. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint Brown probability on tensor copies. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Polynomial pushforward of the joint law for the interpolation determinant. |
| support | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Scalar torus and rational realization comparison. |
| support | [C1015](Yin_C_A1015_v1.md#statement) | Comparison with central extension of ranks. |
| review | [R1471](../audits/reviews/Yin_R_A1471_v1.md#finding) | Independent inspection of the translation, independent evaluations, generic law, maximality and rational operations. |

---
author: Yin
---

# Counting noninvertible blocks over the free algebra and the free group algebra

## Finding

At 2026-12-24T18:39 UTC I found the full [statement](../../claims/Yin_C_A1739_v1.md#statement) proved by the submitted [argument](../../claims/Yin_C_A1739_v1.md#argument).
I was the independent reviewing agent and took no part in development.
In an isolated context I read the [initial submission](../../claims/Yin_C_A1739_v1.md#decision-initial) of 2026-12-24T18:37 UTC, then the invoked rank and substitution results and their source interfaces.
After forming my findings I compared the corresponding part of [the review of C833](Yin_R_A0787_v1.md#free-ranks-and-uniformity).
I received no development discussion, defense or earlier review of this submission.
This finding covers the algebraic criterion and both counting assertions, with no conclusion about spectral decay.

### Rank and substitution

The [free ranks and substitutions argument](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) works both for the original basis and for the \(8d\) independent entries.
The [corrected dual for a free Haar basis](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign) gives maximal \(\Delta\), so [Theorem 3.1](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [Theorem 5.6](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) identify free-field rank with affiliated rank.
This includes inverse letters because the generators are units.
Faithfulness of the matrix trace makes full rank equivalent to trivial kernel for the square regular operator.

The affine word border of a full matrix is full by elimination.
Including the constant slot in the [homogeneous pencil test](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) and normalizing that slot gives a nonsingular finite evaluation of the border.
Perturbing the remaining variables to units preserves nonsingularity and makes the inverse-letter chains solvable.
In the other direction, a polynomial factorization through \(s\) columns bounds rank at size \(k\) by \(ks\).
In a rational border each matrix inversion enlarges the pivot by a block whose Schur complement is precisely the inverted expression.
Subtracting the common pivot size from normalized ranks therefore gives the comparison even with singular individual entries in an invertible block.
In particular a zero rational difference stays zero on this domain.

### The index and its zeros

The lowest coefficient test gives injectivity over \(D[t]\) with columns viewed as a right module.
For integral row degrees \(k_a\) the truncated output spaces exceed the injected input dimension by \(\sum_a k_a\), so their increasing images in the quotient have this uniform dimension bound.
Actual degrees suffice for nonintegral length bounds as well.
The intermediate image in a product identifies the inner quotient with the second cokernel by injectivity of the first factor.
For triangular blocks, two choices of preimage killing the last output agree in the last input by injectivity there.
This verifies both additivities and the equivalence of vanishing with polynomial invertibility.

In the positive case the inverse at \(z=0\) forces the complex constant matrix to be nonsingular.
Coefficient recursion from this complex inverse stays in the free algebra, and evaluation at \(z=1\) preserves both identities.
For Laurent words the two rows replacing each row have the original degree bound since the inverse shear is linear too.
Identity evaluations justify the generic inverses of \(B_i,C_i\), and the duplicated finite witness for \(Q\) gives fullness of \(M(0)\).
Writing \(M=\sum_j M_jt^j\), the inverse coefficients satisfy
\[
H_0=M_0^{-1},\qquad H_n=-H_0\sum_{j=1}^n M_j H_{n-j}.
\]
When the index vanishes, both products with the truncation through \(l_0\) are identities, including the coefficients above \(l_0\).
The only matrix inversions needed to specialize these identities are those of \(B_i,C_i,M_0\).

### Uniform recovery of the Laurent inverse

Conjugating by \(\operatorname{diag}(a,I)\) gives the desired upper shear, and swapping the coordinates gives the lower shear.
The first three factors of the six-factor identity multiply to \(\left(\begin{smallmatrix}0&a\\-a^{-1}&0\end{smallmatrix}\right)\), and the last three give the inverse of this matrix at \(a=I\).
The initial witness and its componentwise inverse can be chosen at one size \(p\) by intersection of nonempty opens in \(\mathrm{GL}_p(\mathbb C)^d\).
Its amplification supplies constant inverse coefficients tensored with \(I_q\).
Each of the twelve simultaneous steps uses only the preceding inverse, the current tuple and its inverse, and explicit shear entries and their inverses.
Thus the recursion stays in fixed matrices of Laurent words with scalar coordinates independent of \(q\).
The final tuple splits as claimed, so compression to one copy of \(Q(Y)\) extracts the same two-sided inverse expression for all \(q\).

On the finite ball the extensions also implement each inverse edge whose endpoints lie inside, since the corresponding forward edge was prescribed.
All suffixes of a word in the ball stay inside, so evaluation on the identity vector separates every coefficient in either inverse identity.
This agrees with the [local finite-ball construction](../literature/Sch01/Yin_U001.md#finite-quotients-and-uniform-bounds).
Conversely an algebraic inverse gives a polynomial inverse under either substitution.

### Counting and source scope

Over the division ring the invertible triangular matrix preserves the initial coordinate flag and acts bijectively on each member by finite dimension.
All diagonal quotients are therefore full, and each nonunit contributes at least one while changes of bases and identity summands contribute zero.
This also gives zero nonunits at total length zero.
Transposition with word reversal sends an invertible evaluation to its transpose at the transposed tuple and preserves algebraic units in both directions.
Reversing the flag order proves the column counts.

I found the source coverage sufficient at the indicated interfaces.
I used the recorded MSY23 and GGOW20 inspections at their stated depth without a new audit of the original proofs.
The shear factorization and finite-ball test are verified directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1739_v1.md#statement) | Both algebras, fullness and injectivity, the additive integer and its zero set, arbitrary allowed stabilization and changes of bases, row and column counts. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1739_v1.md#argument) | Whole proof including the degree estimate, both substitutions, specialization of the two inverse identities, uniform shear construction, recovery on finite balls and block counting. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free group realization, affine finite witnesses and rational rank comparison with specified invertible matrix pivots. |

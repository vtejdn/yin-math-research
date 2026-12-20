---
author: Yin
---

# Pointwise convergence implies uniform comparison at a free field realization

The parameters of a linear system can vary without a bound even as its coefficients approach a rank drop after normalization.
We first choose one scale for each scalar rational expression and then a pivot of largest scale in each successive column.
The range becomes a graph of expressions with converging representations.
This gives a compactness assertion for the actual solution spaces and a convergence theorem for all the metrics in the uniform comparison.

## Statement

### Uniformity at a full tuple

Let \(X=(x_1,\ldots,x_g)\) and \(X_j\) be tuples in affiliated algebras with faithful normal tracial states on their finite von Neumann algebras.
Allow the algebras to vary.
Use the summed trace \({\rm t}\) on matrix diagonals.
Let \(\mathbb F\) be the free field of the \(g\) complex free letters.
Assume
\[
  M(X)\text{ is invertible in the affiliated ring for every square affine }
                             M\text{ invertible over }\mathbb F .   \tag{1}
\]
There are no automatic adjoints among the letters.
With \(r(A)={\rm t}((I+A^*A)^{-1})\), suppose
\[
                r(L(X_j))\longrightarrow r(L(X))
                \qquad\text{for each fixed square affine }L .      \tag{2}
\]
Then for every fixed shape,
\[
                     \sup_L |r(L(X_j))-r(L(X))|\to0,               \tag{3}
\]
with arbitrary complex coefficients.
Thus all comparisons of [C958](Yin_C_A0958_v1.md#a-uniform-test) for the given alphabet hold uniformly between \(X_j\) and \(X\).
When both tuples are selfadjoint this includes the ranks and slopes of every fixed template with blocks, arithmetic, adjoints and relative inverses.
For unitary tuples the same conclusion holds, by imposing inverse equations for the extra letters.
For uniformly bounded tuples, joint star moment convergence suffices for (2).

### Limits of the projections

Consider a finite list of systems
\[
                 \{v:\exists w,\ B_j v+C_j w=0\}                   \tag{4}
\]
on right affiliated columns, evaluated both at \(X_j\) and at \(X\).
Allow as entries any fixed templates in the letters using arbitrary varying complex coefficients, addition, multiplication and **scalar** relative inverses.
In \(\mathbb F\) a scalar inverse at zero means zero.
At tracial tuples use the inverse between supports extended by zero, even when the element is neither zero nor invertible.
No adjoint operation on a letter is assumed in (4).

Every subsequence has a further subsequence with the following conclusions for the orthogonal projections onto these submodules.

- At \(X\) the projections converge in trace Hilbert space norm.
  Their limits are projections onto submodules which, after fixed permutations of the coordinates, are graphs of matrices of ordinary free rational expressions evaluated at \(X\), with all required denominators invertible there.
  Zero and full submodules are allowed.
- At \(X_j\) the projection entries converge jointly in star moments to the entries of these very same projections at \(X\).

In particular for \(X\) alone, at fixed templates these projections have compact closure in trace Hilbert space, and every projection in the closure still comes from a rational submodule.
There is no assertion that the limit has the same template or that the unbounded expressions themselves have moments.

## Argument

### Two evaluations modulo rank zero in the limit

At every index compare the two tuples \(X_j\) and the constant tuple \(X\).
In each product of affiliated rings over the sequence factor out the ideal of elements whose ranks tend to zero.
Use the same construction on any further subsequence.
Equality of matrices of fixed shapes over a quotient means the whole difference has rank \(o(1)\), by subadditivity and compression to entries.
The ideal is closed under adjoints and under multiplication on either side by arbitrary sequences, since neither multiplication increases the rank of the element.
If the rank of a square matrix tends to its size, its class is invertible with inverse represented by the relative inverses, by the two support identities.
Conversely an invertible class has ranks tending to full size by multiplication with representatives of its inverse.
If a class is zero its relative inverses also have zero class, by equality of the ranks.
These are the [rank quotient operations of C_F0477](Yin_C_F0477_v1.md#relations) with the same argument for arbitrary affiliated matrices.

If a fixed-shape affine \(D_j\) converges coefficientwise to a full \(D\), meaning invertible over \(\mathbb F\), then it is eventually full by [C963](Yin_C_A0963_v1.md#testing-a-scalar-expression).
Both evaluations have invertible quotient classes by (1) and [C964, (2)](Yin_C_A0964_v1.md#pointwise-tests-and-graphs).
The latter applies also to the constant sequence.
Thus for convergent constant rows \(a_j\) and columns \(b_j\) the expression
\[
                          h_j=a_j D_j^{-1} b_j                     \tag{5}
\]
is defined over \(\mathbb F\) eventually and in both quotients, in the latter case with the indicated relative inverse representatives.
At the limiting coefficients, expressions with full denominators have their ordinary evaluations in (1).

If \(h_j=0\) in \(\mathbb F\) for all these indices, both quotient outputs of (5) are zero.
Indeed the polynomial border
\[
                            \begin{pmatrix}D_j&b_j\\a_j&0\end{pmatrix}
\]
has free rank equal to the size of \(D_j\).
This is an upper bound after every substitution by [inner-rank factorization](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
Over either quotient, elimination by triangular invertibles gives diagonal blocks \(D_j,-h_j\), with \(h_j\) here the quotient evaluation.
Multiplication by an invertible in the quotient preserves ranks up to \(o(1)\), since one can multiply back and the two errors have rank \(o(1)\).
The pivot already has rank tending to its size, proving the assertion.
If instead the limiting \(h=aD^{-1}b\) is nonzero in \(\mathbb F\), the limiting border is itself full.
Both quotient outputs are therefore units by the same elimination.

### A scale for every scalar expression

Call a representation (5) regular here when its coefficients converge and the limiting denominator is full.
The limiting output may be zero.
Finite sums and products of regular representations are regular.
Use block sums for sums.
For a product use the upper right inverse block of
\[
                         \begin{pmatrix}
                             D_1&-b_1 a_2\\0&D_2
                         \end{pmatrix}
\]
between \(a_1\) and \(b_2\), with the sequence index suppressed.
The formulas apply both in the free field and in the two quotients.
If the limiting output is nonzero over \(\mathbb F\), the inverse is regular by the negative of the bottom right inverse block of the border above.
In that case taking the scalar relative inverse on representatives gives the same inverse class because the class is a unit.
These operations include multiplication by any converging scalar sequence.
The original letter \(x_i\) is the upper right block of the inverse of the unit triangular matrix with upper right entry \(-x_i\).

We claim that after passing to a further subsequence, any scalar template in (4) has one of the following descriptions common to the free expressions and both quotient evaluations.

- It is zero over \(\mathbb F\) at each index and has zero class on both sides.
- It is a positive scalar sequence \(\lambda_j\) times a regular representation with **nonzero** limiting free output.
  The two quotient classes are then invertible, irrespective of how fast \(\lambda_j\) grows or tends to zero.

Indeed for any regular representation pass to a subsequence of identically zero free outputs or of nonzero free outputs at all indices.
The first case was proved above.
In the second, [C963](Yin_C_A0963_v1.md#decision-reviewed-free-normalization) extracts a positive scalar and a regular representation with nonzero limiting free output.
Its identities over arbitrary algebras with the original denominator invertible give the very same representation in each quotient.
More explicitly, on sequence classes the repeated denominator and both constant changes of coordinates are invertible, even if the norms of the changes diverge.
The output identity follows from their exact block multiplications before taking the quotient, using inverses in the quotient.
Every nonzero scalar sequence with no zero entries is also a unit there.

For arbitrary complex scalar sequences first separate zero terms, and factor out the modulus and take a converging subsequence of phases.
For a sum of two nonzero descriptions, factor out the larger of the two scales at each index and pass to converging subsequences of the two bounded ratios.
This gives a regular representation after division by the larger scale, to which the preceding normalization applies even in case of cancellation.
Products use the product scale, and taking a scalar inverse uses the reciprocal scale and the regular border inverse.
Zero terms, including their relative inverses, have zero class.
This proves the claim by induction from the letters and scalars.
All choices work for finite lists by successively taking subsequences.
Every later finite computation may further restrict the subsequence, since all equalities and limits persist.

### From systems to images

The class of the orthogonal projection onto the image of a matrix \(A_j\) generates exactly the image over the quotient.
Indeed \(A_j A_j^\dagger\) and \(A_j\) generate the same image by multiplication in both directions.
Likewise \(I-A_j^\dagger A_j\) gives the kernel there because it fixes each column annihilated by \(A_j\) in the quotient.
A retained coordinate image of such a kernel is again an image of a matrix.
Thus (4) is computed in the quotient by its actual projected submodule at the indices.
If two submodules so obtained are equal in the quotient, their orthogonal projections have the same class.
For selfadjoint idempotents \(P,Q\) with equal images we have \(PQ=Q\) and \(QP=P\), so taking adjoints gives equality.

By the scalar assertion perform ordinary row and column elimination on \([B_j\ C_j]\) with the same pivot choices over the free field and both quotients.
If all entries are zero in the first case of the assertion, the remaining matrix is zero in both quotients.
Otherwise choose an entry in the second case, invert it and eliminate its row and column.
All new entries and the entries in the change of coordinates are scalar templates, with a bounded number of operations for the fixed dimensions.
In particular a basis of the kernel over the free field, obtained from the free coordinates in diagonal form, gives generating columns for the kernel over both quotients.
Projecting to the retained coordinates now expresses the desired submodule on each side as the image of a common matrix of scalar templates.

### A graph with regular entries

Treat the columns of such an image matrix in order.
Discard a column of zero classes.
In a nonzero column, among its nonzero expressions choose one with largest scale \(\lambda_j\), passing to a subsequence with the same pivot location and converging ratios of all its other scales to that scale.
Divide the column on the **right** by the pivot.
Each new entry has a regular representation, by multiplication with the inverse of the regular factor of the pivot and a converging scalar ratio.
A zero class can be represented by the constant zero.
Take the pivot entry to be exactly the identity.
Use this column to eliminate its pivot row in all later columns by right column operations, leaving earlier columns fixed.
For each elimination use the original scalar templates with their scalar relative inverses, retaining the regular representations as equal descriptions of the divided columns in the quotients.
All remaining entries therefore still have fixed scalar templates.
No matrix inversion operation needs to be added to the template at this step.

At the end, after one common reordering of the rows, the pivot rows in the selected columns form a lower unit triangular matrix in each quotient, with regular representatives for all entries.
Its inverse is a polynomial in the strictly lower part.
Multiplying on the right by that inverse yields a column matrix
\[
                                      \binom{I}{T_j}
\]
in both quotients with every entry of \(T_j\) regular.
The cases of no pivot rows or no remaining rows give the zero or full submodule.
By block sums of the individual representations we may write
\(T_j=U_j D_j^{-1} V_j\) with converging coefficients and full limiting denominator.
Use \(U_j D_j^\dagger V_j\) on each actual tuple, with the respective evaluated \(D_j\).
Its graph has in the quotient the same projection class as the original submodule by the image argument.

Apply [C964, (4)](Yin_C_A0964_v1.md#an-affine-denominator) to these representatives.
The limiting denominators evaluated at \(X\) are invertible by (1).
The projections of the graphs therefore converge jointly in star moments to the indicated graph projections at \(X\).
The original projections differ from these representatives by rank \(o(1)\), hence by trace Hilbert space norm \(o(1)\) since their norms are bounded.
All comparisons hold for a finite list.
On the constant sequence \(X\), add the fixed limiting graphs themselves to the list in C964.
The joint moment convergence now gives convergence in trace Hilbert space norm by expanding the squared norms of the differences.
This proves both conclusions for (4).
Sequential precompactness at fixed templates follows by taking the constant sequence on both sides.
The trace Hilbert space is complete and every limit in the closure is identified by the same subsequence argument.

### The affine comparison

Apply (4) to the graph equations for an arbitrary sequence of affine \(L_j\) of fixed shape.
By the graph input block formula, \(r(L_j(X_j))\) and \(r(L_j(X))\) converge to the same value along the extracted subsequence.
If (3) failed one could choose a subsequence and pencils with absolute differences bounded below by a positive constant, contradicting this assertion.
This proves (3) and hence the uniform comparisons in C958 on the indicated alphabet.
For selfadjoint inputs the alphabet already supplies its adjoints.
For unitary inputs an adjoint letter can be included by introducing the variable \(y\) solving \(x_i y=z\) for each application to an intermediate vector \(z\).
The number of auxiliary coordinates remains bounded at fixed shape, so the projected solution comparisons give the enlarged affine tests and then all the fixed templates in C958.
The bounded moment assertion is [C964](Yin_C_A0964_v1.md#pointwise-tests-and-graphs).

## Current assessment

[Selected decision](#decision-reviewed-free-uniformity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:34 |
| status | open |
| reason | Test uniformity at an arbitrary affiliated realization carrying the full free field, allowing unbounded coefficient growth and unbounded approximants. Identify possible limiting submodules as well as comparison of the trace coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pointwise to uniform affine comparison, relative inverses on the indicated alphabets and rational limiting submodules in trace Hilbert space and joint star moments. |
| argument | [Argument](#argument) | Two rank quotients, scalar normalization and cancellation, finite elimination and a common graph chart, followed by joint moment convergence and the uniform comparison. |
| dependency | [C963](Yin_C_A0963_v1.md#decision-reviewed-free-normalization) | A regular representation with nonzero limiting output after extracting a scalar, including the precise invertible transformations. |
| dependency | [C964](Yin_C_A0964_v1.md#pointwise-tests-and-graphs) | Full limiting pencils give invertible quotient classes. Equation (4) there gives joint graph convergence for regular representations. |
| dependency | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Inner-rank factorization bounds the rank of the scalar zero border at arbitrary substitutions. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Consequences of the uniform affine comparison for systems, adjoints on the specified alphabets and fixed templates. |
| support | [C_F0477](Yin_C_F0477_v1.md#relations) | Quotient by small ranks, here applied to moving coefficients and arbitrary affiliated inputs with the ring steps included. |

### Decision reviewed-free-uniformity

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:39 |
| status | proved |
| reason | Scalar representatives are zero or units modulo vanishing rank after extraction. Pivoting at a largest scale produces a common graph with a regular denominator, so its two tracial evaluations have the same limits even when the coefficients diverge. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pointwise to uniform affine comparison, relative inverses on the indicated alphabets and rational limiting submodules in trace Hilbert space and joint star moments. |
| argument | [Argument](#argument) | Two rank quotients, scalar normalization and cancellation, finite elimination and a common graph chart, followed by joint moment convergence and the uniform comparison. |
| dependency | [C963](Yin_C_A0963_v1.md#decision-reviewed-free-normalization) | A regular representation with nonzero limiting output after extracting a scalar, including the precise invertible transformations. |
| dependency | [C964](Yin_C_A0964_v1.md#pointwise-tests-and-graphs) | Full limiting pencils give invertible quotient classes. Equation (4) there gives joint graph convergence for regular representations. |
| dependency | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Inner-rank factorization bounds the rank of the scalar zero border at arbitrary substitutions. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Consequences of the uniform affine comparison for systems, adjoints on the specified alphabets and fixed templates. |
| support | [C_F0477](Yin_C_F0477_v1.md#relations) | Quotient by small ranks, here applied to moving coefficients and arbitrary affiliated inputs with the ring steps included. |
| review | [R923](../audits/reviews/Yin_R_A0923_v1.md#finding) | Both quotients, cancellation and inverse cases, common elimination, rational projection limits, tracial compactness and the alphabet restrictions. |

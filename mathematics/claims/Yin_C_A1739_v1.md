---
author: Yin
---

# Bounding the number of noninvertible blocks by word length over a free group

A long linearization over a free group can introduce many blocks.
Their number alone gives little information about small singular values, since the blocks that are invertible over the group algebra have bounded inverses on the Hilbert space.
We bound the number of remaining diagonal blocks by twice the sum of the row lengths of the original matrix.
The bound counts blocks after arbitrary stabilization and changes of bases over the group algebra.

I obtained the bound on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For positive words a single degree parameter suffices.
To count both signs of a free generator at unit degree cost, I substitute two-by-two matrices with a shear depending on the parameter.
The essential step is to show that a zero contribution to the degree forces an inverse over the original group algebra.

## Statement

Let \(\Gamma\) be free on \(x_1,\ldots,x_d\), \(1\le d<\infty\), and \(P\) a square matrix over \(\mathbb C\Gamma\) of size \(r\ge1\) invertible over the free field on these variables.
This is equivalent to injectivity in the regular representation, as recalled below.
Use reduced word length and any bounds \(D_a\ge0\) on the lengths of words in row \(a\).
Suppose \(P\oplus I\), allowing any finite identity summand including none, is carried by invertible matrices over \(\mathbb C\Gamma\) on the two sides to a block upper triangular matrix with square diagonal blocks \(L_j\).
Then
\[
          \#\{j:L_j\text{ is not invertible over }\mathbb C\Gamma\}
                                  \le 2\sum_{a=1}^r D_a .                    \tag{1}
\]
The column version also holds.

For \(P\) over the positive free algebra \(\mathbb C\langle x_1,\ldots,x_d\rangle\), require the changes and their inverses over this algebra.
Then the number of blocks not invertible over the positive free algebra is at most \(\sum_a D_a\), with the same column version.

More precisely, in each case there is a nonnegative integer on the square matrices invertible over the free field.
It is additive on products of equal size and on block upper triangular matrices with square diagonal blocks.
It is zero exactly on matrices invertible over the indicated algebra and has the respective upper bound just given.
For the positive algebra use the word lengths before adjoining inverses.
The column versions of the counting assertions do not require the integer to be invariant under taking adjoints.

## Argument

### Substitutions and the polynomial index

Use the [free-field and substitution results of C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
The regular generators realize the free field inside the affiliated ring, and ranks of rational matrices cannot increase under a finite matrix substitution with all required pivots invertible.
Finite matrix ranks are divided by the size of the substitution.
Thus a rational identity over the free field holds at each such substitution.
Conversely a square matrix failing to be invertible over the free field cannot have an invertible finite substitution.
A full square matrix \(Q\) over either algebra has an invertible substitution by complex matrices \(X_i\) of some common size, with all \(X_i\) invertible.
Indeed take an affine border with invertible pivot as in C833.
It is full, so has an invertible matrix substitution by the affine criterion there.
The generators may simultaneously be taken invertible by perturbation.
The pivot for the word chains is then invertible, giving the assertion by elimination.
The free-field rank agrees with regular rank also on Laurent words by elimination over the realized division ring.
In this argument singularity of a square matrix over a division ring is detected by its failure to have full rank, and elementary elimination preserves affiliated rank.

Let \(D\) be a division ring, \(t\) central, and \(M\) a square polynomial matrix of size \(l\) over \(D[t]\) with \(M(0)\) invertible.
On columns of polynomials it is injective by considering the lowest nonzero coefficient.
Use the integer
\[
             b(M)=\dim_D \big(D[t]^l/M D[t]^l\big)                           \tag{2}
\]
in right vector space dimension.
If row \(a\) has degree at most \(k_a\) with nonnegative integral bounds, then \(b(M)\le\sum k_a\).
Indeed columns of degree through \(N\) map injectively into columns of respective degrees through \(N+k_a\).
Their codimension in this finite space is \(\sum k_a\).
The images of the latter spaces in the quotient exhaust it as \(N\) increases.
In particular \(b(M)=0\) is equivalent to invertibility over \(D[t]\), since the bijective right module map then has a right module inverse.

For a product \(M_1M_2\) take the intermediate submodule \(M_1D[t]^l\).
Injectivity of \(M_1\) gives additivity.
For two upper triangular blocks, projection to the last output modulo the last diagonal image gives a surjection on cokernels.
Its kernel is the first cokernel, by subtracting an image to kill the last output and using injectivity of the last diagonal map.
Induction gives the assertion for several blocks.

### Positive words

Use the free field for \(D\) and substitute \(x_i\mapsto(1+t)x_i\).
This gives a matrix \(M\) to which (2) applies with the desired degree bound.
An inverse over the positive algebra gives a polynomial inverse by substitution.
Conversely if \(b(M)=0\), use \(z=1+t\) as the new central variable.
At \(z=0\) the matrix has an invertible complex constant term, since its polynomial inverse over the free field is still defined there.
Expanding a right inverse in powers of \(z\) determines the coefficients successively by multiplication, addition and the inverse of this constant matrix.
Thus all coefficients of the polynomial inverse belong to the positive algebra.
Evaluating at \(z=1\) gives the desired two-sided inverse.

### Both signs of each letter

For \(D\) now use the complex free field on the \(8d\) entries of two-by-two matrices \(B_i,C_i\), all independent free variables.
Both families consist of invertible matrices over \(D\), by their identity substitutions.
Substitute
\[
              x_i\longmapsto B_i
                 \begin{pmatrix}1&t\\0&1\end{pmatrix} C_i .                    \tag{3}
\]
This is a homomorphism of the group algebra into two-by-two matrices over \(D[t]\).
The inverse letter also has degree at most one.
Write \(M(t)\) for the resulting matrix for any full square \(Q\) over \(\mathbb C\Gamma\).
Then \(M(0)\) is invertible over \(D\).
Indeed in a finite substitution take \(B_i\) to be the block identity and \(C_i=\operatorname{diag}(X_i,X_i)\) for an invertible substitution of \(Q\) as above.
Use the rational rank bound, with the inversions of \(B_i,C_i\) allowed.
Thus (2) applies and the degree bound is twice the original sum, since each row becomes two.

An inverse over the group algebra again gives a polynomial inverse.
Suppose conversely that \(b(M)=0\).
The polynomial inverse has some fixed finite degree \(l_0\).
Its coefficients are rational expressions obtained recursively from the coefficients of \(M\) and \(M(0)^{-1}\).
All pivots in this description are among \(B_i,C_i,M(0)\), using matrix inversions.
The two inverse identities, coefficient by coefficient, therefore hold in **every** finite matrix substitution for these block variables where the pivots are invertible.
This uses the rational substitution bound above on each zero difference.
In particular this assertion does not require the substituted \(B_i,C_i\) to have invertible individual entries.

### Following a sequence of shears

For an invertible block \(a\) let \(E_{12}(a)\) denote the two-by-two identity with upper off-diagonal entry \(a\), and use \(E_{21}\) for the other position.
Take arbitrary invertible two-by-two block matrices \(U_i\) over complex \(k\)-square matrices for which \(Q(U)\) is invertible.
The preceding identities give invertibility of \(Q\) after replacing
\[
             U_i\longmapsto U_i E_{12}(a_i)
\]
for arbitrary invertible \(k\)-square matrices \(a_i\).
Indeed take \(D_i=\operatorname{diag}(a_i,I)\), \(B_i=U_i D_i,\ C_i=D_i^{-1}\) and evaluate at \(t=1\).
For \(E_{21}\) conjugate the shear by the permutation interchanging the two positions, absorbing the permutation into \(B_i,C_i\).

Moreover the new inverse is given by a fixed polynomial expression in the old \(Q(U)^{-1}\), \(U_i^{\pm1}\), \(a_i^{\pm1}\) and the constant block operations.
This follows from the indicated recursion through degree \(l_0\), since \(M(0)=Q(U)\) and the inverses of \(B_i,C_i\) are given explicitly.
The expression works in all sizes.

Choose an invertible finite tuple \(X_i\) of size \(p\) such that both \(Q(X)\) and \(Q((X_i^{-1})_i)\) are invertible.
Indeed the first condition holds on a nonempty Zariski open subset of the invertible tuples by the earlier existence statement.
Inversion carries it to another such open set, and the two intersect since the invertible tuples are open in affine space and irreducible.
Start at \(U_i=\operatorname{diag}(X_i,X_i^{-1})\), with arbitrary common identity amplification of size \(q\).
The initial \(Q(U)\) has a constant inverse, up to that amplification and ordering.

For any invertible \(a\) we have
\[
  \operatorname{diag}(a,a^{-1})
             = E_{12}(a)E_{21}(-a^{-1})E_{12}(a)
                         E_{12}(-I)E_{21}(I)E_{12}(-I) .
\]
This follows by direct multiplication and uses both-sided inverses only.
Use the formula first to multiply by \(U_i^{-1}\) on the right, and then to reach
\[
                \operatorname{diag}(I_p\otimes Y_i,\ I_p\otimes Y_i^{-1})
\]
for any invertible \(q\)-square tuple \(Y_i\).
All shear entries are invertible.
The successive formulas give the inverse of \(Q\) at this last tuple by a matrix of fixed Laurent polynomials in the \(Y_i\), with constant matrix coordinates and with no dependence on \(q\).
Indeed each intermediate tuple and its inverse are such matrices by multiplication of the elementary factors, and the assertion for \(Q^{-1}\) follows at each step from the recursion.
Taking the first diagonal block and one \(p\)-coordinate supplies a single Laurent matrix \(R\) with
\[
                    R(Y)Q(Y)=Q(Y)R(Y)=I
\]
for every finite invertible tuple, since the final evaluation is block diagonal with copies of \(Q(Y)\) and \(Q((Y_i^{-1})_i)\).

Such identities hold in \(\mathbb C\Gamma\).
For each finite word ball extend the partial left multiplications of the generators within the ball to permutations on it by matching the two complements.
Every reduced word up to the radius acts on the identity basis vector by sending it to the distinct corresponding basis vector, since every suffix lies in the ball.
Testing the differences on a sufficiently large ball proves both identities in the group algebra.
This proves the zero criterion.

### Counting the blocks

In both cases apply (2) to the indicated substitution.
An invertible change over the original algebra has zero contribution, and stabilization adds zero.
Every square diagonal block is full over the free field by triangularity and fullness of the entire matrix.
Additivity and the zero criteria now bound the number in question by the index of the original matrix.
For columns take the transpose combined with word reversal, a linear anti-isomorphism preserving both algebras and length.
Fullness is preserved since a full matrix has an invertible finite substitution, which transposes to one for the reversed matrix at the transposed generators, still invertible.
Reverse the block order to recover an upper triangular form.
This proves the column bounds.

## Current assessment

[Selected decision](#decision-reviewed-word-index)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:37 |
| status | open |
| reason | The two zero criteria, specialization and stabilized count await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Additive integer detecting algebraic invertibility and row and column length bounds for the number of noninvertible blocks, for positive and Laurent words. |
| argument | [Argument](#argument) | Polynomial cokernel dimension, scalar dilation or a two-by-two shear, transfer of a polynomial inverse through finite substitutions and recovery on word balls. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free-field realization and finite substitutions, including rational rank comparison with specified invertible matrix pivots, as in its free ranks and substitutions section. |

### Decision reviewed-word-index

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:41 |
| status | proved |
| reason | I accept both index constructions. The uniform polynomial inverse at the shear transfers to every admissible finite tuple by the matrix pivot comparison. The resulting Laurent identities on finite balls certify the inverse in the original group algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Additive integer detecting algebraic invertibility and row and column length bounds for the number of noninvertible blocks, for positive and Laurent words. |
| argument | [Argument](#argument) | Polynomial cokernel dimension, scalar dilation or a two-by-two shear, transfer of a polynomial inverse through finite substitutions and recovery on word balls. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free-field realization and finite substitutions, including rational rank comparison with specified invertible matrix pivots, as in its free ranks and substitutions section. |
| review | [R1699](../audits/reviews/Yin_R_A1699_v1.md#finding) | Independent review of the algebraic bounds, both directions of the zero tests, specialization at finite tuples, stabilized counts and both length conventions. |

---
author: Yin
---

# Sharp exponents in terms of rank and word length over a free group

The positive singular mass near zero of a matrix over a complex free group algebra has a power bound in terms of just two integers.
The first is its regular rank and the second is the maximum reduced word length of a group element in its support.
The number of letters and the number of terms do not enter the exponent.
A matrix on one infinite cyclic group already requires this exponent.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The [linear matrix inequalities](Yin_C_A1737_v1.md#statement) give linear small singular mass on the strict diagonal blocks of a free pencil by [C1738](Yin_C_A1738_v1.md#statement).
The [word length bound for stabilization](Yin_C_A1739_v1.md#statement) controls how many such bounds one has to combine.

## Statement

Let \(\Gamma\) be free with specified basis, and \(P\) a finite rectangular matrix over \(\mathbb C\Gamma\).
Use the regular representation, the group trace summed on matrix diagonals, and
\[
       r=\mathrm t\,\mathbf 1_{(0,\infty)}(|P|),\qquad
       b_P(s)=\mathrm t\,\mathbf 1_{(0,s]}(|P|).
\]
Assume \(r>0\) and reduced word length at most \(D\) in the support, with \(D\ge1\) integral.
Then \(r\) is integral and there is a constant \(C_P\) such that, for \(0<s\le1\),
\[
                         b_P(s)\le C_P s^{1/(2rD)}.                         \tag{1}
\]
If all words use only positive basis letters, allowing the empty word, then
\[
                         b_P(s)\le C_P s^{1/(rD)}.                          \tag{2}
\]
Both exponents are best possible for every \(r,D\), even for injective integral square matrices in one generator.
In particular the lower bounds for the Novikov–Shubin exponent in the convention \(\liminf_{s\downarrow0}\log b_P(s)/\log s\) are sharp, allowing infinite exponent at a gap.
The estimates also give finite negative moments on the support at every positive order below the displayed exponent.

More precisely take any \(r\)-square submatrix \(Q\) of full rank.
Such a submatrix always exists.
In (1) one can replace \(rD\) by the smaller of the sums of the row and column lengths of \(Q\), with length the maximum over the words in that row or column.
One can also first multiply its rows and columns by arbitrary group elements and take these sums for the resulting matrix.
In (2) use this improvement when the resulting matrix still uses only positive words.
If the sum used is zero, \(P\) has a gap above zero.
The constant may depend on the choices.
There is no uniformity in the coefficients in this statement.

## Argument

### Passing to a full submatrix

Use only the finitely many basis letters involved, with the trivial case of a constant matrix immediate by finite-dimensional singular value decomposition.
Passing to the subgroup on those letters preserves the trace law by coset decomposition.
By the [free-field realization in C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) the division closure is a division ring, and elimination over it gives the regular rank of \(P\).
Indeed the invertible operations in the affiliated algebra preserve rank and the resulting diagonal form counts the nonzero pivots.
This proves integrality and gives a full \(r\)-square submatrix by ordinary pivot selection over a division ring.

For a bounded matrix \(Y\) write \(N_{>s}(Y)\) for its high singular mass \(\mathrm t\,\mathbf1_{(s,\infty)}(|Y|)\).
It equals the largest dimension of a closed right invariant subspace of the input on which every nonzero vector satisfies \(\|Yx\|>s\|x\|\).
Here invariance refers to the right regular action, so the subspace projection lies in the matrix von Neumann algebra.
The spectral subspace above \(s\) qualifies.
On any such subspace projection to that spectral subspace is injective, so polar decomposition gives the upper bound.
It follows by inclusion at the input and contraction at the output that \(N_{>s}(P)\ge N_{>s}(Q)\).
Since their ranks are the same,
\[
                               b_P(s)\le b_Q(s).                           \tag{3}
\]
Row and column translations are unitary changes and preserve this bound.

### Linearization and strict blocks

Work with the resulting \(Q\), writing \(\mathcal A\) for the group algebra in the general case and the positive free algebra in the positive case.
There is an affine pencil \(L=A_0+\sum_{i=1}^d A_i x_i\) with \(Q\oplus I\) obtained from it by two-sided invertible changes over \(\mathcal A\).
As in [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions), take chains for individual words acting on input coordinates, introducing one variable per letter applied from the right end of the word.
For a positive letter use \(y-x_i z=0\) for new variable \(y\) and previous value \(z\).
For a negative letter use \(x_i y-z=0\), only in the group algebra case.
Form the output rows by summing the last values with their given coefficients and including constants directly.
The auxiliary pivot is triangular with invertible diagonal over \(\mathcal A\).
Eliminating it and changing that pivot to the identity proves the assertion.
All these operations and their inverses act boundedly in the regular representation.
In particular \(L\) is injective.

For the coefficient tuple including the constant index zero there is no subspace \(W\) for which \(\dim\sum_i A_i W<\dim W\).
Such a subspace would contradict injectivity by the regular dimensions on the input and output.
Choose a nonzero subspace of minimum dimension attaining equality, which exists since the whole input does.
Use it and its joint image as the first block.
In the quotient every subspace still has joint image dimension at least its dimension, by applying the inequality to its preimage and subtracting the first equality.
Iterate and use orthogonal increments.
We obtain a block upper triangular form with square diagonal pencils \(L_j\), each with the strict inequality on nonzero proper subspaces and equality at the whole input.
This uses only complex invertible changes of bases.

Each \(L_j\) is injective with
\[
                             b_{L_j}(s)\le C_j s.                          \tag{4}
\]
Indeed [C1737](Yin_C_A1737_v1.md#statement) supplies the weights with positive definite sum for the strict tuple.
Apply the one-block free assertion of [C1738](Yin_C_A1738_v1.md#the-free-group).
For the constant term adjoin a new free generator \(x_0\) and multiply the pencil on the right by \(x_0\).
The tuple \(x_0,x_1x_0,\ldots,x_dx_0\) is a free basis by the inverse change of generators.
Adjoining the generator and multiplying by it preserve the singular law.

### Counting only the blocks that can approach zero

Let \(h\) be the number of these diagonal blocks without an inverse over \(\mathcal A\).
With \(B\) the smaller of the two length sums in the statement, [C1739](Yin_C_A1739_v1.md#statement) gives \(h\le2B\) in the group algebra case and \(h\le B\) in the positive case.
Here \(Q\) and its stabilization satisfy exactly the required invertibility over the free field, and all changes and their inverses lie in the stated algebra.
The other diagonal blocks have bounded inverses.

When \(h=0\) the triangular form is boundedly invertible, giving a gap for \(Q\) and then for \(P\) by (3).
Otherwise for \(0<t\le1\) keep the entire inputs on the invertible blocks and the spectral subspace of \(|L_j|\) above \(t\) on each of the \(h\) remaining blocks.
By (4) the total discarded dimension is at most \(C t\).
On the retained direct sum the triangular pencil is bounded below by \(c t^h\) for some \(c>0\).
Indeed estimate the components from the last to the first, each time multiplying the bound for the output and later components by a fixed constant on the invertible blocks and by at most \(1/t\) for the diagonal inverse on the other retained components.
There are only finitely many components and the off-diagonal entries are bounded.

Transporting this subspace through the changes of bases and the elimination gives the same conclusion for \(Q\oplus I\) with a different positive \(c\), by bounded inverses and preservation of dimension under the changes.
By the high singular mass comparison this gives \(b_Q(ct^h/2)\le C t\).
Thus the exponent \(1/h\) works, which proves all the upper bounds by (3) and enlargement of constants on any remaining interval.
Integration of \(s^{-\alpha-1}b_P(s)\) from zero to one gives the negative moment conclusion for the indicated orders \(\alpha\).

### Sharpness

Let \(x\) generate an infinite cyclic group and let \(J_r\) have ones on the superdiagonal and zeros elsewhere.
Take
\[
                        P=p(x)I_r+J_r,\qquad
       p(x)=x^{-D}(1-x)^{2D}\quad\text{or}\quad p(x)=(1-x)^D
\]
for (1) or (2) respectively.
The lengths are at most \(D\) and the coefficients are integral.
On the Fourier circle the determinant is \(p(x)^r\), nonzero except at one, so the operator is injective.
Near one the first \(r-1\) singular values in decreasing order stay bounded above and below by positive constants by continuity at \(J_r\).
For \(r=1\) the list is empty.
Hence the last singular value is comparable to \(|p(x)|^r\) there.
Away from a neighborhood of one all singular values are bounded below.
Haar length of the sublevel set of this last value is comparable for small \(s\) to \(s^{1/(2rD)}\) or \(s^{1/(rD)}\), respectively.
This proves sharpness.

## Current assessment

[Selected decision](#decision-reviewed-sharp-exponents)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:38 |
| status | open |
| reason | The quantitative exponent, refined length bound and sharpness await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal positive singular mass exponents for rectangular free group matrices in reduced and positive word length, including the refined length sums and moments. |
| argument | [Argument](#argument) | Full submatrix comparison, strict blocks of a linearization, counting only possible singular contributions and the cyclic Jordan examples. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure, regular rank and affine borders for words of both signs. |
| dependency | [C1737](Yin_C_A1737_v1.md#decision-reviewed-deficiency-test) | Strict square blocks have weights with positive definite sum. |
| dependency | [C1738](Yin_C_A1738_v1.md#decision-reviewed-matrix-paths) | Linear singular bound for the one-block free pencil, applied after adjoining one free letter. |
| dependency | [C1739](Yin_C_A1739_v1.md#decision-initial) | Row and column length sums bounding the number of diagonal blocks without an algebraic inverse. |

### Decision reviewed-sharp-exponents

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:41 |
| status | proved |
| reason | I accept the proof. The two independent reviews establish the index bounds and their use on a strict triangular form. A full submatrix retains the total positive mass, and the cyclic examples require the exponents in both length conventions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal positive singular mass exponents for rectangular free group matrices in reduced and positive word length, including the refined length sums and moments. |
| argument | [Argument](#argument) | Full submatrix comparison, strict blocks of a linearization, counting only possible singular contributions and the cyclic Jordan examples. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure, regular rank and affine borders for words of both signs. |
| dependency | [C1737](Yin_C_A1737_v1.md#decision-reviewed-deficiency-test) | Strict square blocks have weights with positive definite sum. |
| dependency | [C1738](Yin_C_A1738_v1.md#decision-reviewed-matrix-paths) | Linear singular bound for the one-block free pencil, applied after adjoining one free letter. |
| dependency | [C1739](Yin_C_A1739_v1.md#decision-reviewed-word-index) | Row and column length sums bounding the number of diagonal blocks without an algebraic inverse. |
| review | [R1700](../audits/reviews/Yin_R_A1700_v1.md#finding) | Independent inspection of the full statement, compression and triangular proofs, length refinements and sharp cyclic examples, using C1739 at the stated interface. |

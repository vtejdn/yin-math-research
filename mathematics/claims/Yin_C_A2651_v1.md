---
author: Yin
---

# The first positive independent determinant measure tests exactly signed trinomials

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an integral scalar determinant at the first positive logarithmic measure has only one possible form after compression.
The other equality case in [C2649](Yin_C_A2649_v1.md#statement) is impossible for a real matrix.
The resulting test is the same one as in the graph criterion of [C2644](Yin_C_A2644_v1.md#statement).

## Statement

Let \(\Gamma\) be torsion-free.
For integral numerical matrices \(A,P,Q\) of compatible sizes form
\[
  T=A+P\operatorname{diag}(g_i)Q,\qquad
  R(x)=A+P\operatorname{diag}(x_i)Q
\]
where the \(g_i\in\Gamma\) can repeat or equal the identity but all \(x_i\) are independent.
Use left convolution, regular trace summed on matrix diagonals, rank of the closed image in trace dimension and \(\mathcal P\) for the integral of the logarithm with zero omitted.
Put \(\mu=m(1+x+y)\) with logarithmic Mahler measure \(m\).

### A square input

For a square of positive order \(n\), put \(f=\det R\).
If \(f\equiv0\), then \(\operatorname{rk}T\le n-1\).
Otherwise suppose \(m(f)\le\mu\).

* At \(m(f)=0\), either \(T\) has rank at most \(n-1\), or it is injective with \(\mathcal P(T)=j\log2\) for some integer \(j\ge0\).
* The only other possible value is \(m(f)=\mu\).
  Then there are a signed trinomial \(Y=1+\alpha u+\beta v\), \(u,v\in\Gamma,\ \alpha,\beta\in\{1,-1\}\), and an integer \(j\ge0\) such that either \(T\) has rank at most \(n-1\), or
  \[
        \operatorname{rk}T=n-1+\operatorname{rk}Y,\qquad
        \mathcal P(T)=j\log2+\mathcal P(Y)
                                    \quad\text{if \(T\) is injective}. \tag{1}
  \]
  The rank identity in this second alternative holds whether or not \(T\) is injective.

If \(1,u,v\) are not distinct, or if \(\langle u,v\rangle\) has infinite abelianization, then \(Y\) is injective with \(\mathcal P(Y)\ge0\).
Thus the only possible obstruction to the rank alternative with a nonnegative logarithm on injective inputs is a signed trinomial with three distinct labels and finite abelianization of the generated subgroup.

### Submatrices

Now allow rectangular \(T\).
Impose the bound \(m(f)\le\mu\) separately on **each** nonzero determinant polynomial of a square submatrix of \(R\).
For any real \(C\ge0\), the following are equivalent over the fixed group.

1. Every such rectangular input has integer rank and \(\mathcal P(T)\ge-C\).
2. Every signed trinomial \(1+\alpha u+\beta v\) with \(1,u,v\) distinct and \(\langle u,v\rangle\) of finite abelianization is injective with \(\mathcal P(Y)\ge-C\).

The same equivalence holds for individual finiteness together with the respective rank assertions.
With a **strict** bound \(m(f)<\mu\) for all these nonzero minors, integer rank and \(\mathcal P(T)\ge0\) hold unconditionally.

## Argument

### Retaining the rank information

For \(f=0\) use [C2646](Yin_C_A2646_v1.md#statement).
For \(f\ne0\) the gap and coefficient bound in [C2649](Yin_C_A2649_v1.md#argument) give either zero or \(\mu\), with all nonzero coefficients of modulus one.
We use the algebraic steps of [C2648](Yin_C_A2648_v1.md#argument) also when the input is singular, so we specify the rank implications here.

The zero-character linearization in [C2646](Yin_C_A2646_v1.md#linearization-at-a-chosen-coefficient) uses invertible operations and added invertible blocks, preserving nullity.
The numerical choice has determinant of modulus one.
Pass to the diagonal blocks in strongly connected component order.
For any upper triangular block matrix, its nullity is at most the sum of those of its diagonal blocks and at least their maximum.
For two blocks, projection of the kernel onto the second input has image in the second kernel and kernel of the projection equal to the first kernel.
Taking dimensions of the range closure and kernel gives the upper bound.
The first kernel is contained by zero extension, and the second gives a lower bound by applying the first argument to the adjoint in reverse order, since square matrices have the same nullity as their adjoints.
Iteration proves the assertion, including equality when at most one block is singular.

By the [component calculation of C2648](Yin_C_A2648_v1.md#which-blocks-give-the-unit-binomials), a removed binomial block reduces by shears and identity pivots to \(1\pm w\).
An infinite order \(w\) gives injectivity and zero logarithm.
At the identity the minus sign gives nullity one, ending in the first rank alternative.
The plus sign gives logarithm \(\log 2\).
Count the latter by \(j\).
No other finite orders occur.

Apply the compression in [C2645](Yin_C_A2645_v1.md#gauge-and-elimination) to the remaining direct sum, with coefficient modulus \(D=1\).
The graph construction and the scalar projection require no injectivity of the group matrix.
Within each component, the gauge and elimination preserve nullity.
Any further passage to diagonal blocks has the same triangular bounds proved above.
We obtain
\[
                  I+\operatorname{diag}(W_i)S,\qquad
            q(y)=\det(I+\operatorname{diag}(y_i)S).
\]
Here \(S\) is integral by the mixed minor bound with \(D=1\).
The projection argument of [C2648](Yin_C_A2648_v1.md#the-remaining-determinant) shows that the scalar measure is unchanged, there is no remaining unit binomial and the affine dimension equals the order \(d\).
If the original measure is zero then \(d=0\) and there is no remaining kernel or logarithmic cost.
In the positive case \(q\) is irreducible up to units.
Indeed a proper factorization would have two nonconstant factors of positive measure by the zero-measure classification, and hence measure at least \(2\mu\).
The component factorization now leaves just one nonconstant block, since every variable is active.
Consequently if none of the removed cycles gives nullity one, the compressed matrix has precisely the nullity of the original square by the triangular bounds.
At injective inputs the logarithm has changed only by the \(j\log 2\) already accounted for, by C2648.

### The six terms cannot occur

By (2) of C2649 the only positive cases have \(d=2\) or \(3\).
A permutation of variables is achieved by reordering rows up to a sign in the determinant.
To invert a variable and multiply by it, exchange the numerical constant and variable parts of its row.
A sign change in a variable changes the sign of that row's variable part.
These operations together preserve real representability as a determinant with one independent variable per row.
After normalizing the minimum exponent to zero in each active coordinate there is no further monomial shift.

In the six-term case we could therefore realize \(1+x+y+z(x+y+xy)\) up to sign.
The new constant matrix has determinant \(\pm1\), so right multiplication by its inverse would give
\[
                  \det(I+\operatorname{diag}(x,y,z)H)
                              =1+x+y+z(x+y+xy)
\]
for a real matrix \(H=(h_{ij})\).
The principal minors give diagonal \((1,1,0)\) and
\[
               h_{12}h_{21}=1,\qquad
               h_{13}h_{31}=h_{23}h_{32}=-1 .
\]
Thus \(r=h_{12}h_{23}h_{31}\ne0\), the opposite product equals \(1/r\), and
\[
                            1=\det H=2+r+1/r.
\]
This contradicts \(r^2+r+1>0\) for real \(r\).

### Three terms give one scalar

In dimension two, orient the three supported points by variable inversions and permutations to obtain \(1+\alpha x+\beta y\) up to an overall sign, retaining the two signs.
At group inputs an inversion with row exchange is multiplication of that row on the left by its old label inverse, using the new inverse label.
Row permutations and these multiplications preserve singular values.
The numerical constant matrix again has determinant of modulus one.
Right multiplication by its inverse preserves nullity and the full logarithm by [C513](Yin_C_A0513_v1.md#argument).
Thus we have \(I+\operatorname{diag}(u,v)H\), with \(H\) of diagonal \((\alpha,\beta)\) and determinant zero.

Write \(H=a b^{\mathsf T}\) with a numerical column and row since it has rank one.
Eliminate the identity pivots in either order in
\[
             \begin{pmatrix} I_2&\operatorname{diag}(u,v)a\\
                              -b^{\mathsf T}&1\end{pmatrix}.
\]
This gives the compressed matrix on one side and \(Y=1+\alpha u+\beta v\) on the other, preserving nullity and the full logarithm by elementary shears.
This proves (1).

If two labels coincide, after collecting and multiplying by a signed group unit the result is a scalar of modulus one or three, or \(2\pm w\) with \(w\) of infinite order.
In the last case the logarithm is \(\log 2\) by the circle mean and the operator is invertible.
For distinct labels and infinite abelianization of their generated subgroup apply [C2642](Yin_C_A2642_v1.md#statement) with constant term one and two added occurrences.
The abelian rank is at least one.
The positive integer rank of this nonzero scalar is one, and its logarithm is nonnegative.

### The same constant for rectangles

Under test 2, the square argument gives the alternative of a full unit of rank loss or injectivity with logarithm bounded below by \(-C\) for **every** square submatrix.
The required presentation on a submatrix follows by restricting the rows of \(A,P\) and columns of \(A,Q\).
Use the [rectangular rank argument of C2642](Yin_C_A2642_v1.md#rectangular-rank).
The alternative on all square submatrices excludes a submatrix of smallest size with fractional rank.
Then a coordinate square of order the rank is injective, and its positive singular law gives a lower bound for the omitted logarithm of the full rectangle by comparison of singular counts at the same mass.
Rank zero gives zero.
This proves test 1 without multiplying the loss by the number of submatrices.
At a strict cutoff the same argument applies with \(C=0\) without any trinomial hypothesis.

Conversely every trinomial in test 2 is a one by one input with independent determinant \(1+\alpha x+\beta y\) of measure \(\mu\).
Its nonzero rank must equal one under test 1.
The individual version uses the same argument, taking only the finite logarithm of the selected square.
No finiteness statement about singular matrices uses an assumption on the full determinant alone.

## Current assessment

[Selected decision](#decision-reviewed-minimal-trinomial-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:50 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The rank alternative and precise logarithm at the first positive measure, unconditional strict cutoff for all submatrices, and equivalent fixed-group tests. |
| argument | [Argument](#argument) | Nullity through component splitting, exclusion over the reals, row inversions, reduction to a scalar and the minor selection argument. |
| dependency | [C2649](Yin_C_A2649_v1.md#decision-reviewed-minimum-and-equality) | The sharp gap, equality cases, dimensions and coefficient bound. |
| dependency | [C2648](Yin_C_A2648_v1.md#decision-reviewed-exact-mahler-reduction) | Component calculation, cycle logarithms, scalar projection and removal of unit binomials at denominator one. |
| dependency | [C2646](Yin_C_A2646_v1.md#decision-reviewed-exposed-dimension) | Rank bound at zero polynomial and the zero-character linearization. |
| dependency | [C2645](Yin_C_A2645_v1.md#decision-reviewed-cycle-dimension) | The gauge, triangular elimination, exponent restriction and mixed minor bound. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Elementary shears and multiplicativity for the full logarithm. |
| dependency | [C2642](Yin_C_A2642_v1.md#decision-reviewed-single-height-relation) | Single-relation alternative and the rectangular rank and logarithm comparison. |
| support | [C2644](Yin_C_A2644_v1.md#decision-reviewed-two-directions) | The graph test for the same trinomials. |

### Decision reviewed-minimal-trinomial-test

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:54 |
| status | proved |
| reason | The six-term equality case is impossible over the reals. At the sharp cutoff, testing every square submatrix leaves just the stated signed trinomial assertion with no loss in the lower bound. Below the cutoff the rank and sign assertions follow unconditionally. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The rank alternative and precise logarithm at the first positive measure, unconditional strict cutoff for all submatrices, and equivalent fixed-group tests. |
| argument | [Argument](#argument) | Nullity through component splitting, exclusion over the reals, row inversions, reduction to a scalar and the minor selection argument. |
| dependency | [C2649](Yin_C_A2649_v1.md#decision-reviewed-minimum-and-equality) | The sharp gap, equality cases, dimensions and coefficient bound. |
| dependency | [C2648](Yin_C_A2648_v1.md#decision-reviewed-exact-mahler-reduction) | Component calculation, cycle logarithms, scalar projection and removal of unit binomials at denominator one. |
| dependency | [C2646](Yin_C_A2646_v1.md#decision-reviewed-exposed-dimension) | Rank bound at zero polynomial and the zero-character linearization. |
| dependency | [C2645](Yin_C_A2645_v1.md#decision-reviewed-cycle-dimension) | The gauge, triangular elimination, exponent restriction and mixed minor bound. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Elementary shears and multiplicativity for the full logarithm. |
| dependency | [C2642](Yin_C_A2642_v1.md#decision-reviewed-single-height-relation) | Single-relation alternative and the rectangular rank and logarithm comparison. |
| support | [C2644](Yin_C_A2644_v1.md#decision-reviewed-two-directions) | The graph test for the same trinomials. |
| review | [R2633](../audits/reviews/Yin_R_A2633_v1.md#finding) | Independent review of the square and rectangular claims, including singular rank accounting, classification, real minor obstruction, scalar normalization and the direct inputs. |

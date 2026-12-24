---
author: Yin
---

# An ordinary minor and one scalar for two group labels

With two group terms in distinct rows and columns the regular rank can fall below the ordinary generic rank by less than one.
The only possible loss of rank or negative logarithm comes from an ordinary minor with a nonfactorable determinant.
Its four coefficients give the scalar to test, with a specific order of multiplication.
Even a singular scalar gives a lower bound with no subtraction.

I obtained the comparison on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It refines the [projection method of C1767](Yin_C_A1767_v1.md#concentration-of-the-logarithm) at two exceptional entries and applies without a norm restriction.

## Statement

Let \(a,b\) generate a noncyclic subgroup of a torsion-free group \(G\).
Take any rectangular integral matrix \(B(x,y)\) with two additional terms \(c x,d y\), where \(c,d\) are nonzero integers and the two positions are in distinct rows and distinct columns.
Use commuting indeterminates, write \(r\) for the rank over \(\mathbb Q(x,y)\) and fix **any** nonzero minor of order \(r\), with determinant
\[
                 p=A+B_1 x+C y+D xy,\qquad
                 \Delta=AD-B_1 C .                                 \tag{1}
\]
Put \(B=B(a,b)\), \(M=\max(1,\|B\|)\).
Use the left regular norm, rank \(\rho\) and logarithmic integral \(\mathcal P\) omitting zero, with the group trace summed on the diagonal.

One always has \(r-1<\rho(B)\le r\).
If \(\Delta=0\) then
\[
                        \rho(B)=r,\qquad\mathcal P(B)\ge0.           \tag{2}
\]
For \(\Delta\ne0\) either (2) holds or, with \(T=A+B_1 a+C b+D ab\), one has
\[
 \begin{split}
               \rho(B)&=r-1+\rho(T),\\
       \mathcal P(T)&\le\mathcal P(B)
                           \le\mathcal P(T)+2(r-1)\log M.           \tag{3}
 \end{split}
\]
This includes simultaneous negative divergence in (3).
For a square matrix with \(r\) equal to its size and \(\Delta\ne0\), (3) always holds and \(\mathcal P(B)=\mathcal P(T)\) if \(T\) is injective.
When (2) fails, every nonzero minor of order \(r\) gives (3).
The coefficients in (1) are at most \(M^r\) in absolute value if \(\sup_{|x|=|y|=1}\|B(x,y)\|\le M\).
Independently they are bounded by the product of the absolute row sums of the chosen square submatrix, counting each term separately.

## Argument

Place the two special terms at the last two diagonal positions by permutations on the full rectangular array, meaning the intersection of its last two rows and last two columns.
Eliminate the maximal ordinary rank in the block avoiding these rows and columns by ordinary rational operations.
For the remaining array, the top left block is zero, the top right and bottom left blocks are ordinary and the bottom right is a constant matrix plus \(\operatorname{diag}(cx,dy)\).
When eliminating the first ordinary block, this form follows by using the already cleared rows and columns in the pivot steps.

Let the ranks of the remaining top right and bottom left blocks be \(i,j\).
Take \(i+j\) further ordinary pivot directions, leaving zeros and a \((2-j)\)-by-\((2-i)\) block of affine forms.
Indeed one uses the top rows to eliminate in the last two columns and the first columns to eliminate in the last two rows, after ordinary basis changes putting both ordinary blocks into identity and zero form.
Entries between the pivot directions can be cleared by shears.
The remaining block is the constant-plus-diagonal block restricted to the complementary column directions and projected to the complementary row directions.
Every elimination here makes sense also after substitution and adds the same pivot ranks.
If \(i+j>0\), that block has at most one row or at most one column, and vanishes on substitution whenever formally zero.
If \(i=j=0\) it has generic rank two.
This proves \(\rho(B)\le r\).

### Minors with a separated determinant

Call the chosen square submatrix \(F\).
Suppose \(\Delta=0\).
If it involves at most one of the variables, substitution has full rank and nonnegative logarithm by [the circle calculation of C1762](Yin_C_A1762_v1.md#logarithm-of-a-symbol).
In particular its logarithm is the logarithm of the maximum absolute coefficient of its determinant, by the mean formula for a linear factor, since the nonidentity generator has infinite order.

If it contains both terms, apply the above elimination to \(F\).
The remaining top left zero block has both sizes equal to some \(q\).
Generic invertibility requires \(i=j=q\le2\).
Ordinary operations in this calculation multiply the determinant by a nonzero rational factor, say \(k\) in total, so the determinant of the final \((2-q)\)-square block is \(kp\), absorbing permutation signs.
Their cost on full logarithms is \(\log|k|\).
Indeed these are invertible ordinary changes and bounded block shears, with pivots scaled to one.
The latter have zero full logarithm by conjugacy to their inverse.
The [change of metric formula](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) applies for injective squares, even at negative divergence.

For \(q=2\) the final block is empty.
For \(q=1\) its entry is affine, so \(\Delta=0\) means it involves at most one variable.
For \(q=0\) the remaining block has ordinary off-diagonal entries and diagonals \(u+cx,v+dy\).
Here \(\Delta=0\) means the product of the off-diagonal entries is zero.
Thus the block is triangular.
In all cases the diagonal factors are nonzero constants or linear functions of individual infinite-order generators.
They are injective, so the triangular block is injective.
By [bounded triangular factorization](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) and the circle mean, its logarithm is the sum of the logarithms of the respective largest coefficient moduli.
This is the logarithm of the largest coefficient modulus of \(kp\), since the two factors, when both present, have separate variables.
Thus \(F(a,b)\) has rank \(r\) and logarithm at least zero after subtracting \(\log|k|\), by integrality of \(p\).

This proves (2).
Indeed taking submatrices decreases the singular values in decreasing order, by compression on each side.
For clarity, restriction on the output decreases the squared modulus in operator order, and input restriction is the same argument on the adjoint, using equality of the positive counts there.
The trace comparison in operator order follows by intersecting the larger spectral subspace for the smaller operator with the complementary spectral subspace for the larger one.
Here the positive masses of \(F(a,b)\) and \(B\) agree by the upper rank bound, so the comparison applies to the logarithm omitting zero by truncation.

### The two cross minors

Suppose now that \(\Delta\ne0\).
Both special terms occur in \(F\).
Delete the row of \(x\) and the column of \(y\) from \(F\) to obtain the ordinary matrix \(P\).
It has nonzero determinant.
Indeed, writing \(p_x,p_y,p_{xy}\) for the derivatives, \(p p_{xy}-p_x p_y=\Delta\).
Differentiating \(\log p\) formally, meaning taking the \(y\)-derivative of \(p_x/p\), gives
\[
             \Delta=-cd\,p^2
                  (F^{-1})_{j_x i_y}(F^{-1})_{j_y i_x},
\]
where the two terms are at \((i_x,j_x),(i_y,j_y)\).
This follows from the cofactor formula and the derivative of the inverse.
Both cross minors therefore have nonzero determinant.

Permute the rows and columns of the **whole** array to write
\[
       B=\begin{pmatrix}P&U\\ V&Z\end{pmatrix},\qquad
       S= Z-VP^{-1}U .
\]
Use the same operations on the commuting matrix.
Only a distinguished row of \(V\) involves \(a\), and only a distinguished column of \(U\) involves \(b\).
The common corner of these indices in \(S\) is \(T/k\), where \(k=\pm\det P\), since elimination gives the determinant of \(F\) divided by \(k\) in the commuting case and the sole mixed product occurs in the order \(ab\).
Every other entry on that row is affine only in \(a\), every other entry on that column affine only in \(b\).
The rest are ordinary constants.

In the commuting calculation \(S\) has rank one.
If any entry off both distinguished lines were nonzero, its two-by-two minor with the corner would express \(p\) as a product of an affine polynomial in \(x\) and one in \(y\), contrary to \(\Delta\ne0\).
If any entry on a distinguished line other than the corner is nonzero, adjoining its row and column to \(P\) gives a nonzero order \(r\) minor with separated determinant.
Hence (2) follows from the first case.
Otherwise \(S\) has just the one possibly nonzero entry \(T/k\) also upon substitution.
It is nonzero since \(1,a,b,ab\) are distinct by noncyclicity.
The support of this scalar has strictly positive trace.
This proves the rank assertion of (3) and the strict lower bound.

### Cost at a singular corner

Write the factorization
\[
  B=
     \begin{pmatrix}I&0\\ VP^{-1}&I\end{pmatrix}
     \begin{pmatrix}P&0\\0&S\end{pmatrix}
     \begin{pmatrix}I&P^{-1}U\\0&I\end{pmatrix}.
\]
The middle logarithm equals \(\mathcal P(T)+(1-\rho(T))\log|k|\).
By the [metric formula of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric), the right shear adds
\[
           \tfrac12\mathrm t\log(I+K (P^{-1}U)^*P^{-1}U K)
\]
where \(K\) projects onto \(\ker S\) and \(\mathrm t\) denotes the summed trace.
Indeed the kernel of the middle factor lies entirely in that last set of input coordinates and the shear has determinant one.
The left shear adds
\[
           \tfrac12\mathrm t\log(I+L VP^{-1}(VP^{-1})^* L)
                      \qquad (L=p_{\ker S^*})
\]
by applying the calculation to the adjoint, since the right shear preserves the range.
The square metric calculation applies also to rectangular matrices by padding with zeros and extending the changes by identity.

Both corrections are nonnegative.
Removing each projection can only increase the trace logarithm, by moving the outside factor across to its adjoint and using order.
For the first this gives at most
\[
   \tfrac12\mathrm t\log(PP^*+UU^*)-\log|k|
                          \le (r-1)\log M-\log|k|
\]
by [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the row restriction of \(B\).
Use \(P^*P+V^*V\) for the other.
This proves (3), with the equality when both projections vanish.
For a full square of generic full rank, \(S\) has just the one position, giving the last square assertion.
The coefficient bounds follow by taking Fourier coefficients on the scalar torus and bounding the determinant there, or simply expanding it using the absolute row sums.

## Current assessment

[Selected decision](#decision-reviewed-two-terms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:40 |
| status | open |
| reason | The minor alternatives and logarithmic comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An arbitrary nonzero maximal commuting minor controls both the regular rank and the omitted-zero logarithm after evaluating two exceptional terms. |
| argument | [Argument](#argument) | Upper rank by ordinary elimination, separated determinants, cross minors and the costs of both shears at a kernel. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic rank and the mean of a linear factor. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Right and left metric corrections on the complementary supports. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm with separate diagonal factors. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded invertible matrices in a finite tracial algebra. |

### Decision reviewed-two-terms

| Field | Value |
| --- | --- |
| date | 2026-12-24T21:45 |
| status | proved |
| reason | I accept the proof after checking the generic upper rank, both cross minors and the two singular shear costs against R1738. The cross-minor identity is also [Kra99, Proposition 10](../literature/pdf/Kra99--arxiv-v3.pdf#page=11) and is derived here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An arbitrary nonzero maximal commuting minor controls both the regular rank and the omitted-zero logarithm after evaluating two exceptional terms. |
| argument | [Argument](#argument) | Upper rank by ordinary elimination, separated determinants, cross minors and the costs of both shears at a kernel. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic rank and the mean of a linear factor. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Right and left metric corrections on the complementary supports. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithm with separate diagonal factors. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded invertible matrices in a finite tracial algebra. |
| review | [R1738](../audits/reviews/Yin_R_A1738_v1.md#finding) | Independent inspection of the full statement and all proof steps, including the cited metric and determinant inputs. |

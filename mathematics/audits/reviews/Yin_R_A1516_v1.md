---
author: Yin
---
# Ordered submatrices of rank at most three and the sixteen translates

## Finding

At 2026-12-24T03:02 UTC I independently checked the full statement and argument of [C1557 v1 through its initial decision](../../claims/Yin_C_A1557_v1.md#decision-initial).
I was a separate agent outside proof development.
I received the fixed proposal, then inspected its mathematical prerequisites at the uses below, with no development discussion, author defense or earlier finding on this proposal.
All three parts pass at the stated scope.

### Rank and the inverse

The coordinate sum and shift height on \(\Lambda\) separate the two generators, and a nonzero shift moves a nonzero multiple of \(X_0\) to a different coordinate.
Thus C1550 applies, and the two successive heights also suffice for C1555.
Separate common denominators act by units on every selected submatrix, with the first on the left and the second on the right.
The commuting symbol is faithful since the cleared monomials have distinct height pairs.
A nonzero ordinary minor of size one, two or three gives full rank at evaluation by the scalar, two-row and three-row results.

For a maximal affiliated pivot \(B\) of size \(k<3\), a nonzero residual entry \(s\) would give an original bordered submatrix of rank \(k+\rho(s)>k\).
The summed trace gives additivity after elimination and faithfulness gives strictness.
Integrality applies to that original square of size \(k+1\), forcing full rank even though the residual entry need not have ordered form.
For \(k=3\) the rank cap itself forces the residual block to vanish.
The empty pivot covers zero rank, with identity kernel projection and zero range projection and generalized inverse.
The dimension bounds and both coefficient bounds imply the advertised rank cap.

The cleared full square has finite full logarithm, so both \(B\) and its inverse are logarithmically integrable in the sense of C513.
Every initial column block of an affiliated unit is left invertible, hence has injective Gram matrix by polar decomposition.
The scalar Schur inversions of C131 therefore stay in \(D_G\) also for affiliated rational entries.
For \(Z=VBW\) the two Gram matrices dominate the identity, so their inverses are bounded as well as rational.
Multiplication of the proposed inverse gives \(V(V^*V)^{-1}V^*\) and \(W^*(WW^*)^{-1}W\), which are selfadjoint and fix \(V\) on the left and \(W\) on the right respectively.
This verifies the Moore-Penrose identities in the affiliated algebra.
On the positive supports the singular laws are reciprocal with the same trace mass, so the positive logarithm of the inverse controls the negative part for \(Z\).
For Gaussian integer polynomial data, cutting to \(B\) by contractions increases no positive singular value by the product tail bound of C1311 at contraction threshold one.
The rank intervals agree, giving the asserted sign.

### Zero rectangles and the tests

After clearing, a smaller coefficient rank equal to \(n-d\) gives \(d\) zero rows or columns by an invertible change on the corresponding side, including \(d=n\).
The only other deficient case has \(n=3\) and both coefficient ranks three, so C1556 gives \(d=1\) and a two by two zero block.
Clearing factors can be absorbed into the allowed changes.
The complementary rows and columns contribute at most \(2n-p-q\) to rank, proving maximality.

In the HNN lists of C1551, killing \(H\) and setting \(c=X_0^{-1}vX_0\) puts \(c^{-1}v\) in the abelian base.
Conjugation by \(X_0\) then respects each indexed relation as well as the first, and \(X_0,v\) generate the quotient.
This leaves the original groups, finite presentation when required, embeddings and size bounds of C1552 unchanged.
For \(A=LR\) of rank \(h>0\), the two identity pivots preserve nullity and full logarithm in passing to \(I_h+RDL\), whose commuting determinant is one.
Its rank is at least \(\min(h,3)\), yielding the stated nullity bound.
Through \(h=3\) it is injective with finite full logarithm, nonnegative for Gaussian integer data by the integral factorization in C1552.
At \(h=0\) the original matrix is the identity.
Thus the omitted ranks contribute zero nullity and admit the common lower bound zero for the signed tests in every size.
This preserves the individual and uniform implications, including sizes with no retained tests.

### Sources and limits

I found no missing source for the new deductions.
I checked the cited interfaces, including the [logarithmic ring](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [affiliated invertibility](../literature/MSY23/Yin_U004.md#msy23-u004), using the accepted prerequisites at their indicated scopes.
This review covers the reduction of the universal questions and gives no conclusion on the remaining higher ranks or on Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1557_v1.md#statement) | All three parts, including the rank cap, rational entries, arithmetic sign, maximal rectangle and restricted universal tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1557_v1.md#argument) | Entire proof from minors through affiliated inversion, zero rectangles, the quotient and compression. |
| [Finding](#finding) | [C1556](../../claims/Yin_C_A1556_v1.md#decision-reviewed-ordered-three) | Size three rank, zero block, finiteness and sign under the prescribed quotient. |
| [Finding](#finding) | [C1550](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Scalar and size two cases and both rectangular coefficient bounds. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Matrix logarithmic ring and inversion criterion. |
| [Finding](#finding) | [C1555](../../claims/Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | Separate denominator clearing and ordered rational evaluation. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar Gram elimination for inverse entries. |
| [Finding](#finding) | [C1538](../../claims/Yin_C_A1538_v1.md#decision-reviewed-rank-two-tests) | Adjoint closure and rationality of affiliated matrix inverses. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tails for rectangular contractions. |
| [Finding](#finding) | [C1551](../../claims/Yin_C_A1551_v1.md#decision-reviewed-fixed-exponents) | HNN presentation, generators and preservation of finite presentation. |
| [Finding](#finding) | [C1552](../../claims/Yin_C_A1552_v1.md#decision-reviewed-sixteen-translates) | Identity pivots, Gaussian integer factors, test classes, finite presentation and uniform transfer. |

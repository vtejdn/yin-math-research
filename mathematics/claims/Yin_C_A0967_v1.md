---
author: Yin
---

# Rank separation despite uniform comparison and exact smooth measurements

For two tuples near the same free limit the [uniform comparison](Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) may hold even when no simultaneous change of basis has small rank errors.
The separation here is algebraic and does not require bounded condition numbers.
It persists when the tuples have exactly the same recorded values for any prescribed subquadratic number of continuously differentiable real measurements.

## Statement

### A finite bound

Fix \(d\ge2,\ n\ge1\).
Let \(\mathcal T\) be either the space of \(d\) Hermitian matrices of size \(n\), or the space of \(d\) unitary matrices of that size.
Let \(f\) be a \(C^1\) function on a nonempty open subset of \(\mathcal T\) with values in \(\mathbb R^m\).
In every nonempty open part of its domain there are tuples \(X,Y\) with \(f(X)=f(Y)\) satisfying the following bound simultaneously for every nonzero \(S\in M_n(\mathbb C)\).
Write \(k=\operatorname{rank} S,\ r_i=\operatorname{rank}(X_i S-SY_i)\) and \(D_n(l)=l(2n-l)\).
Then
\[
                        \sum_{i=1}^d D_n(r_i)>
                                  (d-1)D_n(k)-m .                   \tag{1}
\]
In particular for **all** invertible \(S\),
\[
             \max_i\frac{\operatorname{rank}(X_i S-SY_i)}n
                        >1-\sqrt{\frac{1+m/n^2}{d}} .              \tag{2}
\]
All ranks in (1) are ordinary complex ranks, without normalization.
The tuples can be taken arbitrarily close in operator norm in each open part.
The measurements have equal values on the two tuples, with no prescribed common value.

### Limits

Let \(n_j\to\infty\), and take uniformly bounded tuples \(Z_j\) of either type in the corresponding sizes with joint star moment limit \(Z\) satisfying the [full affine condition](Yin_C_A0965_v1.md#uniformity-at-a-full-tuple) for the \(d\) letters.
For any \(m_j=o(n_j^2)\) prescribed \(C^1\) real measurements defined on a neighborhood of each \(Z_j\), there are \(X_j,Y_j\) arbitrarily close to \(Z_j\) with the same measurements, satisfying (1) at each index.
The norm errors from \(Z_j\) can be required to tend to zero at any prescribed positive rate.
Thus the two tuples converge to \(Z\) in all the uniform comparisons of [C958](Yin_C_A0958_v1.md#a-uniform-test), with the adjoint letters included.
The infimum over arbitrary invertible \(S\) of the maximum relative defect rank has lower limit at least \(1-1/\sqrt d\).
Even for a sequence \(S_j\) of arbitrary rank, vanishing relative defect ranks force \(\operatorname{rank} S_j/n_j\to0\).

For example one may require exactly the same eigenvalue lists with algebraic multiplicities and the same singular value lists for each of any \(o(n_j)\) prescribed scalar star polynomials, with degrees and coefficients allowed to depend on \(j\).
There exist initial tuples \(Z_j\) with the hypotheses of either type, on some sequence of sizes, including unitary tuples tending to free Haar unitaries.
For \(d=2\) in the Hermitian case, the two letters can equivalently be encoded in one matrix and its adjoint, retaining a positive rank gap for the two defects together.

## Argument

### Counting bad pairs in complex coordinates

First allow arbitrary complex matrices for the two tuples.
Fix the ranks \(k\ge1,r_i\).
The matrices of rank \(l\) have finitely many charts with \(D_n(l)\) complex parameters.
For \(l>0\) choose an invertible \(l\)-square minor, put it first by permutations and write the other two adjacent rectangles arbitrarily.
The remaining corner is their product through the inverse minor by zero Schur complement.
This is a rational parametrization with the stated count, also valid as the singleton zero for \(l=0\).
For \(S\) of rank \(k\) we may use \(D_n(k)-1\) parameters, since simultaneous scaling of \(S\) preserves the ranks of the defects.
Fix a chosen nonzero entry of the invertible minor to one.

For fixed such \(S\) the linear map
\[
                  (A,B)\longmapsto AS-SB
\]
has rank \(D_n(k)\).
Use independent invertible changes of basis on the two spaces to put \(S\) into the form \(\operatorname{diag}(I_k,0)\), conjugating \(A,B\) on their respective sides.
The image consists precisely of the matrices with zero bottom right corner of size \(n-k\).
For each \(i\) introduce a separate output matrix of rank \(r_i\) by the charts above.
Solving \(X_i S-SY_i\) equal to that output uses at most
\(2n^2-D_n(k)\) further parameters.
Indeed choose any nonzero maximal minor of the linear system and solve the corresponding equations for the pivot unknowns by its inverse, keeping the others arbitrary.
Ignoring compatibility of the remaining equations only enlarges the parametrized set.
The coefficients are rational in the chosen entries of \(S\), and there are finitely many charts.

Hence all pairs with some such \(S\) lie in finitely many rational images in complex dimension \(2dn^2\) with parameter counts at most
\[
              2dn^2-(d-1)D_n(k)-1+\sum_i D_n(r_i).
\]
For a violation of (1) this is at most \(2dn^2-m-1\).
All possible ranks form a finite list.

### An equal-value family in real coordinates

The real dimension of \(\mathcal T\) is \(N=dn^2\).
A real basis of its tangent space at any point is complex linearly independent in the ambient space of \(d\) complex matrices.
For Hermitian matrices use the Hermitian real form.
At a unitary \(U\), use \(U\) times the real form of skew-Hermitian matrices.
For example \(A\mapsto U(I+A)(I-A)^{-1}\) on skew-Hermitian \(A\) near zero is a smooth chart with derivative \(2UA\), with inverse given by the inverse Cayley transform.

Choose any small open part and a point where the real differential of \(f\) has largest rank \(q\) on this part.
On a neighborhood in real coordinates this rank is constant, by a nonzero minor when \(q>0\).
Take the \(q\) corresponding output functions as the first coordinates, retaining the remaining independent input coordinates.
This is a local \(C^1\) change of variables by [the implicit function theorem](../audits/literature/dO14/Yin_U001.md#do14-u001), applied to the \(q\) equations with the invertible partial Jacobian.
All other outputs are constant when these first coordinates are fixed locally on a product box, since their derivatives in the remaining directions vanish by the rank bound.
For \(q=0\) the same follows directly on a ball.
Consequently \(f(X)=f(Y)\) holds on a \(C^1\) family of pairs parametrized by a real open set of dimension
\[
                               s=2N-q\ge 2N-m ,
\]
using the same first \(q\) coordinates for the two tuples.
Its tangent columns at the diagonal pair are complex linearly independent, since they are real independent vectors in a real form.

Choose a projection to \(s\) complex entry coordinates on which these columns are still complex linearly independent.
The projected family is Zariski dense in \(\mathbb C^s\).
Indeed if a nonzero polynomial vanishes on the family, take its first nonzero homogeneous part about the selected point of the image.
Along every real line through the parameter point the first-order expansion of the parametrization forces that homogeneous part to vanish on the image of the real differential.
That image is a real form of \(\mathbb C^s\), on which a nonzero complex polynomial cannot vanish identically.
This contradiction uses only differentiability of the parametrization.

Each bad rational image above projects to an algebraically dependent family in those coordinates, since the number of complex parameters is strictly less than \(s\).
For a direct count, for \(s\) rational functions in \(t<s\) variables with a common denominator take their monomials of degree at most \(h\) and clear the denominator to power \(h\).
The resulting polynomials have degree \(O(h)\), in a space of dimension \(O((1+h)^t)\).
There are \(\binom{s+h}{s}\) monomials, giving a nontrivial relation for large \(h\).
The product of one nonzero relation per chart would vanish on the entire projected family if all its pairs were bad.
This is impossible by density.
Taking the small open part of arbitrarily small diameter proves (1).

The function \(D_n\) is increasing on \([0,n]\) and \(D_n(l)=n^2-(n-l)^2\).
Using \(k=n\) in (1) gives (2).
For arbitrary \(k\) we have \(D_n(k)\ge nk\) and \(D_n(r_i)\le2nr_i\), giving the asserted conclusion for vanishing relative defects.

### Prescribed measurements and free limits

Apply the finite result in arbitrarily small neighborhoods of \(Z_j\).
Taking the two norm errors to zero gives the same joint star moment limit by telescoping on bounded tuples.
The desired uniform convergence to \(Z\) follows from [C965](Yin_C_A0965_v1.md#decision-reviewed-free-uniformity), including the use of adjoints in these two cases.
For the spectral measurements, record the real and imaginary parts of the coefficients below the leading term of the characteristic polynomial of each output \(P\), and the real coefficients below the leading term for \(P^*P\).
These give \(3n_j\) smooth real measurements per polynomial.
Their equality gives the indicated eigenvalue and singular value lists.
Each finite problem uses the neighborhood of that index, with no derivative bound on the measurements.

For existence take a sequence of finite quotients of the free group on \(d\) generators in which every nonidentity reduced word of length at most \(j\) remains nonidentity.
Use [the partial permutations in C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) on the ball of reduced words of radius \(j\), completing the partial translations to permutations and taking the resulting finite image.
The quotient sizes tend to infinity since the ball of radius \(\lfloor j/2\rfloor\) injects.
The regular representations give unitary tuples tending in joint star moments to the free Haar tuple \(U\).
Indeed every fixed nonidentity word eventually has zero normalized trace.
The free field condition holds by [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).

To obtain a Hermitian sequence take the sums of these unitaries with their adjoints.
The limit letters \(Z_i=U_i+U_i^*\) still satisfy the full affine test.
For any full affine \(L\) in \(d\) variables use an invertible numerical evaluation \(L(A)\) by C833.
We may perturb the tuple \(A\) so every entry matrix is diagonalizable with simple spectrum, by perturbing the diagonal in an upper triangular form while retaining invertibility of \(L(A)\).
For each diagonal eigenvalue \(z\) choose a nonzero solution of \(w+w^{-1}=z\).
Thus \(A_i=B_i+B_i^{-1}\) for invertible numerical matrices \(B_i\).
The matrix \(L(x_i+x_i^{-1})\) has a polynomial border with invertible pivot at the \(B_i\) and at \(U_i\), using one equation \(x_i y=v\) for each inverse as in C833.
Its border is full by the invertible numerical evaluation at \(B\).
Therefore that border is invertible at the free Haar letters, proving invertibility of the Schur complement \(L(Z)\).

Finally for two Hermitian letters put \(T=X_1+iX_2\) and \(R=Y_1+iY_2\).
The defects of the two original letters are linear combinations of \(TS-SR\) and \(T^*S-SR^*\).
The maximum of the two new ranks is at least half the maximum original rank by subadditivity.
All slope comparisons with the pair of letters \(T,T^*\) are obtained by linear substitution, and conversely.

## Current assessment

[Selected decision](#decision-reviewed-intertwining-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:41 |
| status | open |
| reason | Test whether the strongest fixed-template tracial comparisons can fail to give any simultaneous approximate intertwiner in relative rank, even with arbitrarily small norm changes and exact extra observations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite equal-measurement pairs, simultaneous algebraic gap for all intertwiner ranks, prescribed neighborhoods of full limits, exact spectral lists, existence of Hermitian and unitary examples and single matrix encoding with its adjoint. |
| argument | [Argument](#argument) | Rational charts for ranks and defects, projective parameter for the intertwiner, real equal-value families with complex independent tangents, measurement count and the two free models. |
| dependency | [dO14](../audits/literature/dO14/Yin_U001.md#do14-u001) | Theorem 5, p. 214 for the local real coordinate change at the chosen derivative minor. |
| dependency | [C965](Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) | All uniform comparisons at the two full limit types. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | The joint, rank and relative inverse comparisons at fixed templates. |
| dependency | [C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | Finite quotient separating the words in one ball by extending partial permutations. |
| dependency | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Fullness at free Haar letters, invertible substitutions and affine border for inverse letters. |

### Decision reviewed-intertwining-gap

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:44 |
| status | proved |
| reason | The projective intertwiner chart saves one complex parameter. Equal measurements leave a smooth family with complex independent tangent columns of strictly larger dimension than every exceptional chart can cover. The gap applies simultaneously at all ranks of the change of coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite equal-measurement pairs, simultaneous algebraic gap for all intertwiner ranks, prescribed neighborhoods of full limits, exact spectral lists, existence of Hermitian and unitary examples and single matrix encoding with its adjoint. |
| argument | [Argument](#argument) | Rational charts for ranks and defects, projective parameter for the intertwiner, real equal-value families with complex independent tangents, measurement count and the two free models. |
| dependency | [dO14](../audits/literature/dO14/Yin_U001.md#do14-u001) | Theorem 5, p. 214 for the local real coordinate change at the chosen derivative minor. |
| dependency | [C965](Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) | All uniform comparisons at the two full limit types. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | The joint, rank and relative inverse comparisons at fixed templates. |
| dependency | [C555](Yin_C_A0555_v1.md#a-uniform-bound-in-the-halting-case) | Finite quotient separating the words in one ball by extending partial permutations. |
| dependency | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Fullness at free Haar letters, invertible substitutions and affine border for inverse letters. |
| review | [R925](../audits/reviews/Yin_R_A0925_v1.md#finding) | All dimension and strict rank bounds, measurement counts, free examples and the two-defect encoding. |

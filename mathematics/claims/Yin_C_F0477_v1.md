---
author: Yin
---

# Nested Moore–Penrose expressions, their ranks and affine realizations

<a id="statement"></a>
## A deterministic bound in terms of finitely many nullities

Let \(s\) be free standard semicirculars in a finite von Neumann algebra with faithful normal tracial state \(\tau\).
Form fixed rectangular expressions using the selfadjoint inputs, complex matrix constants, sums, products, adjoints and Moore–Penrose inverses with arbitrary finite nesting.
Allow singular inputs to the inverse at every step.
At the free tuple use the affiliated Moore–Penrose inverse, taking the reciprocal on the positive singular support, zero on its complement and reversing the polar isometry.
At a finite Hermitian tuple \(X\) of size \(n\), amplify constants by \(I_n\) and take the ordinary Moore–Penrose inverse.
Denote one expression of size \(p\)-by-\(q\) by \(F\).
Use unnormalized matrix trace on channels for range dimensions and rank divided by \(n\) at finite size.

There are a square affine pencil \(L\) injective at \(s\), rectangular constant matrices \(U,V\), finitely many square affine pencils \(L_j\) injective at \(s\), and \(C<\infty\), depending only on the expression, such that
\[
      F(s)=U L(s)^{-1}V,\qquad
         r=(\operatorname{Tr}_p\otimes\tau)(\pi_{\overline{\operatorname{ran} F(s)}})
                                                  \in\{0,\ldots,\min(p,q)\}.
\]
All square pencils are over the same selfadjoint letters with complex matrix coefficients.
Include \(L\) in the list.
For **every** finite Hermitian tuple,
\[
  \operatorname{rank}\big(F(X)-U L(X)^\dagger V\big)
              +|\operatorname{rank}F(X)-nr|
                     \le C\sum_j\dim\ker L_j(X).                        \tag{1}
\]
For every fixed identity of two such expressions at \(s\), the rank of their difference has the same kind of bound.
In particular the identity is exact wherever all pencils of the associated finite list are invertible.
The choice of lists may depend on the identity.

<a id="arrays"></a>
## Consequences for independent Hermitian arrays

Use the [triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc) in any coupling.
The rank and weak singular conclusions below hold almost surely simultaneously for all fixed expressions.

* Their ranks divided by \(n\) tend to their free range dimensions.
  All fixed matrix polynomials in the expressions and their adjoints have weak singular convergence to their affiliated evaluations, and the selfadjoint ones also have weak spectral convergence.
  In the rectangular case count the singular spectrum of the absolute value on the domain.
  In particular the masses at zero of all these singular probabilities converge.
* Any square input to an inverse which is injective at the free point may be treated by the ordinary inverse on success and Moore–Penrose on failure.
  For a square final output \(F\), the free Brown probability has finite positive log moment.
  The array conclusions so far concern singular values and selfadjoint spectra.
* Under the [fixed finite-variance laws](Yin_C_F0385_v17.md#statement), combine a list as in (1) by direct sum.
  Use all sizes when no summand has the obstruction there, and every even size otherwise.
  Then eventually almost surely on the selected sizes the displayed realization is exact with ordinary inverse, and the rank equals \(nr\).
  For square output, on those sizes we have almost-sure weak Brown convergence, the convergence for every continuous test of any fixed finite positive log power growth, and every finite local \(L^p\) potential convergence, \(1\le p<\infty\).
  This is a sufficient selection for the chosen expressions.
  An auxiliary pencil obstruction need not obstruct the original expression.

These conclusions address [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators), particularly the use of pseudoinverses at singular finite evaluations.

<a id="sources"></a>
## Sources and scope of the local proof

For established results proved here in the form needed, the [MSY23 representation theorem, Section 4, Theorem 4.3](../audits/literature/MSY23/Yin_U003.md#theorem-43-constructive-existence-of-representations) provides the scalar free-field representation by a constant row, an inverse linear pencil and a constant column.
[MSY23, Theorem 5.6 and (5.2)](../audits/literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) identifies ranks of rational matrices for tuples satisfying full linear invertibility, and [Theorem 5.25](../audits/literature/MSY23/Yin_U005.md#theorem-525-the-complete-equivalence) relates the division property of the rational closure to integral polynomial ranks.
Here we give the block operations and use the affine determinant criterion at the free semicircular tuple to derive the division and rank facts locally.
For related convergence with ordinary inverses, [CMM+24, Theorem 1, arXiv v4, p. 3](../audits/literature/CMM+24/readme.md#unaudited-discovery-overview) treats selfadjoint nondegenerate rational expressions under almost sure star-distribution convergence to a maximal-\(\Delta\) tuple and eventual well-definedness in the stated sense.
The hypotheses here allow atoms, singular sizes and unbounded empirical moments.
These references identify established or related results and supply no additional premise for (1).

<a id="attribution"></a>
The four equations below and their uniqueness characterization for finite rectangular complex matrices are [Penrose, Theorem 1, p. 406, equations (3)–(6)](../audits/literature/Pen55/readme.md#unaudited-discovery-overview).
For the finite full rank factorization formula (2), compare [Egerváry, pp. 320–321, (5) and (10)](../audits/literature/Ege56/readme.md#unaudited-discovery-overview), taking \(A_1=A,\ A_2=B^*\).
These are attributions for the matrix statements.
The affiliated computation, uniqueness in a star ring and the application to quotients below are proved here.

<a id="proof"></a>
## The division ring in the affiliated algebra

First allow only ordinary square inverses at injective free evaluations, including no inverse as a special case.
At a finite trace an injective square affiliated operator has dense range by polar decomposition and is invertible in the affiliated algebra.
Use the [affiliated algebra and logarithm rules](Yin_C_F0394_v1.md#proof) in every matrix amplification.
For a rectangular affiliated matrix its rank will mean the trace of the range projection in the convention above.
This is also the trace of the initial support.
Products have rank at most either factor's rank by the kernel and range inclusions, or by using the two support projections in the affiliated algebra.
Sums have rank at most the sum by factoring through a direct sum.
Multiplication by an invertible matrix preserves rank in its compatible size, by the product inequality in both directions.

Any expression with only these ordinary inverses has a realization \(U L^{-1} V\) with constant row and column blocks as in the statement.

* For any affine matrix \(D\) use the upper right block of the inverse of \(\left(\begin{smallmatrix}I&-D\\0&I\end{smallmatrix}\right)\).
* For sums use a block diagonal pencil with concatenated output rows and stacked input columns.
  For products \(U_1 L_1^{-1}V_1 U_2 L_2^{-1}V_2\) use
\[
       \begin{pmatrix}L_1&-V_1 U_2\\0&L_2\end{pmatrix}
\]
  with row \((U_1,0)\) and column \((0,V_2)^{\mathsf T}\) in block notation, meaning the vertical stack of zero and \(V_2\).
  Adjoints follow by reversing the factors and taking adjoints.
* For the inverse of a square \(U L^{-1}V\) use the negative of the upper left block of the inverse of
\[
                    K=\begin{pmatrix}0&U\\ V&L\end{pmatrix}.
\]
  The Schur complement is \(-U L^{-1}V\), so \(K\) is injective at the free tuple whenever the inversion is allowed.

These computations are ring identities wherever the designated inverses exist.

Let \(\mathcal D\) be all scalar entries of such ordinary expressions evaluated at \(s\).
This is a unital star subring, using constant rectangular matrices to select entries.
It is a division ring.
In fact take a nonzero scalar \(F(s)=U L(s)^{-1}V\), with \(L\) of channel size \(h\).
If \(F(s)\) had a kernel of positive trace then \(K(s)\) above would have one by triangular elimination.
By the [affine determinant criterion](Yin_C_F0385_v15.md#statement) its coefficients would have a shrunk subspace.
Thus the [dimension estimate](Yin_C_F0385_v15.md#blocks) gives rank at most \(h\) in the unnormalized convention.
But its rank is \(h+\operatorname{rank} F(s)>h\), a contradiction.
So the ordinary inverse is allowed and belongs to \(\mathcal D\).

Every matrix over \(\mathcal D\) has invertible row and column operations putting it into a rectangular diagonal form with \(r\) ones and zeros elsewhere.
Move a nonzero entry to the top left, multiply its row on the left by its inverse, clear the remaining column by left row additions and the remaining row by right column additions, then iterate.
All matrices used and their inverses are ordinary expressions at \(s\).
Thus \(r\) is the affiliated rank, proving integrality.
If \(r>0\) undoing these operations gives a factorization \(AB\), where \(A\) has a left inverse and \(B\) a right inverse over \(\mathcal D\), with inner size \(r\).
Hence \(A^* A,BB^*\) are injective square matrices in the affiliated algebra and invertible there.
For example \(A^*A\) has the same initial support as \(A\) by polar decomposition.
The matrix
\[
                 B^*(BB^*)^{-1}(A^*A)^{-1}A^*                         \tag{2}
\]
is the Moore–Penrose inverse of \(AB\), since it satisfies the four Penrose equations.
For clarity, the equations for an inverse candidate \(Y\) of \(X\) are
\[
              XYX=X,\quad YXY=Y,\quad (XY)^*=XY,\quad (YX)^*=YX.
\]
They give uniqueness in any unital star ring, allowing rectangular sizes.
For two solutions \(Y,Z\), the two products of \(XY,XZ\) in opposite orders equal \(XZ,XY\), so taking adjoints gives \(XY=XZ\).
Likewise \(YX=ZX\), whence \(Y=YXY=ZXY=ZXZ=Z\).
The polar reciprocal satisfies the four equations, also for affiliated operators by functional calculus.
If \(r=0\) the matrix and its Moore–Penrose inverse are zero.
This proves inductively that every expression of the statement at \(s\) can be represented by an ordinary expression and hence by a constant row and column realization.
The injective affine pencil has a finite free logarithm by the affine criterion and dimension estimate, giving finite positive logarithm for its inverse.
Products by bounded rectangular matrices preserve this property by singular comparison, or by padding with zeros in a square amplification.
This gives the free log assertion by the same affiliated rules.

<a id="relations"></a>
## Identities modulo small ranks

We need the following observation for scalar **zero** identities.
Represent an ordinary expression equal to zero at \(s\) as \(U L^{-1}V\).
Then \(K\) as above has a shrunk subspace by the affine criterion.
Thus for every finite tuple, with channel size \(h\) for \(L\),
\[
                   \operatorname{rank}K(X)\le hn,\qquad
      \operatorname{rank}(U L(X)^\dagger V)\le \dim\ker L(X).           \tag{3}
\]
Indeed the shrunk subspace gives the first inequality on tensoring by the physical identity.
For the second, suppress the argument \(X\) and left multiply \(K\) by the invertible shear with upper right block \(-U L^\dagger\).
The new top left block is \(-U L^\dagger V\) and the top right is \(U(I-L^\dagger L)\).
On bottom inputs restricted to \(\operatorname{ran}L^*\) the latter vanishes and the bottom output spans \(\operatorname{ran}L\).
Thus the rank of \(K\) is at least \(\operatorname{rank} L+\operatorname{rank}(U L^\dagger V)\), as needed.

Use sequences of arbitrary physical sizes \(n_i\) and positive scales \(t_i\), which need not tend to infinity.
In the product of the matrix rings of sizes \(n_i\) factor out the sequences of rank \(o(t_i)\).
This is a star ideal by subadditivity, adjoints and the rank inequalities for products.
For matrices with fixed channel dimensions over this quotient, equality means the whole difference has rank \(o(t_i)\), by taking blocks and conversely summing block ranks.
If a square affine pencil \(D\) has kernel dimension \(o(t_i)\) on the sequence, then its class is invertible, with inverse represented by \(D^\dagger\), since both errors from the inverse equations have rank \(o(t_i)\).

Any fixed finite list of ordinary expressions at \(s\) and identities among them transfers into this quotient provided finitely many prescribed injective affine pencils have nullities \(o(t_i)\).
Here is the choice of pencils.

1. Include all realization denominators given by the preceding construction at each step of these ordinary expressions, including each subexpression.
   The realization identities then hold in the quotient by induction.
   In the inverse step both \(L\) and \(K\) are invertible there, so triangular elimination gives the required inverse of the Schur complement.
2. Form also every scalar entry of each difference in a proposed identity, with its own ordinary realization, and include its denominators in the list.
   At the free tuple that entry vanishes.
   By (3) its quotient representation is zero, since its denominator has nullity \(o(t_i)\).
   Only this denominator and the earlier ones need to be invertible in the quotient.
   The singular bordered pencil in (3) is used for the rank bound.

For a nested Moore–Penrose expression replace each inverse successively by the ordinary expression chosen at \(s\) by (2), or by zero in rank zero.
Include the four Penrose identities at each such step for the ordinary representatives in the list just described.
Then the quotient classes of the actual finite evaluations agree with those of the chosen ordinary representatives, by induction and the uniqueness proof.
In particular the output is represented by the sequence \(U L(X_i)^\dagger V\).
For its rank include the two change of basis matrices from elimination over \(\mathcal D\), their inverses, their inverse identities, and the diagonal reduction identity, all expressed by ordinary representatives.
Multiplying on either side by an invertible quotient matrix preserves finite ranks up to \(o(t_i)\).
Indeed take representatives of the inverse as well, and use rank subadditivity and the rank bound for products in both directions with the two inverse errors.
The diagonal reduction thus gives rank \(rn_i+o(t_i)\).
Extra specified identities between expressions are handled by including their ordinary representatives and their differences as before.

This is a finite list for each fixed expression and collection of assertions.
If (1) failed for every \(C\), choose a sequence of tuples where its left side \(t_i\) is positive and exceeds \(i\) times the sum of nullities.
The quotient argument would give \(t_i=o(t_i)\), impossible.
For an identity take the difference as the expression, of free rank zero.
This proves (1) and the assertion about exact identities.

<a id="limits"></a>
## Singular laws and the selection of dimensions

For each fixed affine pencil injective at \(s\), [weak singular convergence](Yin_C_F0397_v1.md#weak) implies nullity \(o(n)\) almost surely under the triangular hypotheses, since its limiting singular law has no mass at zero.
Use (1) for a finite list, also for each proposed polynomial combination.
This proves the ranks.
To see the weak convergence statements, combine all needed realization denominators by direct sum.
Use the [singular approximation of an affine inverse](Yin_C_F0461_v1.md#proof) with its Moore–Penrose prescription, taking no additive letters in that approximation.
On a compact positive interval with continuity endpoints the scalar reciprocal is approximated by \(u p(u^2)\) with \(p\) a real polynomial.
Thus \(L^\dagger\) is approximated by \(p(L^*L)L^*\) up to any fixed small normalized rank and any fixed small norm, in that order, at all large finite sizes and for the free affiliated inverse.
This follows by excluding singular values outside the interval, using the weak limit of the pencil and absence of a free atom at zero.

Multiplying by the two constant factors preserves the estimates with fixed constants.
By (1) the resulting matrix polynomial approximates the actual finite expression in the same sense.
The singular comparisons follow by weak convergence for the polynomial and then shrinking the tolerances, using the projection intersection inequalities in the cited approximation.
For rectangular polynomials pad to a square size and subtract the known extra zero count on the domain.
For selfadjoint outputs use the selfadjoint part of the polynomial approximation, at most doubling the discarded rank.
The Hermitian comparison follows by the same intersection argument, restricting to spectral intervals bounded on both sides before letting the extra endpoint go to infinity in the affiliated case.
This uses the real quadratic form inequality on each restricted subspace.
Together with the rank conclusion this proves the assertion about zero masses of the singular laws.

These triangular assertions can be taken simultaneously for all fixed expressions.
Indeed first take the countable event for the polynomial comparisons with rational complex coefficients of every finite size and degree, including the selfadjoint comparisons and the input singular laws.
Extend to arbitrary coefficients by fixing the finitely many words and clipping each input in norm at a large deterministic level.
By tightness the resulting error in each polynomial has arbitrarily small normalized rank at all sufficiently large sizes by telescoping, and on the clipped inputs the evaluation is continuous in the coefficients uniformly in size.
The free inputs are bounded.
Use selfadjoint parts for the Hermitian comparison and the same projection inequalities throughout.
This gives all polynomial comparisons on that event.
The rest of the argument, including the choice of the ordinary representative and its auxiliary pencils for any expression, is then pathwise.

For fixed laws use each specified finite list.
On the selected sizes the fixed-law determinant theorem in the statement gives eventual invertibility of all the listed pencils.
Thus (1) gives eventual equality and the exact rank.
For square output use the [fixed-law Brown theorem](Yin_C_F0394_v3.md#statement) on \(U L^{-1}V\), with zero drift and the sign incorporated into the output row.
Our selected sizes are a subset of the permitted sizes for \(L\).
This gives the remaining assertions, without an uncountable simultaneous event for that fixed-law conclusion.

## Current assessment

[Selected decision](#decision-nested-reviewed)

## Assessment history

### Decision nested-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:22 |
| status | open |
| reason | Ordinary realizations and the affine shrunk-subspace criterion transfer scalar relations modulo small ranks. The four Penrose equations then transfer the nested expressions themselves. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Deterministic rank comparison](#statement) | A finite list of full pencils, a quantitative rank bound and transfer of identities. |
| argument | [Ordinary inverses](#proof) | Scalar division, rectangular ranks, elimination and the Penrose equations. |
| support | [Random matrix consequences](#arrays) | Simultaneous singular and rank assertions and the fixed-law size selection. |
| support | [Quotients](#relations) | Scalar zero relation, invertibility modulo an ideal, finite lists and the contradiction at an arbitrary scale. |
| support | [Passage to the arrays](#limits) | Joint polynomial comparison, arbitrary coefficients and transfer of the selected-size Brown conclusion. |
| dependency | [Triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and the two negligibility assumptions. |
| dependency | [Fixed finite-variance laws](Yin_C_F0385_v17.md#statement) | Finite-variance fixed laws and the obstruction for individual full pencils. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Pseudoinverse scopes in the rational question. |
| dependency | [Affiliated algebra and logarithm rules](Yin_C_F0394_v1.md#proof) | Logarithmic class and the existence of the Brown probability. |
| dependency | [Affine determinant criterion](Yin_C_F0385_v15.md#statement) | Full affine criterion for a prescribed pencil in the free semicircular tuple. |
| dependency | [Dimension estimate](Yin_C_F0385_v15.md#blocks) | Dimension loss for a shrunk space at the free and all finite tuples. |
| dependency | [Weak singular convergence](Yin_C_F0397_v1.md#weak) | Triangular weak limits of matrix polynomials. |
| dependency | [Singular approximation of an affine inverse](Yin_C_F0461_v1.md#proof) | Scalar approximation after singular truncation and the projection intersection estimates. |
| dependency | [Fixed-law Brown theorem](Yin_C_F0394_v3.md#statement) | Brown, logarithmic test and potential limits at exact sizes. |

### Decision nested-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:30 |
| status | proved |
| reason | Rank comparison reduces arbitrary nesting to finitely many affine kernels. Independent inspection confirms the quotient argument, transfer to the two array regimes and the scope of the classical formulas. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Deterministic rank comparison](#statement) | A finite list of full pencils, a quantitative rank bound and transfer of identities. |
| argument | [Ordinary inverses](#proof) | Scalar division, rectangular ranks, elimination and the Penrose equations. |
| support | [Random matrix consequences](#arrays) | Simultaneous singular and rank assertions and the fixed-law size selection. |
| support | [Quotients](#relations) | Scalar zero relation, invertibility modulo an ideal, finite lists and the contradiction at an arbitrary scale. |
| support | [Passage to the arrays](#limits) | Joint polynomial comparison, arbitrary coefficients and transfer of the selected-size Brown conclusion. |
| dependency | [Triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and the two negligibility assumptions. |
| dependency | [Fixed finite-variance laws](Yin_C_F0385_v17.md#statement) | Finite-variance fixed laws and the obstruction for individual full pencils. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Pseudoinverse scopes in the rational question. |
| dependency | [Affiliated algebra and logarithm rules](Yin_C_F0394_v1.md#proof) | Logarithmic class and the existence of the Brown probability. |
| dependency | [Affine determinant criterion](Yin_C_F0385_v15.md#statement) | Full affine criterion for a prescribed pencil in the free semicircular tuple. |
| dependency | [Dimension estimate](Yin_C_F0385_v15.md#blocks) | Dimension loss for a shrunk space at the free and all finite tuples. |
| dependency | [Weak singular convergence](Yin_C_F0397_v1.md#weak) | Triangular weak limits of matrix polynomials. |
| dependency | [Singular approximation of an affine inverse](Yin_C_F0461_v1.md#proof) | Scalar approximation after singular truncation and the projection intersection estimates. |
| dependency | [Fixed-law Brown theorem](Yin_C_F0394_v3.md#statement) | Brown, logarithmic test and potential limits at exact sizes. |
| review | [Independent review](../audits/reviews/Yin_R_F0481_v1.md#finding) | All assertions, both proof stages, array consequences and source attributions. |

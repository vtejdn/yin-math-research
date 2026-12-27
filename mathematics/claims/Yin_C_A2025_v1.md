---
author: Yin
---

# Three common coefficients for two fractions commuting up to a dilation

The common-denominator test in [C1983 (8)](Yin_C_A1983_v1.md#three-entries-with-a-common-denominator) rules out three simultaneous finite logarithms of differences.
One finite logarithm anywhere in the span already imposes a formula on **all** the linear combinations, with a weight at each of the three coordinates.
After normalizing by one such combination, even matrix polynomials have the logarithms and Brown measures obtained by evaluating at just the three coordinate vectors.

I obtained the result for Yin on 27 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The three coefficients can be injective scalar group-ring elements.
The conclusion applies at the original coefficients without taking independent tensor copies or assuming a logarithmic resolvent of either individual fraction.

## Statement

Let \(M\) have a faithful normal tracial state \(\tau\), \(U=L^0(M)\), and let
\[
  \mathcal L=\{x\in U:\tau\log^+|x|<\infty\},\qquad
                   \ell(x)=\tau\log|x|\quad(x\in\mathcal L).
\]
Use affiliated sums and products, counting any kernel with infinite negative cost.
For matrices use the summed trace for \(\ell\) and Brown measure, so the measure of an \(n\)-square matrix has mass \(n\).
Suppose \(A_0,A_1,A_2\in\mathcal L\cap U^\times\) and
\[
           P=A_0^{-1}A_1,\qquad Q=A_0^{-1}A_2,\qquad
           PQ=q QP,\qquad 0<q\ne1.                                 \tag{1}
\]
For \(t\in\mathbb C^3\) set \(F(t)=\sum t_i A_i\).

Every \(F(t)\) for \(t\ne0\) is an affiliated unit.
Either all of them have logarithm \(-\infty\), or there are unique weights \(p_i\ge0,\ \sum p_i=1\) and a real \(c\) with
\[
                      \boxed{\quad\ell(F(t))=
                    c+\sum_{p_i>0}p_i\log|t_i|.\quad}               \tag{2}
\]
Use \(\log0=-\infty\).
In the second case the indices that must occur to give a finite logarithm are exactly those with positive weight.

In this case take \(b\in(\mathbb C^\times)^3\) and put
\[
                   T_i=F(b)^{-1} b_i A_i,\qquad \sum_i T_i=1 .
\]
Then \(T_i\in\mathcal L\).
For any square matrix \(D\) of noncommutative polynomials with complex coefficients in three variables, **without adjoints**, we have
\[
 \begin{split}
        \ell(D(T))&=\sum_{p_i>0} p_i\log|\det D(e_i)|,\\
        \mu_{D(T)}&=\sum_{p_i>0} p_i
                \sum_{\lambda\in\operatorname{spec}D(e_i)}
                     m_i(\lambda)\delta_\lambda ,                   \tag{3}
 \end{split}
\]
where \(e_i\) are the coordinate vectors and \(m_i\) are algebraic multiplicities.
In particular, for bounded \(T_i\) one has \(\tau T_i=p_i\), and
\[
            \sum_i\|T_i\|_2^2>1,\qquad
            \sum_i T_i T_i^*\not\le I,\qquad
            \sum_i T_i^* T_i\not\le I .                              \tag{4}
\]
For scalar group-ring coefficients over a discrete group with a trace-preserving symmetry permuting the lines of the \(A_i\) transitively, the weights in the finite case are all \(1/3\).
Here the symmetry means a trace-preserving star automorphism or a group of such automorphisms, with nonzero complex multipliers allowed on the three elements.
In particular, if \(A_i\) are integral and \(b_i=1\), the inverse of \(\sum A_i\) cannot be over the group ring with coefficients in \(\mathbb Z[1/m]\) for any positive integer \(m\) prime to three under this symmetry.
The first alternative in (2) also excludes such an inverse.

### The three ranges

In the second case there are complementary affiliated idempotents \(E_i\), of ranks \(p_i\), commuting with \(P,Q\), independent of \(b\).
They have pairwise zero products and sum one.
In the range of each nonzero \(E_i\), both ratios \(A_i^{-1}A_j\), \(j\ne i\), belong to the logarithmic ring of that corner and have Brown probability \(\delta_0\).
Here and below the range means the module of the orthogonal projection onto the image of the affiliated idempotent.
In particular the statement does not require the ranges to be mutually orthogonal.

## Argument

### Dilation of the two remaining terms

Use the [logarithmic ring and determinant](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and the [Brown potential](../audits/literature/HS07/Yin_U002.md#hs07-u002), including its uniqueness.
An element of \(\mathcal L\) has finite \(\ell\) exactly when it is a unit of \(\mathcal L\).
A unit in \(U\) similar within \(U\) to a nontrivial positive multiple of itself has no nonzero eigenvalue by [C1988](Yin_C_A1988_v1.md#the-dichotomy).
If also in \(\mathcal L\), its Brown probability is \(\delta_0\) by [C1504 (1)](Yin_C_A1504_v1.md#statement), since it is invariant under that dilation.
The same Brown conclusion for an element of \(\mathcal L\) does not require injectivity.
In particular, adding the identity to such an element gives a logarithmic-ring unit of logarithm zero, by the Brown formula.

Fix any ordering \(i,j,k\) of the three indices.
For nonzero constants \(a,b'\) let
\[
              V=a A_i^{-1}A_j,\qquad W=b' A_i^{-1}A_k .
\]
Then \(VW=\theta W V\) with \(\theta=q\) or \(q^{-1}\).
Indeed the three \(A_i\) after removing their common left factor \(A_0\) are \(1,P,Q\).
The exponent differences for these ratios have determinant one or minus one, and commuting the two Laurent monomials uses precisely that power of \(q\).
Thus \(S=V W^{-1}\) scales both \(V,W\) by \(\theta\) under conjugation.
The operator \(S\) itself is scaled by conjugating by \(W\), so \(1+S\) is an affiliated unit.
Consequently \(V+W=(1+S)W\) is an affiliated unit scaled by \(S\).
One term alone is also scaled, using the other direction.
Factoring out any occupied term from \(F(t)\) now gives the claimed injectivity in all cases.

Suppose some nonzero \(F(t)\) has finite logarithm.
We can fill every missing position while preserving finiteness.
Indeed, when \(t_i=0\) the operator \(A_i^{-1}F(t)\) is a scaled sum as just proved, or a single scaled term.
Its inverse \(F(t)^{-1}A_i\) belongs to \(\mathcal L\) and is similar to a nontrivial positive multiple of itself.
Adding any multiple of \(A_i\) to \(F(t)\) therefore preserves its logarithm by multiplicativity.

Now take a full list \(b\) giving a finite logarithm.
For each \(i\) put \(V=(b_j/b_i) A_i^{-1}A_j,\ W=(b_k/b_i) A_i^{-1}A_k\), and use
\[
                         T_i=(1+V+W)^{-1}\in\mathcal L .
\]
The one-resolvent splitting of [C1988 (1)–(2)](Yin_C_A1988_v1.md#the-dichotomy) for \(V+W\) gives
\[
                 \mu_{T_i}=p_i(b)\delta_1+(1-p_i(b))\delta_0 ,
                                  \qquad 0\le p_i(b)\le1 .          \tag{5}
\]
Multiplying the \(i\)-th coefficient by \(z\ne0\) changes the logarithm by \(p_i(b)\log|z|\).
Indeed the new sum is \(F(b)(1+(z-1)T_i)\), and the Brown formula gives the assertion also at \(z=1\).
Thus finiteness holds at every full list by changing one coefficient at a time.

The weights are constant on the full lists.
First they are independent of their own coefficient, by comparing two successive changes in that coefficient with their product.
For \(i\ne j\), vary the \(i\)-th coefficient by \(z\) and the \(j\)-th by \(w\).
Writing \(b^{(i,z)}\) for the corresponding change in one position, the two orders give
\[
       (p_i(b^{(j,w)})-p_i(b))\log|z|
                  =(p_j(b^{(i,z)})-p_j(b))\log|w| .
\]
Fix \(w\) and send \(|z|\to\infty\).
The right side is bounded, proving independence also from the other positions.
A common multiplication by a positive scalar gives \(\sum p_i=1\).
This gives (2) on full lists with \(c=\ell(F(1,1,1))\), and uniqueness.

### Extracting the three idempotents

Use the idempotent \(E_i(b)\) of C1988 for \(V+W\) belonging to the atom at one of \(T_i\).
It commutes with \(V+W\) and its dilator \(S\).
Since \(W=(1+S)^{-1}(V+W)\) and \(V=S W\), it commutes with \(V,W\).
The two ratios recover \(P,Q\) by products, inverses and scalar multiples, so \(E_i(b)\) commutes with both.
It therefore commutes with every idempotent so obtained at any other index or choice of full list, by the commutation assertion of C1988 applied to the other sum.

Let \(e\) be the orthogonal range projection of \(E_i(b)\).
Compression to \(e\) is multiplicative on operators preserving the range, since \((1-e)D e=0\) for each such \(D\).
Inverses of the ratios and of \(T_i\) also preserve the range by commutation.
The restriction of \(V+W\) is in the corner logarithmic ring by C1988.
Thus the restriction of \(T_i^{-1}=1+V+W\) is there.
Since \(T_i V=T_j\), \(T_i W=T_k\), both \(V,W\) are in that ring on the range.
The same is true on the image of any further commuting product of the idempotents, by compression to the smaller invariant range.
Each ratio there has Brown probability \(\delta_0\) when the range is nonzero, by the dilation relation with the other ratio in the same corner.

For distinct \(i,j\), the product \(E_i(b)E_j(b')\) must vanish for every two full lists.
Otherwise both \(A_i^{-1}A_j\) and its inverse are in the corner logarithmic ring on the image of the product, impossible since the first has Brown probability \(\delta_0\).
For a fixed list the sum of the three idempotents is therefore an idempotent of rank \(\sum p_i=1\), hence the identity.
Indeed the images are in algebraic direct sum by applying the individual idempotents, and ranks add on these modules by polar decomposition.
Multiplying the two resolutions of the identity for different lists gives \(E_i(b)=E_i(b)E_i(b')=E_i(b')\).
This gives the claimed ranges.

### Evaluation of matrix polynomials

Fix a nonzero range \(E_i U=e U\) and use normalized trace on its corner.
On this range the entries \(T_i,T_j,T_k\) are \(D_0,D_0 V,D_0 W\), respectively, with \(D_0=(1+V+W)^{-1}\), now in the corner.
All three are in its logarithmic ring, and \(\ell(D_0)=0\) there by dilation of \(V+W\).
Consider an affine matrix \(L\) in the \(T\)'s.
Use \(\sum T_i=1\) to absorb its constant part.
Writing \(L_s=L(e_s)\), the evaluated matrix is
\[
             (I_n\otimes D_0)
                          (L_i\otimes1+L_j\otimes V+L_k\otimes W).
\]
For \(L_i\) invertible, factor it out of the second factor.
The remaining perturbation of the identity is a linear combination of \(V,W\) with complex matrix coefficients.
It belongs to the matrix logarithmic ring and is scaled by conjugating by \(I_n\otimes S\).
Its Brown measure is concentrated at zero, so the determinant logarithm of the evaluated matrix is \(\log|\det L_i|\).
Apply this to \(L-zI_n\) for every \(z\) outside the finite spectrum of \(L_i\).
The logarithmic potentials agree there and thus almost everywhere, so by Brown uniqueness the Brown measures coincide.
Their potentials then agree at every \(z\), also for singular \(L_i\) at zero.

For a polynomial matrix, introduce one auxiliary column variable per successive multiplication in each monomial applied to an input coordinate.
The equations prescribing the new variables have identity pivots and linear left multipliers, taken in order from the rightmost variable of each monomial.
Use the final values in the output rows.
This gives a square affine matrix with a unit triangular auxiliary block and Schur complement the required polynomial matrix.
It works both at \(T\) and at \(e_i\).
All triangular changes are over the logarithmic ring, with determinant logarithm zero by the invariant-corner formula for triangular matrices.
Thus the affine logarithm result carries to the polynomial and to each of its scalar shifts, giving the corner Brown formula as well.

To combine the corners, let \(e_i'\) be the three orthogonal range projections individually, without assuming orthogonality between them.
The map adding the columns from \(\bigoplus_i e_i' U\) to \(U\) is a module isomorphism by the idempotent decomposition, with inverse given by the \(E_i\)'s.
This rectangular map, repeated over the matrix positions, intertwines the direct sum of the restrictions with \(D(T)\).
Both belong to their respective logarithmic rings.
Hence [C1504](Yin_C_A1504_v1.md#statement) gives equality of the Brown measures with summed traces, even though the inverse map may be unbounded.
Restoring the corner weights proves (3).
Applying (3) to \(\sum(t_i/b_i) T_i\) and multiplying by \(F(b)\) proves (2) also for lists with zero entries.

### Consequences in the bounded case

For bounded \(T_i\), (5) gives \(\tau T_i=\tau T_i^2=p_i\).
For clarity, outside the norm disk the potential of \(T_i\) has expansion
\[
        \ell(z-T_i)=\log|z|-
                 \operatorname{Re}\sum_{l\ge1}
                      \frac{\tau(T_i^l)}{l z^l}.
\]
This follows by the [bounded logarithm derivative of C1681](Yin_C_A1681_v1.md#bounded-positive-logarithm) on \((1-tT_i/z)^*(1-tT_i/z)\), using cyclicity and integrating the norm convergent geometric series from \(t=0\) to one.
Comparing Fourier coefficients with the potential of (5) gives the two moments.
Now
\[
        \|T_i\|_2^2-p_i=\tfrac12\|T_i-T_i^*\|_2^2 .
\]
Equality for all three terms would make them selfadjoint and hence projections by (5), since a bounded selfadjoint operator has its spectral law as Brown measure by the potential formula.
They are all affiliated units, so all would equal one, contrary to their sum.
This proves (4) by taking traces.

A trace-preserving symmetry as in the statement preserves \(\ell\), so uniqueness of the slopes in (2) makes the weights equal under transitivity.
If the group-ring inverse at the all-ones vector existed over \(\mathbb Z[1/m]\), it would be bounded and the corresponding \(\tau T_i\)'s would belong to \(\mathbb Z[1/m]\) by taking the identity coefficients.
This contradicts \(p_i=1/3\) for \(3\nmid m\).
The calculation does not produce (1) with integral coefficients, nor does it exclude it in general.

## Current assessment

[Selected decision](#decision-reviewed-three-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:10 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three-coefficient dichotomy, all slopes and zero entries, complementary idempotents, polynomial formula (3), strict inequalities (4) and symmetry obstruction. |
| argument | [Argument](#argument) | Dilation and invertibility, coordinate changes and constant slopes, invariant ranges, affine evaluations and polynomial linearization, recombination and trace arithmetic. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Units away from zero under a dilation, splitting for one logarithmic resolvent, commuting idempotents and logarithmic control on the two ranges. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown invariance under arbitrary affiliated similarities and intertwiners of the corner restrictions. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Derivative of the trace logarithm of a positive boundedly invertible matrix. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverse criterion and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential including uniqueness and the triangular formula on invariant corners. |
| support | [C1983](Yin_C_A1983_v1.md#three-entries-with-a-common-denominator) | Earlier difference test at a common denominator. |

### Decision reviewed-three-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:14 |
| status | proved |
| reason | I accept (1)–(5). A finite logarithm propagates to all lists with no missing coefficients. The three commuting idempotents give complementary ranges, permitting calculation of the full matrix logarithms and Brown measures without any boundedness of the inverse change of coordinates. The matrix polynomials use no adjoints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three-coefficient dichotomy, all slopes and zero entries, complementary idempotents, polynomial formula (3), strict inequalities (4) and symmetry obstruction. |
| argument | [Argument](#argument) | Dilation and invertibility, coordinate changes and constant slopes, invariant ranges, affine evaluations and polynomial linearization, recombination and trace arithmetic. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Units away from zero under a dilation, splitting for one logarithmic resolvent, commuting idempotents and logarithmic control on the two ranges. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown invariance under arbitrary affiliated similarities and intertwiners of the corner restrictions. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Derivative of the trace logarithm of a positive boundedly invertible matrix. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverse criterion and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential including uniqueness and the triangular formula on invariant corners. |
| support | [C1983](Yin_C_A1983_v1.md#three-entries-with-a-common-denominator) | Earlier difference test at a common denominator. |
| review | [R1992](../audits/reviews/Yin_R_A1992_v1.md#finding) | Independent review of the dichotomy, weights and splitting, matrix evaluation and bounded consequences with all five direct dependencies. |

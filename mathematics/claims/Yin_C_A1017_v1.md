---
author: Yin
---

# Exact rank distances at every polynomial degree

For two rank extensions by a central variable, the largest normalized rank difference over arbitrary matrices is already the supremum on individual central polynomials.
With a degree bound the same optimization needs matrices, but their entries can still be taken over the center.
The resulting formula is a linear optimization in the scalar kernel dimensions.
We also allow any fixed finite real linear combination of the ranks with coefficient sum zero.

## Statement

### Distances

Take \(E,Z,S,S_Z,\tau\) as in [C1015](Yin_C_A1015_v1.md#restriction-and-order) and \(C=W^*(\operatorname{Proj} Z)\) as in [C1016](Yin_C_A1016_v1.md#rings-and-central-functions).
Use either the central polynomial ring or the central Laurent ring.
Take a finite list \(\sigma_1,\ldots,\sigma_m\) of normalized Sylvester matrix ranks on \(S\) restricting on \(E\) to its given tracial rank \(r\).
For real \(\lambda_a\) with \(\sum_a\lambda_a=0\) put
\[
           F(P)=\sum_a\lambda_a\sigma_a(P),\qquad
           D_L=\sup_{\deg P\le L}\frac{F(P)}{\min(b,b')},
\]
over all \(b'\)-by-\(b\) matrices with \(b,b'\ge1\) and polynomial entries over \(E\) of degree at most the positive integer \(L\).
In the Laurent case one may also allow a common translate of the exponent interval \([0,L]\), since multiplication by a power of the unit \(t\) preserves the ranks.
Write \(D_\infty\) for the corresponding unrestricted supremum.
For \(F=\sigma_2-\sigma_1\) these are directed rank discrepancies.
Allowing both signs gives the corresponding absolute distances.

Use the [common list](Yin_C_A1016_v1.md#convex-structure) of cut polynomials \((c_i,f_i)\) of the given ranks, with zero weights allowed.
Thus the \(f_i\) are pure irreducibles unequal on every nonzero common subcut.
Set
\[
             d_i=\deg f_i,\qquad
             \Delta_{ij}=-\sum_a\lambda_a b_{f_i,j}^{\sigma_a}
                                      \quad(j\ge1)
\]
in \(C\), zero outside \(c_i\).
The sign converts scalar kernel dimensions into differences of ranks.
Then
\[
 \begin{split}
      D_\infty
         &=\sup_{g\in Z[t]} F(g)
           =\tau\left(\sum_i\sup_{j\ge1}(\Delta_{ij})_+\right),\\
      D_1&=\tau\left(\sup_{i,j}
                           \frac{(\Delta_{ij})_+}{d_i j}\right).    \tag{1}
 \end{split}
\]
Use zero for an empty supremum of nonnegative functions.

### The degree constraint

Let \(\mathcal X_L\) be the countable set of finitely supported nonnegative rational arrays satisfying
\[
                    \sum_j x_{ij}\le1\quad(\text{each }i),\qquad
                    \sum_{i,j} d_i j x_{ij}\le L.
\]
Then
\[
             \boxed{\quad D_L=
              \tau\left(\sup_{x\in\mathcal X_L}
                                    \sum_{i,j} x_{ij}\Delta_{ij}\right).\quad}
                                                                     \tag{2}
\]
For every finite nonempty family of trials the integral of its pointwise maximum is attained by a square polynomial matrix over \(Z\) of degree at most \(L\), after division by its size.
In particular the supremum in (2) is unchanged by restriction to square matrices over the center.
Consequently \(D_L\le\min(L D_1,D_\infty)\).
The factor \(L\) is sharp, and even for scalar base field the supremum at fixed degree may decrease if one permits only scalar tests.

## Argument

### Reading the two constraints from each matrix

First suppose \(b\le b'\).
Linearize a polynomial matrix of degree at most \(L\) on exactly \(Lb\) inputs.
Use \(x,t x,\ldots,t^{L-1}x\), imposing the \(L-1\) successive relations and using one further multiplication by \(t\) in the final row.
The kernel projects bijectively to the original kernel on every left module.
Thus differences of nullities are unchanged, with the original rank combination \(F\) being the negative of that combination of nullities.

Use the endomorphism \(T\) on the projection in [C1015, (4)](Yin_C_A1015_v1.md#calculating-the-extension) of this pencil.
For a projective \(H\) use the density \(z(H)\in C_+\) specified by
\[
                   \tau(e z(H))=\dim_e H
                               \quad(e\in\operatorname{Proj} Z).
\]
It exists by the [partition argument of C1016](Yin_C_A1016_v1.md#densities-on-the-center) with the size of the projection as the bound.
Additivity and inequalities follow by testing every such projection.
For each \(i,j\) add the densities of the multiplicity modules of all length-\(j\) chains of \(T\) matching \(f_i\), restricting each to its equality cut as in [C1014, (3)](Yin_C_A1014_v1.md#the-summands).
Write \(m_{ij}\) for the sum.
The matching cuts of a single chain for different \(i\) are disjoint.
Hence
\[
       \sum_{i,j} j m_{ij}\le Lb I,\qquad
             F(P)=\tau\left(\sum_{i,j}\frac{m_{ij}}{d_i}
                                                  \Delta_{ij}\right). \tag{3}
\]
For the equality use the kernel calculation there with [C1016, (4) and (6)](Yin_C_A1016_v1.md#parameters-and-representation).
The rank of the base and the constant nullity are common to all the ranks and their coefficients sum to zero.
The bound by the input dimension and boundedness of the \(\Delta_{ij}\)'s justify the sum.

There is also a separate bound at each \(i\).
\[
                              \sum_j m_{ij}\le b d_i c_i .          \tag{4}
\]
Indeed on any \(e\le c_i\) central, compare two additional ranks by (5) of C1016.
Use the length-one companion of \(f_i\) on \(e\) and the generic choice elsewhere for the first, the generic choice everywhere for the second.
The scalar kernel densities increase by \(e\) on **every** power matching that factor on the cut, and by zero on the coprime parts.
Thus by the calculation in (3) the kernel increase on \(P\) is \(\tau(e\sum_j m_{ij})/d_i\).
It is at most \(b\tau(e)\) by the **original** input size on \(e\), giving (4).

Consequently \(x_{ij}=m_{ij}/(b d_i)\) satisfies both constraints as functions in \(C\).
To compare its objective with the supremum of the numerical rational trials, truncate to a finite set and round each entry down in steps \(1/n\).
The result is a rational feasible array on each member of a finite central partition.
Let \(n\) tend to infinity and then exhaust the array, using (3).
This proves the upper bound in (2).
For \(b>b'\) apply the same bound to the transpose with coefficient adjoints, using the anti-involution of the polynomial or Laurent ring fixing \(t\).
Replace each rank by its pullback along this operation, which is again a Sylvester rank by interchanging rows and columns, including a block reversal for triangularity.
It still extends \(r\).
The corresponding labels use the coefficient adjoints of the \(f_i\), with the same degrees, cuts and values of the loss functions there by (1) of C1016.
The upper bound is unchanged.

### Realizing the lengths over a central cut

The inverse problem for matrix polynomials over an infinite field with prescribed elementary divisors, degree and both singular parts is treated by [De Terán, Dopico and Van Dooren](../audits/literature/DDV15/readme.md#yin).
Here the degree is bounded above.
We give a direct basis construction with coefficients in a commutative regular ring.

Work on one nonzero central projection \(e\), writing \(R=eZ\).
Use finitely many monic, pairwise relatively prime pure irreducibles \(g_i\in R[s]\) of degrees \(d_i\), and nonnegative integers \(k_{ij}\), finitely supported, with
\[
           \sum_j k_{ij}\le n,\qquad
                   h=\sum_{i,j} d_i j k_{ij}\le n L.
\]
We construct a square \(n\)-by-\(n\) matrix polynomial of degree at most \(L\) with the same nullity on every module in the sense of C982 as the direct sum of \(k_{ij}\) copies of the scalar \(g_i(t)^j\).
For \(h=0\) take the identity.

Let \(A\) act by multiplication by \(s\) on the direct sum of \(k_{ij}\) copies of \(R[s]/(g_i^j)\).
This is free of rank \(h\) over \(R\).
For each \(i\) assign the corresponding summands to distinct positions in a list of \(n\) positions.
Each position is now cyclic since its polynomials are pairwise coprime.
Indeed the polynomial residues from Bézout identify the quotient by their product with this direct sum.
Using successive powers of its generator gives an \(R\)-basis by monicity.
Altogether this yields a basis
\[
                      A^r v_a,\qquad 0\le r<l_a,\quad 1\le a\le n,
                    \qquad \sum_a l_a=h ,
\]
where length zero has generator zero.

If two lengths are \(a,b\) with \(a\ge b+2\), denote their generators by \(v,w\).
Shorten the first list by one and replace the second by the length \(b+1\) list on
\[
                                   w'=w+u A^{a-b-1}v .
\]
Up to the last new vector these changes involve only the retained vectors of the first list, and are elementary additions.
The new last vector has coefficient \(r+u\) at the omitted vector \(A^{a-1}v\), where \(r\in R\) is the corresponding coefficient of \(A^b w\) in the old basis.
Choose \(u=0\) on the support of \(r\) and \(u=e\) on its complement.
Then \(r+u\) is a unit.
This gives a basis again, also if \(b=0\).
Each step decreases the sum of squared lengths, ending with all lengths at most \(\lceil h/n\rceil\le L\).

Write the end relations as
\[
                       A^{l_j}v_j=\sum_{a,r<l_a}
                                          A^r v_a\, b_{arj}
\]
where the sum uses positions \(a\) and \(0\le r<l_a\), with zero right side at a zero length.
Take the \(n\)-by-\(n\) matrix
\[
                  P_{a j}(t)=\delta_{aj} t^{l_j}e
                                  -\sum_{0\le r<l_a} b_{arj}t^r.
\]
It has the required degree.
Each empty position gives a separate identity entry.
For the others start with \(tI-A\) in the balanced basis.
Each column before the last in a list is the relation \(t e_{a,r}-e_{a,r+1}\) on the coordinate vectors.
Eliminate those rows and columns by their unit pivots.
It replaces \(e_{a,r}\) in every remaining column by \(t^r e_{a,0}\), giving exactly the indicated matrix on nonempty positions, with separate unit pivots.
All operations and changes of basis are invertible, so preserve the kernel up to bijection, with unit blocks contributing zero nullity.
In the original companion basis the last-coordinate calculation of [C1015](Yin_C_A1015_v1.md#the-value-for-one-chain) identifies the kernel of \(tI-A\) with the claimed direct sum of kernels.
This proves the realization over the cut.

### Attaining finite maxima

Take a finite nonempty family of trials in \(\mathcal X_L\).
Use a common denominator \(n\).
Partition the identity by the finitely many involved supports \(c_i\) and by which trial first attains the largest objective.
These are projections in \(C\), so lie in \(Z\).
On each piece \(e\) ignore absent labels and use \(g_i=e f_i,\ k_{ij}=n x_{ij}\) for the winning trial.
The \(g_i\) are relatively prime by [C1014](Yin_C_A1014_v1.md#factoring-on-central-cuts).
Apply the construction above and combine the matrices on the pieces, keeping size \(n\).

The contribution of a single \(g_i(t)^j\) in the rank combination is \(\tau(e\Delta_{ij})\).
This follows from (1) of C1016 and the zero sum of coefficients.
The same is true after adding identity blocks and matching kernels as above, since matrix width contributes nothing to the rank combination.
Central pieces add by the rank factorizations in [C1015](Yin_C_A1015_v1.md#matching-finite-data-on-the-center).
After division by \(n\) this gives exactly the integral of the finite maximum.
Exhausting the countable family proves (2) by normality, using the zero trial and the common bound \(\sum_a|\lambda_a|\) from (4) of C1016.

### End cases and sharpness

When \(L=1\) the second constraint alone implies the first.
Every nonzero objective is bounded above by the largest positive reward per unit of degree, and \(x_{ij}=1/(d_i j)\) at a single position is permitted.
This gives the second line of (1) and the upper bound \(D_L\le L D_1\).
When \(L\) increases without bound each finite trial satisfying just the first constraints eventually qualifies.
The supremum is then the sum of the separate positive suprema.
It is bounded by \(\sum_a|\lambda_a|\) since \(|\Delta_{ij}|\le\sum_a|\lambda_a|\, b^{\sigma_a}_{f_i,\infty}\) and for each rank the latter terminal densities sum to at most the identity.

For finitely many labels and exponents, take a central partition selecting the largest positive contribution at each label, or no power if no choice is positive.
On each piece form a **single scalar polynomial** by multiplying those chosen powers, using the unit for an empty product.
Combine them along the partition.
The kernel of the product is the direct sum of the selected kernels by Bézout on every module.
Thus \(F\) of this central polynomial is the integral of that sum of finite positive maxima.
Passing to the supremum proves the first line of (1).

Finally for base field \(\mathbb C\), take \(\sigma_1\) the equal mixture of the length-one evaluations at \(L\) distinct nonzero scalars and \(\sigma_2\) generic.
With \(F=\sigma_2-\sigma_1\) one has \(D_1=1/L,\ D_L=1\), in both ring conventions.
For a strict size effect at degree one take \(\sigma_1\) the length-two Jordan evaluation at the scalar one and \(\sigma_2\) the equal mixture of length one there and the generic point.
All scalar polynomials of degree at most one have equal ranks, while at \(j=2\) the positive kernel difference is \(1/2\).
Thus \(D_1=1/4\) by (1), attained by a size-two pencil.

## Current assessment

[Selected decision](#decision-reviewed-degree-distances)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:49 |
| status | open |
| reason | Determine whether central tests retain the full normalized discrepancy, including at a prescribed degree. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp directed suprema at all degrees, finite attainment over the center, unrestricted reduction to scalar polynomials and sharp examples. |
| argument | [Argument](#argument) | Kernel multiplicity constraints, scalar comparisons, a balanced basis over central cuts, realization of rational trials, limits and examples. |
| dependency | [C1015](Yin_C_A1015_v1.md#calculating-the-extension) | Linearization, value of each chain and central kernel addition on all modules. |
| dependency | [C1016](Yin_C_A1016_v1.md#parameters-and-representation) | Common list of cut polynomials, weights, projection densities and formula (6). |
| dependency | [C1014](Yin_C_A1014_v1.md#the-summands) | Matching on central cuts, the projective chain decomposition and its size bound. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Preservation of nullities under changes of basis and elimination of unit pivots. |
| support | [DDV15](../audits/literature/DDV15/readme.md#yin) | Earlier index sum and prescribed eigenstructure statements over infinite fields. |

### Decision reviewed-degree-distances

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:53 |
| status | proved |
| reason | The linearization and the width test give distinct constraints. Balancing the cyclic bases realizes every finite family of rational trials. Unrestricted degree allows scalar products on the selected cuts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp directed suprema at all degrees, finite attainment over the center, unrestricted reduction to scalar polynomials and sharp examples. |
| argument | [Argument](#argument) | Kernel multiplicity constraints, scalar comparisons, a balanced basis over central cuts, realization of rational trials, limits and examples. |
| dependency | [C1015](Yin_C_A1015_v1.md#calculating-the-extension) | Linearization, value of each chain and central kernel addition on all modules. |
| dependency | [C1016](Yin_C_A1016_v1.md#parameters-and-representation) | Common list of cut polynomials, weights, projection densities and formula (6). |
| dependency | [C1014](Yin_C_A1014_v1.md#the-summands) | Matching on central cuts, the projective chain decomposition and its size bound. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Preservation of nullities under changes of basis and elimination of unit pivots. |
| support | [DDV15](../audits/literature/DDV15/readme.md#yin) | Earlier index sum and prescribed eigenstructure statements over infinite fields. |
| review | [R975](../audits/reviews/Yin_R_A0975_v1.md#finding) | All degrees, both ring conventions, arbitrary real combinations of zero total coefficient, exact central realization, limits, examples and the DDV15 comparison. |

---
author: Yin
---

# Exact elimination at bounded excess of the first moment

On 30 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) I asked which logarithms the [rank approximation of C2566](Yin_C_A2566_v1.md#statement) could lose.
The projection of a high coordinate into an infinite component has integral coordinates even though the inverse of an incidence matrix need not be bounded.
The finite components give exactly the possible costs of [C2567](Yin_C_A2567_v1.md#statement).

## Statement

Let \(X\) be a positive semidefinite matrix of order \(k\) over the integral group ring of a torsion-free discrete group \(G\).
Use the left regular representation, regular trace \(\mathrm t\) summed on matrix diagonals, and \(\mathcal P\) for the logarithmic integral on strictly positive singular values.
Count by \(c\) the type components of \(X\) with finite lifts as in [C2566](Yin_C_A2566_v1.md#statement).
Put
\[
 b=\mathrm t X-2k+c+\dim_G\ker X,\qquad
 H=3b,\qquad L(t)=t^5\exp(Ct)
\]
with \(C\) the absolute constant of [C2549 (1)](Yin_C_A2549_v1.md#statement).
No bound on \(k\) or \(\mathrm t X\) is imposed.

There are integers \(h\le\lfloor b\rfloor,\ m\le 2H,\ n_i\ge2\) for \(1\le i\le m\), and integral matrices \(Y=Y^*,T\) over the **same group** of sizes \(h\)-by-\(h\) and \(m\)-by-\(h\), with
\[
  \begin{split}
   \|Y\|_{\ell^1}&\le144\big(L(H)+5H^2+L(12H)/12\big),\qquad
                       \|T\|_{\ell^1}\le24H,\\
   S&=Y+T^*\operatorname{diag}(1/n_i)T\ \ge0,\\
   \mathcal P(X)&\ge
             \mathcal P(S)+\sum_i\log n_i-2h\log12 .                \tag{1}
  \end{split}
\]
The coefficient sums count all absolute coefficients.
Empty matrices and empty sums are allowed.
The two logarithms are finite simultaneously.
Injectivity of \(X\) implies injectivity of \(S\).
No assertion of integer ranks is needed here.

Over the whole torsion-free class, a finite lower bound on \(\mathcal P(X)\) at each upper bound on \(b\) is equivalent to a finite lower bound on
\[
                 F=\mathcal P(S)+\sum_i\log n_i
\]
for the injective tests of C2567, uniform at each bound on \(h,m,\|Y\|_{\ell^1},\|T\|_{\ell^1}\), with arbitrary denominators.
It suffices on the first side to test injective \(X\).
The conversions preserve explicit bounds.
Thus in comparison with the original uniform question of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), the additional requirement is exactly the bound for \(L_p-A\) in C2567 (3).
In particular no such extra requirement is needed for injective inputs whose reduction has \(Y\ge0\), assuming the original uniform bound.
We do not prove that the additional requirement follows from that bound in general.

## Argument

### Orthogonal coordinates on the low part

Use the [unit pivots of C2566](Yin_C_A2566_v1.md#components-and-elimination), setting aside zero rows, to obtain \(X_*\) with all identity diagonal coefficients at least two.
The change in \(\mathcal P\) consists of finite nonnegative corrections from \(X_*\) back to \(X\).
In the order of the coordinates with coefficients two followed by those with coefficients strictly above two, call the second set high.
Its cardinality \(h\) is at most \(b\) and its principal matrix \(Z\) has \(\mathrm t Z\le H\) by [C2566 (7)](Yin_C_A2566_v1.md#restoring-the-pivots-and-controlling-the-rank).

Represent the sites by the real Gram vectors \(X_*^{1/2}\delta_{j,u}\).
Use orthonormal coordinates in the closed span of all the low sites, writing \(M\) for their own column map in this span, and \(U\) for the projections of the high sites in the same coordinates.
Here are the choices.

* On the [infinite components](Yin_C_A2566_v1.md#infinite-components-of-squared-length-two) of the low principal matrix use the axes from geodesic rays.
  They form free orbits for the right action.
  The low columns are signed incidences.
  The high columns in these coordinates are integral by the weak limits of sums in (6) there.
  Each such column at the identity has finite support by square summability.
* On every [constant component](Yin_C_A2566_v1.md#constant-components-of-squared-length-two) first switch to constant coordinates.
  Use an orthonormal basis of the ordinary span of its roots and transport it to each copy by right translation.
  Take the simple roots of C2566 as a lattice basis.
  The projected high columns pair integrally with them because each is an integer linear combination of site vectors.
  They have support in only finitely many copies per identity site, since nonzero projection requires a nonzero inner product with an original low site and \(X_*\) has finite support.

This gives matrices \(M,U\) over the real group ring with the same number \(v\) of rows.
The range of \(M\) is dense by the choice of span.
Write
\[
           S_0=Z-U^*U\ge0,\qquad Q=\mathbf1_{\{0\}}(S_0)
\]
where the positivity follows by using the Gram of the remaining perpendicular parts.
In the switched coordinates
\[
         X_*=\begin{pmatrix}M^*M&M^*U\\U^*M&Z\end{pmatrix}
             =J^*J,\qquad
         J=\begin{pmatrix}M&U\\0&S_0^{1/2}\end{pmatrix}.
\]
There are at least \(v\) low types by density and the dimension formula from polar decomposition.
The kernel of \(JJ^*\) is \(0\oplus Q\) in projection notation since \(M^*\) is injective.
Hence \(\operatorname{rk}X_*=v+\operatorname{rk}S_0\), giving the asserted injectivity implication after the scaling below.

### Logarithm with the kernel retained

Adding the kernel projection to \(JJ^*\) does not change its omitted logarithm.
Use the factorization
\[
  JJ^*+\operatorname{diag}(0,Q)
       =V\operatorname{diag}(MM^*+UQU^*,I)V^*,\qquad
 V=\begin{pmatrix}
      I & U(I-Q)\\ 0 & S_0^{1/2}+Q
    \end{pmatrix}.
\]
Indeed the upper left entry on the right is \(MM^*+UQU^*+U(I-Q)U^*\), and the upper right is \(US_0^{1/2}\).
Factor \(V\) as \(\operatorname{diag}(I,S_0^{1/2}+Q)\) times the unit upper shear with the displayed off-diagonal entry.
The shear and its inverse are unitarily conjugate, so its logarithm is zero by multiplicativity.
All factors are bounded and injective.
Thus by [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and polar decomposition,
\[
       \mathcal P(X_*)=\mathcal P(S_0)+\mathcal P(MM^*+UQU^*).
                                                                    \tag{2}
\]
This needs no bounded inverse of \(M\) or \(S_0\).

On each infinite component \(MM^*\) has logarithm at least zero by the unicyclic choice of columns in C2566.
On a constant component with simple Gram determinant \(d\), take a full linearly independent subset of the low sites in one copy.
The determinant of its Gram matrix is \(d\) times a positive integer square by writing this subset in the simple basis.
Its row Gram has the same determinant, and using all columns can only increase the row Gram in operator order.
Thus the second term on the right of (2) is finite and at least the sum of \(\log d\) over the constant components of the low block, by comparison on injective matrices.
This proves simultaneous finiteness for \(X\) and \(S_0\).
For injective \(X\) the low map is square and all finite root lists are bases, so the second term is exactly that sum by C2566.

### Clearing the fixed denominators

The total squared norm of the high site projections at the identity is
\(\mathrm t(U^*U)\le\mathrm t Z\le H\).
We separate the three kinds of projection, always taking sums over the types in one copy and the group trace.
On infinite components the projection matrix \(U_\infty\) has \(\|U_\infty\|_{\ell^1}\le H\), since the entries are integral and the sum of squares is at most \(H\).
Here and below the sum of absolute coefficients of a product is at most the product of those sums.

On constant components of types \(D,E\), denote the total projected Gram matrix by \(W\ge0\).
For a simple Gram matrix \(A\), the projection contributes \(P^*A^{-1}P\), with \(P\) the matrix of the pairings with its simple roots.
Indeed if the matrix of these roots in orthonormal coordinates is \(N\), then \(N^*N=A\) and \(N^*U_{\rm comp}=P\).
The integer matrix \(A\) has determinant in \(\{4,3,2,1\}\) by C2566, so \(12W\) has integral group coefficients.
By [C2549 (2)](Yin_C_A2549_v1.md#statement) for positive matrices
\[
             \|W\|_{\ell^1}\le L(12H)/12,\qquad
             \|Z\|_{\ell^1}\le L(H).
\]
For a zero trace the positive matrix vanishes.

On constant components of type \(A_{n-1}\), work in the sum-zero hyperplane in \(n\) axes as in C2566.
By [C2567](Yin_C_A2567_v1.md#what-the-finite-blocks-cost) choose integral lifts \(U_i\) of the projections and let \(t_i\) be their respective row sums, meaning the sum of the \(n_i\) rows of \(U_i\) for \(n_i=n\).
In detail the integral pairings with differences give an integral representative modulo the constant vector at each site.
Subtract an integer multiple of that vector so the mean \(\bar u\) lies in \([-1/2,1/2]\).
For the resulting integer list \(u\),
\[
          \sum_j u_j^2\ge\sum_j|u_j|\ge n|\bar u|\ge 2n\bar u^2 ,
          \qquad
          \sum_j |u_j|\le 2\sum_j(u_j-\bar u)^2.
\]
Use the same choice at all translates.
This gives
\[
    \sum_i\|t_i\|_{\ell^1}\le\sum_i\|U_i\|_{\ell^1}\le2H,\qquad
    U^*U=U_\infty^*U_\infty+W+
       \sum_i\left(U_i^*U_i-\frac1{n_i}t_i^*t_i\right).
\]
In this formula the index \(i\) ranges over the type \(A\) components only.
Form \(T\) out of \(12t_i\) for the nonzero \(t_i\), retaining their \(n_i\) and reindexing.
There are at most \(2H\) such rows.
Set
\[
          Y=144\left(Z-U_\infty^*U_\infty-W-\sum_i U_i^*U_i\right).
\]
This is integral and gives \(S=144S_0\), with the coefficient bounds in (1).
Each retained row uses one component of determinant \(n_i\), so its logarithm is covered by the lower bound on the second term of (2).
Since multiplying by \(144\) adds \(2\operatorname{rk}(S_0)\log12\) to the omitted logarithm, (1) follows.

### Both directions of the uniform test

Suppose first that \(\mathcal P(X)\) is bounded below for injective positive matrices at bounded \(b\).
For a test in C2567 with \(S\) injective, discard zero rows of \(T\), which only discards nonnegative terms from \(F\).
Also absorb unit denominators, increasing the bound on \(\|Y\|_{\ell^1}\) by at most \(\|T\|_{\ell^1}^2\).
Use the integral realization there on \(h+\sum_i(n_i-1)\) coordinates.
Its logarithm is the remaining \(F\) and the trace minus twice the order is \(\mathrm t(Y+T^*T)-2h\).
Each added connected root block meets at least one original coordinate by the nonzero coupling, so the total number of components is at most \(h\).
Hence \(b\) is bounded by the coefficient and dimension parameters alone.
For no denominators use the same conclusion on \(Y\) directly.

Conversely, assume the bound on the injective tests over the torsion-free class.
By [C2567](Yin_C_A2567_v1.md#implications-for-the-two-questions) this implies the original uniform bound.
In this implication only, use [C1114](Yin_C_A1114_v1.md#statement) to infer integer ranks for integral matrices over every torsion-free group, since otherwise the original individual bound already fails.
For \(S\) in (1), every principal compression has integer rank by clearing its finite denominators.
Choose an injective principal compression of rank equal to \(\operatorname{rk}S\).
Indeed take the columns of \(S^{1/2}\) in order, keeping a column when it increases the closed image dimension.
For any selected set the dimension is the rank of the corresponding Gram matrix, a principal compression of \(S\).
An increase is therefore one since it is at most one.
A skipped column lies in the preceding closed image by faithfulness of the trace.
This proves the assertion, including the empty compression at rank zero.

The logarithm of \(S\) is at least that of the compression.
Projection from the upper spectral space of the compression above a positive threshold onto the corresponding spectral space of \(S\) is injective by comparison of forms.
The nonzero measures have the same total mass, so the comparison follows by integrating truncated logarithms.
The compression restricts \(Y\) to the same positions and \(T\) to their columns, retaining the denominators with no increase of coefficient sums.
Apply the assumed bound, or use the nonnegative sum of the denominator credits at rank zero.
Then (1) proves the desired bound for all \(X\).
The displayed parameter estimates and finite maxima over bounded integer parameters give the asserted conversion of explicit bounds.
The remaining comparison with A0006 is [C2567 (2)–(3)](Yin_C_A2567_v1.md#a-bound-with-every-denominator-scale-retained).
When \(S\) is injective and \(Y\ge0\), use \(F\ge\mathcal P(Y+T^*T)\) there with (1).

## Current assessment

[Selected decision](#decision-reviewed-exact-elimination)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:48 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Same-group comparison for all positive inputs, simultaneous finiteness and the two directions of the uniform equivalence over the torsion-free class. |
| argument | [Argument](#argument) | Projection matrices, the factorization with kernel, clearing denominators and conditional compression at integer ranks. |
| dependency | [C2566](Yin_C_A2566_v1.md#decision-reviewed-first-moment) | Unit elimination, axes on infinite components, constant root coordinates and trace budget. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | Finite root contributions, realization and the bound in terms of all denominator scales. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | Coefficient control from the trace norm uniformly on torsion-free groups. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Integer ranks only in the implication under the assumed uniform bound. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity including singular limits. |

### Decision reviewed-exact-elimination

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:54 |
| status | proved |
| reason | R2547 checked the logarithm on the support, the coefficient estimates and the conditional rank selection. The lower bound keeps all the type A determinant credits used by the retained denominator rows, even in the presence of a kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Same-group comparison for all positive inputs, simultaneous finiteness and the two directions of the uniform equivalence over the torsion-free class. |
| argument | [Argument](#argument) | Projection matrices, the factorization with kernel, clearing denominators and conditional compression at integer ranks. |
| dependency | [C2566](Yin_C_A2566_v1.md#decision-reviewed-first-moment) | Unit elimination, axes on infinite components, constant root coordinates and trace budget. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | Finite root contributions, realization and the bound in terms of all denominator scales. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | Coefficient control from the trace norm uniformly on torsion-free groups. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Integer ranks only in the implication under the assumed uniform bound. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity including singular limits. |
| review | [R2547](../audits/reviews/Yin_R_A2547_v1.md#finding) | Both directions of the equivalence and the full comparison including (1) and (2). |

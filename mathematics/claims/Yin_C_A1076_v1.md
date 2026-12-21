---
author: Yin
---
# Resolving singular systems with two errors measured on the original algebra

A point on an algebra can describe the geometry of a space of outputs even when none of the operators in the equations are bounded.
The estimate below separates the two errors.
It costs one missing rank at the equation and at most twice a missing rank at the whole system.
Both errors are computed from the point, without adjoining a single singular inverse.

## Statement

### The space seen through a block of rows

Let \(S,C\) be finite matrices of width \(n\) over a unital complex \(*\)-algebra \(A\), let \(C\) have \(p\) rows and set \(D=[S;C]\).
Fix a [quadratic point of C1072](Yin_C_A1072_v1.md#definition-by-comparison-and-splitting).
Use \(W\) for its form coordinates.
In its [tracial realization](Yin_C_A1074_v1.md#statement) put \(U=L^0(\mathcal M)\), use \(\mathrm t\) for the matrix trace summed over the state \(\tau\), and \(\|Y\|_1=\mathrm t(|Y|)\).
The rank \(r(X)\) is the trace of the support of \(X^*X\).

There is a unique orthogonal projection \(E\in M_p(\mathcal M)\) with
\[
     EU^p=\{Cz:z\in U^n,\ Sz=0\},\qquad \mathrm t(E)=r(D)-r(S).       \tag{1}
\]
Right columns here are columns over the affiliated algebra, with its closed operations.
For \(u,v>0\) put
\[
    P_{u,v}=vI+uS^*S+C^*C,\qquad K_{u,v}=CP_{u,v}^{-1} C^* .
\]
Then \(0\le K_{u,v}\le I_p\).
For \(0<v\le1\) one has
\[
 \boxed{
 \begin{aligned}
 \|K_{u,v}-E\|_1
 &\le r(S)-W(I+C^*C,uS^*S)\\
 &\quad +2\big(r(D)-W(I,v^{-1}D^*D)\big).
 \end{aligned}}                                                     \tag{2}
\]
Both deficits are nonnegative and tend independently to zero as \(u\rightarrow\infty\) and \(v\downarrow0\).
In particular \(K_{u,v}\rightarrow E\) in trace norm and strongly in the tracial representation, with no restriction on the relative speeds.

For **either** background of C1072 and a point \(F\) in it, take the exact rank \(r\) of that point when \(e=0\), or its tracial rank when \(e=1\).
Then
\[
 r(D)-r(S)=
     \lim_{a,u\rightarrow\infty}
        F\big(a C\mid [a\sqrt{2u}\,S;\ e a C]\big).                  \tag{3}
\]
The right side equals the left at every scale in the exact case.
In the quadratic case the specialization to rank preserves the algebra and all changes of variables.
In particular the tracial rank gives an exact point.

### Recovering the metric

For a positive boundedly invertible output metric \(G\in M_p(\mathcal M)\) set
\[
                  V_E(G)=\tfrac12\mathrm t_E\log(EGE|_E),
\]
with the trace restricted to the corner and zero in a zero corner.
For \(G=I+L^*L\) with \(L\) bounded, the finite observation integral
\[
       B_{u,v}(L)=\frac12\int_0^1
                W(P_{u,v},t C^*L^*LC)\,\frac{dt}{t}                 \tag{4}
\]
equals \(\tfrac12\mathrm t\log(I+LK_{u,v}L^*)\).
It differs from \(V_E(G)\) by at most
\(\tfrac12\|L\|^2\|K_{u,v}-E\|_1\).
For \(L\) over \(A\) acting boundedly the integrand uses only \(A\).
For general \(L\) use the recovered tracial representation to evaluate \(W\) on the enlarged algebra.
Rescaling and (1) give every metric.
A change of input by an invertible matrix over \(U\) preserves the solution space.
For an invertible bounded change \(T\) on the output with bounded inverse, if \(E'\) projects onto the transformed space, then
\[
              V_E(T^*G T)=V_E(T^*T)+V_{E'}(G).                     \tag{5}
\]

### Varying the point

Suppose a net of quadratic points converges pointwise to a quadratic point on \(A\).
If \(r(S),r(D)\) converge to their values at that point, the right side of (2) tends to zero **jointly** along the net and the two scales.
For any finite list of systems satisfying these rank conditions, all their solution projections converge jointly in tracial \(*\)-moments of the entries.
One can replace any of those projections by its \(K_{u,v}\) during the limit.
The volumes converge for fixed scalar matrix metrics, also via (4) along the joint limit after rescaling.
Thus under pointwise convergence, convergence of every matrix rank is equivalent to joint moment convergence of the projections of all finite systems.
No norm or moment bounds on generators occur in this criterion.

## Argument

### Dimension and the upper estimate

We use polar decomposition and the [inverse on the support in the affiliated algebra](Yin_C_A0837_v1.md#systems-on-affiliated-columns), denoted by \(\dagger\).
Every image \(XU^k\) is the range of its final projection \(XX^\dagger\), and the kernel is the range of \(I-X^\dagger X\).
Projections with the same range on affiliated columns agree, by multiplying each by the other on both sides.
On the range of a projection \(Q\), the rank of the restriction of \(X\) is \(r(XQ)\).
Its initial projection is a subprojection of \(Q\), with complement in \(Q\) exactly the kernel there.
The equality of initial and final traces therefore proves dimension addition for this restriction.

Apply this to \(C\) on the kernel of \(S\), where the remaining kernel is that of \(D\).
This gives (1).
The same reasoning gives the Sylvester rank axioms over \(U\).
Normalization, zero and direct sums follow from projections.
A product has rank at most that of its left factor by range inclusion and at most that of its right factor by kernel inclusion.
Project the image of an upper triangular block matrix onto the last output block.
Its image there has the rank of the last diagonal block, and its kernel in the original image contains the range of the first diagonal block.
Dimension addition gives the triangular inequality for ranks.
Pullback now gives the exact point on \(A\).

The matrix \(C P_{u,v}^{-1/2}\) is a contraction.
By [C1074 (2)](Yin_C_A1074_v1.md#representation-and-topology) and splitting,
\[
 \begin{split}
 \mathrm t(K_{u,v})+W(vI+C^*C,uS^*S)
      &=W(vI,uS^*S+C^*C)\ \le\ r(D).
 \end{split}
\]
Indeed the stacked matrix with \(S\) scaled by \(\sqrt u\) has unchanged kernel.
For \(v\le1\) the second term on the left is at least \(W(I+C^*C,uS^*S)\).
This bounds \(\mathrm t(K_{u,v})-\mathrm t(E)\) by the first deficit in (2).
That deficit decreases to zero since the observation there is
\(W_U(I,uX^*X)\) for \(X=S(I+C^*C)^{-1/2}\), of rank \(r(S)\).
Here \(W_U\) is the observation on \(U\) defined by the given trace, and the change of variables follows from (2) of C1074 by factoring out the base.
The second deficit decreases to zero by [C1074 (4)](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations).

### The lower estimate

Let \(J\) include the last \(p\) coordinates into the output of \(D\) and put
\[
           H=D^\dagger J E .
\]
By (1), \(JE\) takes values in the image of \(D\), so \(SH=0,\ CH=E,\ HE=H\).
In particular \(H^*P_{u,v}H=E+vH^*H\) with support \(E\).
Writing \(P=P_{u,v}\), the matrix
\[
         P^{1/2} H (E+vH^*H)^\dagger H^*P^{1/2}
\]
is the final projection of \(P^{1/2}H\).
Compress its upper bound by \(CP^{-1/2}\).
This gives
\[
         0\le K_0=(E+vH^*H)^\dagger\le K_{u,v},\qquad K_0\le E .
\]
Now \(HH^*\le D^\dagger(D^\dagger)^*\), and hence by adjoint symmetry and comparison on \(U\),
\[
 \begin{aligned}
 \mathrm t(E-K_0)&=W_U(I,vH^*H)=W_U(I,vHH^*)\\
 &\le W_U(I,vD^\dagger(D^\dagger)^*)\\
 &=r(D)-W(I,v^{-1}D^*D).
 \end{aligned}
\]
The last line integrates \(v/(\lambda+v)\) only on \(\lambda>0\) in the spectral measure of \(D^*D\), since \(D^\dagger(D^\dagger)^*=(D^*D)^\dagger\).
Taking the two positive differences from \(K_0\) proves
\(\|K_{u,v}-E\|_1\le\mathrm t(K_{u,v})-\mathrm t(E)+2\mathrm t(E-K_0)\), as required.
The uniform norm bound gives convergence in \(L^2\), hence strong convergence by testing first on the dense matrices of vectors from \(\mathcal M\) in tracial \(L^2\) and then using the uniform bound again.

For \(e=1\) the expression in (3) is exactly \(\mathrm t(K_{u,(2a^2)^{-1}})\) by (1) of C1074.
For \(e=0\) use the rank difference and invariance of rank under invertible row scaling.
This proves (3).

### Finite metric comparisons

Let \(Y=LC P^{-1/2}\), a bounded matrix.
Then by (2) of C1074
\[
       W(P,tC^*L^*LC)=\mathrm t\big(tYY^*(I+tYY^*)^{-1}\big).
\]
Indeed factor \(P+tC^*L^*LC\) through \(P^{1/2}\) on both sides.
Dividing by \(t\) leaves a bounded integrand, and integration gives (4) since \(YY^*=LK_{u,v}L^*\).
With \(E\) in place of \(K_{u,v}\), polar decomposition of \(LE\) gives \(V_E(I+L^*L)\).
For positive \(A_1,A_2\), the difference of the two operators \(A_i(I+tA_i)^{-1}\) is
\((I+tA_1)^{-1}(A_1-A_2)(I+tA_2)^{-1}\).
This proves the asserted error by trace norm contraction.
For general \(G\), take \(b>0\) so \(bG\ge I\) and subtract \(\tfrac12\mathrm t(E)\log b\) from \(V_E(bG)\).
The input assertion follows by bijective substitution on columns.
The bounded corner identity [C837 (3)](Yin_C_A0837_v1.md#projecting-a-solution-space) gives (5) since \(TE\) has closed range on Hilbert space and the same final projection on affiliated columns.
That identity applies to any projection by taking a bounded system with \(C=E\) and no equations.

### Joint limits

At any fixed scales both deficits in (2) converge along the net by hypothesis.
Each is monotone in its own scale, so choosing the two scales at the limit point controls all further scales eventually in the net.
For fixed \(u,v\) the entries of \(K_{u,v}\) are in the bounded part of the iterated localization of C1074.
Indeed this matrix is a compression of the graph projection of
\([\sqrt v I;\sqrt u S;C]\) onto the last rows, by the calculation in [C1074 (7)](Yin_C_A1074_v1.md#measuring-in-a-graph).
Thus moments of any finite family of these matrices at fixed scales converge by the trace topology there.
Each entry of a matrix has trace norm at most the summed trace norm of the matrix by compression.
In a fixed word in the entries of projections, telescoping therefore bounds the trace error on replacement by \(K_{u,v}\) by the sum of the corresponding errors in (2), since all entries are contractions.
Using first fixed scales and then their uniform estimates proves both assertions on joint moments.
For fixed positive invertible scalar matrix metrics, the logarithm in the corner can be evaluated on \(EGE+I-E\) in the full matrix algebra.
Its spectrum stays on a fixed compact subinterval of \((0,\infty)\), so polynomial approximation proves convergence of the volumes.
The error bound for (4) then applies along the joint limit.
Conversely take \(C=I\) to recover the trace of the kernel projection of each \(S\).

## Current assessment

[Selected decision](#decision-reviewed-two-errors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:32 |
| status | open |
| reason | The inverse of the stacked system on its support supplies a lower bound with an error on the original matrix, while splitting controls the upper error. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All affiliated systems, specialization, the two errors, metric formula, change of coordinates, varying points and the rank criterion. |
| argument | [Argument](#argument) | Support calculations, both estimates, bounded metric interpolation, joint limits and the converse. |
| dependency | [C1072](Yin_C_A1072_v1.md#decision-reviewed-shares) | Splitting, comparison, adjoint symmetry, normalization and the exact rank identification. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Affiliated realization, bounded graphs, rank, spectral calculus and trace topology on the bounded subalgebra. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated inverses on supports, projection ranges and the metric cocycle in a bounded corner. |

### Decision reviewed-two-errors

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:36 |
| status | proved |
| reason | The two observable rank deficits control the solution projection and its metric jointly. Preservation of changes of variables means applying the same matrix substitution or pullback before specialization. As R1033 shows, an inequality specific to quadratic cost can fail after specialization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All affiliated systems, specialization, the two errors, metric formula, change of coordinates, varying points and the rank criterion. |
| argument | [Argument](#argument) | Support calculations, both estimates, bounded metric interpolation, joint limits and the converse. |
| dependency | [C1072](Yin_C_A1072_v1.md#decision-reviewed-shares) | Splitting, comparison, adjoint symmetry, normalization and the exact rank identification. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Affiliated realization, bounded graphs, rank, spectral calculus and trace topology on the bounded subalgebra. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated inverses on supports, projection ranges and the metric cocycle in a bounded corner. |
| review | [R1033](../audits/reviews/Yin_R_A1033_v1.md#finding) | All singular systems, both independent errors, geometry and joint limits, including the precise substitution scope and all inputs. |

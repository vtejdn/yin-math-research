---
author: Yin
---

# Computability of traces of projections in a complex division closure

Consider the [unrestricted finite-rank test](../tasks/Yin_T_A0003_v3.md#contract).
A formula for an affiliated projection may use arbitrary complex constants, even constants of higher computational complexity than the group.
We show that this does not increase the computational complexity of the trace.
This separates the issue of recovering a kernel projection from the choice of constants.

## Statement

Let \(G\) be a finitely generated marked discrete group, \(B_G\) its word problem, and \(X\) an oracle with \(B_G\le_T X\).
Write \(U_G=L^0(\mathcal N(G))\), \(D_k(G)=\operatorname{Div}_{U_G}(kG)\), and let \(k_X\) be the field of complex numbers computable in \(X\).
Computability means approximation within \(2^{-j}\) on input \(j\), using rational real and imaginary parts.
For finite matrices write \(\operatorname{rk}\) and \(\nu\) for the affiliated image and kernel dimensions with the canonical group trace and the unnormalized matrix trace.

1. Every field automorphism of \(\mathbb C\) fixing \(k_X\) preserves the ranks of all matrices over \(\mathbb CG\) on applying it to their scalar coefficients.
   In particular the [countable coefficient test of C159](Yin_C_A0159_v1.md#statement) can use \(k_X\).
2. The rank of **each** finite matrix over \(D_{\mathbb C}(G)\) is lower semicomputable in \(X\).
   This means there is an \(X\)-computable increasing sequence of rational lower bounds with limit the rank, allowing repeated terms.
   In particular the trace of every orthogonal projection over \(D_{\mathbb C}(G)\) and every eigenvalue of a square matrix over \(k_X G\) are computable in \(X\).
   These conclusions allow torsion and require no soficity.
3. Suppose now \(G\) is torsion-free and \(A\) is a finite matrix over \(D_{\mathbb C}(G)\).
   Then
   \[
    \begin{split}
      &\nu(A)\text{ is computable in }X\\
      &\quad\Longleftrightarrow\
      \exists J\ge G\text{ finitely generated and torsion-free},\
            B_J\le_T X,\quad
                       p_{\ker A}\in M_n(D_{\mathbb C}(J)),          \tag{1}
    \end{split}
   \]
   where \(n\) is the number of inputs and the projection is included by the actual subgroup embedding.
   If \(A\) is over \(D_{\mathbb Q}(G)\), the last condition can equivalently use \(D_{\mathbb Q}(J)\), allowing a different overgroup.

The assertions about an individual matrix are nonuniform.
In particular no algorithm is given to read an arbitrary complex number from its name, to choose a chart from the word problem, or to recognize that an expression is defined.
Even for a rational group-ring matrix, one noncomputable nullity relative to its word problem would refute both [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) and complete deletion on its own torsion-free group.

## Argument

### An algebraic set given by its open complement

Here is the observation about complex coefficients.
Call a closed set in \(\mathbb C^s\) effectively closed in \(X\) if its complement is a union of rational open boxes enumerable in \(X\), in the \(2s\) real coordinates.
Suppose \(Y\) is such a set and is also Zariski closed over \(\mathbb C\), with no effectivity requirement on its equations.
Then \(Y\) has a Zariski-dense set of \(X\)-computable points.
If \(Y\ne\varnothing\), one sequence of such points can be computed uniformly in \(X\) for this particular set, using finitely many additional rational boxes and coordinate choices as constants in the algorithm.

Indeed take one irreducible component \(V\) and a smooth point on it outside the other components.
In a neighborhood of that point, after permuting coordinates, \(Y\) is the graph of a holomorphic map of \(d=\dim V\) complex coordinates into the remaining \(s-d\).
This is the smooth coordinate neighborhood used in the [interpolation argument of C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring), choosing a nonsingular coordinate projection on the tangent space.
There are closed rational boxes \(B,C\) with nonempty interiors in these coordinate spaces such that over every \(u\in B\) the section
\[
                        \{v\in C:(u,v)\in Y\}                      \tag{2}
\]
is a singleton and the graph over the interior of \(B\) is relatively open in the smooth locus.
To choose them take a small product neighborhood in the chart, first shrinking the box for the values around the point and then shrinking the box for the arguments by continuity.
In dimension zero use a singleton base and isolate the component point in the full coordinate box.
An empty list of value coordinates likewise needs no search.

For rational complex \(u\) in the interior the point of (2) is computable in \(X\) uniformly in \(u\).
Enumerate the open boxes excluded in the section, by testing whether their argument projections contain \(u\).
Search simultaneously over rational open boxes of diameter less than \(2^{-j}\) for one that together with finitely many excluded boxes covers \(C\).
A finite rational box cover is testable by subdividing at all faces and checking the resulting cells, including their boundaries.
Some small box contains the unique point, and compactness supplies a finite cover of the rest.
The center of any successful box approximates the point.

These computed points are dense in the graph over the open box by continuity, hence Zariski dense in \(V\), since a proper closed subvariety cannot contain a nonempty smooth coordinate neighborhood of an irreducible complex variety.
There are finitely many components.
Interleaving the finitely many sequences proves the claim.
The boxes, the permutations and the dimensions are just finite data, even when no procedure extracting them from a negative description of \(Y\) is supplied.

### All ranks on fixed supports

Fix a rectangular size and finite supports and let \(T(z)\) be the corresponding group-ring matrix with independent variables for all the coefficients.
For rational \(q\) put \(Y_q=\{z:\operatorname{rk}T(z)\le q\}\).
By [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) this is Zariski closed.
It is also effectively closed in \(X\).
Indeed on any bounded rational box choose a rational \(D>\|T(z)\|^2\) by the sum of absolute coefficient bounds.
With \(n\) inputs,
\[
  n-\operatorname{tr}\big((I_n-T(z)^*T(z)/D)^j\big)
                          \ \uparrow\ \operatorname{rk}T(z).        \tag{3}
\]
This follows by spectral calculus as in [C395](Yin_C_A0395_v1.md#rank-approximation-on-promised-expressions).
Each term is a real polynomial in the real and imaginary parts with rational coefficients computed by finitely many word tests.
On rational subboxes its strict inequality above \(q\) can be certified by rational interval bounds, which cover the whole strict locus by arbitrarily small subdivisions.
Enumerate over \(j\) and boxes, using interiors of the original bounding boxes to cover the parameter space.
This enumerates the complement of \(Y_q\).

Consequently \(Y_q\) is the Zariski closure of points in \(k_X^s\).
Any automorphism of \(\mathbb C\) fixing \(k_X\) preserves this closure, since it is a homeomorphism for the Zariski topology and fixes all these points.
This proves assertion 1, using that \(k_X\) is a countable conjugation-stable field.
For example division by any specified nonzero computable number is computable by first finding a positive lower bound for its modulus.
For the additional conclusion use precisely the field-invariance hypothesis of [C159](Yin_C_A0159_v1.md#a-field-controlling-ranks).

There is also a direct rank computation from below for each value, even if its original coordinates are not supplied to the algorithm.
Take \(r=\operatorname{rk}T(z_0)\).
The possible ranks at these sizes and supports have no strictly decreasing infinite sequence.
Indeed their sublevels would give a strictly descending chain of closed algebraic sets, impossible by finite generation of polynomial ideals.
Thus one can choose rational \(q>r\) with no rank in \((r,q]\).
Otherwise choose successively smaller ranks strictly above \(r\).
Then \(r\) is the maximum on the nonempty set \(Y_q\).
By the first part take an \(X\)-computable sequence Zariski dense in \(Y_q\).
The supremum of its ranks is \(r\), since a strict upper bound below \(r\) on the sequence would give the same weak bound on its Zariski closure by C128.
Use (3) with the computed points, taking rational lower approximations and running maxima, to approximate \(r\) from below.
This uses a single rational \(q\) and finitely many charts for the whole computation, independent of the requested precision.

### Division closure and coefficient-free trace bounds

Write a matrix \(Y\) over \(D_{\mathbb C}(G)\) as \(Y=D_0-C L^{-1}B\) with all four blocks over \(\mathbb CG\) and \(L\) of size \(l\) invertible in affiliated matrices.
This uses the finite Schur construction for the individual expressions and their direct sum, as in [C429, (5)](Yin_C_A0429_v1.md#rational-expressions-and-fixed-points).
Then
\[
           \operatorname{rk}Y
              =\operatorname{rk}\begin{pmatrix}D_0&C\\ B&L\end{pmatrix}
                    -l .                                           \tag{4}
\]
The two triangular eliminations are invertible in affiliated matrices and preserve rank.
The preceding lower approximation for the group-ring matrix proves assertion 2 for \(Y\).
For an orthogonal projection \(p\) apply it also to \(I-p\).
The sum of their ranks is the known matrix size.
Run the two lower bounds until they confine the trace to an interval of the requested length.
In particular a description of the complex constants in a formula for \(p\) is unnecessary for the **existence** of this trace algorithm.

As another consequence, every eigenvalue of any matrix over \(k_X G\) is computable in \(X\).
Indeed the sublevel loci of its pencil \(T-zI\) at rational thresholds below full rank are effectively closed in \(X\) by (3), now using computable coefficients and interval approximations.
They are Zariski closed by C128.
They are proper by bounded invertibility at sufficiently large \(|z|\), hence finite.
Every eigenvalue occurs in one of them by faithfulness of the trace.
The singleton-section argument therefore computes that eigenvalue, without a uniform enumeration assertion.

### Recovery in an overgroup

If the right side of (1) holds, use assertion 2 on \(J\).
The [subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserves all defined operations, the kernel projection and the trace.
This proves necessity without any assumption about the coefficient field of the input.

For sufficiency we explain why the [construction of C429](Yin_C_A0429_v1.md#the-criterion-for-an-individual-matrix) also works here.
Let \(T=I-(I+A^*A)^{-1}\), a bounded positive contraction with kernel equal to that of \(A\).
Its entries are in the same division closure by [Gram elimination](Yin_C_A0132_v1.md#argument).
The [free row and Gram formulas](Yin_C_A0124_v2.md#a-single-gram-inverse) use group letters and rational operations on the given matrix, including true affiliated inverses.
If the nullity is an integer these already recover the projection in a free extension with the same word problem bound.

Otherwise let \(\nu(A)=b+t\) with \(b\) a nonnegative integer and \(0<t<1\).
First reduce to a bounded positive scalar of nullity \(t\) by the free rows of [C429](Yin_C_A0429_v1.md#the-criterion-for-an-individual-matrix), including the scalar compression of [C248 v2](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar).
They use only the integer \(b\), the operator and fresh free letters.
With \(k,m\) as in C429 choose \(\delta=t^k<1/4\) and \(4m\delta<1-t<5m\delta\).
The strict inequalities are attainable because the interval for \(m\) has length \((1-t)/(20\delta)\).
Since \(t\) is computable in \(X\), the digit construction in (10) of C429 gives a subset \(I\) of the nonnegative integers decidable in \(X\) with
\[
                4\delta+\delta^2\sum_{j\in I}(1-\delta)^j
                                =(1-t)/m .
\]
The product, lamp and array calculation there gives a bounded matrix of this nullity, using only independent copies of the given scalar and the additional group letters.
Taking \(m\) copies of its positive Gram matrix as a supplementary block raises the total nullity of the block sum with \(T\) to \(b+1\).
Recover its kernel projection by the integer case and retain the original diagonal block.

The array group depends on the decidable set \(I\), and none of the other group constructions requires any operation on the coefficients of \(A\).
The free product, direct product, restricted wreath product and array word tests therefore retain the bound \(X\) exactly as in C429.
The resulting finitely generated group is torsion-free by those same normal forms and extensions.
All matrix operations preserve the complex division closure, and if the input is over \(D_{\mathbb Q}(G)\) they preserve the rational one.
This proves (1).

If the [unrestricted criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) holds on \(G\), then \(D_{\mathbb C}(G)\) equals the actual regular closure.
It therefore contains the kernel projections of all matrices over it, by matrix regularity with positive definite involution as used in [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
Thus every individual nullity over that division closure is computable in \(B_G\).
If this fails even for one rational group-ring matrix, complete deletion fails there and integer nullity fails since every integer is computable.

### Scope and provenance

The main investigation for Yin on 13 December 2026 UTC used effective closedness of the complex rank loci to remove the coefficient restriction from the necessity direction of C429.
The argument needs the full Zariski closedness on the space of coefficients.
The countability of the rank set alone does not supply the computable points.
The recovery in (1) takes place in an overgroup, with no assertion of descent to \(G\).

## Assessment history

### Decision computable-traces

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:06 |
| status | open |
| reason | The passage through a computable chart and the projection result for arbitrary constants await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coefficient invariance, individual lower approximations and trace and eigenvalue computability, both directions of (1) with arbitrary complex constants, and the obstruction to complete deletion. |
| argument | [Proof](#argument) | Effective sections of algebraic sets, support stratification, (1)–(4), choice of constants and overgroup construction. |
| dependency | [Rank sublevels](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closedness on finite supports, smooth coordinate neighborhoods, finite components and the descending chain condition. |
| dependency | [Countable fields](Yin_C_A0159_v1.md#decision-countable-coefficient-test) | The conclusion for any countable conjugation-stable field controlling complex ranks. |
| dependency | [Trace approximation](Yin_C_A0395_v1.md#rank-approximation-on-promised-expressions) | Polynomial trace approximation from word tests. |
| dependency | [Recovery](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Schur matrices, the integer and fractional constructions in assertion 4 and preservation of the word problem bound. |
| dependency | [Gram elimination](Yin_C_A0132_v1.md#argument) | Actual matrix inverses over a scalar division closure. |
| dependency | [Supplementary block](Yin_C_A0124_v2.md#a-single-gram-inverse) | Recovery by free rows at integer nullity. |
| dependency | [Scalar compression](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Removing the integer part and producing the bounded scalar. |
| dependency | [Inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup operators, projection and trace. |
| dependency | [Unrestricted witnesses](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of complete deletion with equality of the two closures. |
| dependency | [Matrix regularity](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Kernel projections over the actual regular closure. |

### Decision reviewed-computable-traces

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:17 |
| status | proved |
| reason | The independent review verifies the algebraic and effective chart argument, individual rank and trace algorithms, point eigenvalues and the full overgroup equivalence. The cited descending chain input is made explicit here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coefficient invariance, individual lower approximations and trace and eigenvalue computability, both directions of (1) with arbitrary complex constants, and the obstruction to complete deletion. |
| argument | [Proof](#argument) | Effective sections of algebraic sets, support stratification, (1)–(4), choice of constants and overgroup construction. |
| dependency | [Rank sublevels](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closedness on finite supports and the smooth coordinate neighborhood argument. |
| dependency | [Components](Yin_C_A0030_v1.md#components-and-exact-support) | Density on complex components by the constructible comparison. |
| dependency | [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Stacks, Lemma 10.31.3 for finite polynomial rings and termination of descending chains of algebraic sets. |
| dependency | [Descending ranks](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) | Application to decreasing rank sublevels at fixed supports. |
| dependency | [Coordinate charts](../audits/literature/dO14/Yin_U001.md#do14-u001) | The implicit function theorem for the local graph on a smooth component. |
| dependency | [Countable fields](Yin_C_A0159_v1.md#decision-countable-coefficient-test) | The conclusion for any countable conjugation-stable field controlling complex ranks. |
| dependency | [Trace approximation](Yin_C_A0395_v1.md#rank-approximation-on-promised-expressions) | Polynomial trace approximation from word tests. |
| dependency | [Recovery](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Schur matrices, the integer and fractional constructions in assertion 4 and preservation of the word problem bound. |
| dependency | [Gram elimination](Yin_C_A0132_v1.md#argument) | Actual matrix inverses over a scalar division closure. |
| dependency | [Supplementary block](Yin_C_A0124_v2.md#a-single-gram-inverse) | Recovery by free rows at integer nullity. |
| dependency | [Scalar compression](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Removing the integer part and producing the bounded scalar. |
| dependency | [Inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup operators, projection and trace. |
| dependency | [Unrestricted witnesses](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of complete deletion with equality of the two closures. |
| dependency | [Matrix regularity](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Kernel projections over the actual regular closure. |
| support | [Singleton section](../literature/pdf/GHR11--arxiv-v2.pdf#page=9) | Galatolo, Hoyrup and Rojas, arXiv v2, Proposition 2.6.1(1),(3) and Remarks 2.6.1(1) for the compact singleton computation, proved directly in the argument. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0388_v1.md#computable-traces) | The full statement and proof, including arbitrary complex constants, all actual inputs and the nonuniformity of the algorithms. |

## Current assessment

[Selected decision](#decision-reviewed-computable-traces)

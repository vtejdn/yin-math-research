---
author: Yin
---

# Finite equations for an inverse over noncommuting subgroups and a logarithmic height bound

The first subgroup in the [inverse test of C2161](Yin_C_A2161_v1.md#statement) can be nonabelian.
With finite intersections, a list of complex linear relations on the first subgroup gives a finite system on the second.
Without any further algebraic hypothesis on the groups the coefficients can be complex.
When the first group is virtually locally indicable, one can bound the degrees and heights of all the required numbers.
The second subgroup can then be tested by **integral** matrices, allowing singular ones.

I obtained the result for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The key is to detect each coordinate of a linear relation by a one-parameter rank drop on a finite direct power.
The height estimate of [C1271](Yin_C_A1271_v1.md#statement) then controls the exceptional parameter.

## Statement

Use discrete \(G\), subgroups \(H,K\) and a union \(\Omega\) of double cosets \(H g K\).
Impose the three graph hypotheses of [C2161](Yin_C_A2161_v1.md#statement), including the bound \(b\) on common \(K\)-neighbors of distinct \(H\)-vertices, but **no** abelian hypothesis.
Require in addition that
\[
                        |H\cap g K g^{-1}|\le e
                                     \qquad(g\in\Omega)             \tag{1}
\]
for a finite \(e\).
Use the same notation for group von Neumann algebras, affiliated rings and the measure closure \(\mathcal V_\Omega\).
Take an injective \(k\)-square matrix \(A\) over \(\mathbb ZG\) with at most \(s\) occupied pairs of matrix position and group label.
Put \(B=2+|A|_1\) with the sum of absolute coefficients.

1. Membership of \(A^{-1}\) in \(M_k(\mathcal V_\Omega)\) is equivalent to solvability over \(U_K\) of the finite equations (7) below.
   Under this condition there is a representation
   \[
                   A^{-1}=D^\dagger J C^\dagger E                  \tag{2}
   \]
   with \(D\) injective over \(\mathbb ZH\), \(C\) injective over \(\mathbb CK\), and \(J,E\) made of zeros and group elements.
   The matrix sizes and numbers of terms are bounded in terms of \(k,s,b,e\).
   The relative inverses in this assertion use the actual subgroup algebras.
   In particular the representation uses just finite sums of products from the two actual division closures, with one group translation between them.
2. Suppose \(H\) has a locally indicable subgroup of index at most \(j\).
   Fix \(k,s,b,e,j\).
   There are constants \(c,c_0\ge1\) and an integral matrix \(C_0\) over \(K\), possibly singular, with bounded sizes and number of occupied positions and \(|C_0|_1\le B^{c_0}\), such that
   \[
       b_A(t^2/c)\le b_D(t)+b_{C_0}(B^{c_0}t)
                            \qquad(t>0).                           \tag{3}
   \]
   This assumes the membership in part 1.
   Here \(b_X(t)\) denotes the trace of the positive singular values in \((0,t]\), summed over coordinates.
   All bounds are independent of the labels and of the coloring constants.
3. For these matrices individual determinant class and complexity-controlled lower bounds on \(K\) transfer separately to \(A\).
   In fact, for \(K\) also having a locally indicable subgroup of bounded index,
   \[
                    \mathcal P_G(A)\ge-C_1\log(2+|A|_1)              \tag{4}
   \]
   with \(C_1\) depending only on the indicated fixed parameters and this additional index bound.
   The logarithm omits zero and uses the summed trace.

In part 2 the order bound \(e\) can be taken to be \(j\) once the intersections are finite.
A finite subgroup meets the locally indicable subgroup trivially and its elements therefore occupy distinct cosets.
In particular one can take two locally indicable subgroups with quasiconvex orbits in a free vertex action on a bounded-valence hyperbolic graph, with \(H\) malnormal and all indicated intersections trivial, and a fixed finite union of the double cosets.
Indeed the [common neighbor argument of C2161](Yin_C_A2161_v1.md#common-neighbors-in-the-graph-action) uses only quasiconvexity and almost malnormality of the first subgroup, and quasiconvexity of the second.
The estimate assumes no rank or logarithmic bound on the ambient group.
It still requires the stated approximation of the individual inverse.

## Argument

### Bounding the coefficients of a complex linear relation

We need a fact about a group \(H\) with a locally indicable subgroup of index at most \(j\).
Here locally indicable means that every nontrivial finitely generated subgroup maps onto the infinite cyclic group.
Let \(D\) be an arbitrary integral matrix on \(H\).
Set \(P=I-DD^\dagger\).
For a finite list of columns \(v_a\), each supported on a single group label with coefficient one in one row, consider
\[
                        \sum_a c_a P v_a=0,\qquad c_a\in\mathbb C.    \tag{5}
\]
The bounded columns in this equation can be viewed as vectors in the trace Hilbert space, by evaluating at the identity.
Take a basis among them and express every other column in this basis, treating the zero space separately.
At fixed matrix sizes, length of the list, \(j\) and number of occupied coefficient positions in \(D\), every resulting coordinate is a root of a nonzero integral polynomial of bounded degree with coefficients at most \((2+|D|_1)^C\) in absolute value.
Here \(|D|_1\) is the absolute coefficient sum and the constants are independent of the labels and \(H\).

Suppose the basis has length \(m>0\), given by \(P v_1,\ldots,P v_m\).
For a test column \(v\) and a basis position \(i\), let \(\gamma\) be its coordinate at \(i\).
On \(H^m\) take the alternating tensor \(w(z)\) of the \(m\) columns \(v_1,\ldots,v_m\) after replacing \(v_i\) by \(v-z v_i\).
This is the sum of the \(m!\) ordered tensors with the corresponding signs.
Use all tuples of row indices for its rows.
The group-ring column is affine in \(z\).
By the trace product identification with Hilbert tensor products,
\[
                     P^{\otimes m}w(z)=0
                                      \quad\Longleftrightarrow\quad z=\gamma .
\]
Indeed the other basis terms in \(P v\) give repetitions, and the alternating tensor on the basis is nonzero by applying its dual coordinate functionals.

Form the horizontal block matrix \(U\) of the \(m\) maps acting by \(D\) in one slot and identities in the others.
Its closed image complement has projection \(P^{\otimes m}\).
The individual complementary projections act on separate factors and their product projects onto the common kernel of the adjoint maps.
Hence \([U,w(z)]\) has strictly larger rank than \(U\) at every \(z\ne\gamma\), and equal rank at \(\gamma\).

The product of \(m\) copies of the locally indicable subgroup is locally indicable by projecting a nontrivial finitely generated subgroup to a nontrivial factor image.
Its index is at most \(j^m\).
Thus the rank increment when positive is at least \(j^{-m}\), by the [complex integer ranks in JZLA20](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) on that subgroup and the finite-index trace calculation used in [C1271](Yin_C_A1271_v1.md#statement).
In detail the matrix on coset coordinates of an index \(b\) subgroup has summed trace on the range projection equal to \(b\) times the original, by right translation of the diagonal entries.
As \(z\to\gamma\), \(z\ne\gamma\), there is therefore at least \(j^{-m}\) trace of positive singular values at most \(\|[U,w(z)]-[U,w(\gamma)]\|\).
This follows by intersecting the input kernel at \(\gamma\) with the high spectral space at \(z\).
The norm stays bounded near \(\gamma\), so the omitted logarithm tends to \(-\infty\).

Apply [C1271 (2)](Yin_C_A1271_v1.md#statement) with the integral coefficients of \(D\) as parameters together with \(z\), and the labels as marked letters in the indicated product factors.
Only a bounded finite collection of templates is needed, by specifying the occupied positions, basis choice and placement of the labels, allowing equalities when evaluated.
If every polynomial on the resulting finite list became either identically zero in \(z\) after fixing the integer parameters or nonzero at \(\gamma\), the estimate would be bounded below in a neighborhood of \(\gamma\).
Indeed the identically zero specializations are omitted in the bound and the remaining terms have bounded absolute logarithms there.
The divergence just proved forces at least one nonzero specialized polynomial to vanish at \(\gamma\).
Its degree is bounded and substituting the integer parameters gives the claimed coefficient bound.
This proves the assertion about (5), using just a single moving scalar in the final rank test.

### The finite equations

Use [C2161 (5)–(8)](Yin_C_A2161_v1.md#separating-the-translates-in-the-inverse-equation), which require no commutativity.
In its notation
\[
  A=\sum_i a_i A_i=L D,\quad D=\operatorname{col}_i A_i,\qquad
  L=[a_1 I_k,\ldots,a_h I_k],\qquad h\le s.
\]
Let \(S_i\) represent the left \(K\)-cosets in
\[
                  \Omega\cap a_i^{-1}
                      \left(K\cup\bigcup_{j\ne i} a_j\Omega\right),
\]
of number at most \(1+(h-1)b\).
Make the same matrix \(J\) inserting one block \(x I_k\) at output \(i\) per \(x\in S_i\).
Put \(P=I-DD^\dagger\).
It is over \(M_H\).
By the cited separation, membership implies \(D A^{-1}=J Z'\) for some matrix \(Z'\) over \(U_K\).
Conversely it suffices to solve
\[
                     L J Z'=I_k,\qquad P J Z'=0.                   \tag{6}
\]
Indeed \(D\) is injective and its image on affiliated columns is the module of \(I-P\).
Thus the second equation gives \(JZ'=D u\), with \(u=D^\dagger JZ'\), and the first gives \(A u=I_k\).
All labels used in \(J\) belong to \(\Omega\), so this recovers the inverse in the required closure, by bounded truncation and continuity in measure as in C2161.
Moreover the homogeneous equations have only the zero solution over \(U_K\) since \(A\) is injective and \(J\) is injective on \(K\)-columns by the independence of the distinct \(xK\) in each block.

The first equation of (6) is already a finite system over \(\mathbb ZK\) on splitting the outputs by left \(K\)-cosets, as in [C2161 (9)–(10)](Yin_C_A2161_v1.md#equations-on-the-second-subgroup).
For the second, group the finitely many labels of \(J\) by their double cosets \(H g K\).
In each block decompose each label as \(h_x g k_x\).
For a single output column the equation on this double coset is of the form
\[
                          \sum_a P v_a g y_a=0 ,
\]
where \(v_a\) is a coordinate column times \(h_x\), and \(y_a\) is the corresponding unknown entry multiplied on the left by \(k_x\).
By [C1973](Yin_C_A1973_v1.md#relations-on-one-double-coset), distinct double cosets separate.
Let \(L_g=H\cap g K g^{-1}\).
The last equation is equivalent to vanishing of the following tensor over \(\mathbb C\):
\[
                    \sum_a\sum_{\ell\in L_g}
                        P v_a\ell\otimes (g^{-1}\ell^{-1}g)y_a ,
\]
where the notation sums over the entire column list \(a\) and separately over all \(\ell\in L_g\).
Indeed after multiplying on the right by a common clearing unit in \(U_K\) we may assume all the second factors bounded.
At any labels \(h\in H,k'\in K\) the array of this tensor equals the coefficient of the displayed product sum at \(h g k'\).
Every decomposition of that point occurs once by the changes \(h\mapsto h\ell,\ k'\mapsto(g^{-1}\ell^{-1}g)k'\).
The convolution formula follows by trace Hilbert approximation or the matrix coefficient inner product.
The Fourier maps separate bounded factors, and hence separate finite algebraic tensors by choosing evaluations on finite-dimensional spans, as in [C2052 (9)–(10)](Yin_C_A2052_v1.md#an-ordered-product-in-the-idempotent-identity).
Cancel the common clearing unit to conclude.

Write the first factors in a basis selected from that finite list as in (5), applied to the \(v_a\ell\).
Each basis coefficient in the tensor must vanish.
These are ordinary linear equations over \(\mathbb CK\) for the unknown entries of the column.
They use the same coefficient matrix on every output column.
Putting the systems together gives
\[
                                C Z'=E ,                           \tag{7}
\]
with \(E\) the inclusion of the \(k\) coordinates for the identity output in the first equation of (6).
The number of coset equations, basis choices and coefficient slots is bounded by the parameters of part 1, since there are at most \(kh(1+(h-1)b)\) inputs to \(J\), the first equation uses at most that many translation blocks, and averaging uses at most \(e\) terms per position.
The homogeneous argument proves injectivity of \(C\), since a nonzero kernel projection would have a nonzero column over \(U_K\).
Thus \(Z'=C^\dagger E\) when a solution exists.
Both \(D^\dagger,C^\dagger\) have rational entries on their own groups by injectivity and [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic), using the finitely generated support subgroups first.
This proves part 1.

### Replacing the numbers by integral matrices

Under the index bound on \(H\), every scalar coordinate just used is algebraic with degree bounded and a defining integral polynomial of height at most \(B^c\) by (5), enlarging a constant \(c\) here and below.
Height of an integral polynomial here means the maximum absolute coefficient.
The integer coefficients from the original matrix have modulus at most \(B\).
Use a separate variable for each of the boundedly many algebraic coordinates, keeping the entries as polynomials with integer coefficients times group labels, before collection.
For each variable choose the primitive integral minimal polynomial of its value with positive leading coefficient.
Its height is still at most \(B^c\).
Indeed the leading coefficient divides that of the given polynomial by primitive factorization over the integers, and its roots are among those of the given polynomial, whose moduli are at most one plus its height by the geometric series estimate.
Expanding the product of the linear factors proves the claim.

On the power basis of the corresponding rational polynomial quotient, multiplication by the variable has the rational companion matrix.
The dimension is bounded and numerators and denominators are at most \(B^c\).
Evaluation at all the distinct complex roots diagonalizes this matrix by the Vandermonde change of coordinates, of norm and inverse norm at most \(B^c\) after another enlargement.
For the inverse bound the square of the Vandermonde determinant is a nonzero symmetric integral polynomial of bounded degree in the roots, hence a rational number with denominator at most a bounded power of the leading coefficient by the elementary symmetric polynomial identities.
The cofactor bound now suffices.

Take tensor products of these finite spaces, with each variable acting on its own space.
No independence of the chosen algebraic numbers is required.
After the changes of coordinates the new rational matrix over \(K\) is a direct sum over **all** choices of one root per variable, including the actual \(C\).
Some other blocks may be singular.
Clear all denominators by a common positive integer of size at most \(B^c\), by the bounded number of slots and the bounds on the rational entries.
This gives \(C_0\) with the asserted size, term and coefficient bounds.
In the case of no variables use the identity scalar space.

By the two-sided singular comparison under bounded invertible multipliers in [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values), including the scalar used in clearing,
\[
                         b_C(t)\le b_{C_0}(B^{c_0}t).
\]
Indeed the direct sum includes every positive singular value of the particular block in the sense of trace counts.
The invertible multipliers preserve total rank and increase singular values in trace order by at most the product of their norm bounds.
This gives the inequality also at atoms using complementary strict upper counts.
In (2) we have \(\|E\|=1\) and \(\|J\|\) bounded in terms of \(k,s,b\).
The truncation argument of [C2161 (3)](Yin_C_A2161_v1.md#size-integer-coefficients-and-powers) gives (3) after increasing \(c,c_0\).

### The logarithm

For each matrix \(X\) put \(I_X=\int_0^1 b_X(u)\,du/u\), which is the integral of the negative logarithmic part with zero omitted.
Integration of (3) gives
\[
                       I_A\le 2 I_D+2 I_{C_0}+O(\log B).
\]
Indeed the extra intervals have lengths \(\log c\) and \(c_0\log B\) and the ranks are bounded.
For either integral comparison matrix the positive logarithmic part is \(O(\log B)\) by the coefficient bound and the size.
By [C1271 (3)](Yin_C_A1271_v1.md#statement), \(I_D=O(\log B)\), and also \(I_{C_0}=O(\log B)\) under the second index bound.
This proves (4).
For arbitrary \(K\) use the respective integral lower bounds there instead, padding by zeros for rectangles.
At fixed \(k,|A|_1,b,e,j\) the bound on \(s\) is automatic, so only a bounded input budget on \(K\) is required.
This establishes both transfers without asserting that all inverses are in the indicated measure closure.

## Current assessment

[Selected decision](#decision-reviewed-nonabelian-equations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:24 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonabelian finite system for a measure-approximable inverse, conditional transfer of individual and budget bounds, algebraic coordinates, integral realization of all root choices, the uniform logarithmic height estimate and geometric case. |
| argument | [Argument](#argument) | Projection on a direct power and its single-scalar rank drop, clearing the finite intersections, finite equations over the second subgroup, companion matrices and integration of positive singular comparisons. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Separation (5)–(8) before the abelian assumption, first coset equation, inverse truncation, and geometric bound on neighbors. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Complex parameter estimate (2) and fixed number of positions estimate (3) at bounded index, including finite-index trace scaling. |
| dependency | [JZLA20 U001](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Complex integral ranks on locally indicable groups, as applied in C1271. |
| dependency | [C1973](Yin_C_A1973_v1.md#decision-reviewed-each-double-coset) | Independence of different double cosets after common clearing. |
| dependency | [C2052](Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Finite intersection averaging and separation of bounded tensors by their Fourier coefficients. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion of injective rectangular matrices on the subgroups. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Trace singular comparison at strict counts, including rank preservation under boundedly invertible changes. |

### Decision reviewed-nonabelian-equations

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:28 |
| status | proved |
| reason | I accept the recovery over noncommuting subgroups, the coordinate and integral realization bounds and the logarithmic height result with the finite intersection and index hypotheses as stated. The inverse approximation is still needed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonabelian finite system for a measure-approximable inverse, conditional transfer of individual and budget bounds, algebraic coordinates, integral realization of all root choices, the uniform logarithmic height estimate and geometric case. |
| argument | [Argument](#argument) | Projection on a direct power and its single-scalar rank drop, clearing the finite intersections, finite equations over the second subgroup, companion matrices and integration of positive singular comparisons. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Separation (5)–(8) before the abelian assumption, first coset equation, inverse truncation, and geometric bound on neighbors. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Complex parameter estimate (2) and fixed number of positions estimate (3) at bounded index, including finite-index trace scaling. |
| dependency | [JZLA20 U001](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Complex integral ranks on locally indicable groups, as applied in C1271. |
| dependency | [C1973](Yin_C_A1973_v1.md#decision-reviewed-each-double-coset) | Independence of different double cosets after common clearing. |
| dependency | [C2052](Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Finite intersection averaging and separation of bounded tensors by their Fourier coefficients. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion of injective rectangular matrices on the subgroups. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Trace singular comparison at strict counts, including rank preservation under boundedly invertible changes. |
| review | [R2131](../audits/reviews/Yin_R_A2131_v1.md#finding) | Independent verification of the full statement and argument, including scalar rank drops on direct powers, all algebraic choices in the integral realization and the logarithmic transfer. |

---
author: Yin
---

# Ordered products at two or more kernel coordinates

## Statement

Let \(H\) be a finitely generated torsion-free group, let \(m\ge1\), and take \(T\in M_m(\mathbb CH)\).
For **each** integer \(D\ge2\) there is a torsion-free group \(J=\langle x,y\rangle\) with an embedded copy of \(H\) and the following properties.
The group admits the height \(y\mapsto1,\ x\mapsto0\), with kernel \(N\).
Write \(x_j=y^{-j}xy^j\).
There is a map \(N\to\bigoplus_\mathbb Z\mathbb Z\) taking the \(x_j\) to their freely independent abelian basis elements, and **every \(D\) consecutive \(x_j\)'s freely generate**.
In particular the hypotheses of [C415, single direction](Yin_C_A0415_v1.md#a-single-direction) hold.

We use the following set of words for some finite \(d\).
\[
      \mathcal L_d=
       \big\{x_{d-1}^{e_{d-1}}\cdots x_1^{e_1}x_0^{e_0}:
                                 e_j\in\{-1,0,1\}\big\}.            \tag{1}
\]
Each index may be used only once and all indices occur in decreasing order.
All letters in a nonempty support can even be taken at indices divisible by \(D\).
Every nonzero member of the complex span of these words is an affiliated unit, by [the ordered scalar calculation](Yin_C_A0415_v1.md#scalar-expressions-with-the-variables-in-a-prescribed-order).

There is an \((m+1)\)-square matrix
\[
                        P=\begin{pmatrix}1&R\\ C&E\end{pmatrix}
                \quad\text{over }\operatorname{span}_{\mathbb C}\mathcal L_d
\]
with
\[
                       E-CR=-T                                      \tag{2}
\]
in the original group algebra embedded in \(\mathbb CJ\).
Thus \(P\) has the nullity of \(T\) and these two matrices have a nonzero finitely supported right kernel simultaneously.
Upon replacing the \(x_j\) in (1) by commuting indeterminates, the same complement is the **negative augmentation** of \(T\).

There is also a square pencil of some finite size \(n\),
\[
                  M=A_0+x A_1+y A_2,\qquad
                  n-\operatorname{rank}_{\mathbb C(z)}(A_0+z A_1)
                                                              =m+1,  \tag{3}
\]
with \(A_1,A_2\) disjoint diagonal projections and with \(\nu_J(M)=\nu_H(T)\).
Here \(\nu\) is the group kernel dimension with **unnormalized** matrix trace.
The coefficients of \(P\) and \(M\) can be taken integral if \(T\) has integral group coefficients.
By group-ring row and column operations with invertible matrices, \(M\) reduces to \(T\) with an identity summand.
In particular, writing \(D_J\) for the actual division closure of \(\mathbb CJ\) in \(U_J=L^0(\mathcal N(J))\), the kernel projections of \(T,P,M\) all have entries in \(D_J\) or all fail this membership.
This last comparison is within **one overgroup** and does not descend membership from \(D_J\) to \(D_H\).

### The case of two coordinates

For \(m=1\) one may in particular take
\[
 \begin{split}
           X_i&=r_i s_i,\qquad Y_i=r_i^{-1}s_i^{-1},
                       \qquad [X_i,Y_j]=1\quad(i>j),\\
            R&=\sum_i c_iY_i,\qquad C=\sum_i X_i,\qquad
            E=\sum_{i\ne j}c_j X_iY_j,\qquad T=\sum_i c_i X_iY_i.    \tag{4}
 \end{split}
\]
Here \(r_1,s_1,\ldots,r_k,s_k\) are \(x_j\)'s at distinct decreasing indices.
In particular \(X_iY_i=[r_i,s_i]\) uses the convention \([r,s]=rsr^{-1}s^{-1}\).
We may specify any finite list of elements of \(H\) for the \(X_iY_i\), with no imposed commutation among these elements.
All mixed terms in \(E\) have representatives in (1).
The commutation relations of (4) are only required for \(i>j\).

These statements have the following consequences, for any fixed \(D\ge2\).

* The scalar analytic zero-divisor assertion for all torsion-free groups is equivalent to injectivity of every \(P\) in (4) with \(T\ne0\), or of the corresponding \(M\) of edge defect **two**.
  The assertion means that every nonzero complex group-ring scalar acts injectively by left convolution.
* [A0002](../tasks/Yin_T_A0002_v1.md#contract) is equivalent to the absence of a nonzero finite-support kernel in the same tests with \(T\ne0\).
  The condition uses the nonzero collected element \(T\), not merely a nonempty list.
* For [A0001](../tasks/Yin_T_A0001_v1.md#contract), it suffices to prove integer ranks of all square matrices on the ordered lists (1), allowing unbounded size.
  It also suffices to prove integrality just for the matrices \(P\) in (2), or just the pencils in (3) produced below, allowing \(m\) to vary.
  One may take integral coefficients and test just for nullity \(1/2\) in these last two families.

There is an unconditional distinction from the one-dimensional defect test.
Even with \(m=1\), the commuting matrix of \(P\) can have rank one while its actual rank is two.
Thus the scalar rule for an ordered sum in (1) cannot simply be applied to a commuting determinant of a matrix of such sums.
This does not exhibit a nonintegral rank.

## Argument

### Prescribing the diagonal products

We first construct a torsion-free overgroup \(L\) of \(H\) with pairs \(\rho_i,\sigma_i\) for a prescribed finite list \(h_1,\ldots,h_k\) from \(H\).
Use \(k\ge1\) and enlarge the list to contain generators of \(H\), even if some of the coefficients to be attached to these generators will be zero.
An identity label is allowed.
We require
\[
        U_i=\rho_i\sigma_i,\qquad V_i=\rho_i^{-1}\sigma_i^{-1},
     \qquad U_iV_i=h_i,\qquad [U_i,V_j]=1\quad(i>j).                \tag{5}
\]
Proceed in increasing order.
Adjoin \(U_i\) as a stable letter centralizing the subgroup generated by all earlier \(V_j\).
This is an HNN extension identifying that subgroup with itself by the identity.
Put \(V_i=U_i^{-1}h_i\).
The height of the new stable letter is one and that of \(V_i\) is minus one.
Thus \(U_i^{-1},V_i\) have infinite order.
Adjoin a further HNN letter \(\rho_i\) with
\[
                    \rho_i^{-1} U_i^{-1}\rho_i=V_i
\]
and put \(\sigma_i=\rho_i^{-1}U_i\).
These choices give (5).
Torsion-freeness and injectivity at each step follow by [HNN normal form](Yin_C_A0377_v3.md#normal-form-source) and the [Bass–Serre tree](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability), since a finite-order element fixes a vertex in the tree without inversions.
This permits arbitrary relations inside \(H\).

### Putting all the labels on one orbit

Choose \(2k\) positive multiples of \(D\) in strictly decreasing order \(j_1>\cdots>j_{2k}\) with all their nonzero ordered differences distinct.
One can use \(D\) times the powers \(2^0,\ldots,2^{2k-1}\), since after division by \(D\) the exponent of two in any positive difference gives the smaller exponent and then the larger exponent is determined.
Let \(S\) be this index set.
Define \(a:\mathbb Z\to L\) by \(a(j_{2i-1})=\rho_i,\ a(j_{2i})=\sigma_i\), with all other values equal to the identity.
Use the restricted direct sum \(L^{(\mathbb Z)}\) and the translates \(a_j(t)=a(j-t)\).
Let \(F_D\) be a free group with basis \(v_0,\ldots,v_{D-1}\) and write \(\bar j\) for the residue of \(j\) in \(\{0,\ldots,D-1\}\).
In the direct product
\[
                 L^{(\mathbb Z)}\times\mathbb Z^{(\mathbb Z)}\times F_D
\]
put \(x_j=(a_j,e_j,v_{\bar j})\), where \(e_j\) is the \(j\)-th integral basis vector.
The simultaneous shift sends \(x_j\) to \(x_{j+1}\) by translating the first two coordinate arrays forward and cyclically permuting the last basis.
Adjoin \(y\) with \(y^{-1}x_j y=x_{j+1}\) via this semidirect product.
Let \(x=x_0,\ J=\langle x,y\rangle\).
The entire ambient product and its cyclic extension are torsion-free.
The kernel \(N\) of height in \(J\) is generated by all the \(x_j\), by moving powers of \(y\) to the left.
Its second coordinate gives the required independent degrees.
The last coordinate proves freeness on every \(D\) consecutive indices.

Take \(r_i=x_{j_{2i-1}}\), \(s_i=x_{j_{2i}}\) and \(X_i,Y_i\) as in (4).
At coordinate \(t=0\) of the first factor these give \(U_i,V_i\).
For \(t\ne0\), at most one element of \(S\) has \(j-t\in S\), by the ordered difference condition.
Thus at that coordinate at most one of all the \(r_i,s_i\) can be nonidentity.
The products \(X_iY_i\) and all cross commutators are trivial there.
In the second factor this holds by commutativity and in the last factor it holds because all the chosen indices are multiples of \(D\), so their last components lie in one cyclic subgroup.
It follows that each \(X_iY_i\) is exactly the element supported at \(0\) in the first factor with value \(h_i\) there, and that \([X_i,Y_j]=1\) for \(i>j\).
Since the list contained generators of \(H\), we have embedded \(H\) in \(J\).
The use of a sparse set of powers here isolates the commutators as in [C248 v3](Yin_C_A0248_v3.md#a-uniform-two-generator-embedding), with the ordered cross products prescribed separately by (5).

### One extra row and column

Write
\[
                         T=\sum_{i=1}^k u_i v_i' h_i
\]
with \(u_i\) a constant column of length \(m\) and \(v_i'\) a constant row of length \(m\).
Use one index per scalar coefficient occurrence, taking a coordinate column and the corresponding scalar multiple of a coordinate row.
For \(m=1\) use \(u_i=1,\ v_i'=c_i\).
Repetitions and zero rows allow the prescribed generating list.
Set
\[
           C=\sum_i u_i X_i,\qquad R=\sum_i v_i'Y_i,\qquad
                  E=\sum_{i\ne j} u_i v_j' X_iY_j .                \tag{6}
\]
Choose \(d=1+j_1\).
Each \(X_i\) and \(Y_i\) belongs to \(\mathcal L_d\).
For \(i<j\) the mixed term \(X_iY_j\) is already in the required order, and for \(i>j\) use \(Y_j X_i\), by (5) and the preceding embedding.
Thus every entry of \(P\) belongs to the prescribed span.
Subtracting the full product \(C R\) leaves exactly \(-\sum_i u_i v_i' X_iY_i=-T\).
The ordered representatives are distinguished by their degrees, so the commuting replacement is well-defined and every omitted diagonal product becomes one there.
This proves the assertion about augmentation.

Explicit elimination gives
\[
       \begin{pmatrix}1&0\\-C&I_m\end{pmatrix}
       P\begin{pmatrix}1&-R\\0&I_m\end{pmatrix}
                            =\operatorname{diag}(1,-T).
\]
Both exterior matrices have group-ring inverses.
The asserted equality of nullities follows by this identity, polar decomposition on affiliated columns, and [the actual subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
A finitely supported kernel vector also transfers in each direction since all the operations preserve finite support.
On returning from \(\mathbb CJ\) to \(\mathbb CH\) take any nonzero component on a right coset of \(H\) and translate it to the identity coset.

### Realizing the defect

In \(y^d P\) replace each ordered monomial by the word
\[
                 (y x^{e_{d-1}})(y x^{e_{d-2}})\cdots(y x^{e_0}).
\]
This is an identity by moving each \(y\) to the left and using \(x_j=y^{-j}xy^j\).
It includes entries of the original constant matrix, where all exponents are zero.
Every monomial now contains \(d\ge1\) **positive** occurrences of \(y\) and no inverse of \(y\).

Apply [the linearization of C413](Yin_C_A0413_v1.md#a-fixed-linear-pencil), with a separate occurrence for each word applied to each relevant input.
In detail, for multiplication by \(w=x,y\) impose \(w u-v=0\) to obtain the output \(v\), and for \(x^{-1}\) use \(xv-u=0\).
Give the source a fresh copy by one extra equality before each multiplication.
The added equations, in order of computation, have a triangular block on the auxiliary variables with diagonal entries among the signed identities and \(x\).
These are group-ring units.
The Schur complement at that block is \(y^d P\).
Permuting rows and columns as in C413 puts the coefficients of \(x,y\) on disjoint diagonal positions with entry one.
All operations and their inverses before the permutations used only group-ring units as pivots, so \(M\) is equivalent over \(\mathbb CJ\) to \(P\) with an identity summand, using also \(y^{-d}\) on the output.
This proves the group-ring assertion and preserves integral coefficients for integral data.

For the rational rank in (3), set \(y=0\) and \(x=z\) in the **linear pencil** before evaluating in any group.
Undo the constant permutations.
The auxiliary triangular block remains invertible over \(\mathbb C(z)\), since no pivot used \(y\).
Every computed word contains \(y\) with strictly positive multiplicity, so the Schur complement is zero of size \(m+1\).
This proves (3) exactly.

For the comparison in \(D_J\), suppose an invertible group-ring change of input \(F\) takes the affiliated kernel module with projection \(q\) to another such kernel module.
Its new orthogonal projection is
\[
             Fq\big(q F^* Fq+I-q\big)^{-1}q F^* .
\]
Indeed \(Fq\) has initial support \(q\) and the Gram matrix with the added complementary projection is a positive affiliated unit.
The displayed expression acts identically on the image of \(Fq\) and is selfadjoint with image there.
When \(q\) is over \(D_J\), [positive pivot inversion](Yin_C_A0132_v1.md#argument) puts this expression over \(D_J\).
Using \(F^{-1}\) gives the converse.
Output changes preserve kernels and identity blocks only add zero kernel blocks, proving the comparison.

### Consequences and limits

For \(m=1\) the entire argument applies with (4).
Conversely, from any test of that form with the given cross commutations, (2) follows by direct multiplication, so a failed scalar analytic or finite-support test gives exactly the corresponding failure on a nonzero group-ring scalar in a torsion-free group.
One can start with any finitely generated \(H\) since any failure uses only finitely many labels in the original group-ring input and subgroup inclusion preserves kernel dimensions.
For finite zero products include both finite supports.

For the matrix assertion, arbitrary rectangular matrices can first be replaced by their adjoint squares without changing nullities.
If integrality fails, the [half-nullity reduction of C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) permits a positive integral square input of nullity \(1/2\) over a finitely generated torsion-free group.
Thus testing the indicated ordered matrices, or their lifted pencils, excludes every failure.
The other implication follows by torsion-freeness of \(J\).

Finally take \(H=\langle h\rangle\) infinite cyclic and \(T=1-h\) in (4), using the two labels \(1,h\).
The augmentation is zero and \(1-h\) is an affiliated unit by the infinite shift.
Therefore the commuting matrix of \(P\) has rank one and the actual matrix has rank two.
The distinction is caused by the diagonal products omitted in (6).
They are commutators in the group and become one in the commuting test.
For the original scalar expressions of [C415, (10)](Yin_C_A0415_v1.md#scalar-expressions-with-the-variables-in-a-prescribed-order) every index occurs in a prescribed order without the second passage through the same list.
The two-coordinate test retains the entire scalar analytic and algebraic zero-divisor questions even when every prescribed finite length of consecutive conjugates is free, with the group and \(d\) allowed to depend on that length.

## Assessment history

### Decision ordered-products

| Field | Value |
| --- | --- |
| date | 2026-12-13T00:57 |
| status | open |
| reason | The simultaneous realization of the ordered terms, the precise defect, finite kernels and the universal consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any prescribed length, full matrix and scalar cases, actual and commuting ranks, kernel projection comparison and the reductions to the three tests. |
| argument | [Proof](#argument) | Whole argument including all injections, the powers of two, orders of products, linearization and the example. |
| dependency | [Ordered scalars](Yin_C_A0415_v1.md#decision-reviewed-one-dimensional-edge) | Independent degrees and scalar injectivity on (1), and comparison with the single defect test. |
| dependency | [Normal form](Yin_C_A0377_v3.md#normal-form-source) | Both HNN embeddings in (5), including the infinite cyclic subgroups. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Torsion in extensions without inversions. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and kernel projections. |
| dependency | [Linearization](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Word equations and disjoint diagonal coefficients, with the additional pivot restriction and edge computation here. |
| dependency | [Positive pivots](Yin_C_A0132_v1.md#argument) | Inversion in the division closure for the projection formula. |
| dependency | [Half-nullity](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Positive integral square input of prescribed half nullity from any complex failure. |
| support | [Sparse positions](Yin_C_A0248_v3.md#a-uniform-two-generator-embedding) | Earlier isolation of commutators with ordered differences. |

### Decision reviewed-ordered-products

| Field | Value |
| --- | --- |
| date | 2026-12-13T01:12 |
| status | proved |
| reason | The independent review verifies the two HNN extensions, single orbit and ordered representatives, the exact Schur complement and edge defect, and both finite and analytic kernel comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any prescribed length, full matrix and scalar cases, actual and commuting ranks, kernel projection comparison and the reductions to the three tests. |
| argument | [Proof](#argument) | Whole argument including all injections, the powers of two, orders of products, linearization and the example. |
| dependency | [Ordered scalars](Yin_C_A0415_v1.md#decision-reviewed-one-dimensional-edge) | Independent degrees and scalar injectivity on (1), and comparison with the single defect test. |
| dependency | [Normal form](Yin_C_A0377_v3.md#normal-form-source) | Both HNN embeddings in (5), including the infinite cyclic subgroups. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Torsion in extensions without inversions. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and kernel projections. |
| dependency | [Linearization](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Word equations and disjoint diagonal coefficients, with the additional pivot restriction and edge computation here. |
| dependency | [Positive pivots](Yin_C_A0132_v1.md#argument) | Inversion in the division closure for the projection formula. |
| dependency | [Half-nullity](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Positive integral square input of prescribed half nullity from any complex failure. |
| support | [Sparse positions](Yin_C_A0248_v3.md#a-uniform-two-generator-embedding) | Earlier isolation of commutators with ordered differences. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0358_v1.md#ordered-products) | Whole statement and proof, source checks and limits, including dependence of the group and word lengths on the required free interval. |

## Current assessment

[Selected decision](#decision-reviewed-ordered-products)

---
author: Yin
---

# Finitely presented examples with abelian edges killed in all sofic quotients

The path estimate of [C1287](Yin_C_A1287_v1.md#statement) does not require the edge images to embed in sofic quotients.
Here is a family where every sofic quotient kills every edge group.
In particular one can impose different powers on the two ends of a loop, and the bound remains independent of those exponents.

I constructed these examples on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I use the full construction of the vertex in [C590](Yin_C_A0590_v1.md#a-single-group) to obtain the required centralizers.

## Statement

Take the two-generator finitely presented torsion-free nonsofic group \(J\) of C590 with the specified generators \(a,b_0\).
Use \(d=b_0^{-1}a b_0\) and put
\[
                        w=[d,a],\qquad c=[d^2,w],
         \qquad [x,y]=xyx^{-1}y^{-1}.                                 \tag{1}
\]
The word \(c\) has infinite order, is trivial in every sofic quotient, and generates an isolated subgroup of \(J\).
Moreover \(C_J(c^r)=C_J(c)\) for every nonzero integer \(r\).

Take any finite connected graph with vertices \(J^{m_v}\) for positive integers \(m_v\).
At an edge choose a free abelian group of rank at most the two endpoint exponents, meaning the numbers \(m_v\) of copies.
Embed it at each end by **any** integer matrix of full column rank into the powers of \(c\) in the separate coordinates.
Use separate choices also for a loop.
Then the fundamental group \(G\) has the following properties.

* It is finitely presented, torsion-free and nonsofic.
  Every homomorphism to a sofic group kills all the edge groups.
* The omitted-zero logarithm with the sum of the group trace on the diagonal satisfies
  \[
                   \mathcal P_G\left(B_0+\sum_\alpha A_\alpha w_\alpha\right)
                    \ \ge\ -(\log 2)\sum_\alpha
                             \operatorname{rank}_{\mathbb Q}(A_\alpha)s_\alpha
  \]
  with the path convention of [C1287 (1)](Yin_C_A1287_v1.md#statement).
  Here the \(A_\alpha\) are integral scalar matrices and \(B_0\) is any integral matrix of the same size over the base vertex.
  The \(w_\alpha\) are loops based there and \(s_\alpha\) count just the edge traversals.
  In particular every integral or algebraic group matrix is of determinant class.
* The ranks of all matrices over \(\mathbb CG\) are integers.

For example this applies to
\[
             \langle J,t\mid t c^r t^{-1}=c^s\rangle
                       \qquad(r,s\in\mathbb Z\setminus\{0\}).
\]
It does not settle the determinant sign for these groups.

## Argument

### A translation with trivial pointwise stabilizer of its axis

By [C590 (4)](Yin_C_A0590_v1.md#making-the-word-uniform) the group \(J\) sits inside \(W(K)^{\mathbb Z/M\mathbb Z}\rtimes\mathbb Z\), with the last factor shifting positions.
At position zero, \(a\) has entry \(u\) and \(d\) has entry \(v=v_1\) in the [multiple HNN extension of C589 (2)](Yin_C_A0589_v1.md#making-each-generator-a-commutator).
The two translates have no other common occupied position.
Thus \(w\) is supported at zero with entry \(h=h_1\) of infinite order in \(K\).
The word \(c\) is supported there with entry
\[
                               z=v^2 h v^{-2} h^{-1}.
\]
The entire word \(w\), hence also \(c\), dies in every sofic quotient by [C590](Yin_C_A0590_v1.md#detection-with-the-fixed-word).

In \(W(K)\) the vertex group is \(V=K\times\langle u\rangle\) with \(v u v^{-1}=h u\).
Use the [normal form and coset tree inputs of C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), including the [vertex-coset description](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank).
Every nonempty power of \(z\) with positive exponent is reduced with four crossings per copy.
Indeed \(h,h^{-1}\) belong to neither \(\langle u\rangle\) nor \(\langle h u\rangle\), by their projections to the cyclic factor and nontriviality in \(K\).
Thus the path from \(V\) to \(zV\), repeated by all powers of \(z\), gives a line on which \(z\) translates by four edges.
This proves infinite order.

At the vertex \(vV\) the two consecutive positive crossings have common stabilizer contained, after translation by \(v^{-1}\), in
\[
                        (V\cap v^{-1}Vv)\cap(V\cap v Vv^{-1})
                        =\langle u\rangle\cap\langle h u\rangle .
\]
The two equalities for intersections follow from the normal form test for a single pinch.
The last intersection is trivial, since the exponents agree by projection to the cyclic factor and then that power of \(h\) must be trivial.
Hence the pointwise stabilizer of the line is trivial.

For \(r\ne0\), the points of the line minimize displacement by \(z^r\) on the vertices.
Off the line one adds twice the distance to the line to the displacement \(4|r|\), by projecting to the nearest vertex and using the unique paths in the tree.
Every element centralizing \(z^r\) therefore preserves the line and acts by a translation, since a reflection reverses a nonzero translation.
The oriented edge types on this line repeat \(v,v,v^{-1},v^{-1}\), a sequence of least period four.
The tree action preserves each oriented edge type by the quotient graph.
Thus every such translation has length a multiple of four with sign, and it agrees on the line with a power of \(z\).
The pointwise stabilizer calculation gives
\[
                              C_{W(K)}(z^r)=\langle z\rangle.
\]

In the semidirect product containing \(J\), centralizing \(c^r\) forces the shift to preserve position zero, and the conjugation there must centralize \(z^r\).
This gives \(C_J(c^r)=C_J(c)\).
If \(x^m=c^r\) with \(m>0,\ r\ne0\), then \(x\) centralizes \(c^r\) and its shift in \(\mathbb Z\) is zero.
All coordinates other than zero have trivial \(m\)-th powers, hence are trivial by torsion-freeness of \(W(K)\).
At zero the coordinate belongs to \(\langle z\rangle\), proving \(x\in\langle c\rangle\).
The case \(r=0\) follows directly from torsion-freeness.

### Applying the path estimate

Each integer matrix in the statement embeds the chosen lattice, by full column rank and infinite order.
If an element of \(J^{m_v}\) has finite conjugacy orbit under the image \(A\), it commutes with a finite-index subgroup of \(A\).
In each coordinate with nontrivial image some power \(c^r\) with \(r\ne0\) occurs in the projection of that subgroup.
The coordinate therefore commutes with \(c\), by the centralizer calculation.
This proves commutation with all of \(A\), also for embeddings with nonprimitive image.
The other centralizer condition of [C1286 (2)](Yin_C_A1286_v1.md#metrics-over-a-subgroup) is automatic by torsion-freeness.
The vertex determinant signs from [C590 (1)](Yin_C_A0590_v1.md#a-single-group) now give the bound and individual determinant class by [C1287](Yin_C_A1287_v1.md#statement).

The presentation uses finitely many vertex presentations, commutation relations between the factors at each vertex, finitely many additional letters and just the edge relations on the finite bases, with the letters of a spanning tree set to the identity.
The vertices embed by the same graph normal form used in C1287.
Finite-order elements fix vertices, since each has a finite orbit in the coset tree and preserves the center of the finite subtree spanned by that orbit, with no edge inversions.
This proves torsion-freeness.
The group is nonsofic by inclusion of \(J\), using heredity to subgroups as in [C590](Yin_C_A0590_v1.md#detection-with-the-fixed-word).
Any map to a sofic group kills \(c\) in each factor by restriction and the same heredity.
Thus it kills the edges.

Finally the vertex ranks are integral by C590 (1), and the complex filtrations agree at each incidence by [C724](Yin_C_A0724_v1.md#statement), using the abelian edge images and the vertex determinant signs.
The equality of rank groups in [C399 v4 (2)](Yin_C_A0399_v4.md#the-two-operations) gives the rank assertion.

## Current assessment

[Selected decision](#decision-reviewed-invisible-edges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:20 |
| status | open |
| reason | The explicit examples and the centralizer calculation await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The word (1), isolated subgroup, centralizers and all graph conclusions. |
| argument | [Argument](#argument) | Support, axis, stabilizers and passage to the vertex products and the whole graph. |
| dependency | [C590](Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | The fixed group, coordinate realization and properties of the vertex powers. |
| dependency | [C589](Yin_C_A0589_v1.md#making-each-generator-a-commutator) | The multiple HNN extension and its commutator relations. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Reduced paths and vertex embeddings. |
| dependency | [coset tree input](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Coset trees and stabilizers. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | The graph estimate and individual determinant class under the two incidence conditions. |
| dependency | [C724](Yin_C_A0724_v1.md#statement) | Agreement of complex filtrations. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | The rank group of a graph. |

### Decision reviewed-invisible-edges

| Field | Value |
| --- | --- |
| date | 2026-12-22T17:24 |
| status | proved |
| reason | The review checks the support calculation, the two types of shift, the oriented axis and the application to every full-column-rank lattice image. It also checks the rank and presentation conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The word (1), isolated subgroup, centralizers and all graph conclusions. |
| argument | [Argument](#argument) | Support, axis, stabilizers and passage to the vertex products and the whole graph. |
| dependency | [C590](Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | The fixed group, coordinate realization and properties of the vertex powers. |
| dependency | [C589](Yin_C_A0589_v1.md#making-each-generator-a-commutator) | The multiple HNN extension and its commutator relations. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Reduced paths and vertex embeddings. |
| dependency | [coset tree input](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Coset trees and stabilizers. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | The graph estimate and individual determinant class under the two incidence conditions. |
| dependency | [C724](Yin_C_A0724_v1.md#statement) | Agreement of complex filtrations. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#the-two-operations) | The rank group of a graph. |
| review | [R1239](../audits/reviews/Yin_R_A1239_v1.md#finding) | All statement and argument clauses, including the graph inputs, integral estimate and individual algebraic determinant class. |

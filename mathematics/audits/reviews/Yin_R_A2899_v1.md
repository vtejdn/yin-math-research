---
author: Yin
---
# The real unit class and the group change in C2909 v1

## Finding

At 2027-01-01T11:44 UTC an agent working for Yin in an isolated context reviewed the entire statement and argument of C2909 v1 independently of their development.
The reviewer received the fixed mathematics, the A0006 v2 contract, the relevant inputs from C2890 v1 and C1165 v1 and the local Sch04 original, without prior assessments, reviews, development discussions or author defenses.
The argument establishes both tests and all the stated group consequences with the specified changes of group.
I found no mathematical gap.

### The unit and the exact sequence

For \(J^*=-J\) and \(J^*J=I_m\), the realification of \((I_m+iJ)/2\) has block rows \((I_m,-J)/2\) and \((J,I_m)/2\).
These give exactly the final projection of the stated isometry, so subtracting \((m-1)/2\) copies of the realified complex unit recovers \([1_A]\).
Conversely, if \(L\) is complemented to \(A^{2s}\) and \(Q\) to \(B^t\), the stabilized isomorphism has source \(A^{1+2s+2t}\) and target \(P_{\mathbb R}\oplus A^{2s}\oplus (Q^\perp)_{\mathbb R}\).
The rotations on the target are skew-adjoint for the projection metrics, and the polar isometry exists because the module isomorphism is invertible between finite projection corners.
This proves the assertion even when the realification has a virtual preimage and no cancellation is available.
Diagonalizing the realification matrix over the complex numbers gives blocks \(P,\bar P\) for any complex projection \(P\), hence \(cr(x)=x+\bar x\) for differences as well.

I checked Thomas Schick's [Sch04, Theorem 2.1 and (2.2), p. 335](../../literature/pdf/Sch04.pdf#page=3), [Theorem 2.16 and its specialization, p. 337](../../literature/pdf/Sch04.pdf#page=5) and [Definitions 3.7 and 3.8, p. 340](../../literature/pdf/Sch04.pdf#page=8) in the original bearing the pagination of *Algebraic & Geometric Topology* 4 (2004), 333–346.
The printed statements and definitions support the operations used here.
The PDF itself did not independently establish the arXiv revision label in C2909.
I accept the nonequivariant exact sequence at statement level and checked its maps against these passages and the discussion on pp. 343–344, without auditing the source proof.

All applications are to separable unital real algebras, including their finite spatial tensor products and matrix algebras, so the \(\sigma\)-unitality requirement holds.
At \(q=2\), the connecting map has image \(rK_0(B)\) because the inverse complex Bott map onto \(K_0(B)\) is an isomorphism and forgetting uses the real two by two representation followed by Morita equivalence.
Even the sign choice discussed in Remark 3.15 leaves this image unchanged.
At \(q=0,-1\) the kernels of complexification are the images from degrees \(-1,-2\), respectively.
For the trivial group the operation \(\chi\) is multiplication by \(\eta\) and \(\chi^3=0\) integrally.
The unit inclusion sends the nonidentity stable component of real invertibles, represented by \(-1\) by determinant sign, to \(\eta[1_A]\).
These facts give exactly the equivalence in the first test.

### Tensor products

Complexifying the spatial representation on the real tensor product identifies the resulting algebra with \(B_1\otimes B_2\), with simultaneous conjugation on the two factors.
Tensoring a real projection with the realification matrix is realification of the corresponding complex tensor projection up to permutation of coordinates.
Bilinearity therefore gives (4), with \(d_1\boxtimes r(x_2)=0\) because \(c(d_1)=0\).

For the maps in degree \(-1\), the displayed matrix \(U\) satisfies \(UU^*=U^*U=I\) by \(v^*v=p\), \(vv^*=q\) and \(vp=qv=v\), and conjugates \(p\oplus0\) onto \(q\oplus0\).
The rotation homotopy from \(\operatorname{diag}(V,V^*)\) to the identity preserves the stabilized comparison of the two induced maps.
Adding a common projection in a stable equivalence adds the same homomorphism on both sides, so these maps factor through the Grothendieck group.
Each corner homomorphism has degree zero, even when nonunital, and hence commutes with the coefficient action of \(\eta\) by associativity of the Kasparov product.
Complexification carries the corner map to the corner for the complexified projection.
Thus \(c(m_{d_1}(y_2))=m_{c(d_1)}(c(y_2))=0\), so \(m_{d_1}(y_2)=\eta z\) in degree \(-1\).
It follows that \(\eta(d_1\boxtimes d_2)=\eta^3z=0\), which puts the remaining term of (4) in the image of \(r\).
This argument requires neither injectivity of complexification nor vanishing of the product itself.
For \(2x=[1_B]\), the difference between the doubled class and the conjugate sum on the square is \((x-\bar x)\boxtimes 2x=0\).
Applying the two-factor conclusion to two such squares yields exactly the fourth power asserted.

### Group and Task scope

The regular tensor representation identifies the algebra carrying the odd skew-adjoint unitary with a matrix algebra over the real reduced algebra of the direct square or fourth power, as required by C2890.
Its odd-size reduction needs only one further free cyclic factor, including when the size is one.
Conversely a skew-adjoint \(b\) satisfying (2) has \(bb^*=b^*b\ge c_0I\), so its real polar unitary gives both equations on the group carrying \(b\).
The predecessor implication uses the size-fifteen conclusion on the target of the homomorphism under C2890's two norm bounds, before adjoining any free factor.
These are applications of C2890 as supplied, without a new review of its upstream results.

For an uncountable starting group the finitely many projections and stable equivalence witnesses descend to a countable subgroup by norm approximation of their entries.
The right-coset decomposition preserves reduced norms, the unit and the gap, and conjugation restricts to the subgroup.
Thus the separability needed above is available before using Sch04, and the finite support of the resulting \(b\) suffices for the final finitely generated subgroup.
Direct powers, free products by cyclic reduction, and subgroups preserve torsion-freeness.
This proves the existence equivalence across the class and leaves open whether the complex equation forces a scalar gap on the same initial group.
The summed matrix trace is unchanged by conjugation on projections, giving the necessary trace \(1/2\) on the virtual class.
C1165 uses the same realification convention in its real assembly argument and supplies no required assembly hypothesis here.
These checks give no torsion-free example, converse to the predecessor implication, or resolution of the determinant bounds in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2909 v1 statement](../../claims/Yin_C_A2909_v1.md#statement) | All definitions, tests and group consequences. |
| [Finding](#finding) | [C2909 v1 argument](../../claims/Yin_C_A2909_v1.md#argument) | Whole argument, including exactness, naturality, stabilization, passage between groups and source applicability. |
| [Finding](#finding) | [C2890 v1 statement](../../claims/Yin_C_A2890_v1.md#statement) | Odd-size reduction and the conditional size-fifteen conclusion on the target. |
| [Finding](#finding) | [C2890 v1 argument](../../claims/Yin_C_A2890_v1.md#argument) | Applicability of the real corner and free extension conclusions, including the scalar gap convention. |
| [Finding](#finding) | [C1165 v1 statement](../../claims/Yin_C_A1165_v1.md#statement) | Comparison only with the real and complex rank setting. |
| [Finding](#finding) | [C1165 v1 real assembly](../../claims/Yin_C_A1165_v1.md#real-assembly) | Realification and trace convention for comparison only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Limits of the reduction relative to both lower-bound questions, excluding Task completion. |

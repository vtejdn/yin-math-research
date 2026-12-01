---
author: Yin
---

# Independent review of the disappearing-marker graph family

Review performed at 2026-12-01T19:00 UTC for Yin.
The inspected target is the entire [Statement](../../claims/Yin_C_A0121_v3.md#statement) and [Argument](../../claims/Yin_C_A0121_v3.md#argument) of C_A0121 v3 as present at this time.
The reviewer did not develop this extension and read no draft or development discussion.
The fixed statement and proof were inspected without consulting their assessment history or any prior conclusion about v3.
The earlier independent [review of v2](Yin_R_A0259_v1.md#full-support-for-the-specified-marked-input) is reused only for its unchanged normal-twist and bounded-elimination interfaces.
The changed rows, both epsilon-dependent isolations and the zero parameter were checked directly below.

## Constant nullity and a drop in expected graph support

The complete argument is correct at its stated scope.
For every complex parameter the row nullity is one; every nonzero parameter gives full expected graph support, whereas the support at the zero input is the displayed trace-one constant projection.
No mathematical correction is required for acceptance.
This verifies a limitation of marker removal, not a new group-coverage or rationality counterexample.

### Row rank and the zero parameter

The first left auxiliary corner entry is still \(\lambda(a_1)\otimes c\), and the second right auxiliary corner entry is still \(\lambda(a_2)\otimes c\).
They are boundedly invertible and independent of \(\epsilon\).
The rectangular corner bound of C_A0123 therefore gives full rank one for the one-by-two row at every parameter, including zero and arbitrary nonreal parameters.
The trace convention is the canonical group trace with unnormalized coordinate trace, so the two-coordinate input has kernel trace \(2-1=1\).

Applying the same corner bound to the scalar \(a_1+a_2\) gives regular rank one.
In a finite von Neumann algebra this scalar is injective with dense range and has an affiliated inverse; no bounded inverse is required here.
At zero both entries of the row are \(a_1+a_2\).
Thus its Hilbert-space kernel is exactly \(\{(x,-x):x\in\ell^2(G)\}\), by injectivity of that scalar.
The two entries of \(Y_1\) agree, so \(Y_1(x,-x)=0\).
The graph is precisely \(\{(x,-x,0):x\in\ell^2(G)\}\), whose orthogonal projection is the displayed one-half matrix.
This is already a projection in \(M_3(\mathbb C)\subset M_3(\mathcal N(H))\).
Expectation fixes it and its support equals itself, proving \(P_0=Q_0\) and \(\operatorname{tr}(Q_0)=1\).

### Applicability to every bounded edge row

The v2 border argument uses the forms \(L=(a_1+b,U_1)\) and \(R=(U_2,a_2-b)\), the two invertible corners, and the vertex-one location of the lower border row.
Its normal twist, four-block polynomial, finite-evaluation rank bound and explicit bounded right-inverse elimination do not use generation of a vertex by the supports of \(U_1\) or \(U_2\).
Here \(U_1=a_1+b\) and \(U_2=a_2-b+\epsilon a_2^2\) remain bounded elements of their respective vertex algebras and preserve those corners.
For a bounded edge relation, \(\eta_x+\eta_3L\) still belongs to the first vertex algebra.
The identical specialization and elimination therefore give the stated ordered equation for the common twisted blocks \(\alpha_1,\alpha_2,\alpha_3\).
This includes all bounded \(\mathcal N(H)\) coefficients by the normal extension checked in v2, rather than only finite Fourier sums.
The new choice of \(U_1\) creates no extra hypothesis or lost invertibility.

### Both nonzero-parameter isolations

For a direct verification, write \(A=\lambda(a_2)\) and \(B=\lambda(b)\otimes B_0\), with auxiliary constant matrices amplified on the regular Hilbert space.
The actual two blocks are
\[
 U_{11}=Ar-B+\epsilon A^2r_2,\qquad
 U_{21}=Ac+\epsilon A^2c_2.
\]
Set \(D_2=r_2-rc^{-1}c_2=-xy\) and \(E_2=c^{-1}c_2=x+y\), both invertible diagonal finite matrices.
Substitution into the unchanged ordered equation gives
\[
 \alpha_1
 =\alpha_2+\epsilon\alpha_3A^2D_2
   +\epsilon(\alpha_2+\alpha_3B)AE_2.
\]
Only the commuting group and diagonal factors already justified in v2 are moved in this calculation.
In particular the unmarked \(a_2\) term cancels from the first parenthesis, while the \(-b\) term has zero lower-left auxiliary block.

The three terms on the right are supported respectively in \(H\), \(Ha_2^2\), and \(Ha_2\).
These cosets are distinct in the actual double by the matrix formula for \(b^j a^k\) and the vertex embeddings.
Entrywise orthogonal restriction is valid for bounded edge coefficients because they belong to the finite-trace \(L^2\) space and have Fourier support in \(H\).
At \(Ha_2^2\), the equality gives \(\epsilon\alpha_3A^2D_2=0\).
For every \(\epsilon\ne0\), the scalar parameter, group monomial and finite matrix are invertible, so \(\alpha_3=0\).
At \(Ha_2\), the remaining equality then gives \(\epsilon\alpha_2AE_2=0\), hence \(\alpha_2=0\).
The whole equality yields \(\alpha_1=0\), and faithfulness of the edge twist gives all three original edge coefficients zero.
No lower bound uniform in \(\epsilon\) is needed or asserted.

For \(Q_\epsilon=s(E_H(P_\epsilon))\), faithful expectation gives \(P_\epsilon\le Q_\epsilon\), so every row of \(I-Q_\epsilon\) is a bounded edge row annihilating the graph.
The preceding conclusion covers exactly those rows and forces \(Q_\epsilon=I_3\) for \(\epsilon\ne0\).
This argument is separate from the zero case, where both isolating terms vanish and cannot force any edge coefficient to be zero.

### Input convergence and the precise limitation

The change in the second row is \((\epsilon a_2^2,0)\), which has operator norm \(|\epsilon|\), and \(Y_1\) is fixed.
The finite input therefore converges in operator norm to the zero-parameter input.
Its row nullity is one throughout, while the trace of the expected graph support is three for every nonzero parameter and one at zero.
This proves failure of preservation of full expected support in the proposed marker-removal limit without claiming any convergence of the graph projections themselves.
The support at the limiting input is a constant matrix and remains rational; the example therefore supplies no counterexample to rationality of the support.
It also does not disprove a separate argument that transports an original graph by a verified coordinate map.

Every coefficient belongs to the actual subgroup generated by \(b,a_1,a_2\).
Within either vertex the displayed support lies in the commuting subgroup generated by \(a_j,b\), which is proper: the vertex also contains \(I+3E_{23}\), and \([b,I+3E_{23}]=a\ne I\).
Thus the loss of generating support is real and is not being hidden in the specialization.
No conclusion is transferred to arbitrary matrices over the property-(T) vertices or their double.

The new argument, its unchanged v2 interfaces and the stated boundary cases have all been checked.
The earlier v2 review supplies only the indicated unchanged evidence; it does not automatically cover this different graph.
No computation, formal verification, new source audit or further generalization is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Statement](../../claims/Yin_C_A0121_v3.md#statement) | Entire parameter family, all complex parameters, constant nullity, nonzero full support, zero projection and non-generating boundary. |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Argument](../../claims/Yin_C_A0121_v3.md#argument) | Whole argument including both epsilon-dependent coset restrictions and the limit-scope conclusion. |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Actual double](../../claims/Yin_C_A0121_v1.md#statement) | Same cyclic edge, commuting elements and embedded vertices; no new group or quotient. |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Paired finite representation](../../claims/Yin_C_A0121_v1.md#the-finite-quotient-detecting-the-commutator) | Unchanged paired bases and finite matrices giving c, negative xy and x plus y invertible. |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Rectangular corner bound](../../claims/Yin_C_A0123_v1.md#statement) | Row rank for every parameter and injectivity of the scalar a1 plus a2 at zero. |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Bounded normal edge twist](../../claims/Yin_C_A0121_v2.md#the-finite-quotient-and-bounded-edge-coefficients) | Unchanged normal bounded-coefficient and injectivity interface. |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Bounded border elimination](../../claims/Yin_C_A0121_v2.md#from-a-graph-relation-to-an-exact-vertex-equation) | Unchanged four-block specialization and exact row factorization; applicability checked for the new U1 and U2 without a generation assumption. |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Ordered equation and cosets](../../claims/Yin_C_A0121_v2.md#two-isolated-cosets-kill-every-bounded-edge-relation) | Ordered equation (17) and bounded L2 coset restriction only; the changed marker coefficients are checked in this review. |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Support from bounded rows](../../claims/Yin_C_A0121_v2.md#full-support-and-the-precise-scope) | Faithful-expectation inclusion and application to rows of the complementary expected support. |
| [Constant nullity and a drop in expected graph support](#constant-nullity-and-a-drop-in-expected-graph-support) | [Earlier independent review](Yin_R_A0259_v1.md#full-support-for-the-specified-marked-input) | Reuse only of the unchanged v2 normal-twist, bounded-elimination and support interfaces; no automatic coverage of v3. |

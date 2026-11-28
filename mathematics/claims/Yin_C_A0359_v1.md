---
author: Yin
---

# A common path label and an affiliated intertwiner for a traceless system of size two

## Statement

Suppose the three [traceless commutator identities](Yin_C_A0243_v2.md#statement) hold in the regular representation of a finitely generated torsion-free group \(G\), with the same bounded biorthogonal vectors and their prescribed orthogonal partition.
Use the two finite local relation matrices \(A,B\) in [the local-map construction](Yin_C_A0254_v1.md#the-original-group-ring-matrices).
Choose bases containing the first two output vectors on each side, so that \(\alpha_i\) is a coordinate column at a row of \(A\) and \(\beta_i\) is a coordinate row at a column of \(B\), for \(i=1,2\).
Give each matrix its bipartite term graph: a nonzero coefficient at \(g\) in row \(a\), column \(b\) contributes an edge from \(a\) to \(b\) with label \(g\); reverse traversal has label \(g^{-1}\).
Collect equal group terms within each entry before building the graphs.
Multiply the labels in path order, allowing the empty path.
Write \(\mathcal A_{ij}\) for the labels of paths from distinguished row \(i\) to row \(j\) of \(A\) and \(\mathcal B_{ij}\) for those between the corresponding distinguished columns of \(B\).
Put \(L_i=\mathcal A_{ii}\), \(K_i=\mathcal B_{ii}\), \(I_i=L_i\cap K_i\), and \(I=I_1\).

Then \(\mathcal A_{12}\cap\mathcal B_{12}\) is nonempty, and is exactly \(Ic\) for **every** \(c\) in that intersection.
The two half-trace projections \(p_i\) of the system lie in \(\mathcal N(I_i)\), and \(I_2=c^{-1}Ic\).
There is a scalar affiliated operator \(u\) with left and right supports \(p_1,p_2\), respectively, such that \(u c^{-1}\) is affiliated to \(\mathcal N(I)\).
In particular \(p_1\) and \(c p_2 c^{-1}\) are equivalent in \(\mathcal N(I)\).
The subgroup \(I\) must be infinite.

If \(I\) is abelian, every common label \(c\) satisfies \(c p_1 c^{-1}=1-p_1\), and \(p_1\) is supported as a group Fourier series on
\[
                       I_\infty=\bigcap_{n\in\mathbb Z}c^n I c^{-n}.
\]
This group is infinite, and some nonidentity element in it is inverted by a positive power of \(c\), giving an embedded Klein bottle group.
If \(I=\langle a\rangle\) is cyclic, \(c\) must invert a nontrivial power of \(a\), and that power together with \(c\) generates an embedded Klein bottle group.
Thus proving triviality of \(I\), separating the open path labels in a finite quotient, or excluding this inversion for a cyclic \(I\) each rules out the proposed system at the stated scope.

## The diagonal difference pairs opposite paths

Work over the group affiliated algebra \(U\).
Take the projections \(P=I-AA^\dagger\) and \(Q=I-B^\dagger B\), writing \(^{\dagger}\) for the affiliated Moore--Penrose inverse.
Put \(X_i=P\alpha_i,\ Y_i=\beta_i Q,\ U_{ij}=X_i^*X_j,\ V_{ij}=Y_iY_j^*\).
The entries \(U_{ij},V_{ij}\) are the distinguished entries of the bounded projections \(P,Q\).

We recall precisely how the local equations enter.
Each row of \(P\) solves \(lA=0\), and each column of \(Q\) solves \(Br=0\).
Their simultaneous anchor values therefore have the forms \(a x_i\) and \(z_i b\), respectively, for \(z_i=y_i^*\), with common multipliers on the two indices.
The off-diagonal identities and the diagonal difference in the [local multiplier calculation](Yin_C_A0254_v1.md#what-local-maps-can-do-on-the-two-output-directions) give \(x_1z_2=x_2z_1=0\) and \(x_1z_1=x_2z_2\).
It follows that \(X_1Y_2=X_2Y_1=0\) and \(X_1Y_1=X_2Y_2\).
By the [individual and joint rank computations](Yin_C_A0254_v1.md#the-original-group-ring-matrices), \(X_i\) has right support \(p_i\), \(Y_i\) has left support \(p_i\), and both \(p_i\) have trace \(1/2\).
The two \(X_i\) have the same final support, since their joint range and each individual range have the same dimension.
The two \(Y_i\) have the same initial support by the row version of the same calculation.
These assertions refer to affiliated image modules or their bounded range closures.

Consequently \(U_{ii}\) and \(V_{ii}\) are positive with support \(p_i\).
The left and right supports of \(U_{12}\) are \(p_1,p_2\), because \(X_2\) maps onto the entire initial module of \(X_1^*\) and \(X_1^*\) is injective there.
Likewise \(V_{21}\) has supports \(p_2,p_1\).
Premultiplying the diagonal equality \(X_1Y_1=X_2Y_2\) by \(X_1^*\) and postmultiplying by \(Y_1^*\) gives
\[
                   U_{11}V_{11}=U_{12}V_{21}.                          \tag{1}
\]
The left side has strictly positive trace: \(V_{11}^{1/2}U_{11}V_{11}^{1/2}\) is positive with support \(p_1\), by the same-support statement.
Each group coefficient of \(U_{ij}\) outside \(\mathcal A_{ij}\) vanishes.
Indeed the \((i,j)\) entry of any power of \(AA^*\) is supported on row-to-row path labels, and \((I-AA^*/C)^n\) converges strongly to \(P\) for \(C>\|A\|^2\).
Similarly the powers of \(B^*B\) use column-to-column paths, so \(V_{ij}\) is supported on \(\mathcal B_{ij}\).
Trace of the right side of (1) is the absolutely convergent sum of the products of their Fourier coefficients at \(g,g^{-1}\), by Cauchy--Schwarz.
Its strict positivity gives an actual \(c\) with both coefficients nonzero and hence a finite path of label \(c\) on each side from anchor one to anchor two.
For any such path label on one side, concatenation with loops and reverse paths gives \(\mathcal A_{12}=L_1 c=cL_2\); the identical argument gives \(\mathcal B_{12}=K_1c=cK_2\).
This proves the asserted coset equalities for every common label, including those outside the nonzero Fourier coefficients.
It also shows the support of \(U_{ii}\) lies in \(\mathcal N(L_i)\) and the support of \(V_{ii}\) in \(\mathcal N(K_i)\), using bounded functional calculus in each von Neumann algebra.
Their common support thus lies in \(\mathcal N(I_i)\): the intersection of the two subgroup von Neumann algebras has Fourier support in the subgroup intersection, where conditional expectation fixes its elements.
If \(I_i\) were finite, torsion-freeness would give \(I_i=\{e\}\), whose scalar algebra contains no projection of trace \(1/2\).

## Transport in the intersection

Multiplying (1) by \(U_{11}^{\dagger}\) on the left and \(V_{21}^{\dagger}\) on the right gives
\[
            u=U_{11}^{\dagger}U_{12}=V_{11}V_{21}^{\dagger}.
\]
Here \(U_{11}^{\dagger}U_{11}=p_1\) and \(V_{21}V_{21}^{\dagger}=p_2\), and the supports just computed remove these two projections.
The quotient is a module isomorphism from \(p_2U\) to \(p_1U\).
Fix any common label \(c\).
The first expression times \(c^{-1}\) lies in the affiliated algebra of \(L_1\), since \(U_{12}c^{-1}\) has Fourier support there.
The second times \(c^{-1}\) lies in the affiliated algebra of \(K_1\): the bounded element \(cV_{21}\) has Fourier support in \(K_1\), and \((cV_{21})^\dagger=V_{21}^\dagger c^{-1}\).
The bounded transform of \(u c^{-1}\) belongs to both subgroup algebras, hence to \(\mathcal N(I)\) by the same Fourier argument.
Recovering the affiliated operator from its bounded transform proves the descent.
The polar partial isometry of \(uc^{-1}\) in \(\mathcal N(I)\) has final support \(p_1\) and initial support \(c p_2 c^{-1}\).

If \(I\) is abelian these supports agree, giving \(c p_1 c^{-1}=1-p_1\) since \(p_1+p_2=1\).
Iterating this identity in both directions puts both projections in \(\mathcal N(c^nIc^{-n})\) for all \(n\).
Intersect their Fourier supports to obtain the assertion for \(I_\infty\).
Torsion-freeness and the trace again force this subgroup to be infinite.
The nonzero vector \(p_1-I_H/2\) belongs to \(L^2(\mathcal N(I_\infty))\) and conjugation by \(c\) negates it, where \(I_H\) denotes the identity operator.
Choose a group element \(a_0\in I_\infty\) at which its Fourier coefficient is nonzero.
On the orbit of \(a_0\) under conjugation by \(c\), the coefficients alternate in sign with constant modulus.
Square summability makes the orbit finite, and its length must be even, say \(2k\).
The element \(b=a_0(c^k a_0 c^{-k})^{-1}\) is nonidentity by the orbit length; all factors belong to the abelian group \(I_\infty\).
Conjugation by \(c^k\) swaps the two factors before inversion, giving \(c^k b c^{-k}=b^{-1}\).
This gives the Klein bottle embedding by the normal form argument below, using \(c^k\) as stable letter.
For cyclic \(I\), \(I_\infty\) is generated by \(a^m\) for an integer \(m>0\) and is normalized by \(c\).
Centralization by \(c\) would fix \(\mathcal N(I_\infty)\) pointwise and imply \(p_1=1-p_1\), impossible for a projection.
So \(c a^m c^{-1}=a^{-m}\).
To check the claimed embedding, put \(b=a^m\).
Any relation \(b^j c^k=e\) implies that \(c^k\) commutes with \(b\), hence \(k\) is even since \(b\) has infinite order.
Conjugating \(b^j c^k=e\) by \(c\) gives \(b^{-j}c^k=e\), so \(j=0\), then \(k=0\) by infinite order of \(c\).
The relation \(c b c^{-1}=b^{-1}\) puts all words in precisely these normal forms.

## A finite quotient exclusion

For any specified homomorphism \(\pi:G\to D\) into a finite group, the sets \(\pi(\mathcal A_{12})\) and \(\pi(\mathcal B_{12})\) can be found exactly by finite reachability.
On each side start at anchor one with accumulated label \(1_D\), keep states consisting of a graph vertex and a label in \(D\), and traverse either orientation of each edge multiplying by its image on the right.
Keep all labels at anchor two.
If the two lists are disjoint, (1) gives a contradiction.
A shortest path to any reached state uses fewer than the number of graph vertices times \(|D|\) edges, by removing a repeated state.
A finite permutation action gives the same obstruction if the two lists of images of one fixed point under the path labels are disjoint.
Overlaps after applying a homomorphism give only necessary conditions on (1).
The cyclic conclusion requires the actual subgroup intersection, and the existence of a complete traceless system for an arbitrary torsion-free group remains open.

## Assessment history

### Decision group-path-labels-and-the-abelian-intersection

| Field | Value |
| --- | --- |
| date | 2026-11-28T13:56 |
| status | proved |
| reason | The positive diagonal pairing couples the two open paths, and descent of their module isomorphism constrains conjugation on their common loop group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common path labels, subgroup supports and the Klein bottle consequence. |
| argument | [The diagonal difference pairs opposite paths](#the-diagonal-difference-pairs-opposite-paths) | Two positive diagonal corners and opposite paths in the trace. |
| argument | [Transport in the intersection](#transport-in-the-intersection) | The common affiliated element, conjugate supports and even conjugacy orbit. |
| argument | [A finite quotient exclusion](#a-finite-quotient-exclusion) | Reachability in a specified finite quotient. |
| dependency | [Statement](Yin_C_A0243_v2.md#statement) | Bounded paired vectors with an orthogonal partition. |
| dependency | [What local maps can do on the two output directions](Yin_C_A0254_v1.md#what-local-maps-can-do-on-the-two-output-directions) | The common multipliers and the individual half supports. |
| dependency | [The original group-ring matrices](Yin_C_A0254_v1.md#the-original-group-ring-matrices) | Kernel, range and joint dimensions for the local pencils. |
| review | [Group path labels and the abelian intersection](../audits/reviews/Yin_R_A0246_v1.md#group-path-labels-and-the-abelian-intersection) | Independent review of the fixed argument and its used interfaces. |

## Current assessment

[Selected decision](#decision-group-path-labels-and-the-abelian-intersection)

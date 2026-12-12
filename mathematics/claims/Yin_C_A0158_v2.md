---
author: Yin
---

# Exact subgroup supports and descent of the regular closure to graph vertices

## Statement

For a countable discrete group \(G\) write \(M_G=\mathcal N(G)\), \(U_G=L^0(M_G)\), \(R_G\) for the \(*\)-regular closure of \(\mathbb CG\) in \(U_G\), and \(D_G\) for its division closure.
Use the canonical subgroup inclusions and trace-preserving conditional expectations, applied entrywise.
Write \(s\) for the support of a positive operator.

Let \(H\le G\) and let \(E\) be a unital \(*\)-regular subring with
\[
                        R_H\subseteq E\subseteq R_G\cap U_H.
\]
Then the following conditions are equivalent.

1. For every matrix projection \(p\) over \(R_G\), the projection \(s(E_H(p))\) has entries in \(E\).
2. The same holds for the kernel projections of rectangular matrices over \(\mathbb CG\).
3. The algebraic multiplication map
   \[
                   R_G\otimes_E U_H\longrightarrow U_G,\qquad
                   x\otimes y\longmapsto xy                      \tag{1}
   \]
   is injective.

Under these conditions \(E=R_G\cap U_H\).
In particular when \(E=R_H\) they give exact descent, without an Artinian assumption on \(R_H\).

Here are two classes of applications.

* If \(H\) is separable in \(G\) and \(R_G\) is semisimple Artinian, the conditions hold with \(E=R_G\cap U_H\).
  In particular for torsion-free \(G\) with complex strong Atiyah they hold over the division ring \(D_G\cap U_H\).
  Equality with \(D_H\) is not asserted in this separability result.
* Suppose \(G\) is the fundamental group of a finite connected graph of countable groups with injective edge maps and a chosen maximal tree.
  Take a connected subtree of this tree with any subset of the nontree edges joining its vertices.
  Let \(H\) be the fundamental group of that subgraph with the corresponding stable letters.
  On **each omitted edge** \(C\), assume either that condition 2 above holds for \(C\le G\) with \(E=R_C\), or the following sufficient hypotheses of [C145](Yin_C_A0145_v1.md#statement).
  Require \(D_C\) semisimple Artinian and a nonempty \(G\)-set with a Følner condition for every finite subset of \(G\) and finite \(C\)-stabilizers at every point.
  The set can depend on the edge.
  Then conditions 1–3 hold for \(H\le G\) with \(E=R_H\).
  No assumption on the vertex division closures or on the retained edges is needed.

In particular, for arbitrary countable \(A,B\), even with torsion,
\[
                 R_{A*B}\cap U_A=R_A,\qquad
                 D_{A*B}\cap U_A\subseteq R_A.                \tag{2}
\]
For finitely generated \(A\), the unrestricted equation of [A0003](../tasks/Yin_T_A0003_v3.md#contract) on an affiliated element of \(A\) is therefore unchanged by passing to a free product with any finitely generated \(B\), with the corresponding markings.
If \(D_A\) is regular the second intersection in (2) equals \(D_A\) for every countable \(B\), without a condition on \(D_B\).

## Argument

### Coordinate projections of finite systems

We use [regularity and relative inverses](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) with the inherited positive definite involution.
Over each \(*\)-regular subring being used, finite rectangular matrices have the same relative inverses and support projections as in the actual affiliated algebra.
For rectangular matrices this follows by adjoining zero blocks and using matrix regularity and uniqueness.
The [canonical inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserve these operations.
In particular \(R_H\subseteq R_G\), and \(R_G\cap U_H\) is itself \(*\)-regular by closure under relative inverses.

Every matrix projection over \(R_G\) is the projection onto the image in specified coordinates of a finite homogeneous group-ring system, using right \(U_G\)-modules.
Here and below the projection associated with an affiliated column matrix \(X\) is the left support \(XX^{[-1]}\), whose right module is exactly the image.
To verify the finite-system assertion, encode \(y=xv\), \(x\in R_G\), by group-ring equations with auxiliary variables.
This is immediate for group-ring entries, and addition and composition of the graphs implement sums and products.
Develop the graphs for \(x\) and \(x^*\) together, reversing the order in adjoints of products.
For \(y=x^{[-1]}v\) impose
\[
                     y=x^*w,\qquad x^*(xy-v)=0              \tag{3}
\]
with a new \(w\).
Indeed the first condition puts \(y\) on the initial support of \(x\), and the second says that \(xy\) is the range projection of \(x\) applied to \(v\).
This gives exactly the relative inverse, with \(w\) available since \(x^*U_G\) is the initial support module of \(x\).
The adjoint is the relative inverse of \(x^*\).
The recursive description of the regular closure therefore proves the assertion, by applying the graph equations to the entries of a projection and retaining the output column.
This is the graph procedure of [C158 v1](Yin_C_A0158_v1.md#group-ring-equations-for-a-regular-closure-matrix) without a finite marking hypothesis.

If \(p\) is a projection in \(M_n(M_G)\), \(Q_H(p)=s(E_H(p))\) is the least projection in \(M_n(M_H)\) dominating \(p\), by compression and faithfulness.
For a constant coordinate selection \(L\), write \(\operatorname{lp}\) for left support.
Then
\[
                 Q_H(\operatorname{lp}(Lp))
                          =\operatorname{lp}(L Q_H(p)).       \tag{4}
\]
In fact the left side is \(s(L E_H(p)L^*)\), since the least dominator of the support of \(LpL^*\) is the support of its expectation.
The kernel of \(L E_H(p)L^*\) consists of vectors \(\xi\) with \(Q_H(p)L^*\xi=0\).
This proves (4).
For \(p\) the kernel projection of the auxiliary system above, the coordinate image of its affiliated kernel is the right module of \(\operatorname{lp}(Lp)\), even if the corresponding bounded map does not have closed Hilbert image.
Thus condition 2 implies 1 by (4) and matrix regularity of \(E\).
The reverse implication follows immediately from the group-ring kernel projections belonging to the respective regular matrix rings.

### The multiplication map

Let \(X\) be any rectangular matrix over \(R_G\) with \(n\) inputs and \(p=\pi_{\ker X}\).
Set
\[
                 q=1-Q_H(1-p).
\]
This is the largest \(H\)-projection dominated by \(p\).
For \(v\in U_H^n\) we have
\[
                       Xv=0\quad\Longleftrightarrow\quad qv=v,
                                                               \tag{5}
\]
by taking the left support of \(v\).
Under condition 1, \(q\) is over \(E\).
Apply (5) with \(X\) a row \((x_i)\) and \(v\) the column of second tensor legs of an element killed by (1).
Then
\[
        \sum_i x_i\otimes v_i
                =\sum_{i,j} x_i q_{ij}\otimes v_j=0
\]
since \(Xq=0\).
This proves injectivity.

Conversely, assume (1) is injective, and take \(v\in U_H^n\) with \(Xv=0\).
For every row \((x_i)\) of \(X\), in the ordinary complex tensor product \(R_G\otimes_{\mathbb C}U_H\) there is a finite identity
\[
         \sum_i x_i\otimes v_i
                =\sum_j (a_j e_j\otimes b_j-a_j\otimes e_j b_j),
       \qquad a_j\in R_G,\ e_j\in E,\ b_j\in U_H.              \tag{6}
\]
Indeed the tensor on the left vanishes after balancing over \(E\).
In the first factor take a complex basis of the span of the \(x_i,a_j,a_j e_j\).
Equating its coefficients gives a finite homogeneous system over \(E\) on \(v_i,b_j\).
Use separate \(b_j\)'s for the different rows.
Every solution projects to a solution of \(Xv=0\) by multiplying (6), and the given column lifts.
Take the projection onto the kernel of this finite system and the left support of the rows selecting the first \(n\) coordinates.
By matrix regularity this gives a projection over \(E\) dominated by \(q\), fixing the given \(v\).
Do this for every column of \(q\).
Their finitely many projections have join over \(E\), by taking the range of their concatenation, and that join equals \(q\).
Taking \(X\) to be any projection now proves condition 1.

For \(x\in R_G\cap U_H\) apply the conclusion about \(q\) to \(X=(x,-1)\).
Its entire kernel projection is over \(M_H\), and therefore over \(E\).
The first column of that projection is
\(\binom{1}{x}(1+x^*x)^{-1}\), by the graph formula in the affiliated ring.
Its upper entry has its actual inverse in \(E\) by regularity, so right division gives \(x\in E\).
This proves the asserted equality, also for unbounded \(x\).

### Separable subgroups

Choose a decreasing sequence of finite-index subgroups \(G_i\ge H\) with intersection \(H\), by enumerating the exclusions and intersecting their preimages of the images of \(H\).
For a group-ring kernel projection \(p\) over \(G\), the diagonal corner at the identity coset in the finite-index representation equals \(E_{G_i}(p)\).
The represented group-ring matrix is over \(\mathbb CG_i\) and the representation preserves the kernel projection.
Consequently \(Q_i=Q_{G_i}(p)\) is over \(R_{G_i}\) by [finite-index restriction](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) and regularity.
The projections increase, since their admissible algebras decrease, and \(Q_i\le Q_H(p)\).
Their supremum belongs to every \(M_n(M_{G_i})\) and hence to \(M_n(M_H)\) by Fourier support.
It dominates \(p\), so it equals \(Q_H(p)\).

If \(R_G\) is semisimple Artinian, the right modules \(Q_i R_G^n\) form an ascending chain in a module of finite length and stabilize.
The nested projections then agree from some point on.
This puts \(Q_H(p)\) over \(R_G\cap U_H\), as claimed.
When \(G\) is torsion-free with complex strong Atiyah, \(D_G\) is a division ring by the [torsion-free criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface), so \(R_G=D_G\).
The intersection with \(U_H\) is a division ring since the subgroup inclusion reflects invertibility.
The argument gives no stabilization in \(R_H\) itself.

### One cut between free subalgebras

Let \(M_1,M_2\) be finite tracial von Neumann subalgebras free over a common von Neumann algebra \(B\).
Use the trace-preserving expectations on the ambient algebra and their matrix extensions.
Take bounded rectangular rows \(L_i\) over \(M_i\) with the same input size and let \(p\) be their common kernel projection.
Put \(Q=s(E_B(p))\) and
\[
           e_i=Q-s((L_i Q)^* L_i Q).
\]
Thus \(e_i\) projects onto \(\ker L_i\) inside \(Q\).
We claim the individual vertex supports are
\[
                             s(E_{M_i}(p))=e_i.              \tag{7}
\]
Indeed \(p\le Q\), \(e_1\wedge e_2=p\), and the [two-row identity](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) gives
\[
                  \operatorname{tr}(p)
                   =\operatorname{tr}(e_1)+\operatorname{tr}(e_2)
                      -\operatorname{tr}(Q).
\]
It uses only the [general free projection assertion](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) after amplification and insertion of \(1-Q\).
If \(f=s(E_{M_1}(p))\), then \(p\le f\le e_1\), so \(f\wedge e_2=p\).
Apply the same identity to \(1-f,1-e_2\), with the same \(p,Q\).
The restricted kernels are now \(f,e_2\).
Comparison gives \(\operatorname{tr}(f)=\operatorname{tr}(e_1)\), whence equality by faithfulness.
The other calculation exchanges the indices.
This proves (7) for arbitrary support of the expectation, with no bound below on its nonzero spectrum.

### Passing across an omitted edge

Consider first a single amalgamation \(G=A*_C B'\).
Write \(M_1=M_A,\ M_2=M_{B'}\), free over \(M_C\) by normal form.
Suppose condition 2 holds for \(C\le G\) over \(R_C\).
A group-ring matrix can be reduced to a sum \(Y_1+Y_2\) over the two vertex group rings by the [word linearization](Yin_C_A0145_v1.md#arbitrary-matrices-and-completion-of-the-induction).
Explicitly, split a product \(uv\) in an entry into an extra input \(w\), the equation \(w=v x_j\) and the contribution \(uw\) in that row.
Splitting off the first factor reduces the number of multiplications.
Then take the common kernel of the rows \((Y_1,-I),(Y_2,I)\).
Its coordinate image is the desired original kernel by deletion, all equations being over \(\mathbb CG\).
Consequently its edge support \(Q\) is over \(R_C\).
By (7) its \(A\)-support belongs to a matrix ring over \(R_A\) since the first row and \(Q\) are there.
Formula (4) gives condition 2 for \(A\le G\) over \(R_A\), and the other vertex is identical in scope.

For an HNN step put \(G=\langle A,t\mid t C_2 t^{-1}=C_1\rangle\), where the notation means the specified identification of the two edge images.
Use the [amplification in C145](Yin_C_A0145_v1.md#amalgams-and-the-hnn-matrix-construction) from [Ueda's tracial model](../audits/literature/Ued08/Yin_U001.md#ued08-u001).
With \(T=\operatorname{diag}(1,t^{-1})\), the algebras
\[
         M_2(M_A),\qquad T M_2(M_{C_1})T^*
\]
are free in \(M_2(M_G)\) over \(\operatorname{diag}(M_{C_1},M_{C_2})\).
The corresponding algebraic group-ring subalgebras generate \(M_2(\mathbb CG)\), since the first supplies the matrix units and the second contains \(t e_{12}\).
Start with the given matrix in two copies, replacing each entry \(x\) by \(x I_2\).
Use the preceding linearization on blocks and again stack the two rows.

After reordering coordinates let \(p\) be the actual group-ring kernel projection of the stacked matrix.
For each incidence \(C_i\), condition 2 gives the full \(Q_{C_i}(p)\) over \(R_{C_i}\), since conjugation preserves the condition.
The base expectation discards the off-diagonal blocks and takes the corresponding subgroup expectations on the diagonal blocks.
By (4) the support of each such expectation is the left support of the corresponding coordinate rows of \(Q_{C_i}(p)\), hence over \(R_{C_i}\).
The two blocks together give \(Q\) over \(R_A\) in ordinary coordinates.
Formula (7) now gives the support of the expectation onto the first matrix algebra over \(R_A\).
This expectation applies \(E_A\) entrywise.
Deleting the added coordinates and taking the first of the two initial copies by (4) proves condition 2 for \(A\le G\) over \(R_A\).
No normalization by two enters a support computation.

For the sufficient action hypotheses in the statement, the precise condition is that for every finite \(S\subset G\) and \(\varepsilon>0\) some finite nonempty \(F\) in the set satisfies \(\sum_{g\in S}|gF\mathbin{\triangle}F|<\varepsilon |F|\).
The [first part of the proof of C145](Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) gives condition 2 for that incidence over \(D_C\subseteq R_C\).
It uses no vertex regularity.
There the finite coset windows exhaust the kernel under translation, each restriction to \(C\) has finite support by the stabilizer hypothesis, and finite length of \(D_C^n\) gives a finite list with the entire restricted support.
A finite edge always qualifies by the one-point action.

Finally add the omitted edges to the selected subgraph, first adding the other tree edges with their new vertices and then the remaining loops.
The intermediate groups embed by normal forms.
The edge hypothesis in \(G\) restricts to each intermediate group containing that incidence, since a kernel projection and the expectation onto the incident subgroup agree on the smaller group.
The same is true of the action hypotheses.
At each step we have proved condition 2 and hence condition 1 for the preceding subgroup.
For nested subgroups \(H\le A\le G\), least domination gives
\[
                    Q_H(p)=Q_H(Q_A(p)).
\]
Thus condition 1 with the respective regular closures composes.
This proves the graph assertion and (2) by taking a trivial edge.

### Consequences and limits

By the [finite-rank detection theorem](Yin_C_A0131_v1.md#decision-group-algebra-criterion), the unrestricted equation for an affiliated element of a finitely generated group is equivalent to membership in its regular closure.
This proves the asserted invariance using (2).
If \(D_A\) is regular, its proper involution gives \(D_A=R_A\), and subgroup inclusion gives the opposite containment needed for equality in the second part of (2).
Even if both factors contain zero divisors, the supports in (7) still descend.
The argument does not assert rational recovery inside a nonregular vertex division closure.

The [earlier amenable-action theorem](Yin_C_A0158_v1.md#decision-subgroup-kernel-support) yields rank approximation on its own hypotheses and exactness there for semisimple Artinian subgroup closures.
The present graph result gives exactness on a different hypothesis even for unrestricted vertex regular closures.
For the [graph groups of C377 v8](Yin_C_A0377_v8.md#statement) there is no general identification here of the enlarged incident coefficient field with the original edge division closure.
A search on 2026-12-12 UTC for subgroup intersections of affiliated regular closures, tensor injectivity and graph groups recovered [Sánchez-Peralta's finite-edge result](https://doi.org/10.1007/s00039-025-00710-4) at its [recorded scope](../ledger/Yin_L_A0001_v1.md#known-positive-results).
No universal-localization assertion from that comparison is used, and this search did not assess historical priority.

## Assessment history

### Decision exact-subgroup-supports

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:28 |
| status | open |
| reason | The tensor equivalence and exact descent through the indicated graph cuts await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three equivalent conditions, the actual intersection, profinite and graph hypotheses, and both free-factor consequences. |
| argument | [Argument](#argument) | Equations (1)–(7), affiliated graph and tensor calculations, finite-index stabilization, both types of graph cut and iteration. |
| dependency | [Regular closures](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Existence and uniqueness of relative inverses, iteration and matrix regularity with the inherited involution. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings and reflection of units. |
| dependency | [Finite index](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) | Coset matrices, supports and the identity-coset block. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Integral ranks for torsion-free groups imply a division ring. |
| dependency | [Two-row proof](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | The general free projection calculation and equation (4) with deficient expected support. |
| dependency | [Graph proof](Yin_C_A0145_v1.md#decision-graph-regularity) | Edge restriction using only the indicated action and ring assumptions, graph normal forms, linearization and the HNN matrix model. |
| dependency | [Ueda's model](../audits/literature/Ued08/Yin_U001.md#ued08-u001) | Proposition 2.1 at the orientation and with the base expectation used here. |
| dependency | [Finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Detection of the regular closure for finitely generated groups with any finite marking. |

### Decision reviewed-exact-subgroup-supports

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:33 |
| status | proved |
| reason | The independent review verifies the finite systems in the affiliated modules and the least dominating projection calculation. The graph and separability conclusions have their respective coefficient rings. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three equivalent conditions, the actual intersection, profinite and graph hypotheses, and both free-factor consequences. |
| argument | [Argument](#argument) | Equations (1)–(7), affiliated graph and tensor calculations, finite-index stabilization, both types of graph cut and iteration. |
| dependency | [Regular closures](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Existence and uniqueness of relative inverses, iteration and matrix regularity with the inherited involution. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated embeddings and reflection of units. |
| dependency | [Finite index](../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) | Coset matrices, supports and the identity-coset block. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Integral ranks for torsion-free groups imply a division ring. |
| dependency | [Two-row proof](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | The general free projection calculation and equation (4) with deficient expected support. |
| dependency | [Graph proof](Yin_C_A0145_v1.md#decision-graph-regularity) | Edge restriction using only the indicated action and ring assumptions, graph normal forms, linearization and the HNN matrix model. |
| dependency | [Ueda's model](../audits/literature/Ued08/Yin_U001.md#ued08-u001) | Proposition 2.1 at the orientation and with the base expectation used here. |
| dependency | [Finite-rank criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Detection of the regular closure for finitely generated groups with any finite marking. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0172_v2.md#whole-finding) | All three equivalent conditions, both settings, graph iteration and free-factor invariance including the required finite-rank criterion. |

## Current assessment

[Selected decision](#decision-reviewed-exact-subgroup-supports)

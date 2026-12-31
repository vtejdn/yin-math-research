---
author: Yin
---

# Intersecting two spaces of affiliated coefficients with rational left multipliers

For A0006 v2 on S49, [C2752](Yin_C_A2752_v1.md#restricting-the-unknowns) gives rational solutions with prescribed support in place of arbitrary affiliated solutions.
For homogeneous equations we would also like to recover a solution already given.
We can do this for two subgroups by using the full affiliated algebras as vertex and edge coefficients in the graph argument.

## Statement

Let \(J\) be a locally indicable group, so every nontrivial finitely generated subgroup maps onto \(\mathbb Z\).
Take any \(H,K\le J\) and put \(C=H\cap K\).
Use the affiliated algebras \(U_L\) of the left regular representations and the actual division closures \(D_L\) of \(\mathbb C L\) in them.
Use the inclusions by decomposition on right cosets.
Products of spaces below denote finite sums of products.

If \(y_1,\ldots,y_d\in U_K\) have left linearly independent classes over \(D_K\) modulo \(D_K U_C\), their classes are left linearly independent over \(D_J\) modulo \(D_J U_H\).
In particular
\[
                         D_J U_K\cap D_J U_H=D_J U_C .                \tag{1}
\]
For an explicit consequence take finite rows \(x\) over \(U_H\) and \(y\) over \(U_K\) with
\[
                   xP+yQ=0,\qquad P,Q\text{ over }D_J.              \tag{2}
\]
The two matrices have the same number of columns and the respective row counts are the lengths of \(x,y\).
Then for some finite rows \(u,v,w\) over \(U_H,U_K,U_C\), respectively, there are matrices \(A,F\) over \(D_H\) and \(B,T\) over \(D_K\) such that
\[
       x=uA+wF,\qquad y=vB+wT,\qquad
                  AP=0,\quad BQ=0,\quad FP+TQ=0 .                   \tag{3}
\]
All statements concern actual affiliated entries, without integrability assumptions.

## Argument

### Subgroup independence and free letters

By C1436 with trivial normal subgroup the rings \(D_L\) on locally indicable groups are division rings and equal the regular closures.
By C1596 (3), for any subgroup \(V\) of such an \(L\) the multiplication
\[
                 D_L\otimes_{D_V} U_V\longrightarrow U_L             \tag{4}
\]
is injective.
Consequently any left \(D_V\)-independent family in \(U_V\) stays left \(D_L\)-independent in \(U_L\), by extending it to a basis.
The same reasoning applies to classes modulo a left \(D_V\)-subspace and its left \(D_L\)-span.
Indeed use a basis of the subspace and lift a basis of the quotient.

Suppose there is a relation
\[
                 \sum_{a=1}^d f_a y_a=\sum_{i=1}^{r} b_i z_i,
                    \qquad f_a,b_i\in D_J,\quad z_i\in U_H,           \tag{5}
\]
where not all \(f_a\) vanish.
Use \(N=r+1\) copies of the left \(J\)-set \(J/H\), the free group \(M\) on their disjoint union and the groups
\[
                       W=M\rtimes J,\qquad B_0=M\rtimes K .
\]
They are locally indicable by the free kernel argument in C2752.
Let \(t_l\) be the letter at \(H\) in copy \(l\).
It commutes with \(U_H\) since it commutes with the bounded polar and spectral data.
Right multiplication of (5) by \(t_l\) gives
\[
               \sum_a f_a y_a t_l=\sum_i b_i t_l z_i.
\]
The \(N\) rows \((b_i t_l)_i\) are left dependent over \(D_W\) since \(N>r\).
A nonzero left combination killing the right sides gives a nontrivial \(D_W\)-linear relation on the indexed family \((y_a t_l)_{a,l}\), since at least one \(f_a\) is nonzero.
All these elements lie in \(U_{B_0}\).
By (4) there is a relation
\[
                \sum_{a,l} e_{al} y_a t_l=0,
                      \qquad e_{al}\in D_{B_0},                       \tag{6}
\]
with some coefficient nonzero.

### Differentiation over the full affiliated edge

Use the graph presentation of \(B_0\) in C2752, with vertex \(K\) and a loop centralizing the stabilizer at each chosen representative of a \(K\)-orbit of the free basis.
Each \(t_l\) is chosen in its own orbit, with stabilizer \(C\).
At the vertex use the full algebra \(U_K\) and at each edge the full affiliated algebra of its stabilizer.
The edge relations hold on these algebras by affiliated calculus.
In C398 condition (H) is automatic with these coefficients, since the support of any subgroup expectation lies over that subgroup's von Neumann algebra.
By C398 part 1 the regular closure \(S\) of the evaluated graph ring in \(U_{B_0}\) is its universal matrix localization at the matrices invertible there.
It contains \(D_{B_0}\) as well as \(U_K\), so (6) is an identity in \(S\).

For each \(k\) there is a derivation on \(S\) into
\[
                         U_{B_0}\otimes_{U_C} U_{B_0}
\]
with outer actions, zero on \(U_K\), sending \(t_k\) to \(1\otimes1\) and each other chosen loop letter to zero.
Balancing gives \(c\otimes1=1\otimes c\) for **every** \(c\in U_C\), verifying the relation at \(t_k\).
As in C398 the upper triangular homomorphism with evaluation on both diagonals inverts every matrix on the localization list.
It gives the required extension, since uniqueness fixes both diagonal evaluations.
The derivative of every element of \(D_{B_0}\) is a finite sum of simple tensors with both factors in \(D_{B_0}\).
Indeed this is true for the generators, and persists by the product and inverse rules in that division ring.

Project the first factor to the right \(U_C\)-module
\[
                          Z=U_{B_0}/D_{B_0}U_C .
\]
In the derivative of (6) every term coming from \(e_{al}\) is killed by this projection, since the subsequent factors multiply on the right in the second tensor factor.
The \(y_a\) have zero derivative.
What remains is
\[
                \left[\sum_a e_{ak} y_a\right]\otimes1=0
                            \quad\text{in }Z\otimes_{U_C}U_{B_0}.
\]
Tensoring the inclusion of \(U_C\) into \(U_{B_0}\) with \(Z\) preserves injectivity because \(U_C\) is von Neumann regular, so its modules are flat as recalled in C398.
Hence \(\sum_a e_{ak}y_a\in D_{B_0}U_C\).
By (4) with \(K\le B_0\), the given independence of the \(y_a\) modulo \(D_K U_C\) implies \(e_{ak}=0\) for all \(a\).
This holds for every \(k\), contradicting (6).

### Recovering a solution

For (1), expand a finite list of elements of \(U_K\) in a left basis modulo \(D_K U_C\) with remainder in \(D_K U_C\).
If a combination over \(D_J\) lies in \(D_J U_H\), the independence just proved kills all coefficients of the basis terms.
The remainder lies in \(D_J U_C\), proving (1) since the reverse inclusion is immediate.

By taking adjoints the independence also holds on the right with multipliers on the right, and with \(H,K\) interchanged.
Choose entries of \(u,v\) representing right bases of the spans of the classes of the entries of \(x,y\) modulo \(U_C D_H,U_C D_K\), respectively.
The remainders for both rows involve finitely many coefficients from \(U_C\).
Take a common right \(D_C\)-basis \(w\) for the span of those coefficients.
This gives the first two equations of (3).
In (2) the right independence of \(u\) modulo \(U_K D_J\) now gives \(AP=0\), and that of \(v\) modulo \(U_H D_J\) gives \(BQ=0\).
Finally \(w\) is right independent over \(D_J\) by (4) and adjoints, giving \(FP+TQ=0\).
Empty bases may be omitted.

## Current assessment

[Selected decision](#decision-reviewed-affiliated-intersection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:18 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independence modulo the smaller subgroup span, the intersection (1) and recovery of an arbitrary solution as in (3). |
| argument | [Argument](#argument) | A dependence after adjoining many commuting partners of one subgroup, reduction to the other subgroup with all letters, differentiation over full affiliated algebras and basis expansions. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Division rings and regular closures on locally indicable groups. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Injectivity in (3) for subgroup affiliated algebras in a locally indicable group. |
| dependency | [C2752](Yin_C_A2752_v1.md#decision-reviewed-finite-systems) | The free groups with permuted bases, local indicability and their graph presentations. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Universal localization with full affiliated vertices and edges, triangular extension and flatness over a von Neumann regular ring. |

### Decision reviewed-affiliated-intersection

| Field | Value |
| --- | --- |
| date | 2026-12-31T14:23 |
| status | proved |
| reason | The independent review verifies extraction of the dependence in the smaller group, differentiation with full affiliated coefficients and the tensor quotient. The adjoint independence and basis expansion recover the prescribed pair of rows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Independence modulo the smaller subgroup span, the intersection (1) and recovery of an arbitrary solution as in (3). |
| argument | [Argument](#argument) | A dependence after adjoining many commuting partners of one subgroup, reduction to the other subgroup with all letters, differentiation over full affiliated algebras and basis expansions. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Division rings and regular closures on locally indicable groups. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Injectivity in (3) for subgroup affiliated algebras in a locally indicable group. |
| dependency | [C2752](Yin_C_A2752_v1.md#decision-reviewed-finite-systems) | The free groups with permuted bases, local indicability and their graph presentations. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Universal localization with full affiliated vertices and edges, triangular extension and flatness over a von Neumann regular ring. |
| review | [R2739](../audits/reviews/Yin_R_A2739_v1.md#finding) | Independent verification of the full statement and argument including (1) and the representation (3) of the original solution. |

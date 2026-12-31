---
author: Yin
---

# Independent review of the subgroup constraints and separation in C2752

## Finding

On 2026-12-31 at 14:07 UTC I independently checked both statements and the complete argument of [C2752 v1](../../claims/Yin_C_A2752_v1.md#statement).
I was a separate reviewing agent with no role in the proof development.
I received the fixed mathematics, the specified dependency passages and the contract for scope, with no prior findings, assessments or development discussion.
I find both assertions valid, including the term bound independent of the column height.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) concerns logarithmic determinants, whereas this finding covers the algebraic assertions alone.

### Division rings and differentiation

The projection of a finitely generated subgroup of \(W\) to \(J\) supplies an infinite cyclic quotient when its image is nontrivial.
In the kernel the free action on the basis tree gives a free subgroup, by taking a spanning tree in the quotient and lifting the remaining edges to obtain free generators.
This works for any cardinality of \(G/H\).
In C1436 with complex coefficients and trivial kernel the only block has minimal projection equal to the unit, so (1) and (3) show that \(D_W=R_W\) is a division ring, and likewise for each subgroup of \(W\).

In the graph presentation each chosen letter centralizes exactly the required stabilizer in \(J\), and the translated letters recover the permuted basis, as in C2748.
Centralization extends to the stabilizer division ring by inversion.
The evaluated graph ring lies in \(D_W\) and contains the group ring, so its regular closure is \(D_W\).
Every finite projection there is its own range projection and has a finite expression using the permitted inverses.
For each stabilizer, C1596 part 2 with trivial kernel and bound one therefore gives (H) of C398.
Part 1 of C398 applies even with infinitely many loops.
For the differentiated loop the commutation relation gives \(c\otimes 1=1\otimes c\) over \(D_C\).
All other defining relations admit the zero derivative on the remaining generators, with inverse derivatives forced by the product rule.
The triangular map inverts the required matrices since the off-diagonal ideal is square-zero and the evaluated diagonals are invertible.
Localization and uniqueness on each diagonal thus give the claimed derivations.

### One contraction for all block rows and columns

The letter at \(g_aH\) is a \(J\)-translate of the letter at \(H\) precisely for \(a\in I\).
Changing \(s_a\) by right multiplication by a member of \(C\) preserves the derivative tensor by balancing.
The span in (4) is stable under outer multiplication by \(D_{K_i}\) on both sides, which suffices for inverses without requiring \(h\) to normalize \(K_i\).

For the combined finite list of right factors a relation \(\alpha_0+\sum_f\alpha_f x_f=0\) gives the row with coefficients \(\alpha_f\) and target \(-\alpha_0\).
These relations form a left vector space over \(D_C\), so solving a basis of rows enforces every relation, including those between repeated factors.
The original solution lies in the prescribed translated affiliated algebras in \(W\).
Assertion (1) at \(m-1\) allows arbitrary finite widths here and gives the prescribed values in (5), even when some intersections are empty.
This defines a single left linear map on the span and then on \(D_W\) by a complement.
Consequently \(u\phi(v)\) respects balancing, and \(h\phi(h^{-1}z)\) belongs to \(D_{K_i}\) since each nonempty intersection has representative \(c\) with \(hc\in K_i\) and direction \(C\cap K_i\).

### Rank and induction

Differentiating \(u_{la}Y_a\) contributes the diagonal correction \(s_a\phi(s_a^{-1}Y_a)\) for \(a\in I\) and the product \(u_{la}y'_{ak}\) for every \(a\).
The common map and the same \(Y_a\) throughout (3) make \(b_0\) independent of both indices and \(y'_{ak}\) independent of \(l\).
Thus the right side of (6) factors as \(A Y'\) through \(r\) columns.
If separation at \(m-1\) applies to \(b_0\), each term sends this matrix to
\[
        \bigl(\operatorname{diag}(A_s,\ldots,A_s)A\bigr)
        \bigl(Y'(h_s I_N)\bigr).
\]
This factorization holds over the larger division ring in the indicated order.
The sum has rank at most \(rB_{m-1}(d)<N\), but the separated left side is invertible diagonal.
Membership follows, and (1) at \(m-1\) cuts the remaining terms back to \(J\cap H_i\) since the representatives \(c_{ij}\) lie in \(J\).
The diagonal corrections already have the required direction \(D_C\).
This proves the implication from (3) using only smaller numbers of groups.

For (1), right coset decomposition preserves affiliated operations, and \(t_l\) commutes with the bounded polar and spectral data of every element of \(U_H\).
The identity \(PA=0\) eliminates the first unknowns in \(U_{\widetilde W}\) without any rank condition there.
Applying (1) at \(m-1\) to (7) permits separate variables for each triple.
Projection onto \(G\) has kernel \(M\) contained in both subgroups, so the surviving cosets are exactly \(c_{ij}K_i\).
Only now is the residual column over \(D_W\), where \(\ker P=\operatorname{im}A\) supplies the common \(Y\).
The reverse inclusion uses subgroup inclusions directly.

For (2), \(S(V_a x)\) is column \(a\) of \(A\) times \(x\) for \(x\in D_H\), and \(x t_l\in D_{K_i}\) for \(x\in D_{H_i}\), \(i>1\).
Membership of \(PS(b)\) in \(V'\) would again give (3), contradicting the hypothesis by the common implication.
The separator at \(m-1\) now uses widths at most \(Nd\).
Composition gives rows \(A_sP e_l\) and right factors \(t_lh_s\), hence at most \(NB_{m-1}(Nd)\) complex-linear terms in a locally indicable overgroup of \(W\).
This induction includes zero widths and the zero image of \(A\), starting with a single coordinate for \(m=0\).

### Source scope

The cited project statements and the orbit argument supply the inputs used here at the stated hypotheses.
I found no missing substantive source at these interfaces.
I took the cited project results as inputs and did not re-audit their full proofs or external references.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2752 v1 statement](../../claims/Yin_C_A2752_v1.md#statement) | Both universal assertions, arbitrary ambient group in (1), locally indicable overgroup and uniform term bound in (2). |
| [Finding](#finding) | [C2752 v1 argument](../../claims/Yin_C_A2752_v1.md#argument) | Whole simultaneous induction, derivations, common contraction, rank comparison, construction of the array and separator. |
| [Finding](#finding) | [C2748 v1 group construction](../../claims/Yin_C_A2748_v1.md#removing-a-whole-list-at-once) | Local indicability for the free group with permuted basis. |
| [Finding](#finding) | [C2748 v1 orbit](../../claims/Yin_C_A2748_v1.md#differentiation-at-one-orbit) | Graph presentation and extension of the derivative for each selected orbit. |
| [Finding](#finding) | [C1436 v1 statement](../../claims/Yin_C_A1436_v1.md#statement) | Equations (1) and (3) with trivial kernel and complex coefficients. |
| [Finding](#finding) | [C398 v1 edge supports](../../claims/Yin_C_A0398_v1.md#coefficients-and-edge-supports) | Graph coefficients and condition (H) for all stabilizers. |
| [Finding](#finding) | [C398 v1 conclusions](../../claims/Yin_C_A0398_v1.md#conclusions) | Part 1 for the graph ring with the specified localization matrices. |
| [Finding](#finding) | [C1596 v1 statement](../../claims/Yin_C_A1596_v1.md#statement) | Part 2 for the support of each subgroup expectation with bound one. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |

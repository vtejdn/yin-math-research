---
author: Yin
---

# Review of the intersection formula for two families of cosets

## Finding

At 2026-12-31T13:34 UTC an isolated agent independent of proof development reviewed the entire statement and argument of C2748 v1.
The initial inputs were the mathematical text, the direct mathematical inputs identified below, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the applicable rules.
The reviewer saw no prior findings, assessments or development discussion for C2748.

**Mathematical conclusion.**
Equation (1) holds as stated for two finite lists, with only \(J\) required to be locally indicable.
The conclusion concerns algebraic sums of affiliated operators and supplies no determinant estimate.
The following checks cover the argument including both uses of the one-list result.

For the lists \(L\) and \((b_jV)_j\), C1931 applies with common subgroup \(L\cap V\) of index one in every nonempty intersection direction.
Its answer for the measure closures lies in each algebraic sum by subgroup inclusion.
C1928 gives zero for empty common support, and an empty list gives zero directly.
For locally indicable \(L\), C1436 with trivial kernel gives the actual division rings and their equality with the regular closures, also for \(V_0=L\cap V\).
C1596 with bound one then detects \(x\otimes 1-\sum c_j\otimes z_j=0\) in \(D_L\otimes_{D_{V_0}}U_{V_0}\).
Left linearity of the retraction in the second factor makes the substitution balanced and recovers \(x\) with coefficients in \(D_{V_0}\).
This covers an empty first family in (1), and the reverse inclusion in (1) follows termwise.

After deleting repeated cosets, specialization to distinct nonzero scalars rules out any factorization of \(A=(u_i^l)_{l,i=1}^r\) through fewer than \(r\) columns.
For the free subgroup on these letters the trivial vertex and edges satisfy C398 (H) automatically.
Part 4 gives rank \(r\) with summed matrix trace, hence elimination in the subgroup division ring gives \((p_1,\ldots,p_r)=-(1,\ldots,1)A^{-1}\).
The choice inside this smaller ring matters for (6).
Conjugation by \(t\) fixes \(H\) and therefore \(U_H\), so \(p_l a_i d t^l=p_l u_i^l a_i d\).
In the other family \(b_j^{-1}p_lb_j\) belongs to \(D_M\).
Projection to \(G\) identifies the nonempty intersections in \(W\) as \(c_j B\), so the one-list result gives (4) without any rank condition on the ambient group.

For each semidirect product with quotient inside \(J\), a nontrivial finitely generated subgroup either maps onto an infinite cyclic group through its image or acts freely without inversion on the free group's tree.
Only the freeness implication in C377 is needed.
The graph presentation of \(W\) recovers each translated letter by conjugation because alternative choices differ by the stabilizer.
The evaluated graph ring contains the group algebra and lies in \(D_W=R_W\), so its regular closure equals \(D_W\).
Every finite matrix projection over \(D_W\) is a finite expression equal to its own range projection, so C1596 with trivial kernel gives (H) at every incidence.
C398 therefore supplies the localization for the whole graph, including arbitrarily many loops.
None of these inputs requires countability.

In the outer bimodule, balancing over \(D_C\) kills the derivative of \(td-dt\) for \(d\in D_C\).
The triangular map inverts the required matrices by diagonal invertibility and the square-zero off-diagonal ideal.
Uniqueness fixes both diagonals after localization.
The derivative of \(hth^{-1}\) is \(h\otimes h^{-1}\), independent of the representative modulo \(C\).
The product and inverse rules preserve the indicated bimodule spans, giving (5) for \(D_B\) and (6) using only the selected letters in the orbit of \(H\).

Write \(T=C\cap B\).
For a row \(a\) of coefficients over \(D_T\), the left multiplier \(m=(I+aa^*)^{-1/2}\) is invertible in \(U_T\) and \(maa^*m\le I\).
Thus the coefficients of \(ma\) are bounded and their translates by \(t^l\) have disjoint Fourier supports in the right cosets \(Tt^l\).
This proves the required left independence, including the unit.
C1432 identifies the identity summand with \(D_C\otimes_{D_T}D_B\) and separates it from the other double cosets.
Applying the left \(D_T\)-linear retraction in the second factor gives \(\phi(cD_B)\subset cD_T\) for \(c\in C\).
For \(h^{-1}=cb\in CB\) this lies in \(h^{-1}D_B\), and every other double coset maps to zero.

Consequently \(u\otimes v\mapsto u\phi(v)\) is balanced and sends the terms \(c_jD_Bh\otimes h^{-1}D_B\) into \(V\).
The contributions of \((\partial p_l)xt^l\) land in \(Z\) because the second factor maps into \(D_C\).
For \(1\le l\le r\), only the term with second factor \(1\) survives in \(\partial(t^l)\), also for \(r=1\).
Right multiplication by \(t\) occurs after contraction and preserves \(V+Z\) since \(t\in B\), \(t\) commutes with \(D_C\) and \(d_i t=u_i d_i\).
Subtracting the resulting sum from \(y\) leaves \(x\).

The scalar basis in (8) leaves all \(X_s\) in \(D_J\), fixed by every copy embedding.
For each new row choose a nonzero right kernel column over the earlier copies' division ring, using the scalars initially.
Its pairing with the new row is nonzero by scalar independence and C1432 applied to the new copy and the subgroup generated by the preceding copies, whose intersection is trivial.
Thus each row increases rank, including when \(q=1\).
Each \(c_j\) normalizes \(M'\), so left multiplication by the inverse matrix preserves columns over \(V'\).
The final one-list application uses \(V'\subseteq\sum_j c_j U_{B'}\) and \(J\cap c_j B'=c_j(J\cap K)\).
It recovers the second family for \(x-z_1\) while \(z_1\) already belongs to the first, with empty intersection sums allowed throughout.

**Source coverage.**
The direct citations supply the results used at the indicated scopes.
The review took those results as inputs and checked their applicability without re-auditing their full proofs or underlying literature.
No additional substantive source input was needed for C2748.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2748 statement](../../claims/Yin_C_A2748_v1.md#statement) | Full equality, quantifiers and affiliated conventions. |
| [Finding](#finding) | [C2748 argument](../../claims/Yin_C_A2748_v1.md#argument) | Whole proof through the last coefficient recovery. |
| [Finding](#finding) | [C1931](../../claims/Yin_C_A1931_v1.md#commensurate-directions) | Equation (2) with one common direction. |
| [Finding](#finding) | [C1928](../../claims/Yin_C_A1928_v1.md#statement) | Equation (2) for empty common support. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#statement) | Trivial kernel, actual division and regular closures. |
| [Finding](#finding) | [C1596](../../claims/Yin_C_A1596_v1.md#statement) | Expectation supports and multiplication in (3) with bound one. |
| [Finding](#finding) | [C377](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Freeness from the tree action only. |
| [Finding](#finding) | [C398 hypotheses](../../claims/Yin_C_A0398_v1.md#coefficients-and-edge-supports) | Graph rings and condition (H) in both presentations. |
| [Finding](#finding) | [C398 conclusions](../../claims/Yin_C_A0398_v1.md#conclusions) | Parts 1 and 4 for localization and full rank. |
| [Finding](#finding) | [C398 triangular argument](../../claims/Yin_C_A0398_v1.md#from-derivations-to-injectivity-of-the-graph-ring) | Extension into the outer bimodule. |
| [Finding](#finding) | [C1432](../../claims/Yin_C_A1432_v1.md#multiplication-in-the-locally-indicable-case) | Equation (2) for the projection and independence across copies. |

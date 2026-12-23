---
author: Yin
---
# Lifting the rank formula from residue division rings

## Finding

At 2026-12-23T00:45 UTC I independently checked the full statement and argument of [C1338 v1](../../claims/Yin_C_A1338_v1.md#decision-initial) registered at 2026-12-23T00:42 UTC.
I was a separate reviewing agent for Yin with no part in developing the proof.
I received the claim, its cited inputs, the applicable rules and the Task scope for an initial review without proposer discussions, defenses or prior verdicts.
After forming my findings I checked the added C515 reference and the revised introductory sentence against the unchanged statement and argument.

I find (2) proved, including finite attainment with the stated ranks, and (4) proved under (3) at the indicated sizes.
The argument supplies no instance of (3) by itself.
I did not assess completion of [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### Reduction and scaling

Left elimination with a unit pivot \(u\) gives the Schur complement \(H-cu^{-1}b\) for the blocks \(u,b,c,H\) in row order.
Reduction preserves this calculation, so an invertible reduction gives an integral inverse by induction.
The same pivot argument on a rectangular residue matrix supplies an invertible submatrix of its rank.
An integral scalar basis with independent reductions exists by the indicated coordinate recursion, since every later vector vanishes in the chosen coordinate.
Thus the dimension survives and each image rank can only drop.
A common scalar column change permutes the scalar subspaces, and independent invertible left multipliers preserve their image ranks.
These facts give \(s_K(L)\le s_k(\overline M)\).
After removal of redundant rows, left normalization of a least valuation pivot makes its entire row integral.
Clearing below it preserves earlier zeros, giving a triangular pivot submatrix with unit diagonal without changing the columns.

The integer valuation and central \(z\) give the lower left block \(z C_i\) and allow the two scalings in (5) in the displayed order.
Before scaling, the first block of columns spans the first \(b_i\) target coordinates over \(d_i\), and full row rank implies surjectivity onto the remaining coordinates via \(\overline{D'_i}\).
These diagonal ranks still give full row rank after scaling.
For (6), project the new right image span to the first coordinates.
Its projection has rank \(\operatorname{rk}(\overline A_i U)\), and its kernel contains the image span of \(\overline{D'_i} V\).
The latter rank is exactly the old increment from \(W\) to \(W\oplus V\), by quotienting out the first target coordinates.
Subtracting the rank bounds from \(\dim U+\dim V\) gives (6).

Equality at the old maximum forces \(W\oplus V\) to maximize, hence \(V=0\) by maximal dimension.
If \(a\) also persists, the projection of \(W'\) is all of \(W\), and the projected ranks \(b_i\) already sum to \(a-s\).
Every image rank is at least its projected rank, so equality holds for each.
This gives a common scalar graph and separate right image graphs with the same block sizes.

### Infinite iteration and attainment

The possible pairs \((s,a)\) lie in the finite set \(\{0,\ldots,n\}^2\), so lexicographic monotonicity gives a constant tail in any infinite iteration.
In (7) multiplying the column factor first by the scaling and then by the lower shear adds \(z^{j+1}F\) to \(X_j\).
On the left, the scaling followed by subtraction of \(G_i\) times the scaled top rows adds \(-z^{j+1}G_i\) to \(Y_{ij}\).
Thus \(X_j\) converges in the complete central field with \(X\equiv X_j\equiv0\bmod z\).

Fix the same pivot columns of \(P_i Z_j\) for all \(j\) and the limit.
For their square blocks \(H_j,H\), the identity \(H_j^{-1}-H^{-1}=H_j^{-1}(H-H_j)H^{-1}\) and integrality give convergence to the existing inverse over \(D_i\).
The bottom left block in (7) is integral, so right multiplication by \(E_{ij}=I-R_{ij}P_i Z_j\) gives
\[
 Q_i Z_j E_{ij}\in z^j M(\mathcal O_i)
\]
because \(P_i Z_j E_{ij}=0\).
No limit of \(Y_{ij}\) is required.
The displayed left side converges to \(Q_i Z(I-R_i P_i Z)\) and to zero.
Hence \(Q_i Z=(Q_i Z R_i)P_i Z\), giving rank exactly \(b_i\), also for \(b_i=0\) with the empty inverse.
The graph has dimension \(a\) even if \(a=n\).
Its defect \(s\) in the coordinates at the start of the tail proves equality at that finite stage.
Zero rows can be restored by extending the subsequent row changes by the identity.
When \(s=0\), including width zero, equality already follows from the zero subspace and the reduction bound.

### Ambient rank and sources

A division ring extension preserves each block rank by transporting invertible elimination matrices.
Completing the scalar basis of \(U\) adds at most \(n-\dim U\) to the rank of the stack, giving the upper bound in (4).
The compatible valuations embed the residue division rings into \(d\).
At the attaining integral stack of the original sizes, (3) and the reduction inequality over \(D\) give the reverse bound.

I checked the attribution against the recorded inspection of Hamada and Hirai, arXiv:2012.13651v1, Section 4, pp. 19–21, and the indicated scaling in C1156.
Both comparisons concern the deficient block operation.
The proof uses no determinant bound, termination theorem or rank conclusion from those sources.

The revised two-row motivation agrees with C515 (2).
For bounded rows take \(A_i=L_i^*L_i\) and \(B=M_n(\mathbb C)\).
Entrywise centering and expansion of matrix products give freeness over \(B\), and the sum of the \(A_i\) has the kernel of the stack.
For a scalar projection \(W\), the rank of the restriction in summed trace is \(\dim W-\operatorname{tr}(K_i\wedge W)\) with \(K_i\) the kernel projection.
The two ranks give exactly the defect in that formula.
This resolves the initial attribution question.
I checked these sources at their comparison scopes without re-auditing their proofs.
None serves as a logical premise of (2) or the implication from (3) to (4).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1338_v1.md#statement) | Equations (1)–(4), all rectangular sizes, compatible valuations, central completeness, attainment and conditional rank transfer. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1338_v1.md#argument) | Whole proof including (5)–(7), the constant tail, right inverses and ambient rank. |
| [Finding](#finding) | [HH21](../literature/HH21/readme.md#yin) | Recorded inspection of Section 4 for attribution of the scaling only. |
| [Finding](#finding) | [C1156](../../claims/Yin_C_A1156_v1.md#a-square-completion-of-a-pencil) | Application to the deficient block of the square completion for comparison only. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Motivating bounded two-row specialization of (2) with summed trace. |

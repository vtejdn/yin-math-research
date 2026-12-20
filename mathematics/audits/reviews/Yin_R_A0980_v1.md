---
author: Yin
---

# Regularity under extension of the center

## Finding

At 2026-12-20T20:24 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of [C1021 v1 as submitted at 2026-12-20T20:20 UTC](../../claims/Yin_C_A1021_v1.md#decision-initial).
The reviewer took no part in developing the proof and received the fixed claim, the applicable rules and scope, and access to its mathematical inputs.
I checked the required portions of [C1020 v1](../../claims/Yin_C_A1020_v1.md#argument) directly, starting while its initial decision was open.
I used no development discussion, author defense or prior project review to reach this finding.

**Conclusion.** The argument establishes both assertions, including finite extensions that need several inseparable generators.
I found no unresolved mathematical step.
For a transcendental generator the regularity conclusion concerns the rank completion.
The claim leaves the center of that completion open.
This review covers one intermediate result for [Task A0009](../../tasks/Yin_T_A0009_v1.md#contract).

### Scalar extension and ranks

In the [minimal length calculation](../../claims/Yin_C_A0778_v1.md#central-variables-and-common-denominators), the normalization for a division ring is replaced here by a finite sum of left and right multiplications in \(E\).
It preserves membership in the ideal, and independence of the second factors keeps the result nonzero.
Every commutator with \(E\) loses the first term, so minimality forces the remaining coefficients to lie in \(K\).
The resulting nonzero element of \(F\) is invertible, and the same independence test identifies the full center.

For degree \(d\), flattening and dividing by \(d\) preserves the [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) and gives \(r\) on coefficients by the \(d\) diagonal copies.
The first column recovers every coefficient, each of rank at most \(d\) times the extended rank.
Conversely all entries are finite \(K\)-linear combinations of the coefficients, so convergence of the coefficients gives rank convergence to the represented limit.
This proves faithfulness and completeness.
Basis change gives conjugacy and the product basis in a tower multiplies the two normalization factors.

For [uniqueness over the coefficient ring](../../claims/Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring), the elements of rank zero form a proper ideal for any normalized rank, so simplicity forces this ideal to vanish.
The entry bounds give completeness on each matrix ring for the given rank divided by its size.
Regularity and simplicity there permit the continuous ring uniqueness theorem, and padding recovers rectangular ranks.
For simple algebraic extensions, the pullbacks along the surjective evaluation agree on \(K[t]\) by ordinary field rank.
For \(K(t)\) I checked [finite matching and localization](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) at the generic rank.
On any finite list, diagonalization leaves only finitely many irreducibles to avoid, and the stated residual companion is coprime to all of them.
Compactness gives one extension, and the Sylvester inequality makes clearing full rank denominators rank preserving.
Both cases therefore use the polynomial uniqueness verified below, without presupposing regularity of the scalar extension.

### Finite identities from C1020

The successive splittings of the projected ideals and of the coordinate kernels give direct summands over \(E\).
Compatible nested idempotents converge because the ranks of their differences equal the absolute dimension differences.
Range inclusions pass to these limits.
In [the increasing sequence](../../claims/Yin_C_A1020_v1.md#the-output-reached-in-finitely-many-steps), the map induced by \(A\) embeds \(A^{-1}(Q)/P_{i+1}\) in \(Q/Q_i\), giving \(P=A^{-1}(Q)\) by faithfulness.
The recurrence for \(U_i\) cancels \(tAV_i\) exactly since \(Q_{i-1}AV_i=AV_i\).
Thus \(XU_i=Q_i\) after evaluation and \(WX=WXH\).

In [the decreasing sequence](../../claims/Yin_C_A1020_v1.md#the-input-invisible-to-all-remaining-rows), \(JA'=H\) gives both displayed factorizations between \(G\) and \(D\).
Telescoping \(T_0^a-t^aH\) in the \(H\) corner factors each \(CT_0^a\) through \(G\).
The stack restricts to an isomorphism from the range of \(H-L_i\) onto its image and kills \(I-H\) and \(L_i\).
Its split inverse gives \(Z_iG=H-L_i\) exactly.
The inclusions \(T_0 L_{i+1}\subseteq L_i\) give invariance of \(L\) and hence the specified \(GL\).

Before evaluation the two triangular products bound the rank from below within \(r(Q)-r(Q_i)\) and \(r(L_i)-r(L)\) of the corresponding split upper bounds.
This yields the pencil formula for every candidate rank.
In [the comparison on polynomial matrices](../../claims/Yin_C_A1020_v1.md#one-coefficient-at-a-time), the matrix units identify the embedded matrix with one of \(d\) equivalent orthogonal corners, giving the central matrix rank divided by \(d\) after normalizing the amplification.
Separate approximations of \(T\) and \(I_b-L\) suffice by complementary supports.
Identity pivots in the auxiliary equations preserve invertible equivalence after adjoining identity blocks.
This verifies the non-discrete polynomial uniqueness used here.
The discrete case has exactly the hypotheses of [JL20, Proposition 5.9](../literature/JL20/readme.md#the-extension-question).

### Passing back to the original matrix

For \(L\ne0\), \(M_b(E)\) is non-discrete already on one entry.
The corner rank is \((r/b)/(r(L)/b)=r/r(L)\), and its center is \(KL\).
Thus [BS24, Remark 4.8 and Theorem 9.5](../literature/BS24/Yin_U001.md#bs24-u001) apply to the single element \(T\).
Tensoring the unital matrix subalgebra inclusion over the field \(K\) preserves injectivity and sends its identity to \(L\).
The shifted approximants belong to copies of \(M_n(F)\) and have inner inverses even when singular.
Their rank errors tend to zero in the ambient matrix size.
For fixed \(Y\), expanding the change of \(X-XYX\) gives three terms, each bounded in rank by the change of \(X\), uniformly in \(Y\).
Hence padding gives arbitrarily small defects for \(GL\), also immediate when \(L=0\).

Left compression to \(U=LU\) leaves the defect of \(GL\) unchanged.
The first lift gives
\[
  G-GY_iG=(I-GU)(G-GZ_iG)
          =(GL-GLU GL)+(I-GU)G(L_i-L).
\]
The second term has rank at most \(r(L_i)-r(L)\).
Multiplication by \(J_2\) now gives the defect for \(D\) with candidate \(Y_iJ_1\), unchanged by compression to \(V=HVW\).
In the last lift, writing \(R=X-XVWX\) gives
\[
  X-XYX=(I-Q_j)R=(D-DVD)+(Q-Q_j)R,
\]
since \(WR=D-DVD\).
The last term costs at most \(r(Q)-r(Q_j)\), independently of \(V\).
The two limits thus require no bound on the candidate inverses.
Invertible changes, clearing unit denominators and compressing diagonal summands transfer the conclusion to all rectangular sizes.

### Completion and the finite cases

The uniform three-term estimate passes approximate inversion to the completion, whose operations and matrix ranks extend by the product and sum inequalities.
The entry bounds give completeness in every fixed matrix size, and the Sylvester axioms pass to limits.
In the correction step \(X(I-YX)=(I-XY)X=D\), so the new defect equals
\[
  D-DZDZD=(D-DZD)+DZ(D-DZD).
\]
Its rank is at most half the old defect rank, while the increment factors through \(D\).
Summability makes the candidates Cauchy and faithfulness makes their limit an exact inner inverse.

In a finite simple extension the complete rank constructed above already realizes this limit.
The isometric embedding of \(E\) preserves non-discreteness, and the verified center at each stage permits iteration through any finite generating list.
In the discrete case \(E_F\) is free of finite rank over the simple Artinian \(E\), so chains of left ideals have bounded length.
The sum of minimal left ideals is nonzero and stable under right multiplication, hence is the whole simple ring.
Successively adjoining a minimal left ideal outside the current sum gives a finite direct decomposition.
Every endomorphism of the left regular module is right multiplication by its value at the identity.
This applies to the inner inverse obtained by splitting the kernel and image of right multiplication and gives regularity in \(E_F\).
The coefficient uniqueness argument now applies in both cases.

### Source coverage

I found the source identifications and hypotheses sufficient for these uses.
I checked BS24 arXiv v3, pp. 9, 11, 13, 15, 31–32 and 45–46, including the proof of Theorem 9.5 at the level of its stated inputs, and JL20 arXiv v1, Proposition 5.9 on p. 26.
I accept those results at the indicated scope without reauditing the underlying continuous geometry, the algebraic approximation theorem or the polynomial classification over division rings.
The check of C1020 covers the inputs above and makes no further assessment of its other conclusions.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1021_v1.md#statement) | All finite extensions, including inseparable ones, and every simple extension in the non-discrete case, with the stated rank, matrix and completion conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1021_v1.md#argument) | Whole proof, including the required C1020 inputs, scalar extension, corner density, the two defect lifts, correction in the completion, towers and the discrete branch. |

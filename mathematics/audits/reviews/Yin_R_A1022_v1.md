---
author: Yin
---

# Independent review of extension to universal matrix localizations

## Finding

At 2026-12-21T10:38 UTC I found that the [argument of C1064 v1](../../claims/Yin_C_A1064_v1.md#argument) proves its full [statement](../../claims/Yin_C_A1064_v1.md#statement).
I checked the working file with Git blob hash `049b582ac864be87778a5b57dc49b55eff20445c`.
The joint limit concerns each fixed finite system of equations, including systems at a finite stage of the iteration.
This review leaves completion of A0009 to a separate assessment.

I worked for Yin in an isolated agent context and took no part in developing or repairing the proof.
I received the human objective, the fixed claim, its input scope and the applicable rules.
I formed my initial findings from the statement, argument and mathematical inputs before reading the assessment tables or [the earlier review of C1059](Yin_R_A1018_v1.md#finding).
I received no proof-development discussion, prior verdict or author defense.

### Inputs and admissible forms

I rechecked the quadratic comparison and the derivation of (6)–(8) in C1059 up to the start of its scalar boundedness assumption.
Comparison in both directions gives equality on equal Gram matrices and the scalar dilation identity even for a nonproper cone.
The increasing additive function of \(\log(1+s)\) has slope \(\alpha\), including when \(\alpha=0\).
This makes \(f\) independent of its scale and allows a common scale for both bases and increments in (3).
Raising the base by \(k|Z|^2\) contributes the first term of (4) and gives \(X^*X\le P+k|Z|^2\) for \(X=\sqrt k\,Z\) in the second.

For (5), the inverse substitutions identify increments at the two bases exactly.
Their difference in \(f\) is therefore constant by passing to sums of bases.
The displayed base for \(UW\) contains terms giving an identity lower bound after each successive substitution.
Thus \(c\) is additive on products, and conjugacy to the inverse forces its value on a shear to vanish.
The pairwise difference estimate and direct sums with zero blocks extend continuity at zero from entries to matrices.

### Existence and comparison

In (6) restriction to the new variables gives the lower bound.
For the upper bound the normalized inequality \(H^*H\ge I\) permits the increase to \(\delta |Hz|^2\).
The substitution into the system with identity coefficient only uses (3), so it requires no inverse in \(A\).
After the shear, the lower bound \(P\oplus tI\) justifies (5), and subtraction leaves the scalar error \(r\log(1+2\delta/t)\).
The two errors for an old output lie in the same interval starting at zero.
After the inner limit the length is bounded by the previous system's value on \(\sqrt{2\delta}\,B_m q_{<m}\), which tends to zero.
This establishes invariance on appending equations.
The residual estimate, the bound on \(|z_m|^2\) and (4) then give finiteness and continuity at zero for every new output.
Finite collections admit common extensions because each symbol uses only finitely many earlier symbols.

Scalar multiples of null expressions stay null by subadditivity, so (4) at \(k\to\infty\) gives the left submodule property.
The two directions of (9) justify independence of representatives.
The lower bounds for \(H\) and its adjoint apply to the entire enlarged set.
They give injectivity on columns of classes, and the fresh equations give surjectivity.
Consequently the localized algebra acts on the quotient and disjoint systems give direct sums, including empty blocks.
Restriction recovers \(V\), which also excludes a zero target whenever such a normalized point exists.

I checked the adjoint step separately because the endomorphism algebra has no prescribed involution.
For \(J_H\), the two null differences in (11) transfer the pairing through \(H^*\) and then \(H\).
Products and sums preserve this transfer.
Applying it to the three terms of the square witness in (12) leaves a pairing with a zero class.
After symmetrization the factor scaled by \(\epsilon^{-1/2}\) remains null at every fixed \(\epsilon>0\), and the other factor vanishes in value by continuity at zero.

For (13), the substituted right system has its residuals among the left equations.
This gives \(U^*NU\le M+E\) with the stated error.
At fixed right parameters the left limits eliminate the residual term even with coefficient \(t'\).
Both gains with background are differences of finite stack values.
Taking the right limits and then \(\epsilon\downarrow0\) removes the remaining errors without any uniform estimate in \(t'\).

### Uniqueness, topology and iteration

Congruence by the inverse gives \(J_H^*J_H\le I\) after normalization.
This estimate and the product and sum bounds propagate (14) through a finite expression using finitely many pointwise neighborhoods.
In (15) the graph column kills the residual and pulls the base back to \(I+\delta |Z|^2\).
The upper bound separates the exact output from the residual using the projection onto \(x\) and the matrix \(\sqrt t\,S\).
For fixed \(\epsilon\) the lower error depends only on \(\delta\) and the residual error only on \(t\).
Sending \(\epsilon\) to zero last proves the joint limit and uniqueness, also for a representative evaluating to a different matrix with the same class on \([x]\).
The local control (14) and continuity of each finite gain give pointwise continuity of extension.
Restriction is affine and continuous, and uniqueness gives affinity of extension and compatibility with pullback.

All entries, witnesses and equalities for a comparison pass to a common finite stage even with kernels in the transition maps.
This suffices for the successive extensions and their coordinatewise topology.
The next stage supplies every required inverse.
I checked the order of factors in the Schur complement and the expansion of \(K^*K\) using \(c^*c=a-1\).
The remaining square completes \(K\), so the complement is again identity plus a Gram matrix with one fewer column.
The induction includes zero columns and proves the asserted scalar version of the universal property.

### Source coverage

I found the source evidence adequate for the uses in this proof.
For Linnell's definition I used the [Lin06 source inspection](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) of §3, published pp. 45–47 and arXiv v2 pp. 4–6.
The two inverse relations give the required unique extension of complex algebra maps directly, and adjoint closure preserves the relations.
No embedding in a fixed ambient algebra or external existence proof is needed.
I did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1064 statement](../../claims/Yin_C_A1064_v1.md#statement) | Both lower bounds, extension and uniqueness, scale continuity, joint limit, affine homeomorphism, naturality, iteration and scalar inversions. |
| [Finding](#finding) | [C1064 argument](../../claims/Yin_C_A1064_v1.md#argument) | Whole proof including (3)–(15), the zero normalization in (5), the quotient, adjoint transfer, comparison, topology and direct limit. |
| [Finding](#finding) | [C1059 definition](../../claims/Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | Quadratic points, comparison, empty sizes and pointwise topology without the boundedness test. |
| [Finding](#finding) | [C1059 comparison](../../claims/Yin_C_A1059_v1.md#slopes-in-a-quadratic-background) | Gram comparison and scalar dilation in (6)–(8) before boundedness, including the normalization change in C1064. |
| [Finding](#finding) | [Lin06](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) | Section 3 definition of universal matrix localization and its use in the complex algebra presentation for the adjoint-closed set. |

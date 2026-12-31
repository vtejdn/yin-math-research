---
author: Yin
---

# Moving a second action across a fixed boundary

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), the last step of [C2726](../claims/Yin_C_A2726_v1.md#statement) orders the crossings of a tree.
It would be significant to remove this geometry, including for the displacement of lamps in an arbitrary permutational wreath product.
Use a second action to weight the same coefficients, and use the boundary twice.

Write \(F=\Phi(P)_{+,-}\) in the two sides of a commensurated cut and use the finite boundary projections \(B_\pm\) supplied by the two orientations in C2726.
By (3) there, the defect of observing the output support on \(B_+\) and that of observing the input support on \(B_-\) have low counts controlled by the finite compressions \(X_\pm\).
Move the group labels by two trace preserving embeddings into one larger finite algebra, producing \(F_0,F_1\).
Write \(H=F_1-F_0\).
At scale \(\delta\) take an inverse \(J_+\) to observing the output support of \(F_0\), and the adjoint \(J_-\) of such a lift on the input support of \(F_1\).
Then \(F_1(I-B_-J_-)\) and \((I-J_+ B_+)F_0\) have ranks at most \(b_{X_-}(\delta)\) and \(b_{X_+}(\delta)\).
Consequently
\[
              H=J_+B_+H+(I-J_+B_+)H B_- J_-+\text{rank error}.
\]
The rank bound is the sum of the two discarded counts.
The norm of \(H\) is at most one, so one may cut out this rank **after** the two inverse multiplications, avoiding any norm amplification of either discarded count.
The remaining trace Hilbert error costs \(O(\delta^{-1})\) times the two boundary errors, in norm.

Take the embeddings in a Bernoulli crossed product via the indicator cocycle of a second commensurated subset, multiplying the group unitary by the product of signs at all changed sites.
Use independent signs with mean \(e^{-s}\) and compare with the original group unitaries.
Write \(\ell(g)\) and \(d(g)\) for the two symmetric difference sizes.
The squared difference in normalized trace on each label is \(2(1-e^{-s d(g)})\).
Thus the full squared error is the sum of this factor times the first oriented crossing count times the squared coefficient norm.
The two boundary errors squared are at most \(O(s)(|B_+|+|B_-|)\sum_g d(g)\|P_g\|^2_{\rm HS}\), finite and controlled by C2726 on the second action.
Take \(\delta=s^{1/4}\) and integrate \(ds/s\) from zero to one.
This should bound the full sum with weight \(\ell(g)\log(1+d(g))\) by the two finite logarithms and the unweighted first moments.
The action may be the same on both sides.
For an affine isometric cocycle \(c\), the Gaussian phase has mean \(e^{-s\|c(g)\|^2}\), and [C1372](../claims/Yin_C_A1372_v1.md#hilbert-space-cocycles) supplies a first moment of \(\|c(g)\|\) for the boundary cost.

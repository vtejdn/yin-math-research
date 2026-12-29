---
author: Yin
---

# Singular values and signed additions in the tensor construction

## Finding

At 2026-12-29T16:16 UTC an isolated agent for Yin independently checked the full statement and argument of [C2375 v1 through its initial decision](../../claims/Yin_C_A2375_v1.md#decision-initial), Git blob `303114e975a6e37a9e8a555150efdf2fe5efa373`.
The reviewer had no role in developing the proof and received the proposal, its declared mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without proposer discussions or prior verdicts on the proposal.
The argument establishes (1)–(3) with their stated hypotheses.
This finding concerns the specified tensor construction and gives no completion verdict for A0006.

Multiplying the inverse shears around \(D_0\) gives the displayed \(B^{-1}\).
Since \(A\ne0\), some third-block vector has \(C_0^*x\ne0\), so the constant selfadjoint compression has a nonzero spectral part with absolute value strictly above one.
Its restriction to \(V\) has logarithm \(\gamma>0\), and the last block ensures \(q>p\).
The Schur complement after eliminating \(V\) in \(B^{-1}\) equals \((SBS)^{-1}\) on \(S\) and has slope \(-\gamma\).
Together with C2372's first pivot this gives all three slopes in (4), including when the section construction uses the \(t^{-2}\) term on the kernel.
Tensoring with the other corner identities multiplies each slope by their trace dimensions.
The upper factor preserves the selected space and the lower factor preserves its complement, also for the inverses, so the refined compression is a Laurent unit and its slope is (5).

Given \(B_n=s\), a position in the first two types contributes mean \(\gamma/(mq)\) and each remaining position contributes \(-\gamma/(m(1-q))\).
The conditional mean is independent of the locations of the \(s\) positions and the variance is \(O(n)\).
The permutation coupling makes \(g\) nondecreasing.
Taking \(K\) large first gives \(g(s)\ge\epsilon/2\) above the cut and lets the positive mean dominate the conditional covariance bound \(\sqrt{C_1n}\).
The binomial ratios over \(O_K(\sqrt n)\) steps preserve a fixed fraction of the modal mass, so the indicated interval has uniformly positive probability.
This proves (6) uniformly in the family and the same binomial estimate verifies the density of the maximizing selection.

At each cyclic frequency \(V(\bar z)^*D_0V(z)\) and its inverse are uniformly bounded with zero logarithm.
The product trace therefore gives second moment \(O(n)\) per coordinate before compression.
Padding by \(2n\) prevents wraparound, which proves (7) for \(l\ge n\).
For fixed \(n,\mathcal U\), C2372's eventual section formula on the refined corner suffices as \(j\) tends to infinity through multiples of \(l\).
Before reversal each cut changes at most \(2n\) position rows.
Integrating the tail difference bounded by the smaller of the original tail and the rank bound gives, by Cauchy–Schwarz, a loss at most \(\sqrt{2C_2 n/l}\sqrt n\) after division by \(jm^n\).
Thus \(C_*\ge\max(7,8C_2/b_0^2)\) suffices without a uniform bound on the refined inverse degree.
The constant construction uses (6) directly.
In both cases \(0<c\le\min(b_0/4,b_0^2/(16C_2))\) suffices in (1) by applying (7) above the cut \(c\sqrt n\).

The identity rows make \(Z^*Z\) invertible for every stack \(Z\).
Since \(Z(Z^*Z)^{-1}Z^*\) is a projection, the logarithmic increment for one coordinate is at most \(\log(1+\|u\|^2)\) under the original trace convention.
This verifies (8) even with reuse, repeated outputs and unitary left multipliers.
The rank error removes at most \(cN/2\) mass and the norm error halves the threshold at worst, with closed endpoints obtained by increasing the test thresholds from below.
The resulting lower bound on \(2L_+(D)\) is \(cN(c\sqrt n-\log 2)\), enough for (2).
The product comparison and change of variable give the factor four for exact \(R_l\).

The derivative terms over all subsets sum to zero, so the positive maximum bounds the absolute derivative and gives the constant-case ratio bound.
For boundedly invertible \(A\), the three full factors of C2372 (6) and their inverses are bounded with zero logarithm.
Triangular invariance gives the inverse on the selected blocks in reverse order.
The product tail estimate at \(e^{t/3}\) costs a factor nine on each second moment.
Consequently \(L_{+,2}(Y_1^{-1})=O(nN)\), and the negative input logarithm at the maximizing selection supplies the required first moment lower bound for (3) by reciprocation.

The declared sources cover the non-elementary inputs used here.
I checked the cited C2372 and C1311 arguments at the interfaces below and used the recorded HS07 evidence for Lemmas 2.3–2.4 and Propositions 2.5–2.6, with traces rescaled on nonzero corners.
I did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2375_v1.md#statement) | Both constructions, density and length hypotheses, spectral tails, cost lower bounds for perturbed output and exact \(R_l\), and constant-case bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2375_v1.md#argument) | Full proof including the refined pivots, conditional selection, section limit, rank and moment estimates, Gram increments and inverse. |
| [Finding](#finding) | [C2372](../../claims/Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | Polynomial and constant constructions, Laurent slopes on corners, tensor compression and inversion, section reversal and extremal derivative. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Spectral comparisons by restriction, including compression, rank errors, sums and rectangular products. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion and multiplicativity on units in matrices and finite tracial corners. |

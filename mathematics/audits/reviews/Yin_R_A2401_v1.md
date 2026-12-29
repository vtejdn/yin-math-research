---
author: Yin
---

# Independent review of splitting, complements and metric tests for addition

## Finding

At 2026-12-29T19:53 UTC an isolated agent for Yin independently checked the full statement and argument of C2431 v1 through its initial decision, Git blob `5ca810f3b6885503482484c843931ea28aa9fb63`.
The reviewer had no role in proof development and received the proposal and its named mathematical inputs without proposer discussion, defenses or prior findings on the proposal.
The argument establishes both reductions, the two metric tests including mixtures, and the construction of (3).
The sign conclusion remains conditional on the specified bounds at every metric.

For a primitive row basis of \(V\), the adjoint of the restricted row map has kernel corresponding to \(V\cap N_i\).
This gives rank \(a_i(V)\), and density of the total image gives the rank inequality.
An integral inverse gives equality in the height change, and the determinant of the unimodular target change cancels in \(\Theta\).
At equality the projected addition is injective by dimension balance and kernel addition is injective by restriction.
The first diagonal block is projected addition composed with the direct sum of the maps from \(P_i\ominus B_i\) onto dense subspaces of \(A_i\).
Their logarithms are finite by the factor height inequalities, and C2427 supplies finiteness for the balanced additions.
This justifies elimination in the logarithmic ring and gives the claimed inequality after adding the heights of kernels and images.

For the complementary construction, integral left inverses give both (4) and \(h_i(K)=\mathcal P(E)\).
Applying the height inequality to \(D\) on its full domain then gives \(\mathcal P(E)\le\mathcal P(D)\).
Since \(U\cap K=0\) and their dimensions add to \(d_0\), both projections in (5) are injective with dense image.
For \(X:U\to K\) the orthogonal projection restricted to \(U\), the two relevant Grams are \(I_U-X^*X\) and \(I_K-XX^*\).
The possible difference in zero masses for \(X^*X\) and \(XX^*\) contributes \(\log 1=0\), and finiteness transfers from \(D|_U\).
Thus (5) gives \(\mathcal P(E^*|_{U^\perp})\le\mathcal P(D|_U)\).
Restriction to each summand preserves its dimension, and the resulting images span densely with total dimension \(d_0-n\).
The block height inequalities and complement symmetry give the reduction, including \(d_0=n\).

Reduced words give freeness over the scalar matrix algebra and coefficient conjugation preserves the expectation and fixes the projections.
With \(SS^*=\sum_iP_i\) and trace mass \(n\), C2430 v1, Git blob `3bf07697395461e494fa6b202785924437b4f0fe`, gives (6) over real metrics.
In the trial for \(W_{N_i}\), scaling the successive orthogonal summands by \(t_j>0\) gives trace penalty \(\sum_j k_jt_j\) and quotient log Gram determinants \(l_C(F_j)-l_C(F_{j-1})+k_j\log t_j\).
Successive integral quotient maps are contractions in these metrics.
Hence (1) applies to their images after weighted height splitting.
As \(t_j\to q_j\), the penalty cancels \(d(N_i)\), and the log term has coefficient \(k_jq_j\), identically zero when \(q_j=0\).
This proves (7) without evaluating a logarithm at a singular trial.

Projecting off all of \(V_{b-1}\) cannot increase the quotient metric on the new lattice columns of \(F\cap V_b\) and leaves them independent modulo \(V_{b-1}\).
Stability gives the asserted lower bound even for a nonprimitive image lattice.
In the first test each intermediate log determinant has coefficient \(p_j-p_{j+1}\le0\).
In the refinement test the endpoint determinants are exact within each metric block, so only the internal coefficients need this sign.
The weighted dimension there telescopes to \(a_i(V_b)-a_i(V_{b-1})\).
Both bounds are affine in the pair \((g_i,w_i)\) at fixed \(C\), so one can mix the pairs separately for each summand and choose them anew at each metric before taking the infimum.
The terminal weights sum to \(n\), leaving precisely the prefix differences with the positive slope gaps in (2).

For \(F\subseteq V\subseteq F'\), subtracting dimensions of the successive closed images of \(N_i\cap F'\) modulo \(F\) and \(V\) gives the intersection dimension \(d(N_i\cap V)-d(N_i\cap F)\).
Thus the quotient rank is \(a_i(V)-a_i(F)\).
Integral projection dimensions give finitely many possible ratios, and minimality gives (3) and precludes a smaller next ratio by lifting and averaging.
This argument can restart at each metric boundary.
The constants from C2421 retain their individual hypotheses, including strictness for the improved rank two bound in four coordinates.

This review checked the declared dependencies at the interfaces below, using the recorded HS07 source evidence without a fresh review of its original proof.
It does not certify the full dependency proofs or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2431_v1.md#statement) | Balanced injective addition, both reductions, the conditional metric test and rank hypotheses for (3) and the explicit bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2431_v1.md#argument) | Full proof including determinant comparison, both flag estimates, convex combinations and quotient rank minimization. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Closed images, intersections, ranks and preservation under actual subgroup inclusions. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Composition and triangular elimination on supports with finite logarithms. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Restricted integral maps, primitive embeddings, height normalization and complement symmetry. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Weighted restriction (7) and construction of stable metric quotients independently of the entropy hypothesis. |
| [Finding](#finding) | [C2421](../../claims/Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Metric splitting (5) and the hypotheses of (2) and (3) for rational tests through five coordinates. |
| [Finding](#finding) | [C2427](../../claims/Yin_C_A2427_v1.md#decision-reviewed-rational-deficiency) | Addition hypotheses and finiteness of the singular logarithm for each balanced injective addition. |
| [Finding](#finding) | [C2430](../../claims/Yin_C_A2430_v1.md#decision-reviewed-linear-penalty) | Complementary compression formula (2), trace normalization and restriction to real metrics. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverse tails and multiplicativity on finite corners with inherited traces. |

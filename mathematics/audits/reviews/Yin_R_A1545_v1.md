---
author: Yin
---

# Independent review of the circle estimate with defective inverses

## Finding

At 2026-12-24T05:28 UTC I found both assertions of [C1585 v1](../../claims/Yin_C_A1585_v1.md#decision-initial) proved at the stated generality, with a computable constant depending only on the operation tree.
I reviewed the entire argument as a separate agent for Yin, with no role in its development.
I read the fixed submission through its initial decision and the cited mathematical inputs, without proposer discussions, defenses or prior findings on the submission.
After forming my findings I checked the relevant passages of the reviews of the prerequisites.
This finding concerns the estimate alone and makes no Task completion assessment.

### Spectral comparisons

The right and left supports have equal sum trace by polar decomposition.
The relative inverse takes positive singular values to their reciprocals.
Including the atom at zero makes \(\Phi_u(T)\) the integral of \(\mu_T([0,e^{-s}))\) over \(0<s<u\).
In the arithmetic bounds the shift by \(\log 2\) costs at most \(2n\,\mathrm t(1)\log 2\) for the two summands, even for \(u<\log 2\).
For products the change of variable gives twice the upper integrals to \(u/2\).
Requiring the right factor to map into the low spectral subspace of the left factor loses at most the trace of the complementary projection by polar decomposition.
Intersecting a low cut with the kernel of a perturbation costs at most its rank, and reversing the comparison gives the two-sided error.
Monotone limits give the strict cuts as well, including at atoms.

For (2) let \(p\) be the indicated intersection.
The product \(T(Kp)\) is closed since \(Kp\) is bounded everywhere, so its affiliated identity \(T(Kp)=p\) holds on the whole space.
On \(p\), the map \(\mathbf 1_{[t,\infty)}(|T|)Kp\) is injective.
Indeed a nonzero vector in its kernel there would give \(\|\xi\|=\|TK\xi\|<t\|K\xi\|\le\|\xi\|\).
The range support therefore has trace \(\mathrm t(p)\) even if the image is not closed.
The lost dimension is bounded by the two terms in the tail comparison of (2).

### Equations and both evaluations

The scalar multiplier \(w^{-j}\) inverts under the relative inverse, and \(w^k\) changes the exponent to \(-(j-k)\).
Normal trace preserving automorphisms transport spectral projections and supports, giving the required laws pointwise.
The corner assertion uses the same calculation with the corner identity and its restricted trace.

The leaf gives exact equations.
Addition and the positive power introduce an exact last row, and in the product the first child's residual column becomes \((B_1S_1-E_1)v_2\) because \(J_2S_2=v_2\).
In each triangular solve, the residual in a child block factors through its old residual matrix, so ranks add as upper bounds for the whole right side matrix.
In (4) the two top errors factor through \(BK_B-I\) and \(BS-E\), while the last factors through the complement of the range support of \(v\).
This gives \(2R+d(v)\) even for a zero input and also bounds the error of the new column.
The last use at zero accounts for exactly the extra final center inverse and its defect in (5).

At the boundary the change to \(-BS\) costs at most \(R\).
On the joint restriction in (6) the graph column has closed image of the same dimension by its identity coordinate.
The composition is genuine by the closed product argument above.
The image meets the strict high spectral space of the modified matrix trivially, and the loss from the cut on \(S\) is at most \(\mu_S((m,\infty))\to0\).
Thus the comparison retains the entire kernel.

### Truncation and uniformity

Each discarded leaf tail contributes its full mass times \(u\) to \(J_u^+\).
Telescoping the polynomial products therefore costs at most \(C_2\sum_b J_u^+(b)\) in \(\Phi_u\) at each of the two evaluations.
For \(Y=e^uP\) the regularized logarithm differs from the trace logarithm in C468 by the constant \(-u l\,\mathrm t(1)\).
Twice the mixed derivative there equals \(\mathrm t(HH^*)\) for the bounded operator \(H=(I+YY^*)^{-1/2}Y'(I+Y^*Y)^{-1/2}\).
The two Gram matrices of the square polynomial have equal laws including zero.
The scalar regularization error lies in \([0,(\log 2)/2]\), so the mean inequality gives the stated upper bound on the boundary average after dropping the center upper integral.
Only continuous functions of the bounded polynomial need integration.

With the integer bounds of (5), (6) and the truncation step, \(1+C_0+C_1+2C_2+C_3+l\) suffices.
Matrix sizes, residual coefficients, arithmetic bounds and counts of leaf occurrences are obtained by finite recursion with each power a single contraction.
No derivative bound enters.
Dividing by \(u\) leaves only the kernel terms by bounded convergence on the positive half-line, even with divergent full logarithmic integrals.

### Sources

The cited calculations cover their uses.
I checked the upper cuts against [R1264](Yin_R_A1264_v1.md#finding), the mixed derivative against [R409](Yin_R_A0409_v1.md#lamp-comparison) and the graph comparison against [R459](Yin_R_A0459_v1.md#finding).
The spectral cuts reduce the dimension comparisons to bounded restrictions, and the differentiation uses only bounded operator calculus and a finite trace.
C516 supplies a comparison method, with the defective equations and the kernel contribution checked here separately.
I used the recorded [AP18 §§2.2 and 7.2](../literature/AP18/readme.md#central-spectral-variables) for spectral calculus and affiliated products and the [JZ19 §§3–4 convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses.
I found no missing substantive source input and did not re-audit the foundations of these operations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1585_v1.md#statement) | All four operations, both lists of defects, both estimates in (1), uniformity and fixed corners. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1585_v1.md#argument) | Whole proof including (2)–(6), domain restrictions, both truncation errors, the disk average and the limit. |
| [Finding](#finding) | [C1311 v1](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Sum and product cuts and integration in arbitrary finite sum trace. |
| [Finding](#finding) | [C468 v1](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Mixed derivative and positivity for the bounded polynomial scaled by \(e^u\). |
| [Finding](#finding) | [C516 v1](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph restriction and spectral dimension comparison at a threshold. |

---
author: Yin
---

# The half-rank bound for residual stacks on free factors

## Finding

At 2026-12-29T20:04 UTC I independently checked [C2436 v1 through its initial decision](../../claims/Yin_C_A2436_v1.md#decision-initial), Git blob `0644612f7a7bc13de9c02fe1f49bcee6d03150d9`.
I was a separate agent outside proof development and received the fixed proposal, its named inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) without proposer discussion, defenses or prior findings on the proposal.
The argument establishes (2) and (3) for every allocation in (1), including fractional ranks and singular stacks.
I checked the five established inputs at their uses below.
This finding covers the whole proposed proof and leaves the proofs behind those inputs and the general A0006 questions outside its scope.

The reduced word rule gives freeness over the matrix base, and the extra base summand has zero centered part even when there is just one group.
For fixed \(s>0\) the shifted data give \(D_\epsilon^{-1}-sI\ge m\epsilon I\), so the extra trial is admissible at the minimizer.
Its value tends to \(\log\det C-n+s\operatorname{Tr}D\) by norm continuity.
The kernel contributes \(\nu\) to \(s\operatorname{Tr}D\), giving the constant \(-n+\nu=-r\) in (6).

For (5), \(B C_0^{-1}B^*\le(qC)^{-1}\) follows by projecting onto the image of \((qC)^{1/2}B\).
The Schur complement on \(Q^\perp\) dominates \((Z_iB)^*Z_iB\) restricted to that space, whose traced logarithm is at least \(2h_i(Q)-2c_i\) by C2427 (6).
An adapted primitive basis and the quotient coordinate maps keep all height arguments over the factor closure.
The weighted splitting uses contractivity for the quotient metric in C692 (7), independently of the integer ranks and size bounds used later in C2421.
Successive kernel dimensions are \(\dim V_j-a_i(V_j)\), so each quotient contributes \(l_j-a_{ij}\) times its shifted slope, or more, since the normalized stable metric has scalar minimum zero in C731 (1).
The scalar supports enter only in the positive trials.
Indeed \(\Pi_i C^{-1/2}Z_i^*=C^{-1/2}Z_i^*\) gives the inverse identity without rationality or commutation.
The matrix \(C^{-1/2}H_i C^{-1/2}\) acts by \(q_i\) on that block and by the identity on its complement, giving the penalty \(k_i(\log q_i+1-q_i)\) in (6).

The dimension formula gives diminishing increments for the closed sums of adjoint images, verifying the ordering construction.
For arbitrary feasible allocations the restriction to \(V\) loses at most its codimension in rank on any substack, proving (7) for the indicated subset.
If \(p_j=\sum_{t\le j}(l_t-\sum_i u_{it})\), then the last \(p_j\) is \(\nu\) and
\[
 \sum_j(l_j-\sum_i u_{ij})\lambda_j
 =\nu\lambda_1+\sum_{j\ \mathrm{nonfinal}}(\nu-p_j)(\lambda_{j+1}-\lambda_j)
 \ge \nu\log s .
\]
This permits signed individual coefficients.
The optimized row value is \(\alpha_i-L(k_i,\alpha_i)\), with \(q_i\downarrow0\) taken after combination for a full positive support.
Zero supports contribute zero.
After subtracting \(\nu\log s\), monotone convergence off the kernel using an upper bound gives \(2\mathcal P_G(Z)\), finite by the uniform lower estimate.
Concavity and the tangent at zero give both remaining comparisons in (2).
For \(K=0\) the loss terms vanish, though the heights may persist.
C2427 (2) applies with the same heights and all private kernel dimensions, yielding (3) with nonnegative private differences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2436_v1.md#statement) | All rank allocations, real scalar supports, constants and private estimates in (1)–(3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2436_v1.md#argument) | Whole proof from the rank increments through the singular limit and private comparison. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Primitive lattice flag, increasing slopes, stable quotient metrics and change of metric (7). |
| [Finding](#finding) | [C731](../../claims/Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Simultaneous heights and (1) at zero for every normalized stable quotient. |
| [Finding](#finding) | [C2421](../../claims/Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Weighted splitting (5) for any size and trace dimensions. |
| [Finding](#finding) | [C2427](../../claims/Yin_C_A2427_v1.md#decision-reviewed-rational-deficiency) | Residual inequality (6), prefix compression and Schur complement in (9), private comparison (2). |
| [Finding](#finding) | [C2430](../../claims/Yin_C_A2430_v1.md#decision-reviewed-linear-penalty) | Formula (1) and the minimizer for the strictly positive shifted family with an extra base summand. |

---
author: Yin
---

# Independent review of generalized inverse tests with subgroup coefficients

## Finding

At 2026-12-29T18:38 UTC a separate agent for Yin independently checked the entire statement and argument selected by [C2410 v1, initial decision](../../claims/Yin_C_A2410_v1.md#decision-initial).
The reviewer had no part in developing the proof and read the fixed proposal followed by the necessary dependency texts, without prior findings, development discussion or author defenses.
The argument establishes both conditional conclusions.

**Recovery for one matrix.**
Taking the adjoint places the unknowns on the right, and conjugation by the group words from \(AA^*\) preserves commutation and infinite order.
Selecting the same coordinate repeatedly in \(M\) retains all the prescribed identifications.
Each column of the adjoint error tends to zero in measure along an approximating sequence, so C2407 applies to the unknown columns of \(BM\) with the negated last column as target.
Rows have independent variables.
The two support identities in C2350 use only \(CAA^*=A^*\).
Right multiplication by \((A^*)^\dagger\) gives \(CAp=p\) for \(p=A^\dagger A\), so \(Ap=A\) yields \(CA=p\) and then \(CAA^\dagger=A^\dagger\).
Thus C2399 applies with multiplier one to the adjoint of each projection entry.
Its coefficient formula stays in the subgroup regular closure, its tail inequality gives boundedness, and taking adjoints gives the order in (2).
The subgroup hypothesis in the individual logarithmic assertion supplies the graph integrals in C516.
The circle logarithm is integrable at the identity, and C824 (2) applies to arbitrary affiliated sums and products here.
This controls the positive logarithm of \(C(AA^\dagger)\), hence the negative logarithm of \(A\) off zero.

**Uniform separation.**
Only \(M\) contains the varying weights, so the finite choices of \(P\) and the stability constant for \(B\) in C2407 are independent of \(h\).
The kernel identity reduces solvability to \(Nw=-y\), with residual \(T\) on the orthogonal complement of the range support.
The two graph equations for an inverse force its output into the initial support and specify its image on the final support, also for rectangular or zero operators.
Separate applications of each weight in these equations and their adjoints keep the integral graph sums linear in \(h\) after fixed denominator clearing.
The C516 upper-tail threshold at \(1/v\) is \(v/\sqrt{1+v^2}\le v\).
The other graph gives (9) by the norm and determinant bounds.

For \(T\ne0\) the rank lattice and \(b_T(t)\le L_-(T)/\log(1/t)\) leave at least \(3/(4b)\) strictly above the chosen \(t\).
Neither applying \(I-NN^\dagger\) to \(Nw+y\) nor restricting \(E^*\) to one column can increase upper counts.
Consequently C2407 (3) with loss \(1/(4b)\) gives the claimed lower bound on \(d_E(a)\).
Since \(a/t\le 2^{-(K-4bc_1)}\), increasing \(K\) preserves the contradiction with the single trial.

**Spectral estimates and finite tests.**
Counting each occurrence of a repeated coefficient in the block sum bounds the full rank loss, with at most \(v\) more per inverse difference by the circle law.
Zero padding preserves all positive counts.
The strict choice \(K>c_3\) places even the included reciprocal endpoint above the norm of the retained part.
Integration at fixed \(K_0\) costs at most \(k\log K_0\) above \(1/K_0\) and gives the factor \(d+1\) below it.
Monotonicity of \(F\) then allows one common \(K\).

At fixed height the finite rank tests apply to every weight choice.
Restriction to the generated group preserves the subgroup kernel projections by C2407, including for the augmented systems.
Each candidate coset list adds only equations of the allowed type.
Distinctness is a finite membership condition, and all solutions yield the same projection, so the resulting bounded coefficients also represent the projection for \(w_0\).
Existence at each solvable tuple gives coverage on the common group bit space with separate subgroup bits.
Together with negative answers and the enumerated exclusions in the effective case this justifies the finite cover and computability claims.

**Sources and limits.**
The five fixed inputs below cover the substantive invocations at the indicated interfaces.
The reviewer found no missing source identification in this argument.
This review accepts those inputs at those interfaces and does not re-audit their full proofs or source histories.
It establishes neither the existence of trials for arbitrary torsion-free groups nor completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2410_v1.md#statement) | Entire individual and uniform assertions, hypotheses, quantifiers and effectiveness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2410_v1.md#argument) | Whole proof from the adjoint expansion through spectral estimates and the finite cover. |
| [Finding](#finding) | [C2407](../../claims/Yin_C_A2407_v1.md#decision-reviewed-module-recovery) | Closed image, regular solutions, kernel, stability, ranks, generated groups and effective patterns. |
| [Finding](#finding) | [C2350](../../claims/Yin_C_A2350_v1.md#decision-reviewed-inverse-tails) | Two support identities for an exact solution. |
| [Finding](#finding) | [C2399](../../claims/Yin_C_A2399_v1.md#decision-reviewed-relative-tails) | Finite coset expansion and bounded subgroup coefficients. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph construction and the two singular tail comparisons. |
| [Finding](#finding) | [C824](../../claims/Yin_C_A0824_v1.md#decision-reviewed-graded-logarithm) | The positive logarithm bounds of C824 (2) for sums and products. |

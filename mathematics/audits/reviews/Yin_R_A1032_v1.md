---
author: Yin
---
# Independent review of fixed-scale tests on affine pencils

## Finding

At 2026-12-21T11:32 UTC I found that the [argument of C1075 v1](../../claims/Yin_C_A1075_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1075_v1.md#statement) in both backgrounds.
I inspected the working file with Git blob ID `79f30d3f1ed9ad0bdf575a2f32d81af3d0f451a5`.
This finding concerns the Claim alone.

I reviewed the mathematics for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the human objective, the fixed inputs and the applicable rules without proposer dialogue or prior verdicts.
I formed my initial findings from the statements, proofs and necessary source evidence before consulting the assessments and prior project reviews.

### Recovering the background

For exact constraints, subtracting the last block of columns times \(C\) from the first leaves \(S\oplus I_p\).
Its rank is \(r(S)+p\), so (1) gives the rank difference in C1072.
For quadratic cost the pullback of the projection is dominated by \(U^*U\).
The diagonal sign preserves that total, and averaging inside the dominated cone leaves blocks \(C^*C\) and \(Q\).
The corresponding measurements therefore sum to \(p\) even if \(U\) has no inverse in the algebra.
The first is \(F(C\mid S)/2\).
The extra identity columns of \(T\) give the lower diagonal block \(2(I+CC^*)\) of \(I+TT^*=LNL\).
Since \(L^{-2}=I-Q/2\), the common output mass and adjoint symmetry give \(V(T)-V(Z)=d_N(Q)\) with the stated sign.
The calculation allows empty blocks and precedes tightness.
The two coordinate changes are finite and continuous, and the empty-background requirement in the proposed test makes them inverse on admissible functions.

### Reduction to pencils

Successive right-to-left evaluation uses only affine equations and gives a unit lower triangular auxiliary block.
Its inverse is polynomial since its strictly lower triangular part is nilpotent.
In the exact case the eliminated diagonal blocks have ranks \(m\) and \(r(M)\), so comparisons and convergence pass through the same additive constant.
Every identically zero minor vanishes at zero, while the entry \(x\) has rank one over \(\mathbb C(x)\) and zero at zero.
The observation \(I_n\) over \(M\) supplies the opposite comparison through \(n-r(M)\).

For quadratic cost the two diagonal blocks of \(H(Y)^2\) give equal observations by adjoint symmetry.
Thus \(V(H(Y))=2V(Y)\), and a scaled generator test gives exactly four times its \(W\) coordinate.
Smallness at one positive scale persists on a neighborhood and at all smaller scales.
The product estimate at \(\sqrt{s}\), the sum estimate at \(2s\), adjoints and scalar coordinate matrices propagate this control through each finite expression.
Only finitely many neighborhoods need to be intersected.

In C1073 (1) take the identity map, residual \(R\) and \(\gamma=1\).
The exact outputs are \(LJ=S\) and \(UJ=C\).
The four error matrices \(Z,UJ,D_L,D_U\) are polynomial here, so the preceding control applies in the topology of pencil tests alone.
With \(\epsilon=t^{-1/2}\) both \(\epsilon\) and \((1+\epsilon^{-1})/t\) tend to zero.
This yields the required joint approximation locally, including the factor two converting \(W\) to \(F\).
After common rescaling the diagonal excess has a constant square root, and the other factors are affine.
Formula (1) of C1075 therefore evaluates each approximant by finitely many tests.
Thus any net whose tests converge to those of a specified point converges to that point.
Constant nets give separation.

### Order and matrix levels

In C1074 (1), a selfadjoint affiliated pencil and its real shifts give bounded spectral functions under the summed matrix trace.
The complementary kernel \(1/(1+(\lambda-s)^2)\) is continuous and bounded by one, so integration against the finite spectral measure is continuous in \(s\).
The kernel is nonnegative and Borel on the product of the spectral line and the shift line.
The spectral measure has mass \(j\), and Lebesgue measure on the shift line is sigma-finite.
The integral over \(s\) is \(\pi\) at every \(\lambda\).
Thus both continuous functions in the comparison have integral \(\pi j\), forcing their nonnegative difference to vanish everywhere.
This proves equality on the tests and hence on all pairs without a moment assumption.

The corner preserves products and both row stacks.
In quadratic comparison the extra input projection \(I-j(I)\) is a square on the upper side of the background inequality.
Independent output permutations and a common input permutation act by block unitaries.
They place the \(m\) active coordinates of \(m\) copies of \(E_{11}\) into one block, and the remaining zero coordinates contribute nothing.
This gives the normalization and works for both members of each pair in the two compositions.
The reciprocal factors give inverse affine continuous maps preserving both orders, and entrywise substitutions commute with the formulas.

### Inputs and sources

I compared the relevant arguments with [R1029](Yin_R_A1029_v1.md#finding), [R1030](Yin_R_A1030_v1.md#finding), [R1031](Yin_R_A1031_v1.md#finding) and the matrix-level check in [R1023](Yin_R_A1023_v1.md#finding).
Restoring each initial selector and omitting the later assessment reproduced the reviewed blob IDs for C1072, C1073, C1074 and C1066.
In particular the C1074 input was `2b770d1c70149223894f87d91c7d421563c0fa7b`.
I checked the realization through the bounded graph and fraction arguments, using the [AP18 inspection](../literature/Miy26/Yin_U004.md#miy26-u004) and R1031 for affiliated operations and spectral calculus.
I used the [JZLA20 inspection](../literature/JZLA20/Yin_U001.md#rank-and-closures) for the Sylvester rank convention.
For the shift integral I checked and accept [Tao11, Theorem 1.7.15](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) in the author's preliminary edition, printed pp. 200–201, PDF pp. 216–217.
I found no unresolved source dependency at these uses.
I did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1075 statement](../../claims/Yin_C_A1075_v1.md#statement) | Both backgrounds, the intrinsic test, affine pencils, topology, orders, matrix levels and naturality. |
| [Finding](#finding) | [C1075 argument](../../claims/Yin_C_A1075_v1.md#argument) | Whole proof including the formula before tightness, polynomial elimination, local uniform estimates, shift integral and corners. |
| [Finding](#finding) | [C1072](../../claims/Yin_C_A1072_v1.md#decision-reviewed-shares) | Exact ranks, comparison and splitting, independent blocks, calibrated measurements, square pullbacks, adjoint symmetry and estimates. |
| [Finding](#finding) | [C1073](../../claims/Yin_C_A1073_v1.md#decision-reviewed-relative-extension) | Both finite estimates and their local uniform application to the polynomial system over the identity map. |
| [Finding](#finding) | [C1074 statement](../../claims/Yin_C_A1074_v1.md#statement) | Realization and evaluation on selfadjoint pencils and their shifts without integrability assumptions. |
| [Finding](#finding) | [C1074 decision](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Evidence for the same tracial realization and the summed matrix trace in (1). |
| [Finding](#finding) | [C1066](../../claims/Yin_C_A1066_v1.md#matrix-levels) | Expansion, corner, complementary projection and normalization adapted to a common input and two outputs. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 for the nonnegative Borel shift kernel and sigma-finite product measures. |

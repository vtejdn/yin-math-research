---
author: Yin
---
# Independent review of the logarithmic comparisons for subgroup observations

## Finding

At 2026-12-30T18:49 UTC an isolated reviewing agent outside proof development checked the entire statement and argument of C2591 v1, including its direct mathematical inputs and the scope relative to A0006 v2.
The agent received the fixed mathematical texts and the review instructions without prior findings on the proof, development discussions or author defenses.
The argument establishes (1)–(5) with the summed matrix trace and with zero singular values omitted.
One illustration needs a precise reading.
The identity block after (1) must comprise rows giving the whole \(I_k\), so projection onto those coordinates recovers every input from \(UF\).
An arbitrary smaller identity block would not suffice.
For trivial groups, \(Q=I_2\) and \(F=\operatorname{diag}(1,1/2)\), one has \(b_Z(1/2)=1\) and \(b_W(1/4)=0\).
The stated hypothesis \(Y^*Y\ge I_k\) of the improved inequality is sufficient as written.

Fourier restriction from \(K\) to \(G\) inside \(L\) retains precisely the coefficients on \(H\).
Thus \(Z=|W^{1/2}Y|\), and injectivity of \(W^{1/2}\) on \(U\) gives the common kernel.
On its complement, \(|Y|\le v\) in the spectral sense gives the norm bound \(\|Q\|v\) for \(W^{1/2}Y\).
Shifting the integral costs at most \(k\log\max(1,\|Q\|)\).
Intersecting the positive spectral subspace of \(Z\) through \(tv\) with \(|Y|>v\) loses at most \(b_Y(v)\).
Its image under \(Y\) has the retained dimension and lies in \(U\), with norm bound \(t\) for \(W^{1/2}\).
Under the lower bound by one the whole starting space works at \(v=1\), including an atom at one.

The polar isometry identifies the initial space of \(Y\) with a subspace of \(U\).
Adjoining identities on the initial complement produces injective squares with \(|AD|=Z+I-P_0\).
For \(0<c<1\) the spectral subspace of \(A\) through \(c\) maps isometrically into \(U\) with \(W^{1/2}\)-norm at most \(c\) on unit vectors, which yields the half factor and doubled depth in (1).
For (6), the caps above one act by invertible outer contractions and preserve the factor costs.
Replacing values below \(e^{-h}\) by one changes the product by rank at most the sum of the two removed dimensions.
Intersection with the perturbation kernel bounds the change of each spectral count by this rank, including at the threshold.
The new factors are invertible contractions, so C513 gives additivity of their full negative logarithms.
Charging \(h\) times each removed dimension restores precisely the clipped costs, with equality at the cutoff handled by leaving that value unchanged.
Monotone convergence covers infinite depth.

For (2) take \(P_j=P\mathbf1_{[0,j]}(|FP|)\), increasing to \(P\) since \(P\) reduces \(|FP|\).
The lower bound gives \(UFP_jF^*U\ge\rho_j\), where the range projection \(\rho_j\le U\) has trace \(\mathrm t(P_j)\).
Pairing with \(W\) and restricting the input in (2) give \(\mathrm t(W\rho_j)\le\|QFP_j\|_2^2\le s^2\beta\).
Thus the trace mass of \(\rho_j\) above \(2s^2\) is at most \(\beta/2\), with no mass at zero.
This proves the assertion by passage to the limit even for unbounded \(FP\).
For the stack use \(a_j=E_H^G(\rho_j)\le U\) directly against \(V_0\).
Since \(\mathrm t(a_jV_0)=\mathrm t(\rho_j W)\), the identical estimate yields \(\beta\le2b_{V_0}(2s^2)\) without a second loss.

The linear system of C347 v3 preserves the actual inverse condition at each inversion by Schur elimination.
Under the rank assumption over \(\mathbb Q J\), subtracting the auxiliary order gives integer ranks for all required submatrices of rational expressions over \(J\).
Among \(b+1\) steps at least one leaves the kernel trace unchanged, hence leaves the projection unchanged.
Permuting unused copies then gives the final kernel already at that step.
It is invariant under every permutation as the kernel of the full stack.
Swapping each used copy with an unused one excludes every reduced word outside \(H\) from its Fourier support.
Expectation and faithfulness now give (3), including the empty selection when \(U=0\).
Each retained row raises rank by exactly one, so its stack has invertible affiliated row Gram matrix and the displayed rational projection formula applies.
This finite argument uses the copy and support principles of C148 and C150 without importing the cyclic subgroup hypothesis of C148 or requiring a spectral gap.

On the common support, testing \(V_0\) against \(\mathbf1_{(0,t]}(W)\) gives \(b_W(t)\le2b_{V_0}(2t)\) with closed upper endpoints.
C448 applies to the bounded output \(C\) even if the auxiliary inverse is unbounded.
The graph retains the input dimension and elimination identifies the nullities, so subtracting the zero mass gives \(b_{V_0}(t)\le b_B(nd^2t)\).
This proves both count bounds and injectivity when \(U=I_b\).
For the logarithms the positive-part tests establish the convex trace comparison on the corner, and polygonal approximation is uniform on the bounded spectral interval.
The gap between the clipped function and its convex minorant increases up to \(e^{-h}\) and decreases until the functions agree.
Its maximum is \(he^{-h}\) for \(h\le1\) and \(e^{-1}\) for \(h\ge1\).
In the scalar example the probability at \(x_0\) tends to \(e^{-h}/x_0\), giving exactly this limiting gap.
At infinity the regularized functions increase to the full negative logarithm on the common support, so the error vanishes.
Shifting by \(\log(nd^2)\) costs at most \(b\log(nd^2)\).
Clearing formal denominators and forming the Gram matrix bound the order and absolute coefficient sum before specialization.
The determinant sign would then bound the negative integral by the uniformly bounded positive part.

For locally indicable \(K\) the fold kernel acts freely on the tree, so \(J\) is locally indicable, as is \(H\).
C1436 with trivial normal subgroup gives denominator one.
C1596 applies to \(X=Q^*\) with \(B=1\), since \(Q^*Q\) and its support have identical expected supports by faithfulness.
C1597 applies to the bounded expectation input \(Q^*Q\) with fixed rationals expressed through integer inverses and no free scalar parameters.
Its open upper endpoints give the same integrals by integrating each singular value first.
The finite rule for \(U\) uses only words in \(H\), conditional on the specified membership tests.
At each relative inverse the rank-increasing columns give \(L_1\) of full column rank, and \(R_1\) contains the identity on those columns.
The two products with the proposed inverse are the range projection of \(L_1\) and the initial projection of \(R_1\), respectively.
The zero branch and finitely many column choices preserve the formula bounds.
Right cosets preserve the chosen actual inverses in \(G\).
Applying the graph estimate to \(UF\) now gives the claimed nullity and (5) with \(k\log D+C_Q/2\) as an admissible constant, bounded over the finite choices.
No rank assumption on \(G\) enters.

The direct mathematical citations cover the uses checked here.
The cited project results were taken at the indicated interfaces, without a new audit of their transitive literature or the historical discovery comparison.
The conclusions concern \(Z\) and the specified lifts over \(G\).
They give neither an estimate on arbitrary subspaces over \(L\) nor a resolution of the individual and uniform lower bounds in the Task contract.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2591 v1 statement](../../claims/Yin_C_A2591_v1.md#statement) | All hypotheses, quantifiers and conclusions, with the full input identity block interpretation specified above. |
| [Finding](#finding) | [C2591 v1 argument](../../claims/Yin_C_A2591_v1.md#argument) | Whole proof, including (6), (7), the sharp scalar error, constants, nullities and all direct uses. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and limits of the reduction only. |
| [Finding](#finding) | [C448 v1](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Threshold comparison and the bounded Schur output with equal nullities. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Multiplicativity for the invertible contractions in (6). |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual auxiliary inverses and graph cutoffs for rational systems. |
| [Finding](#finding) | [C148 v1](../../claims/Yin_C_A0148_v1.md#finitely-many-copies-recover-the-expected-support) | Fold kernel, discrete increments and recovery of subgroup support. |
| [Finding](#finding) | [C150 v1](../../claims/Yin_C_A0150_v1.md#argument) | Least dominating subgroup projection and the copy join comparison. |
| [Finding](#finding) | [C1436 v1](../../claims/Yin_C_A1436_v1.md#statement) | Rank denominator in (1) with trivial normal subgroup. |
| [Finding](#finding) | [C1596 v1](../../claims/Yin_C_A1596_v1.md#statement) | Locally indicable case of the finite rule and support over the original subgroup. |
| [Finding](#finding) | [C1596 v1 copies](../../claims/Yin_C_A1596_v1.md#central-ranks-and-copies) | Fold argument and applicability of the bound one. |
| [Finding](#finding) | [C1597 v1](../../claims/Yin_C_A1597_v1.md#statement) | Allowed operations and computable estimate (2) for fixed rational data. |
| [Finding](#finding) | [C1597 v1 expectation](../../claims/Yin_C_A1597_v1.md#expectation-of-a-bounded-input) | Common support and trace comparison with endpoint adjustment. |

---
author: Yin
---

# Independent review of the determinant comparison at the largest height

## Finding

At 2026-12-31T00:04 UTC an isolated agent who had no part in developing the proof independently checked the entire statement and argument of [C2633 v1](../../claims/Yin_C_A2633_v1.md#statement).
The initial inputs were the fixed mathematics, the direct passages bound below, the original Task contract and the applicable rules.
The reviewer received no previous findings, development discussion or author defenses.
The comparison (2), its limiting consequences, the continuous measure estimate (3) and the stated group-ring applications hold under their respective hypotheses.

### Trace and reduction in height

On the probability space of the arrays, simultaneous right translation preserves the law and intertwines the fields with right shifts of the basis.
The covariance equations define a von Neumann algebra of bounded decomposable operators.
Translation of the summands in a product diagonal gives trace cyclicity by Cauchy–Schwarz, and countability propagates vanishing of the expected positive diagonal at the identity to all sites almost surely.
This gives the faithful finite trace used in C512 with the ordinary sum over coordinates.
It requires neither independence nor ergodicity.

The adjoint relation kills the negative heights in the \(11\) corner because the positive heights already vanish on the second column.
Right multiplication on the first input replaces \(g\) there by \(ga^{-1}\) and leaves its row multiplier in place.
Thus only the old \(a\) terms survive at height zero in that column, even for complex \(\lambda\), since the scalar shift there moves to height \(-k\).
The second column retains \(B\) and \(P_1-\lambda I\).
On the circle the diagonal conjugation contributes \(z^{-\phi(g)}\) to each resulting displacement \(g\).
It fixes the diagonals of the regularized functional calculus even if the conjugating unitary itself lies outside the stationary algebra.
For the analytic polynomial \(Z\), C512 applies with \(W=Z/\epsilon\) since the regularizer is \(\epsilon^2 I\).
In fact, \(2\partial_{\bar z}\partial_z L_\epsilon(Z)=\mathrm t(Y^*Y)\ge0\) with \(Y=(I+WW^*)^{-1/2}W'(I+W^*W)^{-1/2}\).
The submean inequality therefore gives the claimed direction at zero.

### Regularization and limits

The shear \(R\) with upper entry \(-A^{-1}B\) satisfies \(P_{V_1}R=P_{V_1}\) and the lower right entry of \(MR\) is \(H=Q-\lambda I\).
For \(D=H^*H+\epsilon^2 I\), the identity \(I-HD^{-1}H^*=\epsilon^2(HH^*+\epsilon^2 I)^{-1}\) follows by left multiplication by \(HH^*+\epsilon^2 I\).
The two pivots are bounded below by \(\epsilon^2 I\) and \(p_*^2 I\), respectively.
This establishes invertibility before taking the logarithm of the decreased form.
For each elimination \(R_s=I+sN\) with one strictly off-diagonal block, the derivative of \(\mathrm t\log(R_s^*XR_s)\) for \(X>0\) invertible is \(2\operatorname{Re}\mathrm t(R_s^{-1}N)=0\), since \(N^2=0\) and \(\mathrm t(N)=0\).
This verifies the C2449 argument in either block order.
Monotonicity along a positive increment follows by tracing its product with the positive inverse along the segment.
The two pivot logarithms yield (2) without any normality assumption on \(H\).

On a bounded singular spectrum, \(\log\sqrt{s^2+\epsilon^2}/\log\epsilon\) is uniformly bounded for \(0<\epsilon<e^{-1}\) and converges to \(\mathbf 1_{\{0\}}(s)\).
The negative divisor reverses the inequality.
The decreasing logarithms have a common upper bound for small \(\epsilon\), so the limits allow negative infinity, with the kernel term removable on both sides at equal nullities.
For empty \(V_1\) only \(A\) remains at height zero.
Faithfulness gives injectivity for each fixed \(\lambda\), with no assertion of a simultaneous almost sure event over all energies.
The upper bound \(|V|\log^+(K+|\lambda|)\) for the positive integral and the lower bound \(|V_0|\log p_*\) for the full logarithm give the claimed uniformity.

### Atoms, intervals and scope

When \(Q=P_1\), nullities at real energies are summed atom masses.
If the full block \(P_{01}\) annihilates the corresponding eigenspace, its inclusion in the larger kernel gives the reverse inequality of traces.
Equality at all energies permits subtraction of the identical finite atomic measures at fixed \(\epsilon\).
For an interval of length \(e^{-T}\) with \(T>2\) carrying mass, the midpoint lies in \([-K-1,K+1]\).
The positive logarithm is then uniformly bounded on the spectral support and the regularization error is at most \((\log 2)/2\) per unit mass.
Layer integration of the truncated negative part gives (4), with endpoint choices immaterial in the level variable.
The subsystem modulus bounds the mass at length \(2e^{-v}\) by \(c_0(v/2)^{-\gamma}\) once \(v\ge\max(1,2\log(2/c_1))\).
Before this threshold the mass is at most \(|V_1|\).
The interval contributes at least \(T\mu_c(I)\), so integration gives both exponents in (3), including \(1+\log T\) in the numerator at \(\gamma=1\).

At zero a deterministic integral pivot contributes \(\log|\det A|\ge0\) with the unnormalized trace of A0006 v2.
Transfer to successive compressions requires the stated hypotheses at each step, including \(Q=P_1\) and equality of nullities for the omitted logarithms.
The unrestricted individual and uniform questions in the contract remain outside this finding.

### Source check

[Bor26 v2](../../literature/pdf/Bor26--arxiv-v2.pdf#page=3) gives the strict height maximum on page 3 and the block action, right invariance, summed measures in Theorem 3 and interval modulus on pages 6–7.
For the row action on page 6 the reverse coefficient is evaluated at \(g^{-1}x\), as used in C2633, despite the printed \(gx\) in the symmetry condition.
The local proof works for a countable group and uses no conclusion or proof of Theorem 3.
The specified passages suffice for the source uses here.
The review covers the invoked arguments of C512 and C2449 only at the interfaces checked above.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2633 v1 statement](../../claims/Yin_C_A2633_v1.md#statement) | All hypotheses, complex parameters, determinant and nullity bounds, special cases and continuous measure estimates. |
| [Finding](#finding) | [C2633 v1 argument](../../claims/Yin_C_A2633_v1.md#argument) | Entire proof through the group-ring application, including both direct proof interfaces. |
| [Finding](#finding) | [C512 v1](../../claims/Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Stationary trace and subharmonicity with the squared regularization parameter. |
| [Finding](#finding) | [C2449 v1](../../claims/Yin_C_A2449_v1.md#a-phase-between-two-projections) | Invariance of trace logarithms under shear congruence and Schur elimination. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, omitted zeros and the restricted scope of the applications. |
| [Finding](#finding) | [Bor26 arXiv v2](../../literature/pdf/Bor26--arxiv-v2.pdf#page=3) | Definition 1 on page 3 and the array, measure and modulus conventions on pages 6–7. |

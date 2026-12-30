---
author: Yin
---
# Successive Gram identities without sign characters

## Finding

At 2026-12-30T09:47 UTC an isolated agent who had no part in developing the proof independently checked the full statement and argument of C2529 v1.
The reviewer received the fixed mathematical text, the original A0006 v2 contract and the relevant mathematical inputs from C2074 v1 and C513 v1, without development discussions, author defenses or prior findings on the proof.
The argument establishes the stated criterion, including the version with a fixed lattice of odd traces.
It leaves existence of strings of unbounded length open.

**Single square.**
The anticommutation of the two parts of \(T\) makes \(|N|\) commute with both.
Normality of \(N\) gives a unitary polar part on its support, where it conjugates \(T\) to \(-T^*\).
The same conjugation works on either spectral part of \(C\) cut out at zero.
The trace on each such finite corner gives equal singular measures for an operator and its adjoint, including equal nullities by polar decomposition.
On the support of \(N\) each odd trace is both purely imaginary by conjugation and real by the real coefficients and real support projection.
On the remaining selfadjoint part the odd moments converge by bounded convergence.
Their discreteness forces eventual equality to the endpoint difference.
After removing the endpoints, the pushforward weighted by \(x^{2l_0+1}\) annihilates all polynomials and hence vanishes.
Dividing out the weight away from zero gives reflection symmetry on the open interval, with the atom at zero unchanged.
Thus the excess mass at \(+1\) is precisely \(\mathrm t T\), giving the signs in (1).
On \(\ker C\) the idempotent estimate excludes all positive singular values below two, even when the two eigenspaces are oblique.
The fixed lattice follows from integral coefficients, whereas \(T=I/2\) gives the nonzero odd traces \(k/2^{2l+1}\) tending to zero.

**Kernels and logarithms.**
Positivity with a uniform lower bound gives \(\ker C_j=\ker A_{j+1}\).
The complementary idempotents give an isomorphism from the external sum of the two eigenspaces onto that kernel, so their dimensions add.
Their difference from (1) gives (7).
The bounded increasing dimensions have a limit \(m\), and their combinations \(2m_j-m_{j+1}\) converge to it in the fixed lattice.
Once these combinations equal \(m\), any nonzero error in \(m_j\) would double indefinitely.
Faithfulness and nesting therefore give a common kernel of dimension \(m\le m_*\), with the claimed injectivity thresholds.

On the complementary projection \(Q\), both signs and the next \(A_{j+1}\) are injective and preserve the corner together with their adjoints.
This inserts \(QD_jQ\) in (8) without requiring \(D_j\) to preserve \(Q\).
Identity extensions contribute zero logarithm, so the ordinary determinant formula of C513 applies with the summed trace even at determinant zero.
The high spectral space of the compression intersects the corresponding low space of \(D_j\) trivially.
Writing \(r=k-m\) and \(r_*=k-m_*\), the resulting rearrangement bound gives
\[
 \mathrm t_Q\log(QD_jQ|_Q)\le F_r(D)\le -br/r_*\le-b .
\]
The second inequality uses the decreasing average and \(r\ge r_*>0\).
Iteration from any tail index gives the upper bound \(k\log(1+K/q)-hb/2\) for every step count \(h\).
Backwards, comparison on the common support transfers divergence to \(C_j\), and multiplicativity and equality of the two laws there transfer it to each sign.
The discarded kernel contributes a finite omitted-zero integral by the gap.
For finite strings an injective last matrix forces all preceding nullities and all required traces to vanish, giving (5) with \(Q=I\).

**Limits and uniformity.**
Stabilizing all word equalities preserves torsion-freeness, the individual embeddings and every fixed trace condition, including (6).
The limiting group may differ from the groups of the finite strings.
Set \(H_j(x)=\mathrm t\mathbf1_{(0,x]}(C_j)\) for \(x>0\) and take \(s=e^{-v}<1\).
On the support of \(C_j\) the two small singular spaces have zero intersection, so the dimension of their join is the sum even without orthogonality.
Both lie in the spectral space of \(C_j\) for \((0,Ls]\) by commutation with \(C_j\) and the two product orders.
Conversely the split at \(|A_j|=1\) maps each piece of the small space of \(C_j\) by a factor bounded below by one into a space on which the other factor has norm at most \(s\).
Dimension comparison with its high spectral space gives \(H_j(s)\le2F_j(v)\le H_j(Ls)\).
The two Gram bounds with equal kernels now give (9).
In a limit of tails with vanishing mass at a fixed depth \(u\), moment convergence on a common compact interval gives zero mass in the open interval \((0,e^{-u})\).
Even with an atom at zero this contradicts the omitted-zero divergence.
The stated iteration counts end at depths at most \(1+\log d_1\) for the lower estimate and at least one for the upper estimate, with both factors \(2^{-h}\) comparable to \(1/v\).

Clearing denominators changes the logarithm by the rank times \(\log q\).
The support subgroup retains the singular law by right cosets, and naming its finitely many labels gives a fixed template.
Thus an infinite string would violate both torsion-free bounds.
This review covers the direct uses of C2074 and C513, including the doubled Gram calculation \(4\mathcal P_J(B)\) for the indicated input \(B\).
It takes the example's underlying existence result and C513's cited determinant theorem as supplied inputs, without a new source audit.
The literature comparison supplies no proof step.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2529 statement](../../claims/Yin_C_A2529_v1.md#statement) | Both parts, all string and lattice quantifiers, finite variant and consequences. |
| [Finding](#finding) | [C2529 argument](../../claims/Yin_C_A2529_v1.md#argument) | Whole proof through (9), uniform tails and reduction to a finitely generated group. |
| [Finding](#finding) | [C2074 negative factor](../../claims/Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) | Doubled Gram for the indicated invertible negative input. |
| [Finding](#finding) | [C2074 extraction](../../claims/Yin_C_A2074_v1.md#passing-to-an-infinite-string) | Marked group limit without the character condition. |
| [Finding](#finding) | [C2074 spectral comparison](../../claims/Yin_C_A2074_v1.md#a-spectral-test-for-an-infinite-string) | Adaptation to the positive spectrum and compactness of tails. |
| [Finding](#finding) | [C513 logarithms](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ordinary determinant multiplicativity on bounded injective identity extensions. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and conditional implications for both torsion-free questions only. |

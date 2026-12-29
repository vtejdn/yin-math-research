---
author: Yin
---

# Independent review of the unguarded return test and its sharp fourth-root bound

## Finding

At 2026-12-29T08:03 UTC an isolated reviewer for Yin checked the entire statement and argument of [C2288 v1](../../claims/Yin_C_A2288_v1.md#decision-initial).
The reviewer had no role in developing the proof and received the fixed proposal and its cited inputs without development discussion, author defenses or prior findings on the proposal.
The proof passes under either stated commutation hypothesis for (2) and without any commutation hypothesis for (3).
Both examples have the claimed scope.

The individual circle laws suffice for the logarithmic units and the inverse tails.
In particular \(D=|YX^{-1}|^2\) has logarithm zero, and both endpoint logarithms of \(F\) are \(-d\).
Eliminating the two \(A\) pivots and then the \(-F\) pivot contributes \(2d-d\).
Expanding the product in (4) gives \(C(1-V^*)+(1-C)F\), in that order, so its logarithm is \(-d+\ell(L)\) even if the determinant vanishes.
For \(C=V^l\) the geometric sum after multiplication by \((1-V)V^{l-1}\) gives \(1-V^{l-1}\).
Using \(DF=1-F\) recovers the same expansion, and \(X^*DX=Y^*Y\) gives (3), including the empty sum at \(l=1\).
In (1) replacing \(C\) by \(V^l\) preserves the number of terms and their coefficient bounds before collecting equal words.

For \((T,H)=(L,D)\) or \((FL,1-F)\) respectively, the indicated commutation gives \(\operatorname{Re}T=H/2\).
The closed affiliated product \(H^{-1/2}TH^{-1/2}\) has real part \(1/2\), so its inverse has norm at most two by selfadjoint functional calculus.
The logarithms of the positive factors are finite and \(\ell(1-F)=\ell(F)\), giving the same lower bound in both cases.

Equating the two expressions for \(z\) gives \(La=m\) with the signs in (8).
The polar unitary of \(YX^{-1}\) gives the first estimate in (7), and multiplication by \(F^{1/2}\) gives the third.
In \(q_2\) the term containing \(m\) starts with \(X^{-1}D^{-1/2}U\) in (5) or \(X^{-1}F(1-F)^{-1/2}B\) in (6) after the allowed commutation.
Each of these products has exponent at most two, and the remaining inverse square root and \(m\) contribute at most one each.
For \(\xi\), (5) permits moving \(C^*\) across \(F^{-1}\), while in (6) the estimate for \(F^{-1}(1-F)^{-1/2}\) follows by splitting the spectrum of \(D\) at one.
This keeps \(F^{-1}a\) in the latter case within exponent four.
The formulas for \(y,q_1\) preserve that bound.
Taking \(s=(2Kt)^{1/4}<1\) in the inverse tail estimate counts even the endpoint \(t\) by reciprocity, and the total trace four covers larger \(t\).

In the scalar example \(\psi'\ge1/2\) makes the partial marginal fit inside circle measure.
The imaginary parts cancel exactly, leaving two first-order shift differences and \(L=D/2=O(\theta^2)\).
The trial vector therefore supplies at least one singular value bounded by \(K\theta^4\) on each fiber, which gives the stated sharpness after integration.
In the matrix example the two disjoint arcs for each of \(V,g,h\) have half weight and \(\phi'=(1+a^2)/(2\sqrt{1-a^2})\ge1/2\).
Completing the three marginals preserves the Haar law of \(V^2\).
Here \(Fz=(1+ia,1-ia)^{\mathsf T}/2=V(I+V)^{-1}z\), so the kernel has trace at least \((\pi/4-\pi/6)/(4\pi)=1/48\).
The nonzero off-diagonal entries of \(F\) preclude commutation with either diagonal shift on this summand.

The cited interfaces cover the source uses, including the summed trace convention and zero determinants in HS07 U001.
The earlier marker and its guarded version serve only as comparisons.
This review did not re-audit external sources or the full proofs of the cited results.
The sharpness example does not require a fixed power relation, and the kernel example leaves the torsion-free regular group trace question open.
This finding concerns the local claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2288_v1.md#statement) | All hypotheses, both bounds, periodic identity, uniformity and scope of both examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2288_v1.md#argument) | Whole proof, including both inverse estimates, triangular elimination and both Haar constructions. |
| [Finding](#finding) | [C2243 determinant identities](../../claims/Yin_C_A2243_v1.md#factoring-the-determinant) | Pair of arbitrary Haar unitaries, positivity and endpoint logarithms. |
| [Finding](#finding) | [C2243 inverse estimates](../../claims/Yin_C_A2243_v1.md#inverting-with-a-power-estimate) | Circle tails and exponent estimates for sums, products, adjoints and matrices. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion, multiplicativity including zero and matrix traces. |
| [Finding](#finding) | [C2214](../../claims/Yin_C_A2214_v1.md#cancellation-in-the-integral-equations) | Call elimination by triangular shears with invertible pivots. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#a-marker-from-positive-contractions) | Original two rows in (3) and identification of the removed guard. |
| [Finding](#finding) | [C2249](../../claims/Yin_C_A2249_v1.md#decision-reviewed-one-guard) | Guarded periodic equations (9) as a comparison. |

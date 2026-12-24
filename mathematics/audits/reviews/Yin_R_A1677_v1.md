---
author: Yin
---

# Independent review of the reduction to one label per nonperiodic orbit

## Finding

At 2026-12-24T16:57 UTC I verified the full [statement](../../claims/Yin_C_A1717_v1.md#statement) and [argument](../../claims/Yin_C_A1717_v1.md#argument) in the revision identified by the [initial decision](../../claims/Yin_C_A1717_v1.md#decision-initial).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed proposal and checked the cited mathematical inputs at their uses, without proposer discussion, defenses or prior findings on this submission.
The three conclusions of (1), the stable form (2) and the dimension bound (3) all follow.

The growth and orbit hypotheses apply to the normalized coefficients before evaluating any letters.
In C1716 each crossing has one source and one target position.
Writing \(a_j\) for the group element assigned to position \(j\), a crossing from \(j\) to \(k\) therefore carries just \(a_k^{-1}w_\alpha(g)a_j\).
The same change on both sides of each cycle makes even the \(Y\) edges constant on every orbit with identity return label.
Only those orbits supply zero coordinates, and their subsequent row and column changes can be chosen over \(\mathbb F\).
Coincident crossing labels, vanishing projected coefficients and empty spaces cause no extra term.
On the other orbits C1713's elimination uses the identity on the eliminated variable, so it works for rectangular transitions, also across a zero space.
The nilpotent inverse series is finite and all choices after fixing the coefficients range over finitely many identity patterns, giving the required uniform bounds before affiliated elimination.

After specialization to \(x\), the determinants of the stabilizing identities are one and the polynomial units are constant, with the overall factor fixed by evaluation at zero.
An invertible return part of size \(r\) contributes exactly \(p_\gamma r\) to the degree, as its leading coefficient is nonzero.
The nilpotent part contributes neither degree nor kernel of \(I-H_{\gamma,b}\).
Thus each degree bounds the corresponding nullity or invertible size even for a cycle of length one, and the sum of the degrees is at most \(n\).

For \(u\ne e\), torsion freedom gives Haar law, so the scalar determinant is invertible as an affiliated element and its absolute logarithm is integrable.
Bounded positive singular logarithms then control the sum of the negative parts via the determinant.
The right shear uses \(-Q_1^{-1}U,-Q_1^{-1}V\), and the left shear uses \(-WQ_2^{-1}\).
The zeros in their pivot column and row prevent any correction to \(Z\).
Integrating C1710's upper tails against \(dt/t\) for \(t\ge1\) bounds the positive logarithms of each shear and its inverse, since threshold rescaling costs at most the fixed matrix size times a constant.
The negative part estimate by polar decomposition applies to the **whole invertible shear**, using the positive part of its inverse.
No negative logarithm estimate on individual entries is needed.
C1192 applies to these affiliated changes with kernel mass placed at logarithm zero, even when the remaining negative integral diverges.
After clearing, the nullity is \(h_1+h_2-\operatorname{rk}Z\), unchanged by stabilization.
The padded \(Z\) retains its positive singular distribution, also when a side is empty.

Adjoint closure follows by applying minimality to the adjoint subring.
In the Gram induction a left inverse forces full support of the first column's squared modulus, giving a scalar pivot with inverse in the division closure.
For an idempotent \(E\), the displayed square of \(H\) makes \(H\) invertible and \(HP_E=E^*\) gives \(HP_EE=HE\).
Together with \(EP_E=P_E\) and selfadjointness this identifies the range support.
Here the range projection of \(A\) uses the closure of its range, without a closed range hypothesis.
With \(P=P_{AG}\) and \(Q=P_{(GA)^*}\), \(AGA=A\) gives \(PA=A=AQ\), \(AGP=P\) and \(QGA=Q\).
Thus \(QGP\) has products \(P,Q\) with \(A\) and is supported on those spaces, as required for the Moore–Penrose inverse.
Compression and extension of an inner inverse across the invertible and zero summands prove both directions of the final transfer.

I found no missing mathematical or source input at the stated scope.
The four cited interfaces below suffice together with the local calculations and standard spectral and affiliated operator operations.
The proposal has no separate worked example.
This finding concerns the reduction and its boundary cases, without a new full review of the prerequisite claims or any Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1717_v1.md#statement) | All hypotheses, uniformity, rectangular residual pencil, three transfers and dimension bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1717_v1.md#argument) | Whole proof from the common gauge through the inner inverse equivalence. |
| [Finding](#finding) | [C1716](../../claims/Yin_C_A1716_v1.md#decision-reviewed-orbit-separation) | Stable polynomial equivalence, synchronized cycle positions, support of the connecting terms and uniform evaluation. |
| [Finding](#finding) | [C1713](../../claims/Yin_C_A1713_v1.md#decision-reviewed-cycle-determinant) | Identity pivot substitution and return order, with the rectangular extension checked in C1717. |
| [Finding](#finding) | [C1710](../../claims/Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Finite trace sum and product comparisons (3) for affiliated operators. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Rearranged logarithm comparison (3) under affiliated coordinate changes with kernel. |

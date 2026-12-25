---
author: Yin
---

# Extremal Brown potentials for a positive partition of the identity

## Finding

At 2026-12-25T01:10 UTC an isolated agent for Yin independently checked the full statement and argument of [C1820 v1 as submitted](../../claims/Yin_C_A1820_v1.md#decision-initial), including the example and the interfaces below.
The reviewer took no part in development and received the fixed proposal and its mathematical inputs without proposer discussion, defenses or prior findings on the submission.
The proof passes at the stated scope.
The cited initial decision of C1819 is open, so I checked the particular all-Haar argument used here directly.
This finding gives no verdict on the remaining assertions of C1819 or on Task completion.

### Shift and variation

Multiplying the enlarged pencil by \(u_0^*\) on the left replaces its original letters by \(u_0^*u_i\), which together with \(u_0\) form a free basis.
A scalar phase then realizes every shift with modulus \(r\).
The sum of the enlarged coefficients is \((1+r)I\), so C1817 gives the full logarithm even at \(s=0\).
For invertible original trials a common positive lower bound also bounds \(B\) from below.
The product of the row and the isometry is \(W=(B+rY)(I+Y^2)^{-1/2}\).
Then \(WW^*\le B^2+r^2I\), and the bounded determinant product gives exactly the two terms being optimized.
For \(r>0\) the isometry with \(Y=rB^{-1}\) has range equal to the range of the adjoint row.
For \(r=0\) the penalty tends to zero at scalar trials decreasing to zero.
Adding \(\epsilon I\) to each remaining trial translates \(T\) by \(\epsilon I\), justifying the decreasing limit even for a singular first logarithm.
The support trials cost \(k\log(1+x^2)/2\).

For \(s>0\) the derivative of the divided cubic is \(2(k-1)x+(2k-1)s+s/x^2>0\), including at \(k=1\).
At \(s=0\) the derivative of the objective on \(x>0\) has the sign of \(1-kr^2-(k-1)x^2\).
This verifies the interior and endpoint cases, including the supremum at infinity for \(k=1,\ r<1\).
For the proposed variation, \(\sum_i\tau(D_i)=0\) and \(\tau(D)=\sum_i\tau(a_i^2)-1/k=\sigma^2\).
Compression of the diagonal \(D_i\) by the coisometric row gives \(\tau(D^2)\le\sum_i\tau(a_i D_i^2)\le\sigma^2\).
Each penalty varies within its own support and the first logarithm stays above the singular point since \((s+x)I+tD\ge xI/2\).
The two scalar second derivative bounds therefore give a gain of at least \([tg-t^2(1+4/x^2)/2]\sigma^2\), which implies (3) at the stated \(t\).

### Equality and probabilities

Faithfulness turns zero deviation into \(a_i=e_i/k\).
Stationarity gives \(kp=xg\) and \(1-q=(s+x)g\).
Both deleted entries are invertible since \(p,q<1\), and the old and new edge contributions reduce respectively to \(g e_i/(k^2(1-p))=p e_i/g\) and \(r^2gI/(1-q)=qI/g\).
Their sum is \((g^{-1}-s)I\), including for a zero added coefficient.
The order comparison of C1818 applies to this finite selfadjoint list since \(s>0\) improves every nontrivial simultaneous comparison factor.
Thus the right root gives the derivative \(g\) of the regularized potential, equal to the derivative at the smooth maximizing trial.
The cubic forces \(x=O(1/s)\) at infinity, fixing the integration constant.
At zero regularization the spectral limit and the compactified scalar supremum agree, since an escaping trial has limiting value zero for \(k=1\) and minus infinity for \(k>1\).
The three line projections at \(0,\pi/3,2\pi/3\) sum to \(3I/2\), yielding \(k=3/2\) in normalized matrix trace.

The Brown formula applies to this bounded pencil, and common phase invariance permits circular averaging.
For \(r>0\) the mean is \(\log\max(r,|z|)\) also when the radii coincide by integrability of the logarithmic singularity.
For the exterior estimate, positive words of equal length are orthonormal, hence \(\tau((H^m)^*H^m)=\tau(\eta^m(I))\).
The form of \(\eta\) is nonnegative since its summands are squared norms of \(a_i^{1/2}Xa_i^{1/2}\).
Cauchy–Schwarz on the lists \(a_i X,Xa_i\) bounds it by \(\|X\|_2^2\).
Consequently the factorization and scalar Jensen estimate in C1819 give \(0\le 2m(F_0(r)-\log r)\le\log(1+r^{-2m})\) for \(r\ge1\), sufficient for unit disk support.

The right difference quotients of this kernel in \(\log r\) are bounded by one and converge to the closed disk indicator.
Integrating the displayed density to radius \(r<1/\sqrt k\) gives \((k-1)r^2/(1-r^2)\), exactly the derivative of the scalar optimum and tending to one at the boundary.
Agreement outside the disk fixes the constant and decreasing limits give the value at zero.
For \(k=1\) the trace defects \(\tau(e_i-a_i)\) vanish individually, and the reference potential is that of the uniform circle.
For \(b>0\) the nonnegative radial kernel integrates to \(\int_0^v r^{b-1}\log(v/r)\,dr=v^b/b^2\), with value zero at \(v=0\).
Tonelli's theorem justifies both integrations, and (3) is strictly positive on a whole interval whenever the deviation is nonzero.
This proves the claimed equivalences.

### Sources

The recorded source checks suffice for the uses here.
FK52 supplies bounded determinant multiplicativity in the finite tracial setting and HS07 Theorem 2.7 supplies the Brown potential and uniqueness.
The scaled density recorded for HL00 Example 5.5 agrees at \(c=k>1\) and serves only for attribution.
I used those inspected source records without a new audit of the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1820_v1.md#statement) | All parameters, (1)–(3), Brown probability, equality conditions and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1820_v1.md#argument) | Entire proof from shift elimination through strict moment comparison. |
| [Finding](#finding) | [C1817](../../claims/Yin_C_A1817_v1.md#decision-reviewed-haar-variational) | Positive formulas at positive and zero regularization, support and row contraction. |
| [Finding](#finding) | [C1818](../../claims/Yin_C_A1818_v1.md#decision-reviewed-sharp-resolvent) | Root interpretation, deleted equations (5), order uniqueness and three projections. |
| [Finding](#finding) | [C1819](../../claims/Yin_C_A1819_v1.md#decision-initial) | Direct check of the all-Haar radial formula and exterior estimate for the present contraction. |
| [Finding](#finding) | [Exterior argument](../../claims/Yin_C_A1819_v1.md#an-exterior-upper-bound) | Circular means, orthogonality and determinant factorization for \(r\ge1\). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded products in the shift and exterior estimates. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U002.md#hs07-u002) | Brown probability, logarithmic moment and potential for the bounded pencil. |
| [Finding](#finding) | [HL00](../literature/HL00/readme.md#the-comparison-law-in-example-55) | Normalization and attribution of the reference law for real \(k>1\). |

---
author: Yin
---

# Independent review of expansion forced by approximation on lamp cosets

## Finding

At 2026-12-31T09:22 UTC an isolated agent independent of proof development checked the whole statement and argument of C2714 v1.
The initial inputs were the fixed mathematics and contract portions bound below, with no development discussion, prior findings or assessments supplied.
The argument establishes both versions of (1), the growth bound (2) and the quotient obstruction.
These are necessary conditions for the approximation in C2712 (1).
They decide neither lower-bound question of A0006 v2.

For \(fs=tf'\) the coefficient at \(Bf'\) from a scalar \(w_s\) is \(y_{if}t w_s\).
Its adjoint is \(\overline{w_s}t^{-1}y_{if}^*\), giving the stated rectangular left action even for nonnormal, nonabelian \(B\).
The inclusion from C158 preserves the trace, and \(L^2(M_B)f\) identifies with \(\ell^2(Bf)\).
Thus vanishing of the separate coefficients is equivalent to vanishing of the pivot outputs, also for Hilbert space vectors.
The initial projection \(I-P\) of the coefficient matrix has the same unnormalized trace as its final projection, at most the output count.
Subtracting from the input count gives \(\operatorname{Tr}(P)\ge d\).
On \(\operatorname{ran} P\), vanishing of the first coordinates gives \(vK=0\) in \(U_G\), hence \(v=0\) by right multiplication by \(K^{-1}\).
Coset orthogonality then kills all coordinates.
Consequently \(JP\) has initial projection \(P\) and final projection \(Q=s(JPJ^*)\), even if its range is not closed.
For the empty pivot the system has no equations and both projections are identities.

For each positive \(\lambda\), the columns of \(X\) are bounded solutions and \(V\) is the function \(x/(x+\lambda)\) of \(JPJ^*\).
Taking adjoints gives \(U=V^* f_0\), whence \(U^*U\le f_0^*f_0=nI\).
For each \(f\in F_0\) the total squared mass over the rows at \(Bf\) is \(\sum_l\tau(V_{fl}V_{fl}^*)=\tau((V^2)_{ff})\).
Normality of the trace gives the limit on the good orbits, with at most \(b_0\) lost from \(\operatorname{Tr}(Q)\).
No bound uniform in \(\lambda\) on the other coordinates is needed.

Freeness makes \(ga\mapsto Bga\) injective on each selected \(gA\), so the supports over \(F_0,H_0\) give the two separate term bounds.
On that coset the polynomial \(u_g t-h_g\) has degree at most one and at most \(2m\) terms.
Its largest coefficient controls the pair norm up to \(\sqrt{2m}\), including coincident frequencies at different degrees.
With the same \(D\) and torsion-free abelian \(A\), C2709 (1) therefore gives the lower estimate of C2712 (6)–(7) with constants depending only on \(m,D\).
Zero pairs contribute zero, and orthogonality allows arbitrary Hilbert sums.
The bounded outputs \(h_l=u_lR\) follow by elimination in \(U_G\).
For \(Z_0=(D-R)P_E\in L^2\), the simultaneous upper bound is \(\|UZ_0\|_2^2\le n\|Z_0\|_2^2\).
Dividing by \(\rho^{1+2\alpha}\) and passing to the limit in the mass gives the positive-part bound even when the kernel trace is fractional.

Only the integer surplus \(d-b_0>0\) is used for (2).
Since \(T\rho\to\infty\), one has \(\log n\ge 2T-2\alpha\log T-\log C\) eventually.
For a kernel \(B\) of a map injective on \(L\), the image action is free.
Integral cost bounds the number of positions.
Bounded order permits a uniform positive choice of enlargement tolerance with \(r\eta<1\), including \(r=0\).
The resulting bounded \(n\) and \(|H_0|\) allow a common \(m\), so \(b_0=0\) and \(d\ge(1-r\eta)n>0\).
For abelian images the polynomial growth bound forces a bounded first acceptable radius.
In an extension at most \(|Y|(q+1)\) kernel multipliers occur, and distinct quotient representatives give disjoint fibers of size \(|Z|\) for the kernel set \(Z\).
The enlarged size is at most \((1+\delta)^2|Y||Z|\), giving uniform bounds by induction at fixed derived length.
The original homomorphism kernel is unrestricted apart from injectivity on the lamps.

The cited project inputs match their uses.
I took the scalar estimate of C2709 as an input and did not re-audit its upstream sources or the determinant consequences in C2712.
The last paragraph of C2714 proves the uniform Følner property directly.
For attribution of the known uniform amenability of solvable groups, the scoped inputs contain no checked external locator.
The precise family version at bounded derived length remains to be compared with the literature for attribution only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2714_v1.md#statement) | Full hypotheses, both surplus bounds, asymptotics and uniform quotient exclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2714_v1.md#argument) | Whole proof including the coefficient system, projection traces, simultaneous estimate and extension argument. |
| [Finding](#finding) | [Subgroup inclusion](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Trace and affiliated inclusion over right cosets only. |
| [Finding](#finding) | [Lamp coefficient](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) | The six generators and bounded coefficient in (5). |
| [Finding](#finding) | [Scalar tests](../../claims/Yin_C_A2709_v1.md#scalar-tests) | Applicability of (1) to degree one with at most twice the prescribed term count. |
| [Finding](#finding) | [Fourier pairs](../../claims/Yin_C_A2712_v1.md#estimating-each-fourier-pair) | Left coset decomposition, normalization, uniform lower bound (6)–(7). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_A2712_v1.md#a-sufficient-test-for-negative-uniformity) | Hypotheses of (1), growth of the measure times the scale, integral costs and order. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope with the lower-bound questions only. |

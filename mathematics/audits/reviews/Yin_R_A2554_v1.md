---
author: Yin
---
# Independent review of the output support bounds in C2575

## Finding

At 2026-12-30T16:57 UTC, an isolated agent outside proof development checked the entire statement and argument of C2575 v1 and found no mathematical gap.
This initial review used the fixed mathematical text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the direct inputs identified below, without proposer discussion or prior review findings.

**The section and the logarithm.**
Projection to \(P\) and then to each factor of \(K\) rules out torsion.
At \(u\ne e\) the translated edge label is \((x^{-1}a_i x)(u)=a_i(xu)\).
Identity transport around closed walks makes the two vertex transports in (1) consistent on every component, including parallel edges.
The unrestricted product permits all these choices at once, leaving the original label at \(e\).
The input cosets are disjoint, and the complete output gives precisely \(M\) extended to \(K\), hence injective.
On the adjoint side [C1474 (1)](../../claims/Yin_C_A1474_v1.md#a-whole-row-section) gives \(w_x^{-1}t_i^{-1}z_{s_i x}=a_i(x)_e^{-1}\).
Separate changes of representatives are unitary, and unused columns add only zeros.
The bounded square operator \(Y^*\) has rank \(k\) by polar decomposition, and the section has rank \(k|F|\).
Thus in the first inequality of [C1477 (1)](../../claims/Yin_C_A1477_v1.md#two-finite-bounds) the mass \(b=k|F|\) exhausts the section rank and the correction is zero.
Right cosets preserve the regular law over \(H_e\), yielding (2) even for an infinite negative logarithm.
The zero-column example of [C1478](../../claims/Yin_C_A1478_v1.md#statement) illustrates why the largest mass alone can miss the loss when rank is deficient.

**Independent choices.**
For every center, even one outside the occupied sites, distinct \(x\) project to distinct \(xy^{-1}\), so an infinite Fourier support survives in \(U_y\).
Traversing a reversed edge gives \(t_i^{-1}z_{s_i x}=w_x a_i(x)_e^{-1}\).
Iteration gives the alternating word and the right factor \(p\) of (4), with \(z_y p^{-1}(e_j)_z z_y^{-1}\) in \(\mathbb C H_y\).
The empty word and at most \(d^{2l}\) words at each positive even length \(2l\) suffice, irrespective of the reading counts of [C2518](../../claims/Yin_C_A2518_v1.md#an-estimate-for-a-finite-set-of-inputs).

For any common finite list in (4), a tuple of group elements determines one coefficient from each distinct coordinate group.
Consequently each determinant coefficient is the corresponding ordinary scalar determinant.
The chosen minor has a nonzero coefficient, while every enlarged minor vanishes by maximality, including repeated rows by antisymmetry.
Expansion uses only commutation between different columns, so its cofactors multiply on the right in (5).
Applying \(Z\) and cancelling \(Y\) requires no division by the minor.
Each term \(U_iD_i\) lies on finitely many left \(J\)-cosets since every element of \(JH_y\) normalizes \(J\).
For fixed \(d_0\) with nonzero coefficient in \(D\), disjoint projections and \(H_y\cap J=\{e\}\) prevent any cancellation on the selected translate \(w_x z_y^{-1}H_y d_0\).
As \(d_0\) commutes with \(H_y\), each left \(J\)-coset meets it at most once.
Infinite support contradicts (5), proving independence for all centers and hence every subset, including at radius zero.
For (6) each occupied site of a qualifying column is itself a center.
Injectivity of the array and of \(M\) gives initial trace equal to the column count, while the range projection has trace at most \(k\) times the center count.

**The two applications.**
In [C1222 (7)](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) the free tree estimate gives \(\operatorname{Re}h\ge 2-\sqrt3\).
The [successive equations](../../claims/Yin_C_A1222_v1.md#connecting-successive-outputs) retain the original coordinate and iterate a nonzero scalar times \(h\) on it.
Normalizing the sole residual leaves infinite support by augmentation, even after removing a left group label.
Two normalized outputs at the same matrix index and different sites would give identical \(U\)'s by injectivity, impossible since cosets of their distinct coordinate groups intersect in at most one point per pair.
This gives the bound \(k\) before the triangle and Gram operations.

For the [C2006 columns](../../claims/Yin_C_A2006_v1.md#the-finite-input-columns), the scalar quotient is uniquely recovered by right multiplication by \(h^{-m}\).
The disjoint cosets \(z_yH_e\) allow finite rational support to be checked separately at each site.
The retained diagonal \((a-1)h^{-m}\) is injective since an \(\ell^2\) vector constant on infinite \(a\)-orbits is zero.
By the [subgroup conditions](../../claims/Yin_C_A2006_v1.md#statement), summing on \(\Lambda\) gives \(-1\) for \(a-1\) and zero for any finite left multiple of \(h^m\) when \(m\ge1\).
Thus each column qualifies and the invertible factor preserves occupied sites.
At the stated integer radius (6) bounds the exceptions by \(2k^2\sqrt D\), also for \(d=1\) and allowing infinite distances.

The cited local inputs cover the uses checked here.
No external theorem from the search discussion is needed.
This review covers those interfaces without reauditing the earlier constructions or their source histories.
It leaves widely separated outputs and both lower-bound questions of A0006 v2 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2575_v1.md#statement) | Entire statement, including the realization hypotheses, both counts, independence and the two circuit consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2575_v1.md#argument) | Whole argument (1)–(6), the direct input applications and the limits of the conclusions for A0006 v2. |

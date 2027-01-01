---
author: Yin
---

# Independent review of the dyadic construction on three fixed labels

## Finding

At 2026-12-31T23:51 UTC an isolated agent for Yin independently checked the full statement and argument of [C2849 v1](../../claims/Yin_C_A2849_v1.md#statement).
The reviewer had no part in development and received the fixed mathematics, the indicated comparison and compression inputs from C2845 v1, the determinant multiplication rule and the A0006 v2 contract, without prior assessments of this construction or proposer discussion.
I find the finite estimates, the denominator obstruction and the single infinite product example proved at the stated scope.

### Words, equations and bounds

Every finite-order element projects to zero in the integer coordinate and hence belongs to the torsion-free additive kernel.
A finitely generated subgroup in the kernel has a common denominator and is cyclic, while a nonzero projection gives a surjection onto an infinite cyclic group.
In the displayed sets, translation by \(t\) changes just the terminal levels and \(x\) shifts a level by at most \(2^{2n}\) grid steps among \(2^{3n+1}+1\) points.
This proves the required left Følner property for the two generators and hence every fixed finite list.

Multiplication on the right by \(u_b\) at height \(l-1\) adds \(2^{l-1}b\).
In particular the first \(m-2\) bits give each residue below \(M/2\) once, and the final two mixed pairs add \(M/2\) or \(M\).
This recovers precisely \(\nu\) from \(U^{m-2}V\), while ordinary convolution in the cyclic subgroup followed by \(t^m\) gives \(\mu\).
The variance bound on the mean translation distance gives \(\|\mu-\nu\|_1\le M^{-1/2}\).
Multiplying by the maximal entry bound \(1/M\) bounds the squared Frobenius norm of the reshaped difference by \(M^{-3/2}\).

The suffix recursion starts at position \(m\) and ends at \(k+1\), always prepending the new operator.
The prefix recursion then runs from \(k\) down to \(1\), multiplying the suffix on the left by the prefix in its original order.
Thus each of the \(h\cdot 2h\) paths occurs once, with scalar weight \(\gamma E_{\alpha,\beta}\) after cancelling the \(m-\lfloor m/3\rfloor\) factors of \(1/2\).
The reference block contributes \(\gamma P_0\) in the same order, including for \(k=1\) when the only factors are \(U,V\).
In particular the output after solving all other equations is \(\gamma Pz\).

The middle norm exponent is at most \(17/12-5m/96<2\).
Each triple of consecutive tree layers has product norm at most \((\sqrt 2)^3/4\).
Any consecutive run crosses the middle at most once and leaves at most two partial triples, so the powers of the shift between levels have summable norms uniformly in \(k\).
Distinct source levels still have orthogonal destination levels after the same number of shifts.
This gives a bounded auxiliary inverse both before and after augmentation.
For the augmented reference inverse each row and column has at most one term for each consecutive factor length \(r\), bounded by \(2^{-\lfloor r/32\rfloor}\).
Splitting \(V\) uses two identity pivots and bounded couplings.
Eliminating the trees at augmentation adds \(\gamma\sum_j(\mu_j-\nu_j)=0\), so bounded elimination and its inverse transfer the reference bound to \(T_1^{-1}\).
The finite layer bounds and bounded attachments also give uniform bounds on \(T\) and \(T_1\).
Only the augmented inverse of the full system needs such a bound.

The variable count is \(m-1+2+(4h-2)+(2h-1)=6h+2k-1\le12h\).
All entries used in augmentation elimination are dyadic, including the reciprocals of the reference factors there.
Consequently \(T_1^{-1}T\) has dyadic coefficients summing to \(I\), and compression from the identity to each distinct label bounds their norm sum by \(3\|T_1^{-1}\|\|T\|\).

### Trace, thresholds and denominators

The cyclic translation decomposes over right cosets with the original trace on its cyclic algebra.
Each circle root contributes an integrable logarithm of mean zero, as follows also by factoring into rotations of \(1-z\) and integrating \(\log(2|\sin(\theta/2)|)\).
The zero sets have measure zero and multiplication on the right by \(t^m\) preserves the singular distribution.
Thus the scalar pivot is injective with summed logarithm \(\log\gamma-\log M-M\log 2\).
The other pivots are identities, permutations are unitary and the elementary shears have logarithm zero by sign conjugation and inversion.
All these factors have integrable logarithms and affiliated inverses, so the supplied multiplication rule applies.
The augmented scalar pivot is \(\gamma\), leaving exactly \(-(\log M+M\log 2)/d_k\) after normalization, with injectivity preserved by elimination.

Conjugating the arc projection for \(|1+x|\le1\) by \(t^{-m}\) on the left and \(t^m\) on the right gives the input projection of trace \(1/3\).
The lift retains the input coordinate, so its restricted polar isometry identifies this projection with the closed image projection at summed trace \(1/3\).
On that image the norm ratio is at most \(\|T_1^{-1}\|\gamma 2^{-M}\le e^{-M(\log 2)/2}\) eventually.
If the low spectral projection had smaller trace, its complement would meet the image nontrivially by the finite projection dimension inequality, violating the bound on every nonzero vector in that intersection.
The kernel is zero, so normalization gives mass at least \(1/(3d_k)\) on the positive part of the interval.

For \(A=2^rX_k\) integral, every all-output finite restriction \(A_S\) has full column rank and integral Gram determinant at least one.
Consequently \(J_s(A_S)\ge0\) with trace normalized on matrix coordinates and summed on \(S\).
In [C2845 (5)](../../claims/Yin_C_A2845_v1.md#a-finite-compression) take the trivial subgroup and apply the estimate to \(A/K\) at \(s/K^2\), with \(K\ge1\) dominating the coefficient norm sum.
After division by \(|S|\) both logarithms shift by \(-\log K\).
The compression estimate follows here from the two compressed logarithm inequalities and the rank bound on the difference of the compressed product from the identity, since the off-diagonal term factors through \(ES\setminus S\).
Its error per site tends to zero at fixed \(s>0\) with \(s\le1\), giving \(J_s(A)\ge0\).
Taking \(s\downarrow0\) by monotone convergence after subtracting from a constant gives \(r\log 2+\mathcal P(X_k)\ge0\).
Thus even the least clearing exponent tends to infinity.

### Limits and scope

For the depth comparison \(L/(2c)\le M<2L/c\) eventually by the factor four between consecutive choices.
After scaling by \(1/B\), at least \(1/(3d_k)\) of the spectrum has squared singular value at most \(e^{-L}\), and the rest lies in the unit ball.
The regularized gap is therefore at least \(L/(6d_k)-(\log 2)/2-\log B\), which dominates a positive multiple of \(\sqrt L\).
This unbounded loss is consistent with the allowance \(\eta L+C\) in [C2845 (1)](../../claims/Yin_C_A2845_v1.md#two-comparisons).

The product weights are positive and telescope to one, giving a faithful normal state.
The kernel vanishes coordinatewise and the positive log part is uniformly bounded.
The weighted negative contributions dominate a constant times \(2^k/(k(k+1))\), so the logarithm is \(-\infty\).
Choosing \(L/c\le M<4L/c\) instead gives the single-coordinate mass bound (2).
The orders and denominators both grow, leaving the integral questions in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) undecided by this construction.

The determinant rule was supplied as an input and its applicability was checked, without auditing the linked external source or its attribution.
The review covers the stated comparison interface and compression argument only within C2845 and makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2849 v1 statement](../../claims/Yin_C_A2849_v1.md#statement) | All finite and single-tuple assertions, group, constants, trace conventions and limits. |
| [Finding](#finding) | [C2849 v1 argument](../../claims/Yin_C_A2849_v1.md#argument) | Entire construction, both norm estimates, elimination, spectral bounds, denominator obstruction and asymptotics. |
| [Finding](#finding) | [C2845 v1 statement](../../claims/Yin_C_A2845_v1.md#statement) | Comparison (1), its coefficient class and normalization. |
| [Finding](#finding) | [C2845 v1 compression](../../claims/Yin_C_A2845_v1.md#a-finite-compression) | Estimate (5) and argument for the trivial subgroup with matrix coefficients, including rescaling. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Integral coefficient and complexity requirements delimiting this result. |

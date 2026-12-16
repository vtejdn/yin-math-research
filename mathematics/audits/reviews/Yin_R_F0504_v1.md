---
author: Yin
---

# Independent review of fixed observation sets on small disks

## Finding

At 2026-12-16T01:35 UTC a separate Codex reviewer for Yin, outside proof development, checked the entire [F0500 v1 candidate](../../claims/Yin_C_F0500_v1.md#decision-bases-candidate) dated 2026-12-16T01:33 UTC.
The initial inspection used the candidate, its mathematical inputs, the Task contract and applicable rules, without earlier review conclusions, strategy notes, development dialogue or proposer defenses.
After forming the findings the reviewer checked the scope of [R0496](Yin_R_F0496_v1.md#finding) for the unchanged arbitrary subdisk estimate.

The proof establishes the deterministic conclusion with the stated area losses, dimension and precision, uniformly in \(t\) and without a conditioning bound.
The cited project inputs and direct calculations account for the substantive steps.
No unresolved source identification arose in this scope.
This finding covers neither the probabilistic production of the hypotheses nor completion of [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

### Simultaneous oscillation and coverage

The arbitrary subdisk part of F0492 applies on \(2D\) itself without any annular sampling or larger \(n\)-dependent chart margin.
Its scalarization by a norming functional preserves degree and gives the required dimension-independent integral.
At a point where \(F\ne0\), a norming functional there also bounds \(\log\|F\|\) from below by a scalar log modulus with equality at the center, giving submean.
Zeros of a nonzero member lie in the zero set of a nonzero coordinate.

After rescaling, \(3/2+r+s<2\) keeps every averaging disk in the region of nonpositivity.
Dropping the part outside the smaller disk increases the integral, and the area ratio is \((s-r)^2/s^2=(1-s)^2\).
The resulting bound for the supremum minus \(u(z)\) is nonnegative, so the cutoff bounds the integral on the unit disk.
Symmetry of the averaging kernel moves it to the cutoff, whose change in supremum norm is at most \((s-r)\operatorname{Lip}(\phi)\).
The factor \((1-s)^2\) costs another \(O(s)\), giving (4) by the integral bound.

At \(r=3n^{-\lambda}\) the union of the exceptional sets has relative area \(O(n^{\lambda/8} n^{-\lambda/2}(\log n)^A)=O(n^{-\lambda/4})\).
Every grid disk meeting \(D\) lies in \(2D\) eventually, and its diameter is smaller than the comparison radius.
Bounded overlap and division by the area threshold cost a factor \(O(n^{\lambda/10})\), so the discarded disks have total area \(O(n^{-3\lambda/20})|D|\).
Every regular point of \(\Omega\) outside these disks belongs to a remaining disk and itself qualifies that disk for selection.
The exceptional sets on selected disks are contained in the same nonregular set in \(D\).
The bound per disk uses its full area even at the boundary.
For measurability one can fix the finite leaf and basis choices and minimize the largest inverse norm applied to a unit vector over the compact unit sphere on the open set of invertibility.
This minimum varies continuously there.

### Fixed choices and error

There are at most \((dN^d)^d\) choices of \(G\), each giving \(d\) candidate columns.
Pairing these with the \(N^d\) matrices \(H\) fits (5) since \((d^2+d)\sigma<\lambda/8\).
The degree factors multiplying \(Cn\) for \(\det H,P,(\operatorname{adj}H)P\) are at most \(d,(d-1)^2,d(d-1)\), respectively.
This includes \(d=1\) with the constant adjugate.
For \(N<d\) or no admissible choices the empty cover suffices.

At the selected point the stack contains a full basis.
Row replacement in a maximal minor bounds every entry of \(B_l B^{-1}\) by one in modulus.
From \(x=B^{-1}Bx\) and \(\|Bx\|_1\le d e^g\) the largest column norm of \(B^{-1}\) is at least \(e^{-g}/d\).
Writing \(G(z_*)=\Delta B\) with \(\Delta\) invertible diagonal shows that column \(j\) of \(\operatorname{adj}G(z_*)\) is column \(j\) of \(B^{-1}\) times \(\det(G(z_*))/\Delta_{jj}\).
For the chosen column the numerator and both denominator factors of the ratio are nonzero there.
Thus none was dropped as identically zero.
Use (5) at \(z_*\) for the numerator and at the evaluation point for both denominator factors, costing \(e^{3g}\) in total beyond the initial \(d^{3/2}e^g\).

On each group with ordered indices \(a_1,\ldots,a_d\), put \(h=H_l(z)^{-1}y\).
The approximating vector is the sum over \(j,v\) of \((c_{la_jv})_{l\in J_0}\) times the common scalar \(h_j v_{a_j}(z)^{\mathsf T}Y_v(z)\).
This uses the bilinear transpose and fixes at most \(d|U|\) generators per group, including zero generators when \(U\) is empty.
The joint error is bounded by \(\sqrt n\,d^2 e^{-t+5g}\le e^{-t+8g}\) eventually.
Only the representative point needs a common unit vector for the chosen leaves.

### Interfaces

When using F0499 one must arrange a common support \(U\) for the chosen coefficient witnesses and count the standard columns in \(N\).
For example, \(2\chi<\sigma\) absorbs both rounding and the \(d\) extra columns eventually.
The standard columns use zero coefficients under the stated bound on \(Y_l\).
F0499 allows arbitrary coefficient lists, so the small support and the common direction in (2) remain application hypotheses.
For F0495 the fixed restriction to ordinary sites gives \(J\subseteq O\), and \(V\) is admissible for its simultaneous choice of observation spaces.
Under that result's pencil and equation hypotheses its common exceptional set allows addition of the lifted spaces, with the sum of their dimension bounds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Observation sets](../../claims/Yin_C_F0500_v1.md#statement) | All hypotheses, quantifiers, fixed choices, local exceptions and global covering conclusion. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Normed targets, submean, cutoff, simultaneous bound and disk selection. |
| [Finding](#finding) | [Inverse formulas](../../claims/Yin_C_F0500_v1.md#formulas) | Count, degrees, row selection, rescaling, nonvanishing and transfer of the ratio. |
| [Finding](#finding) | [Grouped subspaces](../../claims/Yin_C_F0500_v1.md#space) | Fixed span, dimension, bilinear coefficients, error and coverage. |
| [Finding](#finding) | [Charts](../../claims/Yin_C_F0492_v1.md#statement) | Regular branch, polynomial degree and arbitrary subdisk quantifiers. |
| [Finding](#finding) | [Mean deficit](../../claims/Yin_C_F0492_v1.md#deficit) | Uniform integral on \(2D\) and applicability of scalarization. |
| [Finding](#finding) | [Inverse column](../../claims/Yin_C_F0498_v1.md#direction) | Maximal row minor and simultaneous column bound only. |
| [Finding](#finding) | [Sampled directions](../../claims/Yin_C_F0499_v1.md#statement) | Intended interface only, including the extra support, size and direction requirements. |
| [Finding](#finding) | [Partial observations](../../claims/Yin_C_F0495_v1.md#statement) | Subsequent use of ordinary sites, fixed spaces and common exceptional set only. |

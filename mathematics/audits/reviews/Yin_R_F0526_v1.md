---
author: Yin
---

# Independent review of simultaneous recovery from spread directions

## Finding

At 2026-12-16T03:26 UTC a separate Codex reviewer for Yin, outside proof development, checked the entire [F0522 v1 candidate](../../claims/Yin_C_F0522_v1.md#decision-all-candidate) dated 2026-12-16T03:23 UTC.
The initial inspection used the candidate, its mathematical inputs, the Task scope and applicable rules without prior findings, strategy notes, development dialogue or proposer defenses.
After forming the findings the reviewer checked the applicable independent coverage of the unchanged [chart estimates](Yin_R_F0496_v1.md#finding), [word count](Yin_R_F0502_v1.md#finding), [direction sampling](Yin_R_F0503_v1.md#finding) and [oscillation estimate](Yin_R_F0504_v1.md#finding).

The proof establishes (2) for all coordinates with the same leaves and subspace on each family, including the single point assertion.
The probability bound holds for each prescribed graph, law and system of menus.
The chart and degree constant are fixed in the large \(n\) estimates.
The new steps use the indicated project inputs and elementary calculations, with no unresolved source attribution found.
F0501 provides a comparison with directions varying by group and point.
This review assumes the spread and marked residual hypotheses and does not establish them for a random matrix model or assess Task completion.

### Uniform counts

The squared evaluation is a polynomial of degree at most four in at most \(4dn\) real variables.
The condition (3) gives \(P/Q\le e^{-2g}\), while weakness implies \(P<e^{100}Q\), including \(P=0\).
Thus for large \(n\) no forbidden pair is weak and each leaf has fewer than \(\kappa n\) weak centers by spread.
Each pair word has exactly \(n^k\) lifts to triples, with the weak count multiplied by \(n\) and the same set of possible witnesses.
The word estimate applies since \(k/n\to\infty\).
Choose \(B>1+\log(1/\delta)\) and then \(\kappa\) at most the permitted weak fraction.
The bound \(e^{-Bk}n^{2k}\) counts the union over witnesses, so no choice of vectors or functionals after marking costs another factor.
Counting only distinct pairs gives expected marked word count at most \(e^{-Bk}(nb_n)^k\).
A violation supplies at least \(k!\ge(k/e)^k\) such words even when \(\delta nb_n\) is integral, giving the required exponential decay.

For the incidence count \(X\) of a fixed set of at most \(\eta n\) leaves, independence gives \(\mathbb E e^X\le\exp((e-1)\eta nb_n)\).
Taking \((e-1)\eta<\delta/2\) absorbs the union over \(2^n\) sets since \(b_n\to\infty\).
Neither \(\kappa\) nor \(\eta\) needs any chart or degree data.

### From marked pairs to bounded inverses

Filter each menu for every possible support \(U\) before applying F0499.
The bound \(2^n\exp(-c'nb_n\log n)\) permits subsequent selection of \(U\).
The total direction count is at most \(n\), eventually below the sampling allowance for fixed \(\delta,\chi\), and \(3\chi(d+1)<\lambda/8\) implies \(\chi<1/4\).
Rounding and the \(d\) standard columns fit \(N\le n^{3\chi}\).
The witnesses for retained indices are fixed separately per leaf on all of \(D\).
The extra columns satisfy (4) with zero coefficients by the bound on \(Y_l\), even when no menu contains zero.

Off the sampling exception choose any maximizing basis per leaf.
For \(B_l=H_l^{-1}\) with norm above \(e^{4g}\), a unit vector \(q_l\) maximizing \(\|B_l^*q_l\|\) gives the unit linear functional \(u_l=q_l^*B_l/\|B_l\|\).
Every passing pair at this leaf then has \(|u_l(a_i)|<\sqrt d\,e^{-3g}\le e^{-2g}\).
The same \(a_i\) works on every incident pair, so the uniform count applies simultaneously to these functionals.
The two losses leave at least \((\theta-2\delta)nb_n>\delta nb_n\) marked pairs on leaves with bounded inverse.
The incidence estimate forces more than \(\eta n\) distinct such leaves.

### Fixed choices and simultaneous error

Eventually \(2D\subset D^+\).
The determinant and the entire adjugate with operator norm count as two functions per ordered tuple, of degrees at most \(d C_1n\).
Thus \(2N^d\le n^{\lambda/8}\) suffices for (5) of F0500, independently of the larger collection used later in that claim.
The selected matrices are invertible at the representative \(z_*\), so neither member was omitted as identically zero, also for \(d=1\).
The grid diameter is below the comparison radius.
Use (5) at \(z_*\) for the adjugate and at \(z\) for the determinant to obtain
\[
 \|\operatorname{adj} H_l(z)\|\le e^g\|\operatorname{adj} H_l(z_*)\|,
 \qquad |\det H_l(z)|\ge e^{-g}|\det H_l(z_*)|>0 .
\]
This yields \(e^{6g}\) for the inverse without requiring that the fixed bases maximize again.
The two exceptions are measured against \(D\) once, so \(\rho=\min(\chi/2,\lambda/4)\) works for all \(O(n^{2\lambda})\) families together.

On a group with common ordered matrix \(H=(v_1,\ldots,v_d)\), the multiplier of the coefficient vector for position \(p\) and pool index \(u\) in coordinate \(j\) is
\[
                 (H^{-\mathsf T})_{jp}\,v_p^{\mathsf T}Y_u .
\]
It is common to that group at each evaluation.
Extending the coefficient vectors by zero gives one fixed span of dimension at most \(dN^d|U|\le n^{\xi+\lambda}\), even for \(U=\varnothing\) or \(U\cap J\ne\varnothing\).
The bilinear transpose preserves the Euclidean operator norm, so (4) gives joint error at most \(\sqrt{dn}\,e^{-t+7g}\le e^{-t+10g}\) since \(g/\log n\to\infty\).
For a point mass the sampling exception has mass below one and there is no grid loss.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0522_v1.md#statement) | All hypotheses, order of choices, simultaneous conclusion, constants and point case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0522_v1.md#count) | Full proof beginning with separated tests, adaptive witnesses and both uniform counts. |
| [Finding](#finding) | [Bases](../../claims/Yin_C_F0522_v1.md#bases) | Support selection, sampling, singular functional and number of distinct leaves. |
| [Finding](#finding) | [Fixed choices](../../claims/Yin_C_F0522_v1.md#fixed) | Grid, inverse transfer, common span, dimension and error for every coordinate. |
| [Finding](#finding) | [Regular charts](../../claims/Yin_C_F0492_v1.md#statement) | Fixed branch, degree, enlargement and norm conventions. |
| [Finding](#finding) | [Separated words](../../claims/Yin_C_F0498_v1.md#words) | Constant weak fraction, parameter dimension and reduction from triples to pairs. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0499_v1.md#statement) | Simultaneous sampling bound, filtered menus, maximizing bases, area and point mass. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0500_v1.md#statement) | Radius, spacing and number of covering disks. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Estimate (5) for scalar and matrix functions, family size and exceptional area. |
| [Finding](#finding) | [Single combination](../../claims/Yin_C_F0501_v1.md#statement) | Comparison of the direction choices only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the intended application only. |

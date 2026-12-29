---
author: Yin
---

# Independent review of scaling for nested sets of cyclic poles

## Finding

At 2026-12-29T06:31 UTC an isolated agent who had no part in developing the proof checked the full statement and argument of [C2271](../../claims/Yin_C_A2271_v1.md#statement) through the initial decision dated 2026-12-29T06:29 UTC (Git blob `2d4478fe0ad9f130862c9f67f796ccb895e950f3`).
The reviewer received the fixed proposal and access to its stated inputs, without proposer discussions, defenses or prior review findings.

The proof establishes (2) under (1) for both stated ranges of algebraic multipliers.
The opening reference to assuming the relation in (2) has a local wording slip.
The contradiction hypothesis used throughout is \(PQ=\lambda QP\), the negation of the displayed inequality.

On cancelling a common right factor \(g-\eta\), any surviving full pole stays full because \((g-\xi)R\) is a right ideal.
For a missing pole of order \(e\) in the denominator, the class of the divided numerator in \(R/(g-\xi)^eR\) is killed by right \(g-\eta\).
On each infinite coset orbit the transports are invertible, so finite support forces that class to vanish there.
Malnormality leaves only \(H\), where the required order drops by one exactly when \(\eta=\xi\).
This gives (1) at every stage, including reduction to the ordinary or equal cases of C2262.

In the separated equations of C2262, a unit \(b^y\) forces every \(d_x\) to vanish modulo the full primary factor at a missing pole.
Thus some \(b_x\) is a unit there after cancellation.
At a shared pole the unit entries on the two sides give precisely the ratios in (3).
Separation and the formal lift precede taking any ratios.
Adjunction followed by conjugation by \((a^*)^{-1}\) places \(b^*,d^*\) after the left inverse and replaces \(\lambda\) by \(\overline{\lambda}^{-1}\).
The established right orders become the required left orders since \((g-\xi)^*\) differs from \(g-\xi\) by a Laurent unit.
The conjugate moduli therefore all exceed one after this reduction.

Off \(H\) the two divisibilities of \(d\) multiply because the two exponents on each double coset are free and the primary factors in distinct variables are relatively prime.
On \(H\) one factor suffices, giving (4) and both ordinary products in (5).
Moving the final \(Q\) past \(P^n\) gives the factor \(\lambda^{-n}\) in (7).
Substituting (7) at \(n-1\) into \(tW=z(W_{n-1,m+1}-CU_0)\) recovers (6), with \(Wa=U_0b\).
In (8) the inverse on the selected factors depends on \(z\lambda^{-n}\) and at zero its representative depends only on \(x\).
Division first in \(x\) makes the coefficient of \(a(y)\) vanish at zero, supplying the factor missing from \(Wa\).
The split in (9) uses (8) at \(n+1\) for the first recurrence, so it remains valid at \(n=0\), even when \(a_+=1\).

Modulo the indicated lower row, (6) leaves only pairs of missing poles once the finitely many nonzero ratios are excluded.
Both comparisons in (5) use ordinary multipliers before passing to the quotient.
The resulting comparison of \(q(x)\) with \(\lambda^{-n}q(y)\) leaves only pairs of zeros of \(q\) for large \(n\).
On each such primary factor \(q(x)^{\deg a_0}=0\).
Taking all \(l+1\) lower inputs together thus reduces the entry at \(m+l\) to that row.
In (10) the earliest lower input has index \(m-l\ge N+l(n-1-N)\) for \(n>N\), and (9) supplies the entire starting row.

In (11) the term \(f(q)\) is a Laurent multiple of \(a_0\).
In passing from \(b'\) to \(b'+1\), a shift by \(r\) multiplies \(z^{b'}\) by \(\lambda^{-rb'}\), cancelling the dilation in the new factor.
The constant maps use (11) only at \(n-l\ge1\), while the remaining forward shifts can use (9) down to index zero.
This proves (12) without commuting the maps.

For every embedding the selected values of \(t\) stay away from zero on all branches of the chosen disk.
Since \(|\lambda^{-n}|\le1\) there, the inverses in (8) are uniformly bounded for small \(z\).
On each quotient the first recurrence of (9) acts by a fixed finite sum of permutations with bounded coefficients.
For each sufficiently large fixed \(n\) the induction hypothesis confines the higher coordinates eventually to a fixed finite set of basis lifts, so translating these lifts changes only the prefactor in the exponential bound.
The same holds for the finitely many inputs in (12) once \(b'\) is fixed and \(n\) is sufficiently large.
The original words use \(m+n+O_{b'}(1)\) scalar factors multiplying integral operations, keeping the degree and denominator rates independent of \(b'\) and \(n\).
Consequently one can choose \(b'\) at each level before \(n\) and then \(m\) so that \(\alpha^{b'm}\) dominates all growth, including coefficient recovery on the fixed disks.
All embeddings then give modulus below one for each cleared integral coefficient.
The norm forces simultaneous vanishing, and the nonzero leading coefficient propagates finite support from a finite block.
Divisibility gives one eventual recurrence across the finitely many levels.
Its image makes \(Q\) algebraic, contradicting invariance of the finite nonempty set of nonzero minimal polynomial roots under the dilation.

The three fixed inputs below cover the substantive source uses checked here.
Their earlier dependencies were taken at the stated interfaces, without a new audit of those earlier proofs.
This finding concerns the nested full-order case only and leaves the general determinant questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2271_v1.md#statement) | All hypotheses and conclusions for nested actual poles, full shared orders and both ranges of conjugate moduli. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2271_v1.md#argument) | Entire proof from cancellation and adjunction through the uniform layer, iterated differences, arithmetic descent and contradiction. |
| [Finding](#finding) | [C2262](../../claims/Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Ordinary and equal cases, Laurent separation and lift, integral inverse module with permutation quotients and both product orders. |
| [Finding](#finding) | [C2265](../../claims/Yin_C_A2265_v1.md#decision-reviewed-cyclic-shifts) | Estimates at fixed first exponent, specialization on all branches, original product denominators and coefficient recovery. |
| [Finding](#finding) | [C2268](../../claims/Yin_C_A2268_v1.md#decision-reviewed-diagonal-cyclic-poles) | Local inversion and the vanishing right coefficient, iteration with regular maps and finite support in descending order of levels. |

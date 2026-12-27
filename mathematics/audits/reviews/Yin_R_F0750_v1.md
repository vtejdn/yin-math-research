---
author: Yin
---

# Repeated terminal colors and affine middle maps on a moving flag

## Finding

At 2026-12-27T12:20 UTC an isolated agent independent of proof development reviewed the complete [candidate of 2026-12-27T12:17](../../claims/Yin_C_F0746_v1.md#decision-terminal-middle-candidate) for Yin.
The reviewer received the fixed candidate, its scoped inputs and the applicable rules, and checked the argument and the relevant dependency interfaces without development discussion or prior review findings.
**Verdict.** The argument proves all three assertions at the stated algebraic scope, including the estimate (8).
I found no gap requiring repair.

### Simultaneous prescription and supports

On each active strict type the noises have trivial common kernel by [strict expansion](../../claims/Yin_C_F0424_v1.md#pairs), including the scalar case where some noise must be nonzero.
The normalized generators retain this property since \(F\) is invertible and all auxiliary blocks are tested.
Over the algebraic closure \(k\) of the level field, an invariant channel subspace \(E\) for the normalized input algebra gives an invariant \(E\otimes k^l\) at auxiliary order \(l\).
The drift generators are included by the substitution identity.
Thus the span of all coefficient images of \(E\), tensored with \(k^l\), lies in \(\mathcal U(E\otimes k^l)\).
Its dimension bound rules out a nonzero proper \(E\) by strictness.
This verifies the simplicity needed for [finite simultaneous interpolation](../../claims/Yin_C_F0490_v1.md#density) over the algebraic closure.

A left inverse of the stacked generators supplies the \(L_j\), and a right inverse on each image extended to the full space supplies \(C_j\), also for a zero generator.
Interpolation applies separately to these two families, choosing representatives once and transporting both prescriptions to equivalent copies.
In the product \(L_jG_jC_jG_j\) contraction of auxiliary units changes block indices but leaves both occurrences of the noise color.
Taking a diagonal auxiliary block recovers the identity on the active layers.
Only the resulting linear prescription on word coefficients needs to descend to the fixed field.
One can solve it by a fixed nonzero minor with the allowed finite exclusions.

Write \(p=e_0(s)\) and \(H=pW(s)p\).
The diagonal of \(H\) on the active positions tends uniformly to the identity.
Hence \(H+I-p\) is triangular with invertible diagonal blocks and bounded inverse on the indicated compacts for small shifts.
The corner inverse gives \(e_s p=p\) and \(p e_s=e_s\), whence \(e_s^2=e_s\) and the desired diagonal.
The rightmost \(W(s)\) survives.
Both coordinate changes have identity diagonal and belong to the respective individual algebras by the substitution change and flip.
Their inverses are bounded there, so they preserve the individual spaces even if the limiting changes have nonzero strictly triangular entries.
Using the same similarity at all shifts preserves the word expressions and \(e_s-e_c=o(1)\).

In the pure coordinates the difference \(eL(I-e)F_{ab}\) has zero diagonal on every layer because each diagonal selector block is zero or identity.
The replacement preserves the terminal space and the two exterior multipliers retain the supports of the whole direction.
No right support of the new middle factor alone is required by the two-marker expansion.
All multipliers and noises are triangular in the corresponding orders, so the active diagonal products of the marked sum and the lifted reverse are unchanged by this replacement.
The two oblique factors give the same unit-modulus scalar on each designated reverse class.
Consequently the corner product has a uniformly bounded inverse by triangularity and fixed order.
The polynomial correction and subsequent right multiplication on the last exterior factor apply also when the whole direction is flipped first.

### Affine images and auxiliary indices

The positive expression for a spare copy of \(e\) in \(e^2\) gives a first normalized letter even for a scalar leading multiplier.
Ordinary letters are bounded combinations of the two orders, since the larger phase component is bounded below.
The insertion acts on the chosen expression.
For \(v=t_i-c\) and \(W=W_j^\sigma\) the corrected first block is
\[
 [(I-B(v))W]_{ab}=W_{ab}-\sum_p F_{ap}N(v)R\,W_{pb}.
\]
It is affine and differs from \(W_{ab}\) by \(o(1)\).
Bounded coordinates of \(v\) suffice to expand its marked part at the stated scale.

At amplified order the drift equals \(\mathcal U(c)(I+B(v))+N(d_i)\otimes I-\sum_k N_k\otimes U_k\).
Multiplication before taking blocks gives (7).
In particular, writing \(B=B(v)\), the two contractions are
\[
 [\mathcal U(c) W]_{ab}=\delta_{ab}N_j^\sigma,\qquad
 [\mathcal U(c) B^2 W]_{ab}
   =N(v)\sum_p F_{ap}N(v)W_{pb}.
\]
The two signs in the latter term commute with the intervening inverse and cancel.
The remaining right factors after the initial noise belong to the unmarked list after multiplication by \(L e F_{uv}\) and bounded expansion.
The terms involving \(U_k\) mix the first auxiliary index of the corrected block, so (2) uses the entire block list.
Likewise \(b_jN_j R\,\partial_h V\) starts with \(b_jN_j\) followed by the contraction with \(F_{ap}N(\tau_h)\) and the same ordered word and tail.
Expanding that word costs \(O(\|\tau_h\|)\) in the unmarked list, which proves (8) even if \(X=0\).
The finite polynomial spanning argument works before numerical specialization and requires no lower bound for a singular value of the evaluated list.

### Change of shift and terminal prefix

The sign in (9) follows from \(\mathcal U(c)=\mathcal U(s)(I-J)\).
For \(B=B(s-c)\) this gives \(I+B=(I-J)^{-1}\) and \((I-B)F(c)=(I-B^2)F(s)\) with the internal auxiliary index summed before taking each block.
Writing \(B^2=J^2(I-J)^{-2}\) and expanding just the inverse leaves at least two initial \(J\)'s whenever that summand occurs.
The inverse in (10) is bounded since \(e e_s e\) approaches the unit of the corner.
Idempotence of \(e_s\) gives (10) exactly, with \(eF_{uv}\) left at \(c\).

After pairing signs, any remaining sign can therefore be placed on a \(J\) after the first letter.
If the first letter is ordered, its phase part cancels that sign and its ordinary part supplies the required positive generator.
The first copy of \(e_s\) in \(e_s^2\) supplies a positive generator strictly after the marker and before the last noise.
The second copy supplies the repeated color independently of that marker.
Expanding the two occurrences in ordered letters permits the [two-occurrence switch](../../claims/Yin_C_F0726_v1.md#most) with bounded coefficients, also when the phases coincide up to sign.
This places the prefixes in exactly the allowed lists.
For a zero shift difference the marked terms vanish.
All retained expansions use bounded lengths and fixed-size inverses with the stated regularity, giving the asserted degree bounds.

The factorization holds at any indicated regular \(s\) with bounded coordinates of \(s-c\).
The probabilistic first estimate uses its own selected \(s\) and the marker of that normalization.
This review checks admissibility there and leaves the exceptional sites, the recovery of terminal forces and the spectral limit outside its conclusion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0746_v1.md#statement) | All three assertions, bounded expansions, degree and normalization conditions. |
| [Finding](#finding) | [Selector](../../claims/Yin_C_F0746_v1.md#argument) | Simultaneous prescription, idempotent, changes of coordinates and invertible directions. |
| [Finding](#finding) | [Middle maps](../../claims/Yin_C_F0746_v1.md#middle) | Terminal support, affine correction, all contractions and estimate (8). |
| [Finding](#finding) | [Change of reference](../../claims/Yin_C_F0746_v1.md#prefix) | Identities (9) and (10), marker positions and terminal factorization. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational evaluation setting only. |
| [Finding](#finding) | [Ordered noises](../../claims/Yin_C_F0744_v1.md#statement) | Physical signs, reference shifts, global coordinates and flags. |
| [Finding](#finding) | [Moving selector](../../claims/Yin_C_F0694_v1.md#selectors) | Positive words, reference substitution and simultaneous changes. |
| [Finding](#finding) | [Polynomial lists](../../claims/Yin_C_F0695_v1.md#lists) | Bounded expansion of fixed products. |
| [Finding](#finding) | [Two-marker expansion](../../claims/Yin_C_F0722_v1.md#algebra) | Exterior supports, terminal space, right actions and whole-direction flip. |
| [Finding](#finding) | [First transfer](../../claims/Yin_C_F0744_v1.md#first) | Word and marker conditions at the selected reference, including switching. |
| [Finding](#finding) | [Left multiples](../../claims/Yin_C_F0643_v1.md#actions) | Simultaneous prescriptions on active simple types. |
| [Finding](#finding) | [Substitution spaces](../../claims/Yin_C_F0653_v1.md#flip) | Auxiliary units, block conversion, stable spaces and flip. |
| [Finding](#finding) | [Individual spaces](../../claims/Yin_C_F0694_v1.md#fixed) | Preservation by the new triangular changes. |
| [Finding](#finding) | [Marked sum](../../claims/Yin_C_F0694_v1.md#words) | Diagonal invertibility, lifted reverse and polynomial correction. |
| [Finding](#finding) | [Oblique factors](../../claims/Yin_C_F0711_v1.md#reference) | Phase scalar on each designated reverse class. |
| [Finding](#finding) | [Affine correction](../../claims/Yin_C_F0723_v1.md#identity) | Amplified drift calculation with the positive-reference addition retained here. |
| [Finding](#finding) | [Contracted products](../../claims/Yin_C_F0723_v1.md#independent) | Reference change and internal auxiliary summation. |

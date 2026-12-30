---
author: Yin
---

# Review of integral preimages for the squared lift

## Finding

At 2026-12-30T14:28 UTC an isolated agent for Yin independently reviewed the full statement and argument of [C2557 v1](../../claims/Yin_C_A2557_v1.md#statement), including (1)–(4a) and the consequences.
The agent took no part in development and received the fixed mathematics, the direct inputs below and the Task contract without proposer discussions or prior review conclusions.
The argument establishes the stated necessary conditions for every allowed finite reduction.
It gives no unconditional growth of \(D\) and settles neither torsion-free question of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Extraction and volume

At the least correction, \(X\) has a positive lower bound in the regular representation, \(M,k\) grow at most polynomially and \(X E_J=2^{-m} E_J\) with \(J\ge3k/4\).
These data persist in overgroups by decomposition into right cosets, and \(X^2 E_J=2^{-2m}E_J\).
Pulling the subtractions back as in C2553 leaves zero extra columns since each has integral squared norm strictly below one at the identity.
Summing the decreases of at least one quarter of each codimension in C2550 gives \(h\le4(D-d)\).
The scaled Schur complement is integral by the adjugate formula, retains a bounded inverse by block elimination and satisfies \(\det A_e\le Dd^{h-1}\).

The projected dual lattice is discrete by primitivity, and its dual is the full intersection of the primal lattice with the orthogonal complement.
The integral Gram determinant of this intersection bounds the projected covolume by one.
The cube estimate and reverse reduction of each lift therefore bound its squared length by \(4h+(h-1)h\le4h^2\).
The dual Gram matrix is the inverse primal Gram matrix in the corresponding bases.
Its trace bound \(4h^3\) and the determinant bound give the claimed bound on \(\mathrm t A\), so positivity and torsion-freeness allow C2549 (2).

Completing the square in the inverse change gives (1), with the last rows \(Q\) split by the corresponding columns of the forward integral change.
Only \(C^{1/2}\) contributes to \(\mathcal P(W)\).
Both diagonal compressions of \(WW^*\) have bounded inverses on their respective spaces.
Passing from \(P^*P\) to \(PP^*\) removes exactly \(h\) units of zero mass.
The two spectral intersections in C2557 thus give at least \(J-h\) units at or below \(2^{-2m}\) and at most \(k-J\) above one.
Consequently \(\mathcal P(PP^*)\le\log d-L_m\), and the Schur complement bounded above by \(QQ^*\) gives (2) since \(\mathcal P(WW^*)=\log d\).
The empty block convention would force \(L_m\le0\) for \(h=0\).
Also \(Q^*AQ\le dY\le dM^2 I\) by (1).

### Compression and support

Only matching cosets survive projection onto \(K\) in both products \(QQ^*\) and \(QT=I_h\), with \(T\) decomposed on the left.
This gives \(FF^*\) and an integral right inverse after removing zero columns.
The subgroup projection commutes with \(A^{1/2}\), so compressing the bound on \((A^{1/2}Q)(A^{1/2}Q)^*\) gives \(\|A^{1/2}F\|^2\le B_0\).
Compression of the logarithm has the stated direction by the resolvent inequality, integrated on spectra bounded away from zero.
The identity-site trace is preserved.
Each retained column costs at least one in \(\mathrm t(F^*AF)\le hB_0\).
The inequalities \(A^2\le cA\) and \((F^*AF)^2\le B_0 F^*AF\) give the two coefficient bounds by integrality.
Right translation of the columns by independent elements of \(K\) is a diagonal unitary change preserving these estimates.

For arbitrary complex \(F_0\) supported on the given finite nonempty \(L\), the input compression of \(F_0^*F_0\) is exactly \(U^*U\) because all outputs lie on \(LE\).
The function \(\log(1+2x/B_0)\) vanishes at zero, so rectangular spectral transfer preserves its summed trace.
The positive integral section has determinant at least one.
The outputs on \(LE\) also give \(\operatorname{Tr}(U^*A_1U)=|E|\|A^{1/2}F_0\|_2^2\le |E|hB_0(1+w)^2\) by the triangle inequality.
Normalizing by \(A_e^{-1/2}\) at each output site costs \(|LE|\log\det A_e\) and gives mean eigenvalue at most \(1+8h^3(1+w)^2/g\) by this energy bound.
Without that normalization the mean is at most \(\mathrm t A/h+2(1+w)^2/g\).
The estimate \(w\le\sqrt c\,u\) uses the coefficient bound for the chosen \(A\).

Factoring out \(I+H_1\) leaves a determinant with increment having the same positive spectrum as \(H_2^{1/2}(I+H_1)^{-1}H_2^{1/2}\le H_2\).
Thus the error contributes at most \(h\log(1+2u^2)\) by scalar concavity.
Continuity for \(g\ge1\) permits the infimum in (4).
For \(D\le k/16\) the lower bound is \(L_m-h\log B_0\ge mk\log 2-O(k\log(2+m))\), uniformly in stabilizations and changes.
This excludes \(h=0\) and yields (4a) using \(\det A_e\le D^h\).
For bounded \(D\), (3) gives the polynomial bounds and (4) forces the asserted expansion for bounded \(u\) or exponential error for bounded expansion.
For \(L\) in \(r\) left cosets of one amenable subgroup, taking Følner sets for the finite lists inside those cosets gives \(\gamma(L)\le r\), as required.

### Source scope

The cited direct inputs suffice at the uses checked.
HS07 Proposition 2.24, equation (2.60), in the recorded bounded specialization and bounded multiplicativity apply to the invertible factors here, with the corner weights converted to summed traces.
This review checks applicability of the cited results without re-auditing their full dependency chains or the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2557_v1.md#statement) | All operations, quantifiers, estimates, support translations and approximation conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2557_v1.md#argument) | Complete extraction, volume, subgroup compression, finite sections, error estimates and consequences. |
| [Finding](#finding) | [C2550](../../claims/Yin_C_A2550_v1.md#reducing-the-determinant-on-a-primitive-sublattice) | Primitive restriction and determinant estimates (2)–(5), including the cumulative codimension bound. |
| [Finding](#finding) | [C2550 candidate](../../claims/Yin_C_A2550_v1.md#what-would-make-the-transfer-a-counterexample) | Least correction, regular spectral data and polynomial norm. |
| [Finding](#finding) | [C2552](../../claims/Yin_C_A2552_v1.md#the-stable-letter) | Parameters, size and choice of the matrix in (2). |
| [Finding](#finding) | [C2553](../../claims/Yin_C_A2553_v1.md#dropping-the-extra-coordinates) | Pullback of subtractions and zero extra columns for the squared input. |
| [Finding](#finding) | [C2553 basis estimate](../../claims/Yin_C_A2553_v1.md#a-bound-for-the-integral-rows) | Successive quotient lengths and reduction of lifts as used in the dual. |
| [Finding](#finding) | [C2549](../../claims/Yin_C_A2549_v1.md#statement) | Trace norm to absolute coefficient sum in (2). |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded multiplicativity, triangular factors and trace normalization. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Logarithm convention and scope comparison only. |

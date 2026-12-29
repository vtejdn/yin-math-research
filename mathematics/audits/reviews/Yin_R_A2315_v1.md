---
author: Yin
---

# Independent review of Gram support recovery under transport

## Finding

At 2026-12-29T14:25 UTC I found the full [statement](../../claims/Yin_C_A2347_v1.md#statement) proved by the [argument](../../claims/Yin_C_A2347_v1.md#argument) through the initial decision, Git blob `e0c2be375f00777f8395bf80a716b496371ef15e`.
I reviewed the proposal for Yin as an isolated agent outside proof development, with the fixed text and its necessary inputs, without proposer discussion, defenses or prior findings on the proposal.

**The two coset decompositions.**
One final block suffices even for \(s=1\).
Otherwise at most \(s-2\) strict drops occur in \(s-1\) disjoint pairs of steps, so one pair preserves the partition throughout.
In the finite tracial von Neumann algebra of matrices, injectivity gives full support on both sides by polar decomposition.
Thus \(C,\gamma(C)\) are affiliated units over \(J\) by restriction to the subgroup copy, and cancellation in the stated order gives \(L=\gamma^2(A)A^{-1}\).
Left multiplication by \(B\) or \(BL\) preserves the right coset of a nonzero piece and cannot kill it, since these are bounded injective matrices over \(J\).
Each transformed block occupies at most one coset by \(\gamma^2K_i\le J\).
Equality with \(BLA\) forces as many occupied cosets as blocks, so there is no merger and the matching is a permutation.
Cancelling \(B\) and then taking the left quotient by \(\gamma^2(A)\) gives (6).

Each \(D_t\) is therefore fixed by some positive power.
An infinite orbit stays infinite under that power, so square summability forces the bounded transform to vanish there.
The inverse transform is valid in \(U_F\) since \(I-W^*W=(I+D_t^*D_t)^{-1}\) is injective.
Right multiplication by the cutoff and by \(D_t\) times the cutoff now separates the **left** cosets \(gF\).
After translating by \(g^{-1}\), every label lies in \(S^{-1}S\cap F\).
The stacked \(B_0\) has trivial kernel because a vector killed by every piece is killed by \(A\).
This justifies inversion of \(B_0^*B_0\) over \(F_0\) even for singular individual blocks.
The common odd power fixes \(U_{F_0}\) pointwise, while the square permutes the summands of \(R\).
These coprime powers give \(\gamma R=R\) without needing \(\gamma F_0=F_0\).

**Recovery and the reverse list.**
The common partition gives \(P=E_{K_i}X=E_JX\), so \(\gamma P\) is over \(J\).
The estimate \(\|A^*v\|^2\le s\|P^{1/2}v\|^2\) proves injectivity of \(P\) and boundedness of \(Y^*=A^*P^{-1/2}\) by extension from the dense range.
Then \(Y^*Y=A^*P^{-1}A=R^{-1}\), giving \(MM^*=(YY^*)^2\).
The positive square root belongs to the subgroup algebra, as does \(X\) after restoring \(P^{1/2}\).
In \(\gamma^{-1}(C^*)\) the adjoint inverts the labels without affecting the generated subgroup, and \(\gamma^{-1}\) shifts the reverse list by one.
In the example \(\gamma(B)^*=I+g e_{21}\), so multiplication gives the displayed integral unit, \(C=I\) and \(X_{11}=3-g^2-g^{-2}\).
This tests only (1).

**Scaled identity.**
Pulling back (2) and its adjoint gives the two lists in (3), including the strict inclusion obstruction.
After contraction normalization, absorbing the phase in \(\alpha(A)\) gives C2344 with \(d=\log|\lambda|>0\).
Its one-step inequality already rules out a finite negative logarithm, since then every \(L_{T/p_i}\) and \(L_{T-d}\) tends to the same finite limit.
For \(Z=E_HrX\), contraction of the middle factor in each product with its adjoint and compression give (8).
The spectral projections for \(X<e^{-t}\) and \(Z\ge|\lambda|e^{-t/2}\) have zero meet by (8).
Thus the trace below the latter threshold dominates the trace below the former, preserving divergence after an affine change of variable.
For \(r=1\) divergence holds directly.

Each such \(Z\) dominates every output Gram of the right \(H\)-coset pieces of \(rA\).
An injective piece with finite negative logarithm would force finiteness by the same spectral comparison and polar decomposition.
The partition hypothesis survives transport and scaling.
For \(s\le5\) a nontrivial partition supplies a singleton or pair, and torsion-freeness gives the pair a Haar circle parameter with at worst an integrable logarithmic singularity.
Thus each of \(S,\alpha^{-1}S,\beta^{-1}S\) lies in one right \(H\)-coset, giving \(H=\langle SS^{-1}\rangle\) and both inward inclusions.
Since \(\alpha(A)\alpha(t)^{-1}\) is an affiliated unit over \(\alpha H\) and \(H\le\alpha H\), (2) places every \(\alpha(t)\beta(u)^{-1}\) there for \(u\in S\).
Taking inverses and products gives \(\beta H\le\alpha H\), and the adjoint gives equality.
Commutation then makes both inverse images \(\gamma\)-invariant, so (3) supplies the reverse inclusions under the orbit condition.

**Sources and limits.**
I checked the cited interfaces and found no missing substantive source.
For C2344 I checked the one-step compression argument using the [recorded finite-tracial adaptation of FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) only for bounded invertibles in nonzero corners.
I did not re-audit the original paper.
The trace normalization leaves the compression and support arguments unchanged.
This review establishes necessary conditions for (2) and leaves the general nonnormal case and [A0006](../../tasks/Yin_T_A0006_v2.md#contract) open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2347_v1.md#statement) | Both lists, orbit exception, integral example and consequences of (2) with the stated scalar restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2347_v1.md#argument) | Whole proof including both coset cuts, powers, normalization, spectral estimates and subgroup inclusions. |
| [Finding](#finding) | [C2344](../../claims/Yin_C_A2344_v1.md#decision-reviewed-gram-entropy) | Normalized one-step inequality and divergence for the scaled identity. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Compression, positivity and application of the coset formula to the adjoint. |
| [Finding](#finding) | [C2319](../../claims/Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated inverses, subgroup copies, cutoff separation and recovery from an injective stack. |
| [Finding](#finding) | [C2341](../../claims/Yin_C_A2341_v1.md#decision-reviewed-strict-gram-test) | Ordinary scaled Gram specialization and absorption of the phase. |

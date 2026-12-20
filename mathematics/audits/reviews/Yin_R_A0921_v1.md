---
author: Yin
---

# Independent review of normalization at a finite matrix center

## Finding

At 2026-12-20T14:31 UTC an isolated agent for Yin independently checked the full statement and argument of [C963 v1](../../claims/Yin_C_A0963_v1.md#statement) as registered at 2026-12-20T14:27 UTC.
The reviewer had no part in proof development and received the fixed claim, its named inputs, applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#completion-criteria) without proposer discussion, defenses or prior findings on this claim.
The argument establishes all stated conclusions for any chosen admissible center, with the subsequence allowed to depend on it.
This finding covers the normalization lemma only and leaves Task completion outside its scope.

### Mathematical checks

For a full affine pencil the coefficient matrices cannot shrink a subspace, since the same dimension defect would hold over the free field.
The homogeneous finite test in C833 then applies with the constant coefficient included.
Perturbing the extra matrix to a unit preserves nonsingularity, and right multiplication by its inverse restores the affine form.
Conversely a polynomial factorization through fewer columns precludes any invertible evaluation.
Thus a fixed witness for \(M\) works eventually for \(M_j\).
For a pivot \(B\) of size \(n\), a nonzero scalar Schur complement gives a common witness for pivot and border by testing their direct sum.
In the zero case polynomial inner rank \(n\) bounds the evaluated border rank by \(nt\) at size \(t\).
The invertible pivot already contributes \(nt\), forcing every output entry to vanish.

The increment coefficient for \(h=(l,r,s)\) is \(-M_j(A)^{-1}(M_{j,l}\otimes e_{rs})\), where \(M_{j,l}\) multiplies \(x_l\).
This gives the stated product order and convergence.
At each fixed auxiliary size the free blocks range over all increments.
Vanishing of all word coefficients gives vanishing near zero and hence identically after clearing the ordinary determinant there.
Repeating a tuple \(k\) times transfers the conclusion from multiples of \(k\) to every size.
Conversely the consecutive superdiagonal entries select precisely the specified word, even with repeated letters, and zero increments test the empty word.
This also checks vanishing of every limiting coefficient when \(cM^{-1}d=0\).

The universal columns lie in a finite free module over a polynomial ring in finitely many commuting entries.
Coordinate projection and induction on the kernel give finite generation of their span.
Expanding the generators in the original columns gives a fixed finite set of words.
The identities for one further letter specialize with bounded polynomial coefficients through any rank drop.
Consequently the finite maximum \(\alpha_j\) is positive and convergent, tending to zero in the stipulated cancellation case.
The scaled coordinate columns guarantee a nonsingular minor.
Replacing one column of a maximal minor bounds each coordinate by one in modulus.
Images of word columns use the bounded identities, and images of scaled coordinate columns use the entries of \(B_{j,h}\) in those same scaled columns.
The empty word controls \(\widehat E_j\), while division by \(\alpha_j\) cancels the scale on coordinate columns and normalizes word outputs.
Thus all transformed data have a common convergent subsequence and the finite maximum of the transformed coefficients remains one in the limit.

After the repeated substitution, the two constant changes and the permutation are invertible over every unital complex algebra.
A two-sided inverse of the repeated diagonal gives a two-sided inverse of each copy in its diagonal block.
Cancellation in the prescribed order gives (2), so taking its first diagonal entry works without a stable finiteness hypothesis.
At finite matrix size \(t\), the changes involving \(P_j\) cancel in the determinant and the amplified \(M_j(A)^{-1}\) contributes \(\det M_j(A)^{-t}\).
This verifies (3), in particular \(\det H(A)=1\).

The nonzero limiting word gives an invertible \(K(Z)\) at auxiliary size \(a\) by nilpotence.
The first determinant identity then makes \(M(X)\) invertible at \(X=A\otimes I_a+Z\), and (3) makes \(H(X)\) invertible there.
The enlarged output at \(Z\) and the first diagonal block of (2) at this same \(X\) are both \(ka\)-square and equal for all sufficiently large \(j\).
Continuity of both inversions transports the nonzero output to \(uH(X)^{-1}v\), even if \(\alpha_j\) tends to zero.
The border test gives free-field nonvanishing.

### Source checks

I verified the algebraic rank and substitution inputs of C833 against [MSY23, Theorem 4.1](../../literature/pdf/MSY23.pdf#page=21) and [GGOW20, Theorem 1.4](../../literature/pdf/GGOW20.pdf#page=5) and [Theorem 1.17](../../literature/pdf/GGOW20.pdf#page=10).
The analytic Haar realization is unnecessary for these algebraic uses.
I checked the finite type hypothesis in [Stacks Project, Section 10.31, Lemma 10.31.3](https://stacks.math.columbia.edu/tag/00FM).
I accept these established inputs at statement and applicability depth without re-auditing the original proofs.
In PV21, [Definition 2.3 and Theorem 2.4](../../literature/pdf/PV21--arxiv-v2.pdf#page=10), [Definition 2.7](../../literature/pdf/PV21--arxiv-v2.pdf#page=15) and [Lemma 2.12](../../literature/pdf/PV21--arxiv-v2.pdf#page=19) match the repeated input convention and the ordered products with last input map \(B(Z)E\).
The empty word adds \(E\) to the columns considered locally.
The affine calculation supplies the identities directly.
I found no unresolved source use.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0963_v1.md#statement) | All hypotheses and conclusions, including any admissible center, cancellation and arbitrary unital algebra evaluations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0963_v1.md#argument) | Whole proof from the scalar witness through finite generation, rescaling, convergence and return to the original letters. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Inner rank, affine finite tests and rank bounds for the pivot and border. |
| [Finding](#finding) | [C_F0091](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity for the finite polynomial ring of the universal construction. |
| [Finding](#finding) | [PV21](../literature/PV21/readme.md#yin) | Matrix center, reachable columns and coefficient convention as comparison. |
